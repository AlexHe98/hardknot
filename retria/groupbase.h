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
 * \return the fundamental group, with an unsimplified presentation.
 */
const GroupPresentation unsimplifiedGroup(const Triangulation<3>& tri);

/**
 * Attempts to simplify the given group presentation using GAP.
 *
 * \param gp the group presentation to be simplified.
 *
 * \return the simplified group presentation.
 */
GroupPresentation gapSimplify(const GroupPresentation& gp);

/**
 * Returns a presentation of the fundamental group of the given 3-manifold
 * triangulation which has been simplified using GAP.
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
 * \return the fundamental group, with a presentation simplified using GAP.
 */
inline const GroupPresentation group(const Triangulation<3>& tri) {
    return gapSimplify( unsimplifiedGroup(tri) );
}
