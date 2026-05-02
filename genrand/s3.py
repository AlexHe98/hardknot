"""
Generate random hard 3-sphere triangulations.
"""
import sys
from timeit import default_timer
from regina import *
import snappy
from s3plug import pluggedS3


if __name__ == "__main__":
    start = default_timer()
    knotDatabase = snappy.HTLinkExteriors(cusps=1)
    sample = [ knotDatabase.random() for _ in range(2) ]
    knots = [ Link.fromPD( k.link().PD_code( min_strand_index=1 ) )
             for k in sample ]
    print( "Sampled knots {} and {}".format(
        *( k.name() for k in sample ) ) )
    print()
    sys.stdout.flush()
    tri = pluggedS3(*knots)
    print( "Time: {:.6f}".format( default_timer() - start ) )
    print( "Size: {}".format( tri.size() ) )
    print( "Homology sanity check: {}".format( tri.homology(1) ) )
    print( "Iso sig: {}".format( tri.isoSig() ) )
