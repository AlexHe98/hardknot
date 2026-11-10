/**
 * Attempts to find a smaller triangulation by retriangulating using Pachner
 * moves.
 **/

#include <chrono>
#include <iostream>
#include <string>
#include "triangulation/dim3.h"

using regina::Edge;
using regina::Triangulation;

/**
 * If possible, returns the triangulation obtained by performing the
 * requested pillow flip.
 *
 * If the requested move is not allowed, then this routine returns no value.
 *
 * Specifically, a pillow flip must be performed on an edge of degree 2. The
 * flip involves the two tetrahedra incident to the edge, together with a
 * third tetrahedron which is glued to one of the four faces opposite the
 * edge. The location of the third tetrahedron is specified by:
 * - `incidentTet`, which indicates which of the first two tetrahedra is
 *   glued to the third tetrahedron.
 * - `oppositeVert`, which indicates which vertex of the edge is opposite the
 *   third tetrahedron.
 *
 * The given triangulation `tri` will not be changed.
 *
 * \param tri the triangulation on which to perform the pillow flip.
 * \param edgeIndex the index of the edge about which to perform the pillow
 * flip.
 * \param incidentTet indicates the tetrahedron glued to the third
 * tetrahedron. This must be either 0 or 1.
 * \param oppositeVert indicates the vertex opposite the third tetrahedron.
 * This must be either 0 or 1.
 *
 * \return the new triangulation obtained by performing the requested pillow
 * flip, or no value if the move cannot be performed.
 */
std::optional<Triangulation<3>> withPillowFlip(
        const Triangulation<3>& tri, size_t edgeIndex,
        int incidentTet, int oppositeVert) {
    Edge<3>* edge = tri.edge(edgeIndex);
    if (edge->degree() != 2) {
        return {};
    }
    auto emb = edge->embedding(incidentTet);
    auto untouchedEmb = edge->embedding(1 - incidentTet);
    if (emb.tetrahedron() == untouchedEmb.tetrahedron()) {
        // Edge meets same tetrahedron twice.
        return {};
    }
    int faceNum = emb.vertices()[oppositeVert];
    auto otherTet = emb.tetrahedron()->adjacentTetrahedron(faceNum);
    if ( otherTet == emb.tetrahedron() ||
            otherTet == untouchedEmb.tetrahedron() ) {
        // Third tetrahedron coincides with one of the first two.
        return {};
    }

    // We have three distinct tetrahedra in the correct configuration, so we
    // can certainly perform the requested pillow flip. Here we realise it as
    // a composition of a 2-3 move followed by a 3-2 move.
    Triangulation<3> newTri(tri);
    auto newTet = newTri.tetrahedron( untouchedEmb.tetrahedron()->index() );
    bool success = newTri.pachner( newTri.triangle(
                emb.tetrahedron()->triangle(faceNum)->index() ) );
    assert(success);
    success = newTri.pachner( newTet->edge( untouchedEmb.edge() ) );
    assert(success);
    return newTri;
}

/**
 * If possible, returns the triangulation obtained by performing the
 * requested prism flip.
 *
 * If the requested move is not allowed, then this routine returns no value.
 *
 * In particular, a prism flip must be performed on an edge of degree 5
 * (among other conditions).
 *
 * The given triangulation `tri` will not be changed.
 *
 * \param tri the triangulation on which to perform the prism flip.
 * \param edgeIndex the index of the edge about which to perform the prism
 * flip.
 *
 * \return the new triangulation obtained by performing the requested prism
 * flip, or no value if the move cannot be performed.
 */
std::optional<Triangulation<3>> withPrismFlip(
        const Triangulation<3>& tri, size_t edgeIndex) {
    Edge<3>* edge = tri.edge(edgeIndex);
    if (edge->degree() != 5) {
        return {};
    }

    // The edge-degree should come from two tetrahedra which are incident
    // twice each, plus a third tetrahedron. The prism flip consists of a 2-3
    // move on the first two tetrahedra, followed by a 3-2 move on the edge.
    std::unordered_map<size_t, size_t> faceIncidences;
    std::unordered_map<size_t, size_t> oddTets;
    for (size_t embi = 0; embi < edge->degree(); ++embi) {
        const auto& emb = edge->embedding(embi);

        // Count the incidence of a face to the edge.
        size_t faceIndex = emb.tetrahedron()->triangle(
                emb.vertices()[3] )->index();
        faceIncidences[faceIndex]++;

        // Check tetrahedron incidence parity.
        size_t teti = emb.tetrahedron()->index();
        auto it = oddTets.find(teti);
        if (it == oddTets.end()) {
            oddTets[teti] = embi;
        } else {
            oddTets.erase(it);
        }
    }
    if (oddTets.size() != 1) {
        return {};
    }
    auto untouchedEmb = edge->embedding( oddTets.begin()->second );
    for (const auto& [faceIndex, incidenceCount] : faceIncidences) {
        if (incidenceCount != 2) {
            continue;
        }
        Triangulation<3> newTri(tri);
        auto newTet = newTri.tetrahedron(
                untouchedEmb.tetrahedron()->index() );
        if ( newTri.pachner( newTri.triangle(faceIndex) ) ) {
            if ( newTri.pachner( newTet->edge( untouchedEmb.edge() ) ) ) {
                return newTri;
            }
        }

        // If a prism flip is available, then the initial 2-3 move is
        // performed on the unique triangle incident to the edge exactly
        // twice. Hence, if we reach this point, then we know that no prism
        // flip is available.
        return {};
    }
    return {};
}

bool isSmaller(const Triangulation<3>& tri, size_t initSize) {
    return tri.size() < initSize;
}

int main(int argc, char* argv[]) {
    // We expect precisely the following arguments:
    //  (1) Iso sig
    //  (2) Height
    //  (3) Number of threads
    if (argc != 4) {
        std::cerr << "Program expects exactly 3 arguments: " <<
            "iso sig, height, and number of threads.\n";
        return 1;
    }
    Triangulation<3> tri;
    try {
        tri = Triangulation<3>::fromSig(argv[1]);
    } catch (const regina::InvalidArgument& ia) {
        std::cerr << ia.what() << "\n";
        return 1;
    }
    std::cout << "Triangulation size: " << tri.size() << "\n";
    int height, threads;
    try {
        height = std::stoi(argv[2]);
    } catch (const std::exception& e) {
        std::cerr << "Failed to convert height argument '" << argv[2] <<
            "' to int: " << e.what() << "\n";
        return 1;
    }
    std::cout << "Retriangulating up to height " << height << "\n";
    try {
        threads = std::stoi(argv[3]);
    } catch (const std::exception& e) {
        std::cerr << "Failed to convert threads argument '" << argv[3] <<
            "' to int: " << e.what() << "\n";
        return 1;
    }
    std::cout << "Number of threads: " << threads << "\n\n";

    // Retriangulate.
    auto start = std::chrono::steady_clock::now();
    bool foundSmaller = tri.retriangulate( height, threads,
            nullptr /* tracker */, isSmaller, tri.size() );
    auto end = std::chrono::steady_clock::now();
    std::chrono::duration<double> timeInSeconds = end - start;
    std::cout << "Time: " << timeInSeconds << "\n";
    if (foundSmaller) {
        std::cout << "Successfully simplified!\n";
    } else {
        std::cout << "Failed to simplify\n";
    }
    return 0;
}
