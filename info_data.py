"""
Query data in the experiments/ directory.

Run `python3 info_data.py -h` or `python3 info_data.py --help` to display a
help message which explains how to use this script.
"""
from argparse import ArgumentParser
from experiments.analise import OBJECT_TYPE_FOLDER_NAME
from experiments.analise import analyse, order_data, print_history, print_info


_DESCRIPTION = "Query data in the experiments/ directory. For all modes, " +\
        "the allowed values for <object_type> are: " +\
        ", ".join( OBJECT_TYPE_FOLDER_NAME.keys() )


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Mode.
    modeGroup = parser.add_argument_group(title="mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-l", "--line",
            action="store", dest="line",
            nargs=2, metavar=("<object_type>", "<line_number>"),
            help="Display information about the example of the given " +\
                    "<object_type> at the given <line_number> in the " +\
                    "experiments/ database." )
    exclusiveModes.add_argument(
            "-d", "--detail",
            action="store", dest="detail",
            nargs=2, metavar=("<object_type>", "<line_number>"),
            help="Display a detailed history of how we generated the " +\
                    "example of the given <object_type> at the given " +\
                    "<line_number> in the experiments/ database." )
    exclusiveModes.add_argument(
            "-a", "--analyse",
            action="store", dest="analyse",
            nargs="+", metavar=("<object_type>", "<subtype>"),
            help="Display averages and standard deviations for examples " +\
                    "of the given <object_type> in the experiments/ " +\
                    "database. If the optional <subtype> is provided, " +\
                    "then the analysis will be restricted to objects of " +\
                    "this given <subtype>. All subsequent arguments will " +\
                    "be ignored." )
    exclusiveModes.add_argument(
            "-o", "--order",
            action="store", dest="order",
            nargs="+", metavar=("<object_type>", "<count>"),
            help="Display examples of the given <object_type> in the " +\
                    "experiments/ database, sorted in ascending order by " +\
                    "size. If the optional <count> is provided, then " +\
                    "only the first <count> examples in the sorted list " +\
                    "will be displayed. All subsequent arguments will be " +\
                    "ignored." )

    # Query data according to the requested mode.
    args = parser.parse_args()
    if args.line is not None:
        kind, numString = args.line
        print_info( kind, int(numString) )
    elif args.detail is not None:
        kind, numString = args.detail
        print_history( kind, int(numString) )
    elif args.analyse is not None:
        kind = args.analyse[0]
        if len(args.analyse) == 1:
            subtype = None
        else:
            subtype = str( args.analyse[1] )
        analyse(kind, subtype)
    elif args.order is not None:
        kind = args.order[0]
        if len(args.order) == 1:
            tail = None
        else:
            tail = int( args.order[1] )
        for x in order_data(kind, tail):
            print(x)
    else:
        raise AssertionError( "info_data should never reach this point" )
