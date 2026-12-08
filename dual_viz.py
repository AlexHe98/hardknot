"""
Create a PDF of an unlabelled dual graph of a triangulation.

Usage:
regina-python dual_viz.py -s <signature> [<output_name>] [-v]
regina-python dual_viz.py -g <input_file> [<output_name>] [-v]
regina-python dual_viz.py -d <type_object> <line_number> [<output_name>] [-n] [-v]

If no output_name is given, the default is graphviz/dual_viz.pdf
-v displays the dual graph using Evince.
-n with -d uses a standardised naming convention if no output_name is given.
""" 
from argparse import ArgumentParser
import enum
from pathlib import Path
import subprocess
import sys
from regina import *
from aux.fileman import get_line


_DESCRIPTION = "Create a PDF of an unlabelled dual graph of a triangulation."
_DEFAULT_FOLDER = "graphviz/"
_DEFAULT_OUTPUT = "dual_viz.graph"


def sigToGraph(sig):
    """
    Return the string producing the graphviz code of the dual graph of the triagulation stemming from 
    the signature sig
    """
    tri = Triangulation3.fromSig(sig)
    return tri.dot()


def graphToFile(graph,filename, folder = ""):
    """
    write the graphviz code in filename, adding .graph at the end if not included
    and working in folder if provided
    """
    if not (".graph" in filename):
        filename += ".graph"
    with open(folder+filename, "w") as file:
        file.write(graph)


def filegraphToPDF(filename, folder=""):
    """
    Produces a pdf with same name as filename (put aside the extension) from the graphviz code
    in filename, working in folder if given.
    """
    outname = standard_name(filename,"pdf")
    subprocess.run("neato -Tpdf "+folder+filename+" -o "+folder+outname, shell = True)


def standard_name(filename,kind):
    """
    return filename with extension .kind and swap any existing one if necessary
    """
    try:
        extindex = filename.rindex(".")
        return filename[:extindex]+"."+kind
    except ValueError:
        return filename+"."+kind


class _Mode(enum.Enum):
    SIG = enum.auto()
    GRAPH = enum.auto()
    DATA = enum.auto()
    pass


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Mode.
    modeGroup = parser.add_argument_group(title="mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-s", "--sig",
            action="store", dest="sig",
            nargs=1, metavar="<signature>",
            help="Read dual graph from iso sig" )
    exclusiveModes.add_argument(
            "-g", "--graph",
            action="store", dest="graphFile",
            nargs=1, metavar="<input_file>",
            help="Read graph from .graph file" )
    exclusiveModes.add_argument(
            "-d", "--data",
            action="store", dest="dataLocation",
            nargs=2, metavar=("<object_type>", "<line_number>"),
            help="Read dual graph from experimental data" )

    # Other arguments.
    parser.add_argument(
            "-n",
            default=False, action="store_true", dest="standardNaming",
            help="Use standardised naming scheme for output file. " +\
                    "Only used when running -d mode with no output_file" )
    parser.add_argument(
            "-v", "--view",
            default=False, action="store_true", dest="view",
            help="View PDF of the graph using Evince" )
    parser.add_argument(
            "output_file",
            nargs="?", action="store",
            help="File in which the graph should be saved. " +\
                    "Only used when running -s or -d mode" )

    # Process input arguments.
    args = parser.parse_args()
    if args.sig is not None:
        sig = args.sig[0]
        if args.output_file is None:
            filename = standard_name( _DEFAULT_OUTPUT, "graph" )
        else:
            filename = standard_name( args.output_file, "graph" )
        try:
            lslash = filename.rindex("/")
            folder = filename[:(lslash+1)]
            filename = filename[lslash:]
        except ValueError:
            folder = _DEFAULT_FOLDER
        graphToFile( sigToGraph(sig), filename, folder )
        filegraphToPDF(filename, folder)
    elif args.graphFile is not None:
        folder = ""
        filename = args.graphFile[0]
        filegraphToPDF(filename)
    elif args.dataLocation is not None:
        # Get iso sig at the requested location.
        kind, indexString = args.dataLocation
        index = int(indexString)
        ref_folder = {
                "unknot": "Unknot",
                "composite": "Composite",
                "sphere": "Sphere",
                "updown": "UpDown",
                "torus": "Torus" }
        ref = "experiments/Output/" + ref_folder[kind] + "/sig_" + kind
        sig = get_line(ref, index)

        # Write dual graph to .graph and .pdf files.
        if args.output_file is None:
            if args.standardNaming:
                filename = kind + "_" + indexString + ".graph"
            else:
                filename = _DEFAULT_OUTPUT
        else:
            filename = standard_name( args.output_file, "graph" )
        folder = _DEFAULT_FOLDER
        graphToFile( sigToGraph(sig), filename, folder )
        filegraphToPDF(filename, folder)
    else:
        raise AssertionError( "dual_viz should never reach this point" )

    # View PDF of graph, if requested.
    if args.view:
        pdfName = standard_name( folder + filename, "pdf" )
        subprocess.Popen(
                ["evince", pdfName], start_new_session=True )
