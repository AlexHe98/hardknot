#include <iomanip>
#include <iostream>
#include "triangulation/dim3.h"
#include "triangulation/example3.h"

int main() {
    regina::Triangulation<3> tri = regina::Example<3>::weberSeifert();
    std::cout << tri.homology().str() << std::endl;
    return 0;
}
