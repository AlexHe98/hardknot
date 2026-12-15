This directory implements a basic program based on Dynnikov moves.

Two programs are offered: 

-dynnikov 
    To compile it, run 
    '''
    make dyn
    '''
    Running ./dynnikov <file> tries to simplify the knot given in file by a list
    of corners using random Dynnikov moves until it runs out of an initial budget.
    Succeeding a destabilisation (removing a line and a column) increases this
    budget.
    The initial budget and the increase can be affected by a multiplier by adding
    -n <int> to the command. Adding -o also prints the current state of the grid 
    diagram if the simplification fails. 
    See the top of dynnikov.c for additional informations.

-sample
    To compile it, run 
    '''
    make samp
    '''
    Running ./sample <int> produces a grid diagram of the unknot of size <int>.
    It generates it by suffling a quadratic number of times an initial triangular
    diagram of the unknot.
    This amount can be multiplied by adding -n <int> to the command.
    Adding the option -r generates a random grid diagram of a knot (not necesseraly
    trivial instead. -p prints the final diagram.
    See the top of sample.c for additional informations.

To obtain an input in the proper format a program in experiments, PD_grids.py,
transforms a PD_code into a file containing the encoding we use for gris  diagrams.
