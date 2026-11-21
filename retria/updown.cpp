/**
 * Up-down simplification for 3-manifold triangulations.
 **/

#include <chrono>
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
    std::cout << "Triangulation size: " << tri.size() << "\n\n";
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

    // Run and time the attempted simplification.
    auto start = std::chrono::steady_clock::now();
    bool simplified = simplifyUpDown( tri, max23 );
    while (simplified) {
        simplified = simplifyUpDown( tri, max23 );
    }
    auto end = std::chrono::steady_clock::now();
    std::chrono::duration<double> timeInSeconds = end - start;
    std::cout << "Time: " << timeInSeconds << "\n";
    std::cout << tri.isoSig() << "\n";
    std::cout << "Triangulation size: " << tri.size() << "\n";
    return 0;
}
