This directory implements the following modules:

- group\
    Uses GAP to attempt to simplify the fundamental group of a 3-manifold
    triangulation. In practice, this is the most effective way to verify that
    the hard 3-sphere triangulations that we generate are indeed 3-spheres.\
    To build group, run
    ```
    make group
    ```
    from within this directory.

- meridian\
    Uses GAP to assist with finding the meridian and longitude of a knot
    exterior.\
    To build meridian, run
    ```
    make meridian
    ```
    from within this directory.

- randomise\
    Uses the same heuristic as updown (see below) to find a new triangulation
    of the same 3-manifold in a random fashion. This can be useful even if it
    fails to reduce the number of tetrahedra; for example, this sometimes
    produces a new triangulation which yields an simpler presentation of the
    fundamental group.\
    To build randomise, run
    ```
    make randomise
    ```
    from within this directory.

- updown\
    Uses a new heuristic for attempting to simplify hard 3-manifold
    triangulations, designed in response to the hard triangulations we
    generate.\
    To build updown, run
    ```
    make updown
    ```
    from within this directory.

You can also build all of the above modules at once by running either
```
make all
```
or simply
```
make
```
from within this directory.
