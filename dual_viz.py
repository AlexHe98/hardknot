"""
Create a PDF of an unlabelled dual graph of a triangulation.

Usage:
regina-python dual_viz.py -s <signature> [<output_name>] [-v]
regina-python dual_viz.py -g <input_file> [<output_name>] [-v]
regina-python dual_viz.py -d <type_object> <line_number> [<output_name>] [-n] [-v]

If no output_name is given, the standard one is graphviz/dual_viz.pdf
-v displays the dual graph using Evince.
-n with -d uses the standard naming convention if no output_name is given.
""" 
from argparse import ArgumentParser
import enum
import subprocess
import sys
from regina import *
from aux.fileman import get_line


_DESCRIPTION = "Create a PDF of an unlabelled dual graph of a triangulation."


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
    modeGroup = parser.add_argument_group(title="Mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-s", "--sig",
            action="store_const", const=_Mode.SIG, dest="mode",
            help="Read dual graph from iso sig" )
    exclusiveModes.add_argument(
            "-g", "--graph",
            action="store_const", const=_Mode.GRAPH, dest="mode",
            help="Read graph from .graph file" )
    exclusiveModes.add_argument(
            "-d", "--data",
            action="store_const", const=_Mode.DATA, dest="mode",
            help="Read dual graph from experimental data" )

    if True:
        parser.print_help()
    #TODO Wheels are off!

    mode = str(sys.argv[1])

    if "-v" in sys.argv:
        end_vis = True
        sys.argv.remove("-v")
    else:
        end_vis = False

    if "-n" in sys.argv:
        standard_naming = True
        sys.argv.remove("-n")
    else:
        standard_naming = False
    
    if mode == "-s":
        sig = str(sys.argv[2])
        try:
            filename = str(sys.argv[3])
            filename = standard_name(filename, "graph")
        except IndexError:
            filename = "dual_viz.graph"

        try:
            lslash = filename.rindex("/")
            folder = filename[:(lslash+1)]
            filename = filename[lslash:]
        except ValueError:
            folder = "graphviz/"
        graphToFile(sigToGraph(sig),filename, folder)
        filegraphToPDF(filename, folder)
    elif mode == "-g":
        folder = ""
        try:
            filename = str(sys.argv[2])
        except IndexError:
            print("A file must be provided with this option")
            sys.exit()
        filegraphToPDF(filename)
    elif mode == "-d":
        kind = str(sys.argv[2])
        index = int(sys.argv[3])
            
        ref_folder = dict([["unknot","Unknot"],["composite","Composite"],["sphere","Sphere"],["updown","UpDown"],["torus","Torus"]])
        ref = "experiments/Output/"+ref_folder[kind]+"/sig_"+kind

        try:
            filename = str(sys.argv[4])
            filename = standard_name(filename, "graph")
        except IndexError:
            if standard_naming:
                filename = kind+"_"+str(index)+".graph"
            else :
                filename = "dual_viz.graph"
        folder = "graphviz/"
        sig = get_line(ref,index)
        graphToFile(sigToGraph(sig), filename, folder)
        filegraphToPDF(filename, folder)

    else:
        print("Mode unrecognised, try -s, -g, or -d")
        sys.exit()
    
    if end_vis:
        outname = standard_name(filename,".pdf")
        try: 
            open(folder+filename+".pdf","r")
            subprocess.Popen(
                    ["evince", folder+filename+".pdf"],
                    start_new_session=True)
        except FileNotFoundError:
            subprocess.Popen(
                    ["evince", folder+filename.replace(".graph",".pdf")],
                    start_new_session=True)
