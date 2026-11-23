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
 * \return the fundamental group.
 */
const regina::GroupPresentation unsimplifiedGroup(
        const regina::Triangulation<3>& tri );
