/**
 * Use GAP to attempt to simplify the fundamental group of a 3-manifold
 * triangulation down to zero generators.
 *
 * Of course, this can only succeed if the triangulation is homeomorphic to
 * the 3-sphere.
 **/

#include <chrono>
#include "gap/libgap-api.h"
#include "utilities/randutils.h"
#include "groupbase.h"
#include "updownbase.h"

// The value of max23 for randomising triangulations via simplifyUpDown().
#define MAX23 8

int main(int argc, char* argv[]) {
    if (argc < 2 || argc > 3) {
        std::cerr << "Program expects either 1 or 2 arguments: " <<
            "iso sig, and optional number of randomisation attempts.\n";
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
    size_t attempts = 0;
    if (argc == 3) {
        // Get user-supplied attempts value.
        try {
            attempts = std::stoull(argv[2]);
        } catch (const std::exception& e) {
        std::cerr << "Failed to convert argument '" << argv[2] <<
            "' to size_t: " << e.what() << "\n";
        return 1;
        }
    }

    // Ensure we get different results when calling this script repeatedly.
    regina::RandomEngine::reseedWithHardware();

    // GAP initialisation.
    char* gap_argv[] = {
        const_cast<char*>("gap"),
        const_cast<char*>("-l"),
        const_cast<char*>("/usr/share/gap"),
        const_cast<char*>("-q"),    // Quiet mode
        const_cast<char*>("--nointeract"),
        nullptr
    };
    int gap_argc = 5;
    GAP_Initialize(gap_argc, gap_argv, nullptr, nullptr, 1);

    // Using GAP, attempt to simplify presentations of the fundamental group
    // arising from various triangulations of the same 3-manifold.
    for (size_t i = 0; i <= attempts; ++i) {
        auto start = std::chrono::steady_clock::now();
        if (i > 0) {
            // Simplification failed with the original triangulation, so try
            // to randomise it by running simplifyUpDown() with the
            // alwaysModify set to true.
            std::cout << "Randomisation attempt #" << i << "\n";
            simplifyUpDown( tri, MAX23, true /* alwaysModify */ );
        }
        std::cout << tri.isoSig() << "\n";
        regina::GroupPresentation gp = group(tri);
        size_t numRels = gp.countRelations();
        auto end = std::chrono::steady_clock::now();
        std::chrono::duration<double> timeInSeconds = end - start;
        std::cout << "Time: " << timeInSeconds << "\n";
        std::cout << "Generators: " << gp.countGenerators() <<
            ", Relations: " << numRels << "\n\n";
        if (numRels == 0) {
            break;
        }
    }
    return 0;
}
