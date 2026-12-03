This repository contains our datadase and additional wrappers to experiment
on it.

Our hard and tough instances are in Output/ sorted in appropriate folders:
Composite Unknot Torus Sphere UpDown

Data on each instance is recorded in different names usually explicit on their
content. Each folder contains a data file reccording at least the size of the
instance, how it was generated and how long it took. 
Looking at the README details this but the easiest way to query our database
is to use info-data.py, notably with the -l and -h options to obtain information
on a single instance. 

Lines with the same number in all files of the same folder concern the same 
instance. Due to the randomness of our processing, redundance may (and does)
appear in our database. 

Generating new elements and adding them to the database can be done using the 
generation files in ../gendata/.


execREAPR.py is a wrapper to run Knoodle on our instances (see the file for usage)
PD\_grids.py converts PD codes into grid diagrams for dynnikov for which there is 
no wrapper.
