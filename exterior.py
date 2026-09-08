"""
Build boundary-minimal knot exterior with meridian and longitude running
along boundary edges.
"""
from timeit import default_timer
from regina import *
from loop.drill import drillMeridian
from loop.embed import embedByFilling


def exteriorMeridianLongitude( knot, useBoundaryLoops=False ):
    """
    Returns a boundary-minimal triangulation T of the exterior of the given
    knot, together with a pair of boundary edges of T representing the
    meridian and longitude.
    """
    start = default_timer()
    if useBoundaryLoops:
        edgeIdealTri = embedByFilling(knot)
        print( "After embedByFilling(): {:.6f}".format(
            default_timer() - start ) )
        assert len(edgeIdealTri) == 1
        drilled = drillMeridian( edgeIdealTri[0] )
        tri = drilled.triangulation()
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
        print( "After layering. Size: {}. Time: {:.6f}".format(
            tri.size(), default_timer() - start ) )

        # Get the meridian and longitude edges.
        merEdge = tri.tetrahedron(tetiMer).edge(enMer)
        for edgeLocation in longCuts:
            if longCuts[edgeLocation] == 0:
                break
        tetiLong, enLong = edgeLocation
        longEdge = tri.tetrahedron(tetiLong).edge(enLong)
    else:
        tri = knot.complement()
        print( "After knot.complement(): {:.6f}".format(
            default_timer() - start ) )
        tri.idealToFinite()
        simplifiedNow = True
        while simplifiedNow:
            simplifiedNow = tri.simplify()
            if not simplifiedNow:
                simplifiedNow = tri.simplify()
        print( "After simplifying: {:.6f}".format(
            default_timer() - start ) )
        merEdge, longEdge = tri.meridianLongitude()
        print( "After meridianLongitude(): {:.6f}".format(
            default_timer() - start ) )

    #NOTE There's no avoiding returning the triangulation. If we just return
    #   the edges, then the triangulation will get garbage-collected and the
    #   edges will no longer have any triangulation to reference.
    return ( tri, merEdge, longEdge )


if __name__ == "__main__":
    knotSig = "eabcdbadcvbZa"   # Figure-eight knot.
    #knotSig = "-cQcaabacadaeafagahaiajafakalamanaoapaqarasatauavawaxayazaAaBaCaDaEaFaGaHalaIaJaKaLaMaNaJaOaPaQaRaiahaSaTaMaLaUaQaVaWaXaYaZasa0a1a2a3a4a5a6a7a8a9a+a-aabbbcbdbeb4afbgbhbibjbkblbmbnbobpbqbrbsbtbfbubEavbbawbxbybzbAbBbCbXaDboabbEbFb+akbGbHblbIbJbqbKbLbMbNbhbObGaPbQbcawbRbSbBbTbUbybVbRbWbZaraXbdbYbZb8aJb0bob1b2bLb3brb7a4b5b6asb6bMb7b8bnb9bIb9a+b-bcbpaacYabcSbcczbdcecAbccVbxbdafcgcHahcibic7b2bjcpb0b9bmbkclcjb-amcncabnaocWapcTbecdcUbeaqcgcPbFarcgbsc6b3bKbjc1b8bkcHbGblcicNbsctb5atcYb-bEbncmcFb+bZb4b5btcebucvcwcxcXbqaacDbocycPazcKaNaAcBcgajaCcVaycDcIaAcTaUazcOaDcmahcObrcubEcFcGcHcIcJcKcLcMcNcOc0axcuc3aEcDaPcaaWbbcCbpcCcRaSaBckaqcfcQbvbPcuaNcIczayaJcMcvaCaFc2avcwc1aGcBawaLcKcxaAaHcOcta-mFnZEZmZ8hIHzMzGbMzgsMHN5zMhMjHzMbgyMzggH-mZm7nZ88ZpZmmdhMvMzQzMzwn30mZm1SYmtlZYYSmZQYS0mZktnZmttmtMzMPMzww5HzMMj"  # Attempted hard unknot.
    #knotSig = "-cIcaabacadaeafagahaiajakalamanaoapaqarasatauavawaxayazaAaBabaCaDaEaFaGaHaIajaJaKaLaMaNaraOaPawazaQaRaoaSaMaTaUadaVaWaXaGaYaZa0a1a2a3aDa4aWa5a6afa7aUa8ata9a+auaBaaa-aab2abbcbZadbeblafbJaiagbhbhaKaibmajbkb0albmb1anbobpbAavaqbrbsasbTatbgaubvbXawbEaxbbbmblbcbybFawb4azbca8asbNaAbpaBbCbyaxaDbEbqaAbSaFbibfbkaGbHbYaybxb3aIb-aJbpbQaCbDbPaqb+a9arbOaEbBbRaKbjbebGbIagbhbub6aLbVazbCaIbabnbMbNbObPbQbRbSbTbUbVbWbXbYbZb0b1b2b3b4bMbPb5b6b2b1b7b8bYbXb9b+b-bacbcccdcecfcgchcicSbVbjckcccfclcmcgcncoc-bpcqcacocrcscQbkbdbHbHavb5aLbea7atbLaFbnaKbRbtcucncbcvcwc+brcuchcxcycecdczcAcUbTbBcxcmclcyczckcvcqcpcwcCcWbZbDcEc0b3bFcGcObNbHcFc6b7bEcDc8b9bCcjcAcBcictcsc5bGcHc4bobJbFAmZmmgZ8mZyWWyggddgZmpZymkZmw+ZmZmZmZmZm-Z-mZmZmZmZmZRWyMz5uMPzMvLJ1SuwwvMzAM1yzM58QMzMzMzMzMzQMQzMzMzMzMzg"    # Hard unknot.
    print( exteriorMeridianLongitude( Link(knotSig) ) )
