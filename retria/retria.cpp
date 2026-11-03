/**
 * Attempts to find a smaller triangulation by retriangulating using Pachner
 * moves.
 **/

#include <chrono>
#include <iostream>
#include <string>
#include "triangulation/dim3.h"

using regina::Triangulation;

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
