/**
 * Randomise 3-manifold triangulations.
 **/

#include "triangulation/dim3.h"
#include "updownbase.h"

int main(int argc, char* argv[]) {
    if (argc < 2 || argc > 3) {
        std::cerr << "Program expects either 1 or 2 arguments: " <<
            "iso sig, and optional max23.\n";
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
    ssize_t max23 = -1;
    if (argc == 3) {
        // Get user-supplied max23 value.
        try {
            max23 = std::stoll(argv[2]);
        } catch (const std::exception& e) {
        std::cerr << "Failed to convert max23 argument '" << argv[2] <<
            "' to ssize_t: " << e.what() << "\n";
        return 1;
        }
    }

    // Ensure we get different results when calling this script repeatedly.
    regina::RandomEngine::reseedWithHardware();

    // Randomise by running simplifyUpDown() with the alwaysModify option set
    // to true.
    simplifyUpDown( tri, max23, true /* alwaysModify */ );
    std::cout << tri.isoSig() << "\n";
    return 0;
}
