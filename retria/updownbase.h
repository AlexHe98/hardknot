/**
 * Up-down simplification.
 *
 * Mirrors the new Triangulation<3>::simplifyUpDown() function which is
 * expected to be released as part of Regina 8.0.
 **/

#include "triangulation/dim3.h"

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
bool simplifyUpDown( regina::Triangulation<3>& tri,
        ssize_t max23=-1, bool alwaysModify=false );
