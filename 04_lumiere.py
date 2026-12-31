"""La même pièce, quatre éclairages."""
import bpy; from atelier import *; import bras
N = []
def scene(): vider(); cube("Sol", (30, 30, .1), (0, 0, -.05), matiere("Sol", (.6, .62, .65), .6)); b = bras.construire(); bras.poser(b, .5, -.25, .25); camera((1.6, -2.1, 1.1), (.15, -.05, .46), 82)
def cas(titre): N.append((f"_l{len(N)}.png", titre)); rendre(N[-1][0], 320, 340, 40)
scene(); fond(.0); lampe("Seule", (1.6, -2.3, 1.2), (0, 0, .5), 90, .1); cas("de face, dure")
scene(); fond(.05); lampe("Principale", (2, -2, 2.6), (0, 0, .5), 120, .25); lampe("Remplissage", (-2.5, -1.5, 1.2), (0, 0, .5), 14, 2, (.8, .9, 1)); lampe("Contour", (-1, 2.4, 2.2), (0, 0, .6), 130, .6); cas("trois points")
scene(); fond(.9); cas("ciel couvert")
scene(); fond(.03, (.2, .3, .6)); lampe("Contre-jour", (-.6, 2.6, 1.8), (0, 0, .5), 260, .8, (1, .75, .5)); lampe("Froide", (2.5, -1, 1), (0, 0, .5), 10, 2, (.5, .7, 1)); cas("contre-jour")
planche([n for n, _ in N], "lumieres.jpg", [t for _, t in N])
