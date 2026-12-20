"""
Create a PDF of an unlabelled dual graph of a triangulation.

Run `regina-python dual_viz.py -h` or `regina-python dual_viz.py --help` to
display a help message which explains how to use this script.
""" 
from argparse import ArgumentParser
import subprocess
from regina import *
from ancil.fileman import get_line
from experiments.analyse import OBJECT_TYPE_FOLDER_NAME


_DESCRIPTION = "Create a PDF of an unlabelled dual graph of a triangulation."
_DEFAULT_FOLDER = "graphviz/"
_DEFAULT_OUTPUT = "dual_viz.graph"
_SUPPORTED_OBJECT_TYPES = [ "sphere", "updown", "torus" ]


def sigToGraph(sig):
    """
    Returns the string producing the graphviz code of the dual graph of the
    triangulation constructed from the signature sig.
    """
    tri = Triangulation3.fromSig(sig)
    return tri.dot()


def graphToFile(graph, filename, folder=""):
    """
    Writes the graphviz code in filename, adding .graph extension if not
    already included, and working in folder if provided.
    """
    if not (".graph" in filename):
        filename += ".graph"
    with open(folder+filename, "w") as file:
        file.write(graph)
    return


def filegraphToPDF(filename, folder=""):
    """
    Produces a PDF with same name as filename (except for the extension) from
    the graphviz code in filename, working in folder if provided.
    """
    outname = standard_name(filename,"pdf")
    subprocess.run(
            "neato -Tpdf "+folder+filename+" -o "+folder+outname, shell=True)
    return


def standard_name(filename, kind):
    """
    Returns filename with extension .kind.

    This routine swaps out any existing extension, if necessary.

    For example, standard_name("foo.pdf", "graph") would return "foo.graph".
    """
    try:
        extindex = filename.rindex(".")
        return filename[:extindex]+"."+kind
    except ValueError:
        return filename+"."+kind


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Mode.
    modeGroup = parser.add_argument_group(title="mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-s", "--sig",
            action="store", dest="sig",
            nargs=1, metavar="<signature>",
            help="Read dual graph from the given isomorphism signature " +\
                    "<signature>" )
    exclusiveModes.add_argument(
            "-g", "--graph",
            action="store", dest="graphFile",
            nargs=1, metavar="<input_file>",
            help="Read graph from the .graph file at <input_file>" )
    exclusiveModes.add_argument(
            "-d", "--data",
            action="store", dest="dataLocation",
            nargs=2, metavar=("<object_type>", "<line_number>"),
            help="Read dual graph from data in the experiments/ " +\
                    "directory. Allowed values for <object_type> are: " +\
                    ", ".join(_SUPPORTED_OBJECT_TYPES) )

    # Other arguments.
    parser.add_argument(
            "-n",
            default=False, action="store_true", dest="standardNaming",
            help="Use a standardised naming scheme for output file. " +\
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

    # Create PDF of requested graph.
    args = parser.parse_args()
    if args.sig is not None:
        # Dual graph of the triangulation constructed from given iso sig.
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
        # Graph stored in given .graph file.
        folder = ""
        filename = args.graphFile[0]
        filegraphToPDF(filename)
    elif args.dataLocation is not None:
        # Get iso sig at the requested location in experiments/.
        kind, indexString = args.dataLocation
        if kind not in _SUPPORTED_OBJECT_TYPES:
            raise ValueError( "dual_viz -d requires <object_type> to be " +\
                    "one of: " +\
                    ", ".join(_SUPPORTED_OBJECT_TYPES) )
        index = int(indexString)
        ref = "experiments/Output/" + OBJECT_TYPE_FOLDER_NAME[kind] +\
                "/sig_" + kind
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

        # Run Evince without blocking, and suppress all its output.
        subprocess.Popen( ["evince", pdfName],
                         stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL,
                         start_new_session=True )
