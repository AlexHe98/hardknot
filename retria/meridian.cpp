/**
 * Realise the meridian and longitude as a pair of boundary edges of a
 * triangulated knot exterior.
 *
 * Adapted from Regina's Triangulation<3>::meridianLongitude().
 **/

#include "gap/libgap-api.h"
#include "triangulation/dim3.h"
#include "groupbase.h"
#include "updownbase.h"

using regina::Edge;
using regina::Triangulation;

namespace {
    // A variant of 3-sphere recognition whose priority is to be fast,
    // at the expense of possibly returning a false negative.
    //
    // If this routine returns true, then t is definitely a 3-sphere.
    //
    // If this routine returns false, then we have good reason to
    // believe that t is not a 3-sphere, though we cannot be certain.
    //
    // It is assumed that t is a connected homology sphere (and so,
    // in particular, we do not bother computing homology).
    //
    // It is possible that this routine will retriangulate t.
    //
    // PRE: t does not have any locked simplices or facets.
    //
    bool fastSphere(Triangulation<3>& t) {
        // Try simplifying the triangulation - see if we can make it
        // small enough to get a precise answer.
        while (t.simplify())
            ;

        if (t.size() <= 10) {
            // This is small enough to just find the answer exactly.
            return t.isSphere();
        }

        // It seems quite hard to find a 3-sphere triangulation that
        // Regina *cannot* simplify to one tetrahedron, so at this point
        // we already suspect that t is not a 3-sphere.  However, we
        // will try a few more things before giving up.

        //TODO Replace Regina group with GAP computation.

        // Note that group() already tries to simplify the group presentation.
        if (t.group().countGenerators() == 0) {
            // Poincare conjecture says yes!
            return true;
        }

        // At this point we suspect very strongly that t is not a 3-sphere.

        // Still: try kicking it, just in case.
        t.subdivide();
        while (t.simplify())
            ;
        if (t.size() <= 10)
            return t.isSphere();

        // Okay: both the triangulation and the fundamental group have
        // resisted our simplification attempts - let's call this a
        // non-sphere and return without spending more time.
        return false;
    }
}   // anonymous namespace

/**
 * Modifies the given triangulated knot exterior so that the meridian and
 * algebraic longitude each follow a single boundary edge, and returns these
 * two edges.
 *
 * Assuming that the input is a real triangulation of the exterior of a knot
 * in the 3-sphere, this routine:
 *
 * - identifies the meridian of the knot exterior, and also the algebraic
 *   longitude (i.e., the non-trivial simple closed curve on the boundary
 *   whose homology in the 3-manifold is trivial);
 *
 * - layers additional tetrahedra on the boundary if necessary so that each
 *   of these curves is represented by a single boundary edge;
 *
 * - returns these two (possibly new) boundary edges.
 *
 * This routine uses fast heuristics to locate the meridian; as a result,
 * **it does not guarantee to terminate**. If it does return, then it
 * guarantees that the result is correct.
 *
 * This routine is fairly restrictive in what triangulations it can work
 * with: it requires the triangulation to be one-vertex and have real (not
 * ideal) boundary.
 *
 * If the meridian and algebraic longitude are already both represented by
 * single boundary edges, then it is guaranteed that, if this routine does
 * terminate, it will _not_ modify the triangulation, and will simply return
 * these two boundary edges.
 *
 * \pre The underlying 3-manifold is known to be the exterior of a knot in
 * the 3-sphere.
 * \pre The given triangulation has precisely one vertex, and its (unique)
 * boundary component is formed from two triangles.
 *
 * \warning This routine may modify the triangulation, as explained above,
 * which will have the side-effect of invalidating any existing Vertex, Edge
 * or Triangle references.
 *
 * \warning If you have an _ideal_ triangulation of a knot complement, you
 * _must_ first run truncateIdeal() and then simplify the resulting
 * triangulation to have two boundary triangles.
 *
 * \exception FailedPrecondition The given triangulation is not a valid
 * one-vertex orientable triangulation with homology `Z`, and with a
 * two-triangle torus as its one and only boundary component. Note that this
 * does not capture all of the preconditions for this routine, but it does
 * capture those that are easy to test.
 *
 * \exception UnsolvedCase An integer overflow occurred during the
 * computation.
 *
 * \exception LockViolation At least one of the two boundary triangles is
 * currently locked. This exception will be thrown before any changes are
 * made. See Simplex<3>::lockFacet() for further details on how such locks
 * work and what their implications are.
 *
 * \return a pair `(m, l)`, where `m` is the boundary edge representing the
 * meridian and `l` is the boundary edge representing the algebraic longitude
 * of the knot exterior (after the given triangulation has been modified if
 * necessary).
 */
std::pair<Edge<3>*, Edge<3>*> meridianLongitude(Triangulation<3>& tri) {
    // The easy part: find the algebraic longitude.
    // This routine also handles all our basic sanity checks.
    Edge<3>* l = tri.longitude();

    // Fetch the three boundary edges.
    // The longitude will be e[0].
    // Since we are modifying the triangulation, we must not
    // reference edges, but rather tetrahedra.
    regina::BoundaryComponent<3>* bc = tri.boundaryComponents().front();
    Edge<3>* e[3];

    int i;
    for (i = 0; i < 3; ++i)
        e[i] = bc->edge(i);

    if (l == e[1])
        std::swap(e[0], e[1]);
    else if (l == e[2])
        std::swap(e[0], e[2]);

    regina::Tetrahedron<3>* bdryTet[3];
    int bdryEdge[3];
    for (i = 0; i < 3; ++i) {
        bdryTet[i] = e[i]->front().simplex();
        bdryEdge[i] = e[i]->front().edge();
    }

    // Our next task is to find the meridian.
    // We do this by repeatedly filling along candidate curves until we
    // obtain a 3-sphere.
    // A candidate curve must cut the longitude exactly once.
    for (long merCut = 0; ; ++merCut) {
        {
            // std::cerr << "Trying filling: " << 1 << ',' << merCut << ','
            //     << (merCut + 1) << std::endl;
            Triangulation<3> t(tri, false, false);
            t.fillTorus(
                t.simplex(bdryTet[0]->index())->edge(bdryEdge[0]),
                t.simplex(bdryTet[1]->index())->edge(bdryEdge[1]),
                t.simplex(bdryTet[2]->index())->edge(bdryEdge[2]),
                1, merCut, merCut + 1);
            // std::cerr << "Filled: " << t.neoSig() << std::endl;
            if (fastSphere(t)) {
                while (merCut > 0) {
                    // Layer over boundary edge 2.
                    bdryTet[2] = tri.layerOn(bdryTet[2]->edge(bdryEdge[2]));
                    bdryEdge[2] = 5;
                    std::swap(bdryTet[1], bdryTet[2]);
                    std::swap(bdryEdge[1], bdryEdge[2]);
                    --merCut;
                }
                return std::make_pair(
                    tri.simplex(bdryTet[1]->index())->edge(bdryEdge[1]),
                    tri.simplex(bdryTet[0]->index())->edge(bdryEdge[0]));
            }
        }
        {
            // std::cerr << "Trying filling: " << 1 << ','
            //     << (merCut + 1) << ',' << merCut << std::endl;
            Triangulation<3> t(tri, false, false);
            t.fillTorus(
                t.simplex(bdryTet[0]->index())->edge(bdryEdge[0]),
                t.simplex(bdryTet[1]->index())->edge(bdryEdge[1]),
                t.simplex(bdryTet[2]->index())->edge(bdryEdge[2]),
                1, merCut + 1, merCut);
            // std::cerr << "Filled: " << t.neoSig() << std::endl;
            if (fastSphere(t)) {
                while (merCut > 0) {
                    // Layer over boundary edge 1.
                    bdryTet[1] = tri.layerOn(bdryTet[1]->edge(bdryEdge[1]));
                    bdryEdge[1] = 5;
                    std::swap(bdryTet[1], bdryTet[2]);
                    std::swap(bdryEdge[1], bdryEdge[2]);
                    --merCut;
                }
                return std::make_pair(
                    tri.simplex(bdryTet[2]->index())->edge(bdryEdge[2]),
                    tri.simplex(bdryTet[0]->index())->edge(bdryEdge[0]));
            }
        }
    }
}

int main() {
    //TODO
    return 0;
}
