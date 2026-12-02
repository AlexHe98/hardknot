Hard knot diagrams and hard triangulations
==========================================

This repository implements various algorithms for generating and working with
hard instances of objects in low-dimensional topology, including hard diagrams
of unknots and composite knots, as well as experimentally hard triangulations
of 3-manifolds and 4-manifolds.

Setup
-------------

Regina v7.4.1 should be properly installed. 
Some programs in this repositories need GAP to work properly, it should
be installed and softwares in retria should be compiled using the 
makefile in the repository beforehand.


Algorithms and procedures
-------------------------

The following scripts are likely of the most interest:

- genrand/composite.py\
    Generates a random hard diagram of a composite knot.

- genrand/s3.py\
    Generates a random hard triangulation of the 3-sphere.

- genrand/unknot.py\
    Generates a random hard diagram of the unknot.

- retria/group.cpp\
    Uses GAP to attempt to simplify the fundamental group of a 3-manifold
    triangulation. In practice, this is the most effective way to verify that
    the hard 3-sphere triangulations that we generate are indeed 3-spheres.

- retria/group.cpp\
    Uses GAP to attempt to simplify the fundamental group of a 3-manifold
    triangulation. In practice, this is the most effective way to verify that
    the hard 3-sphere triangulations that we generate are indeed 3-spheres.

- retria/updown.cpp\
    Uses a new heuristic for attempting to simplify hard 3-manifold
    triangulations, designed in response to the hard triangulations we
    generate.

For information on the other scripts and functions implemented in this
repository, see the detailed documentation and comments within the code.

Experimental data
-----------------

We include databases of thousands of hard instances that were generated using
our methods. See the experiments/ directory for our main databases of
experimental data. There is also some supplementary data in data/.

— *Alex He (a.he@uqconnect.edu.au)* and *Corentin Lunel* (corentin.lunel@kam.mff.cuni.cz), 25 Nov 2026
