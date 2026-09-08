"""
Glue two knot exteriors together by exchanging meridian and longitude curves.
"""
from regina import *
from exterior import exteriorMeridianLongitude


def glueKnotExteriors( myKnot, yourKnot ):
    """
    Returns a triangulation of the closed 3-manifold obtained by gluing the
    exteriors of the given knots by exchanging meridian and longitude curves.
    """
    myTri, myMer, myLong = exteriorMeridianLongitude(myKnot)
    if yourKnot == myKnot:
        yourTri, yourMer, yourLong = myTri, myMer, myLong
    else:
        yourTri, yourMer, yourLong = exteriorMeridianLongitude(yourKnot)
    myBC = myTri.boundaryComponent(0)
    yourBC = yourTri.boundaryComponent(0)

    # Figure out how to do the gluing. In particular, we keep track of vertex
    # roles as follows:
    #   (0) Vertex opposite the boundary face.
    #   (1) Boundary vertex opposite the meridian.
    #   (2) Boundary vertex opposite the longitude.
    #   (3) Boundary vertex common to both the meridian and longitude.
    myTeti = []
    myVertRoles = []
    yourTeti = []
    yourVertRoles = []
    for f in range(2):
        # Roles for myTri.
        myFront = myBC.triangle(f).front()
        myTet = myFront.tetrahedron()
        myTeti.append( myTet.index() )
        myOppVert = myFront.face()
        myRoles = [ myOppVert, None, None, None ]
        for v in range(4):
            if v == myOppVert:
                continue
            ends = {0,1,2,3} - {v,myOppVert}
            ei = myTet.edge(*ends).index()
            if ei == myMer.index():
                myRoles[1] = v
            elif ei == myLong.index():
                myRoles[2] = v
            else:
                myRoles[3] = v
        myVertRoles.append( Perm4(*myRoles) )

        # Roles for yourTri.
        yourFront = yourBC.triangle(f).front()
        yourTet = yourFront.tetrahedron()
        yourTeti.append( yourTet.index() + myTri.size() )
        yourOppVert = yourFront.face()
        yourRoles = [ yourOppVert, None, None, None ]
        for v in range(4):
            if v == yourOppVert:
                continue
            ends = {0,1,2,3} - {v,yourOppVert}
            ei = yourTet.edge(*ends).index()
            if ei == yourMer.index():
                yourRoles[1] = v
            elif ei == yourLong.index():
                yourRoles[2] = v
            else:
                yourRoles[3] = v
        yourVertRoles.append( Perm4(*yourRoles) )

    # Perform the gluing.
    myTri.insertTriangulation(yourTri)
    for f in range(2):
        myTri.tetrahedron( myTeti[f] ).join(
                myVertRoles[f][0],
                myTri.tetrahedron( yourTeti[f] ),
                yourVertRoles[f] * Perm4(1,2) * myVertRoles[f].inverse() )
    assert myTri.isClosed()
    return myTri


if __name__ == "__main__":
    myKnotSig = "eabcdbadcvbZa"   # Figure-eight knot.
    #yourKnotSig = "-cIcaabacadaeafagahaiajakalamanaoapaqarasatauavawaxayazaAaBabaCaDaEaFaGaHaIajaJaKaLaMaNaraOaPawazaQaRaoaSaMaTaUadaVaWaXaGaYaZa0a1a2a3aDa4aWa5a6afa7aUa8ata9a+auaBaaa-aab2abbcbZadbeblafbJaiagbhbhaKaibmajbkb0albmb1anbobpbAavaqbrbsasbTatbgaubvbXawbEaxbbbmblbcbybFawb4azbca8asbNaAbpaBbCbyaxaDbEbqaAbSaFbibfbkaGbHbYaybxb3aIb-aJbpbQaCbDbPaqb+a9arbOaEbBbRaKbjbebGbIagbhbub6aLbVazbCaIbabnbMbNbObPbQbRbSbTbUbVbWbXbYbZb0b1b2b3b4bMbPb5b6b2b1b7b8bYbXb9b+b-bacbcccdcecfcgchcicSbVbjckcccfclcmcgcncoc-bpcqcacocrcscQbkbdbHbHavb5aLbea7atbLaFbnaKbRbtcucncbcvcwc+brcuchcxcycecdczcAcUbTbBcxcmclcyczckcvcqcpcwcCcWbZbDcEc0b3bFcGcObNbHcFc6b7bEcDc8b9bCcjcAcBcictcsc5bGcHc4bobJbFAmZmmgZ8mZyWWyggddgZmpZymkZmw+ZmZmZmZmZm-Z-mZmZmZmZmZRWyMz5uMPzMvLJ1SuwwvMzAM1yzM58QMzMzMzMzMzQMQzMzMzMzMzg"    # Hard unknot.
    yourKnotSig = "-c0caabacadaeafagahaiajakalamanaoapaqarasatauavafawaxayazaAaBaCaDaEaFaGaHaIaJaKaLamapaMaNaOaPaQaRaSaTaUabaVaWaXaYaxaZagava0ada1aXa2a3a4a5a6a7a8a9aFaIa+a-aPaSaabbbcbdbebfbgbhbibjbTakblbmbnbobpbqbrbsbtbubqalavbwbxbybzbAbBbCbDbEbiataFbGbobHbIbJbKbLbMbNbObPbQbtbRbSbqbTbHbKbUbVbPbWbXblbYbZbmbMb0b1bNbXb2bOa3b4bJaxb5b6bCbBb7b8bybAa9b4a+b-bfbgbacbc3acczazbdcecAbDbfcgcwbKahcicNajcWbObkclcLbnbmcnckb2bjcQbocpcJbIbqcrbrcscsbocVbkc1b0blcUbpcqcTbpbtcucsajavcfc6b7becdc8b5bgcwckaraxcRbscrcSbtcGbmcZbYbncUaaayczcac-bAcBcCcDcEcRaQaFcGcHaGaHcIcJcKcLc+bbcMcNcVacaOcuahaPcyaQc2aRcNcycibScabEcFc-a3bicTcoanaUchc4b+aGcHc9aVcWcXcYc9bccQcYaZcea0aOcFbucxcubMaTcUcLavbwcvcEbPcZawaZc1aWaRcMczchbebAcLc5aYcBaEaVc8aIcDcbbcbCcJc7aWcDaCaXc6aKcBcdbScjbp-ZZmZZZdZ8WmDWmdmdmZmZmdmdWaZaZmZmZaZaZm4YmSnJnppZmp-ZppZZZBQMMzMMMoMPLziJzwzwzMzMzwzwLvMvMzMzMvMvM5SNzzzozAAMzAQgBAMMg"
    print( glueKnotExteriors( Link(yourKnotSig), Link(yourKnotSig) ).neoSig() )
