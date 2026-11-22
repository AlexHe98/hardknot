/**
 * Build unsimplified presentation of the fundamental group of a
 * 3-manifold triangulation.
 *
 * This essentially mirrors Regina's implementation of
 *      Triangulation<dim>::group(),
 * except that it has been specialised to `dim == 3`, and the simplification
 * step at the end has been removed.
 **/

#include "triangulation/dim3.h"

using regina::Face;
using regina::GroupExpression;
using regina::GroupPresentation;
using regina::Triangulation;

/**
 * Returns an unsimplified presentation of the fundamental group of the given
 * 3-manifold triangulation.
 *
 * The fundamental group is computed in the dual 2-skeleton. This means:
 *
 * - If the triangulation contains any ideal vertices, the fundamental group
 *   will be calculated as if each such vertex had been truncated.
 *
 * - In contrast, if the triangulation contains any invalid edges (i.e.,
 *   edges that are identified with themselves in reverse), the fundamental
 *   group will be computed _without_ truncating the projective plane cusps
 *   at midpoints of such edges. This means that, if a barycentric
 *   subdivision is performed on a such a triangulation, the result of this
 *   routine might change.
 *
 * \pre The given triangulation has at most one component.
 *
 * \exception FailedPrecondition This triangulation has more than one
 * component.
 *
 * \param tri the 3-manifold triangulation whose fundamental group should be
 * computed.
 *
 * \return the fundamental group.
 */
const GroupPresentation unsimplifiedGroup(const Triangulation<3>& tri) {
    if (tri.countComponents() > 1) {
        throw regina::FailedPrecondition("Computing fundamental group "
                "requires the triangulation to have ≤ 1 component");
    }
    GroupPresentation ans;
    if (tri.isEmpty()) {
        return ans;
    }

    // Each non-boundary not-in-forest triangle is a generator.
    // Each non-boundary edge is a relation.

    // Note: As we walk from left to right through the following expression,
    // the intermediate calculations should never become negative.
    size_t nGens = tri.countFaces<2>() - tri.countBoundaryFacets()
        + tri.countComponents() - tri.size();

    // Insert the generators.
    ans.addGenerator(nGens);

    // Find out which triangle corresponds to which generator.
    size_t* genIndex = new size_t[tri.countFaces<2>()];
    size_t i = 0;
    for (Face<3, 2>* f : tri.faces<2>()) {
        if (! (f->isBoundary() || f->inMaximalForest())) {
            genIndex[f->index()] = i++;
        }
    }

    // Run through each edge and insert the corresponding relations.
    regina::Simplex<3>* simp;
    int facet;
    Face<3, 2>* gen;
    for (Face<3, 1>* f : tri.faces<1>()) {
        if (! f->isBoundary()) {
            // Put in the relation.
            GroupExpression rel;
            for (auto& emb : *f) {
                simp = emb.simplex();
                facet = emb.vertices()[2];
                gen = simp->face<2>(facet);
                if (! gen->inMaximalForest()) {
                    // We define the "direction" for this dual edge to point
                    // from embedding gen->front() to embedding gen->back().
                    //
                    // Test whether we are traversing this dual edge forwards or
                    // backwards as we walk around the edge f.
                    if ((gen->front().simplex() == simp) &&
                            (gen->front().face() == facet))
                        rel.addTermLast(genIndex[gen->index()], 1);
                    else
                        rel.addTermLast(genIndex[gen->index()], -1);
                }
            }
            ans.addRelation(std::move(rel));
        }
    }

    // Tidy up.
    delete[] genIndex;
    return ans;
}

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Program expects exactly 1 argument: " <<
            "iso sig.\n";
        return 1;
    }
    const std::string sig = argv[1];
    regina::Triangulation<3> tri;
    try {
        tri = regina::Triangulation<3>::fromSig(sig);
    } catch (const regina::InvalidArgument& ia) {
        std::cerr << ia.what() << "\n";
        return 1;
    }

    // Compute unsimplified fundamental group, and print details.
    const GroupPresentation gp = unsimplifiedGroup(tri);
    std::cout << gp.countGenerators() << "\n";
    for (const GroupExpression& rel : gp.relations()) {
        std::cout << rel << "\n";
    }
    return 0;
}
