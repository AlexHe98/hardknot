This repository contains our datadase and additional wrappers to experiment
on it.

Our hard and tough instances are in `Output/`, sorted in appropriate
subfolders:
- `Output/Composite`
- `Output/Unknot`
- `Output/Torus`
- `Output/Sphere`
- `Output/UpDown`

Data on each instance are recorded under descriptive file names. Each subfolder
contains a data file recording at least the size of the instance, how it was
generated, and how long it took. This is described in detail in the `README`
within each subfolder, but the easiest way to query our database is to use
`../info-data.py`, notably with the `-l` and `-h` options to obtain information
on any single instance. For more details on `../info-data.py`, see
`../README.md`, or simply run
```
python3 info-data.py --help
```
from the top-level directory `../`.

Lines with the same number in all files of the same folder correspond to the
same instance. Due to the randomness of our generation procedures, duplicates
may (and do) occasionally appear in our database. 

Generating new elements and adding them to the database can be done using the 
generation files in `../gendata/`.

`execREAPR.py` is a wrapper to run Knoodle on our instances (see the source
file for usage).

`PD_grid.py` converts PD codes into grid diagrams which can be read by the
`../dynnikov/dynnikov` program, for which we do not provide a Python wrapper.
