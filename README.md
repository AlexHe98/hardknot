Hard knot diagrams and hard triangulations
==========================================

This repository implements various algorithms for generating and working with
hard instances of objects in low-dimensional topology, including hard diagrams
of unknots and composite knots, as well as experimentally hard triangulations
of 3-manifolds and 4-manifolds.

Setup
-------------

The code depends on several widely-used mathematical software packages. Users
on macOS or Linux can follow the setup instructions below directly.

Users on Windows should use WSL to set up a Linux virtual machine, and then
follow the setup instructions below for Linux. See
<https://learn.microsoft.com/en-us/windows/wsl/install> for instructions on
setting up WSL.

The dependencies for our code are as follows:

- Regina, ideally version 7.4 or newer\
    See <https://regina-normal.github.io/> for installation instructions.

- SnapPy's Python modules\
    For macOS users, see
    <https://snappy.computop.org/installing.html#python-modules-for-macos-or-windows>
    for installation instructions.\
    For Linux (including WSL) users, see
    <https://snappy.computop.org/installing.html#python-modules-for-linux>
    for installation instrucitons.

- C++ compiler which supports C++20\
    This is required to build the C++ modules in `retria/` and `pachner/`.

- libgap, a C++ interface for GAP (Groups, Algorithms and Programming)\
    The only modules which strictly require libgap are `retria/group.cpp` and
    `retria/meridian.cpp`.\
    The default modes for the python scripts exterior.py and glueknots.py in
    turn rely on `retria/meridian.cpp`, but this dependency can be switched off
    by the user if the `retria/meridian` executable has not yet been built.

- Evince\
    This is only used by `dual_viz.py` when run with the -v option.

- C compiler with SDL installed\
    This is only necessary for building the modules in `dynnikov/`.

- Knoodle\
    This is only used by `experiments/execREAPR.py`.\
    For installation instructions, see
    <https://github.com/HenrikSchumacher/Knoodle/blob/main/INSTALLATION_GUIDE.txt>

To build the C++ module pachner/retria, first `cd` into the `pachner/`
directory and use Regina's `regina-helper` utility to automatically generate
the required `Makefile` to compile `retria.cpp` against Regina.
```
regina-helper makefile
```
Then, still from within the `pachner/` directory, run
```
make retria
```

To build the C++ modules in `retria/`, we provide `retria/Makefile`. Depending
on where you have installed Regina, you might need to modify `REGINA_DIR` in
this `Makefile`. If you are unsure, this should be the same directory as the
one used in the `Makefile` generated automatically by `regina-helper makefile`.
Once this has been set up, you can build `retria/foo` by running
```
make foo
```
from within the `retria/` directory. For example, run
```
make updown
```
to build the `retria/updown` executable. See also `retria/README.md`.

For instructions on building the C modules in `dynnikov/`, see
`dynnikov/README`

Algorithms and procedures
-------------------------

The following scripts are likely of the most interest:

- `genrand/composite.py`\
    Generates a random hard diagram of a composite knot, and prints details
    (including a knot/link signature) to standard output.

- `genrand/s3.py`\
    Generates a random hard triangulation of the 3-sphere, and prints details
    (including a first-generation isomorphism signature) to standard output.

- `genrand/unknot.py`\
    Generates a random hard diagram of the unknot, and prints details
    (including a knot/link signature) to standard output.

- `retria/group.cpp`\
    Uses GAP to attempt to simplify the fundamental group of a 3-manifold
    triangulation. In practice, this is the most effective way to verify that
    the hard 3-sphere triangulations that we generate are indeed 3-spheres.

- `retria/updown.cpp`\
    Uses a new heuristic for attempting to simplify hard 3-manifold
    triangulations, designed in response to the hard triangulations we
    generate.

- `info_data.py`\
    Used to query our experimental database.\
    In particular, the `-a` option prints averages and standard deviations
    for instance sizes, generation times, number of attempts across our
    various datasets.\
    Also, there is the `-l` option for extracting detailed information on any
    single instance within the database.\
    See the documentation for more details.\
    This script can be run without any of the dependencies listed above. Just
    a relatively recent version of Python 3 is enough.

- Various scripts in `gendata/`\
    Each of these scripts generates many hard instances and writes them to
    the appropriate database in the `experiments/` directory.

For information on the other scripts and functions implemented in this
repository, see the detailed documentation and comments within the code.

Experimental data
-----------------

We include databases of thousands of hard instances that were generated using
our methods. See the `experiments/` directory for our main databases of
experimental data. There is also some supplementary data in `data/`.

— *Alex He (a.he@uqconnect.edu.au)* and *Corentin Lunel (corentin.lunel@kam.mff.cuni.cz)*, 9 Dec 2026
