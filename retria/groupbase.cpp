/**
 * Build unsimplified presentation of the fundamental group of a
 * 3-manifold triangulation.
 *
 * This essentially mirrors Regina's implementation of
 *      Triangulation<dim>::group(),
 * except that it has been specialised to `dim == 3`, and the simplification
 * step at the end has been removed.
 **/

#include "gap/libgap-api.h"
#include "groupbase.h"

using regina::Face;
using regina::GroupExpression;

// Anonymous namespace for various helper routines.
namespace {
    /**
     * Evaluates the given expression using GAP and returns the first result.
     *
     * \warning Calls to this function _must_ occur within a GAP_Enter() /
     * GAP_Leave() block.
     *
     * \exception std::runtime_error GAP did not produce a usable result. 
     */
    Obj gapEval(const std::string& expr) {
        Obj results = GAP_EvalString( expr.c_str() );
        if ( !results || GAP_LenList(results) == 0 ) {
            throw std::runtime_error("GAP returned empty result");
        }

        // Each element of results is a list of length at most 5, such that
        // the first two entries are:
        // (1) `true` iff evaluation succeeded
        // (2) the result of the evaluation
        Obj firstResult = GAP_ElmList( results, 1 );
        if ( GAP_ElmList( firstResult, 1 ) != GAP_True ) {
            throw std::runtime_error("GAP error evaluation: " + expr);
        }
        return GAP_ElmList( firstResult, 2 );
    }
}   // anonymous namespace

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

GroupPresentation gapSimplify(const GroupPresentation& gp) {
    int gapOK = GAP_Enter();
    if (!gapOK) {
        GAP_Leave();
        throw std::runtime_error("GAP_Enter() failed");
    }

    // Regina's GroupPresentation::gap() returns GAP code which reconstructs
    // the same group presentation in the variable g. We can then use GAP's
    // TzGoGo to simplify this.
    GAP_EvalString( gp.gap().c_str() );
    GAP_EvalString(R"(
    P := PresentationFpGroup(g);;
    TzGoGo(P);;
    Simp := FpGroupPresentation(P);;
    SimpGens := FreeGeneratorsOfFpGroup(Simp);;
    SimpRels := RelatorsOfFpGroup(Simp);;
    )");

    // To pass the simplified relators back to Regina, we need to relabel the
    // generators to be 0-indexed.
    GAP_EvalString(R"(
    n := Length(GeneratorsOfPresentation(P));;
    genNames := List([0..n-1], i -> Concatenation("g", String(i)));;
    F := FreeGroup(genNames);;
    gens := GeneratorsOfGroup(F);;
    mappedRels := List(SimpRels, r -> MappedWord(r, SimpGens, gens));;
    G := F / mappedRels;;

    ExpandedString := function(word, generators)
        local extRep, ans, i, g, e;
        extRep := ExtRepOfObj(word);
        ans := "";
        for i in [1, 3 .. Length(extRep)-1] do
            if i > 1 then Append(ans, "*"); fi;
            g := String(generators[extRep[i]]);
            e := extRep[i+1];
            if e = 1 then
                Append(ans, g);
            else
                Append(ans, Concatenation(g, "^", String(e)));
            fi;
        od;
        return ans;
    end;;

    rels := List(RelatorsOfFpGroup(G), r -> ExpandedString(r, gens));;
    )");
    Obj gapGens = GAP_ValueGlobalVariable("gens");
    size_t numGens = static_cast<size_t>( GAP_LenList(gapGens) );
    Obj gapRels = GAP_ValueGlobalVariable("rels");
    size_t numRels = static_cast<size_t>( GAP_LenList(gapRels) );

    // Rewrite the relators as a vector of strings.
    // Recall that GAP is 1-indexed.
    std::vector<std::string> rels;
    rels.reserve(numGens);
    for (size_t i = 1; i <= numRels; ++i) {
        std::string r{ GAP_CSTR_STRING( GAP_ElmList(gapRels, i) ) };

        // Adjust r to a suitable format for Regina.
        std::replace( r.begin(), r.end(), '*', ' ' );
        rels.push_back(r);
    }

    // Make sure to leave GAP before building and returning the simplified
    // Regina group presentation.
    GAP_Leave();
    return { numGens, rels };
}
