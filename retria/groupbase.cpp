/**
 * Build unsimplified presentation of the fundamental group of a
 * 3-manifold triangulation.
 *
 * This essentially mirrors Regina's implementation of
 *      Triangulation<dim>::group(),
 * except that it has been specialised to `dim == 3`, and the simplification
 * step at the end has been removed.
 **/

#include "groupbase.h"

using regina::Face;
using regina::GroupExpression;
using regina::GroupPresentation;
using regina::Triangulation;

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
