/**
 * Up-down simplification.
 *
 * Mirrors the new Triangulation<3>::simplifyUpDown() function which is
 * expected to be released as part of Regina 8.0.
 **/

#include <chrono>
#include "triangulation/dim3.h"

// Affects the number of random 4-4 moves attempted during simplification.
#define MINIMUM_COEFF_4_4 5
#define SCALE_4_4_DIVISOR 20

using regina::RandomEngine;
using regina::Triangulation;

/**
 * Internal simplification routine using only 2-0 and 2-1 moves.
 *
 * This routine directly modifies the given triangulation.
 */
bool upDownDescentToLocalMinimum_(Triangulation<3>& tri) {
    // This is a pared-down version of Triangulation<3>::simplifyToLocalMinimum(),
    // which mirrors the new
    //      Triangulation<3>::simplifyToLocalMinimumInternal<SimplifyContext:UpDownDescent>()
    // function which is expected to be released as part of Regina 8.0.

    bool changed = false;   // Has anything changed ever (for return value)?
    bool changedNow = true; // Did we just change something (for loop control)?
    while (changedNow) {
        changedNow = false;

        // Look for internal simplifications.
        for ( regina::Edge<3>* edge : tri.edges() ) {
            if ( tri.move20(edge) ) {
                changedNow = changed = true;
                break;
            }
            if ( tri.move21(edge, 0) ) {
                changedNow = changed = true;
                break;
            }
            if ( tri.move21(edge, 1) ) {
                changedNow = changed = true;
                break;
            }
        }
        if (changedNow) {
            continue;
        }
        for ( regina::Vertex<3>* vertex : tri.vertices() ) {
            if ( tri.move20(vertex) ) {
                changedNow = changed = true;
                break;
            }
        }
        if (changedNow) {
            continue;
        }
    }

    return changed;
}

/**
 * Internal simplification routine using only 2-0, 2-1 and 4-4 moves.
 *
 * This routine directly modifies the given triangulation.
 */
bool upDownDescent_(Triangulation<3>& tri) {
    // This is a pared-down version of Triangulation<3>::simplify(), which
    // mirrors the new
    //      Triangulation<3>::simplifyInternal<SimplifyContext:UpDownDescent>()
    // function which is expected to be released as part of Regina 8.0.

    bool changed;

    // Reduce to a local minimum.
    changed = upDownDescentToLocalMinimum_(tri);

    // Variables used for selecting random 4-4 moves.
    std::vector<std::pair<regina::Edge<3>*, int>> fourFourAvailable;
    std::pair<regina::Edge<3>*, int> fourFourChoice;

    size_t fourFourAttempts, fourFourCap;
    int axis;

    while (true) {
        // --- Random 4-4 moves ---

        // For a large triangulation which might otherwise be very
        // difficult to simplify, it can help to try a bit harder here.
        size_t coeff44 = tri.size() / SCALE_4_4_DIVISOR;
        if ( coeff44 < MINIMUM_COEFF_4_4 ) {
            coeff44 = MINIMUM_COEFF_4_4;
        }
        fourFourAttempts = fourFourCap = 0;
        while (true) {
            // Calculate the list of available 4-4 moves.
            fourFourAvailable.clear();
            // Use edges() to ensure the skeleton has been calculated.
            for ( regina::Edge<3>* edge : tri.edges() ) {
                for (axis = 0; axis < 2; axis++) {
                    if ( tri.has44(edge, axis) ) {
                        fourFourAvailable.emplace_back(edge, axis);
                    }
                }
            }

            // Increment fourFourCap if needed.
            if (fourFourCap < coeff44 * fourFourAvailable.size())
                fourFourCap = coeff44 * fourFourAvailable.size();

            // Have we tried enough 4-4 moves?
            if (fourFourAttempts >= fourFourCap) {
                break;
            }

            // Perform a random 4-4 move on the clone.
            fourFourChoice = fourFourAvailable[
                RandomEngine::rand(fourFourAvailable.size())];
            tri.move44(fourFourChoice.first, fourFourChoice.second);

            // See if we can simplify now.
            if ( upDownDescentToLocalMinimum_(tri) ) {
                // We have successfully simplified!
                // Start all over again.
                fourFourAttempts = fourFourCap = 0;
            } else {
                ++fourFourAttempts;
            }
        }

        // At this point we have decided that 4-4 moves will help us
        // no more.
        break;
    }

    return changed;
}

/**
 * Attempts to simplify the given triangulation by making increasingly long
 * sequences of random 2-3 moves, and then simplifying back down.
 *
 * This is a well-climbing heuristic that can be used when
 * Triangulation<3>::simplify() fails. It is partly inspired by techniques
 * used in both the Triangulation<4>::simplifyUpDown() routine, as well as
 * SnapPea's randomize_triangulation() routine.
 *
 * This routine directly modifies the given triangulation. If the
 * triangulation is currently oriented, then this operation will preserve the
 * orientation.
 *
 * If any tetrahedra and/or triangles are locked, these locks will be
 * respected: that is, this routine will avoid any moves that would violate
 * these locks (and in particular, no LockViolation exceptions should be
 * thrown). Of course, however, having locks may make the simplification less
 * effective in reducing the number of tetrahedra.
 *
 * \param tri the triangulation on which to attempt simplification.
 * \param max23 the maximum number of consecutive random 2-3 moves to perform
 * in a single "up" sequence. Note that this routine will usually attempt
 * several "up" sequences of differing lengths, and in particular may
 * eventually pass through triangulations with more than `tri.size() + max23`
 * tetrahedra. If this is -1, then a sensible default will be chosen.
 * \param alwaysModify `true` if the given triangulation should always be
 * modified after this operation, even if the final endpoint has more
 * tetrahedra than the triangulation began with, or `false` if the given
 * triangulation should only be modified if this operation succeeded in
 * strictly reducing the total number of tetrahedra.
 *
 * \return `true` if and only if the number of tetrahedra was strictly
 * reduced.
 */
bool simplifyUpDown(
        Triangulation<3>& tri, ssize_t max23=-1, bool alwaysModify=false ) {
    // This is a pared-down version of the new
    //      Triangulation<3>::simplifyUpDown()
    // function, which is expected to be released as part of Regina 8.0.

    if ( (not alwaysModify) and tri.size() <= 1 ) {
        return false;
    }

    // We want our default max23 to be big enough that this routine is often
    // effective at simplifying triangulations that are otherwise difficult
    // to simplify (otherwise there's not much point in using this routine).
    // On the other hand, we don't want the default value to result in
    // prohibitively long running times.
    if ( max23 < 0 ) {
        max23 = 128;
    }
    size_t origSize = tri.size();

    // Set up a temporary working triangulation, just in case we end up making
    // things worse, not better.
    Triangulation<3> working( tri, false, true );

    // Random 2-3 moves.
    for ( ssize_t consec23 = 1; consec23 < 2 * max23; consec23 *= 2 ) {
        ssize_t perform23 = ( consec23 < max23 ) ? consec23 : max23;

        int coeffReps = 6;
        for ( int rep = 1; rep <= coeffReps; ++rep ) {
            // Attempt perform23 consecutive random 2-3 moves.
            for ( ssize_t i = 0; i < perform23; ++i ) {
                // Pick a random triangle through which to do a 2-3 move.
                regina::Triangle<3>* triangle = working.triangle(
                        RandomEngine::rand( working.countTriangles() ) );
                working.pachner(triangle);
            }

            // Start by simplifying using only 2-0, 2-1 and 4-4 moves (in
            // particular, no 3-2 moves, since we don't want to immediately undo
            // all the random 2-3 moves we just did). This hopefully pushes
            // subsequent moves to go somewhere new.
            upDownDescent_(working);
            working.simplify();
            if ( working.size() < origSize ) {
                // We already simplified, so we might as well stop now.
                tri.swap(working);
                return true;
            }
        }
    }

    // Finish up by trying really hard to simplify.
    bool simplified = working.simplify(); // Did working.simplify() succeed?
    while (simplified) {
        simplified = working.simplify();
    }
    simplified = ( working.size() < origSize ); // Did we reduce size overall?
    if ( simplified or alwaysModify ) {
        tri.swap(working);
    }
    return simplified;
}

int main(int argc, char* argv[]) {
    // We expect precisely the following arguments:
    //  (1) Iso sig
    //  (2) Max23
    //  (3) Number of threads
    if (argc < 2 || argc > 3) {
        std::cerr << "Program expects either 1 or 2 arguments: " <<
            "iso sig, and optional max23.\n";
        return 1;
    }
    const std::string sig = argv[1];
    Triangulation<3> tri;
    try {
        tri = Triangulation<3>::fromSig(sig);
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
    RandomEngine::reseedWithHardware();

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
