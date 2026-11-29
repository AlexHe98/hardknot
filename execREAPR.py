"""
Run knoodlesimplify on the database of hard unknots.
"""
from ast import literal_eval
import subprocess
import sys
from tempfile import NamedTemporaryFile
from timeit import default_timer
from aux.fileman import FileToLists, REAPR_code


def runKnoodleSimplify( pd, simplifyLevel="6" ):
    """
    Runs Knoodle simplification and returns a list of the raw output.
    """
    with NamedTemporaryFile( mode='w+', encoding='utf-8' ) as knoodlePD:
        knoodlePD.write( REAPR_code(pd) )
        knoodlePD.flush()
        return subprocess.run(
                ["knoodlesimplify", f"-s={simplifyLevel}", knoodlePD.name],
                stderr=subprocess.PIPE ).stderr.splitlines()
    raise AssertionError( "runKnoodleSimplify() should never reach here" )


if __name__ == "__main__":
    try:
        simplifyLevel = sys.argv[1]
    except IndexError:
        # Use REAPR by default.
        simplifyLevel = "6"
    filename = "experiments/Output/Unknot/pd_unknot"
    pdList = [ line.rstrip() for line in FileToLists(filename) ]
    count = 0
    failed = 0
    start = default_timer()
    for pdString in pdList:
        count += 1
        pd = literal_eval(pdString)
        foundOutput = False
        for byteLine in runKnoodleSimplify( pd, simplifyLevel ):
            s = byteLine.decode().strip()
            if foundOutput:
                if not s.startswith("Total crossings: "):
                    raise AssertionError(
                            "Unexpected output from knoodlesimplify" )
                numCrossings = int(s[17:])
                if numCrossings > 0:
                    print(pdString)
                    failed += 1
                break
            elif s.startswith("Output:"):
                foundOutput = True
                continue
    print( f"Failed to simplify {failed}/{count} knots." )
    print( "{:.6f} s".format( default_timer() - start ) )
