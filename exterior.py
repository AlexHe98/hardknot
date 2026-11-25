"""
Build boundary-minimal knot exterior with meridian and longitude running
along boundary edges.
"""
from concurrent.futures import ProcessPoolExecutor, as_completed
import subprocess
from timeit import default_timer
from warnings import warn
from regina import *
from loop.drill import drillMeridian
from loop.embed import embedByFilling


def exteriorMeridianLongitude( knot, verbose=False,
                              useBoundaryLoops=False, useGAP=True ):
    """
    Returns a boundary-minimal triangulation T of the exterior of the given
    knot, together with a pair of boundary edges of T representing the
    meridian and longitude.

    The knot can be provided in either of the following ways:

    --> As a Regina Link. It is the user's responsibility to ensure that the
        input is actually a knot, rather than a multi-component link.

        In this case, if useBoundaryLoops is True, then the exterior will be
        constructed using drillMeridian(), and the useGAP argument will be
        ignored.

        Otherwise, if useBoundaryLoops is False (the default), the exterior
        will be constructed by truncating the vertex of an ideal
        triangulation of the complement. See below for details on how the
        useGAP argument is used.

    --> As a Regina Triangulation3 representing the exterior. The boundary
        torus may be represented by either an ideal vertex or a real boundary
        component. It is the user's responsibility to ensure that the
        triangulation is indeed a knot exterior, and the useBoundaryLoops
        argument will be ignored.

        See below for details on how the useGAP argument is used.

        This routine will not modify the given triangulation, and will
        instead work on a clone.

    In the cases described above where useGAP is not ignored, if useGAP is
    True (the default), then this routine will attempt to use GAP to help
    compute the meridian and longitude of the exterior. If the dependencies
    for the GAP-assisted computation are not available, or if useGAP is
    False, then this routine falls back on Regina's
    Triangulation3.meridianLongitude().

    Specifically, the GAP-assisted computation depends on the retria/meridian
    program, which is built by compiling retria/meridian.cpp against Regina
    and GAP.

    Leaving useGAP as True is highly recommended, especially for large-scale
    computations, since the GAP-assisted computation is much better in
    practice at handling difficult triangulations for which Regina's 3-sphere
    recognition heuristics get stuck.
    """
    start = default_timer()
    if isinstance( knot, Link ):
        if useBoundaryLoops:
            # Handle the boundary loops construction separately. This is
            # switched off by default anyway.
            return _exteriorMeridianLongitudeUsingBoundaryLoops(
                    knot, verbose )
        else:
            tri = knot.complement()
            if verbose:
                print( "After knot.complement(): {:.6f}".format(
                    default_timer() - start ) )
    elif isinstance( knot, Triangulation3 ):
        # Work on a clone so we don't modify the input.
        tri = Triangulation3(knot)
    else:
        raise TypeError(
                "exteriorMeridianLongitude() requires the given knot to " +
                "be an instance of either Link or Triangulation3" )

    # Simplify in preparation for Regina's meridianLongitude() heuristic.
    if tri.isIdeal():
        tri.idealToFinite()
    simplifiedNow = True
    while simplifiedNow:
        simplifiedNow = tri.simplify()
        if not simplifiedNow:
            simplifiedNow = tri.simplify()
    if verbose:
        print( "After simplifying: {:.6f}".format(
            default_timer() - start ) )

    # If possible, use GAP to help with finding the meridian and longitude.
    if useGAP:
        # It's hard to know in advance whether the computation would be
        # faster with or without GAP, so just try both in parallel and see
        # which one wins the race.
        enc = tri.tightEncoding()
        executor = ProcessPoolExecutor(max_workers=2, max_tasks_per_child=1)
        withoutGAP = executor.submit(
                _meridianLongitudeWorkerWithoutGAP, enc )
        withGAP = executor.submit( _meridianLongitudeWorkerWithGAP, enc )
        for future in as_completed([ withoutGAP, withGAP ]):
            try:
                result = future.result()
            except FileNotFoundError:
                warn("exteriorMeridianLongitude() could not use GAP due " +
                     "to missing retria/meridian module")
            else:
                # Cancel the other computation.
                if future == withoutGAP:
                    withGAP.cancel()
                else:
                    withoutGAP.cancel()
                break

        # At this point, one of the workers must have given us a result.
        enc, merIndex, longIndex = result
        tri = Triangulation3.tightDecoding(enc)
        merEdge = tri.edge( int(merIndex) )
        longEdge = tri.edge( int(longIndex) )
    else:
        merEdge, longEdge = tri.meridianLongitude()
    if verbose:
        print( "After meridianLongitude(): {:.6f}".format(
            default_timer() - start ) )

    #NOTE There's no avoiding returning the triangulation. If we just return
    #   the edges, then the triangulation will get garbage-collected and the
    #   edges will no longer have any triangulation to reference.
    return ( tri, merEdge, longEdge )


def _meridianLongitudeWorkerWithoutGAP(enc):
    tri = Triangulation3.tightDecoding(enc)
    mer, lon = tri.meridianLongitude()
    return tri.tightEncoding(), str( mer.index() ), str( lon.index() )


def _meridianLongitudeWorkerWithGAP(enc):
    """
    Exceptions
    --> FileNotFoundError
            The retria/meridian program doesn't exist.
    """
    sig = Triangulation3.tightDecoding(enc).isoSig()

    # Last line of the output consists of:
    #   --> tightEncoding
    #   --> meridian edge index (as a string)
    #   --> longitude edge index (as a string)
    lines = subprocess.run(
            ["retria/meridian", sig],
            stdout=subprocess.PIPE ).stdout.splitlines()
    return lines[-1].decode().split(" ")


def _exteriorMeridianLongitudeUsingBoundaryLoops( knot, verbose=False ):
    edgeIdealTri = embedByFilling(knot)
    if verbose:
        print( "After embedByFilling(): {:.6f}".format(
            default_timer() - start ) )
    assert len(edgeIdealTri) == 1
    drilled = drillMeridian( edgeIdealTri[0] )
    tri = drilled.triangulation()
    if verbose:
        print( "After drillMeridian(). Size: {}. Time: {:.6f}".format(
            tri.size(), default_timer() - start ) )
    bc = tri.boundaryComponent(0)
    bcLongCuts = tri.longitudeCuts()

    # Re-map longitude cuts to edge locations.
    longCuts = dict()
    for i in range(3):
        edge = bc.edge(i)
        cuts = bcLongCuts[i]
        front = edge.front()
        teti = front.tetrahedron().index()
        en = front.edge()
        if edge.index() == drilled[0][0]:
            assert cuts == 1
            tetiMer, enMer = teti, en
        longCuts[ ( teti, en ) ] = cuts

    # Layer until the longitude is an edge.
    for n in range( max( longCuts.values() ), 1, -1 ):
        for edgeLocation in longCuts:
            if longCuts[edgeLocation] == n:
                break
        teti, en = edgeLocation
        del longCuts[edgeLocation]

        # Replace with new edge.
        newTet = tri.layerOn( tri.tetrahedron(teti).edge(en) )
        longCuts[ ( newTet.index(), 5 ) ] = n - 2
    if verbose:
        print( "After layering. Size: {}. Time: {:.6f}".format(
            tri.size(), default_timer() - start ) )

    # Get the meridian and longitude edges.
    merEdge = tri.tetrahedron(tetiMer).edge(enMer)
    for edgeLocation in longCuts:
        if longCuts[edgeLocation] == 0:
            break
    tetiLong, enLong = edgeLocation
    longEdge = tri.tetrahedron(tetiLong).edge(enLong)

    #NOTE There's no avoiding returning the triangulation. If we just return
    #   the edges, then the triangulation will get garbage-collected and the
    #   edges will no longer have any triangulation to reference.
    return ( tri, merEdge, longEdge )


if __name__ == "__main__":
    knotSig = "eabcdbadcvbZa"   # Figure-eight knot.
    #knotSig = "-cQcaabacadaeafagahaiajafakalamanaoapaqarasatauavawaxayazaAaBaCaDaEaFaGaHalaIaJaKaLaMaNaJaOaPaQaRaiahaSaTaMaLaUaQaVaWaXaYaZasa0a1a2a3a4a5a6a7a8a9a+a-aabbbcbdbeb4afbgbhbibjbkblbmbnbobpbqbrbsbtbfbubEavbbawbxbybzbAbBbCbXaDboabbEbFb+akbGbHblbIbJbqbKbLbMbNbhbObGaPbQbcawbRbSbBbTbUbybVbRbWbZaraXbdbYbZb8aJb0bob1b2bLb3brb7a4b5b6asb6bMb7b8bnb9bIb9a+b-bcbpaacYabcSbcczbdcecAbccVbxbdafcgcHahcibic7b2bjcpb0b9bmbkclcjb-amcncabnaocWapcTbecdcUbeaqcgcPbFarcgbsc6b3bKbjc1b8bkcHbGblcicNbsctb5atcYb-bEbncmcFb+bZb4b5btcebucvcwcxcXbqaacDbocycPazcKaNaAcBcgajaCcVaycDcIaAcTaUazcOaDcmahcObrcubEcFcGcHcIcJcKcLcMcNcOc0axcuc3aEcDaPcaaWbbcCbpcCcRaSaBckaqcfcQbvbPcuaNcIczayaJcMcvaCaFc2avcwc1aGcBawaLcKcxaAaHcOcta-mFnZEZmZ8hIHzMzGbMzgsMHN5zMhMjHzMbgyMzggH-mZm7nZ88ZpZmmdhMvMzQzMzwn30mZm1SYmtlZYYSmZQYS0mZktnZmttmtMzMPMzww5HzMMj"  # Attempted hard unknot.
    #knotSig = "-cIcaabacadaeafagahaiajakalamanaoapaqarasatauavawaxayazaAaBabaCaDaEaFaGaHaIajaJaKaLaMaNaraOaPawazaQaRaoaSaMaTaUadaVaWaXaGaYaZa0a1a2a3aDa4aWa5a6afa7aUa8ata9a+auaBaaa-aab2abbcbZadbeblafbJaiagbhbhaKaibmajbkb0albmb1anbobpbAavaqbrbsasbTatbgaubvbXawbEaxbbbmblbcbybFawb4azbca8asbNaAbpaBbCbyaxaDbEbqaAbSaFbibfbkaGbHbYaybxb3aIb-aJbpbQaCbDbPaqb+a9arbOaEbBbRaKbjbebGbIagbhbub6aLbVazbCaIbabnbMbNbObPbQbRbSbTbUbVbWbXbYbZb0b1b2b3b4bMbPb5b6b2b1b7b8bYbXb9b+b-bacbcccdcecfcgchcicSbVbjckcccfclcmcgcncoc-bpcqcacocrcscQbkbdbHbHavb5aLbea7atbLaFbnaKbRbtcucncbcvcwc+brcuchcxcycecdczcAcUbTbBcxcmclcyczckcvcqcpcwcCcWbZbDcEc0b3bFcGcObNbHcFc6b7bEcDc8b9bCcjcAcBcictcsc5bGcHc4bobJbFAmZmmgZ8mZyWWyggddgZmpZymkZmw+ZmZmZmZmZm-Z-mZmZmZmZmZRWyMz5uMPzMvLJ1SuwwvMzAM1yzM58QMzMzMzMzMzQMQzMzMzMzMzg"    # Hard unknot.
    tri, mer, lon = exteriorMeridianLongitude( Link(knotSig) )
    print(tri)
    print(mer)
    print(lon)
