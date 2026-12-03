This repository contains our datadabe and additional wrapper to experiment
on it. 

Our hard and tough instances are in Output/ sorted in their proper folders:
Composite Unknot Torus Sphere UpDown

Data on each instance is recorded in different names usually explicit on their
content. Each folder contains a data file reccording at least the size of the
instance, how it was generated and how long it took. 
Looking at the README details this but the easiest way to query our database
using info-data.py, notably with the -l and -h to obtain informations 
on a single instance. 

Lines with the same number in all files of the same folder concern the same 
instance. Due to the randomness of our processing, redundance may (and do)
appear in our database. 

Generating new elements and adding them to the database can be done using the 
generation files in gendata.


execREPR.py is a wrapper to run Knoodle on our isntances (see the file for usage)
PD\_grids.py convert PD code into grid diagrams for dynnikov for which there is 
no wrapper.
