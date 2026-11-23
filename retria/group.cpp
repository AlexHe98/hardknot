/**
 * Build unsimplified presentation of the fundamental group of a
 * 3-manifold triangulation.
 *
 * This essentially mirrors Regina's implementation of
 *      Triangulation<dim>::group(),
 * except that it has been specialised to `dim == 3`, and the simplification
 * step at the end has been removed.
 **/

#include "groupbase.h"

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Program expects exactly 1 argument: " <<
            "iso sig.\n";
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

    // Compute unsimplified fundamental group, and print details.
    const regina::GroupPresentation gp = unsimplifiedGroup(tri);
    std::cout << gp.countGenerators() << "\n";
    for (const regina::GroupExpression& rel : gp.relations()) {
        std::cout << rel << "\n";
    }
    return 0;
}
