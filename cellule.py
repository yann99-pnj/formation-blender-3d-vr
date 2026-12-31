"""La cellule robotique du cours : décor, robot, convoyeur, caisses. Sert aux trois projets."""
import bpy, math; from atelier import *; import bras
PIEDS = .5                                               # hauteur du socle (m)
def decor(leger=False):
    beton, jaune, gris, bleu, noir, acier, vitre = matiere("Béton", (.42, .43, .44), .75), matiere("Jaune", (.95, .62, .02), .5), matiere("Gris", (.22, .25, .29), .4), matiere("Bleu", (.03, .17, .42), .45), matiere("Noir", (.02, .02, .025), .5), matiere("Acier", (.6, .62, .65), .3, 1.), matiere("Vitre", (.75, .9, .95), .05, verre=.9)
    cube("Sol", (6, 5, .04), (0, 0, -.02), beton); a = 0 if leger else .012
    for n, t, p in (("Ligne A", (3.2, .06, .002), (.2, -1.45, .001)), ("Ligne B", (3.2, .06, .002), (.2, 1.45, .001)), ("Ligne C", (.06, 2.9, .002), (-1.4, 0, .001)), ("Ligne D", (.06, 2.9, .002), (1.8, 0, .001))): cube(n, t, p, jaune)
    cube("Socle", (.5, .5, PIEDS), (0, 0, PIEDS / 2), gris, arrondi=a)
    c = cube("Convoyeur", (.36, 2.4, .1), (.62, 0, .5), acier, arrondi=a); cube("Tapis", (.3, 2.36, .012), (0, 0, .055), noir, c)
    for y in (-1., 0, 1.): [cube("Pied", (.05, .05, .45), (x, y, -.275), gris, c) for x in (-.14, .14)]
    t = cube("Table", (.6, .8, .05), (-.15, .85, .475), bleu, arrondi=a); [cube("Pied table", (.05, .05, .45), (x, y, -.25), gris, t) for x in (-.26, .26) for y in (-.35, .35)]
    k = cube("Armoire", (.4, .6, 1.5), (-1.05, .9, .75), gris, arrondi=a); cube("Écran", (.01, .3, .2), (.206, 0, .4), bleu, k); cylindre("Arrêt", .035, .04, (.215, 0, .1), matiere("Rouge", (.8, .02, .02), .35), k, "X")
    for y in (-.7, .1, .9): cube("Poteau", (.05, .05, 1.7), (-1.35, y - .1, .85), jaune)
    if not leger: [cube("Panneau", (.01, .72, 1.3), (-1.35, y, 1.), vitre) for y in (-.4, .4)]
    return c
def caisse(nom, y): c = cube(nom, (.12, .12, .12), (.62, y, .561 + .06), matiere("Carton", (.52, .33, .16), .85), arrondi=.006); cube("Ruban " + nom, (.122, .03, .122), (0, 0, 0), matiere("Ruban", (.75, .62, .4), .4), c); return c
def eclairer(): fond(.45); lampe("Principale", (2.5, -2.5, 3.2), (0, 0, .7), 220, 1.6, (1, .95, .88)); lampe("Remplissage", (-1.5, -3, 2), (0, 0, .7), 60, 2.5, (.85, .92, 1)); lampe("Contour", (-1.5, 3, 3), (0, 0, .8), 130, 1.5)
def robot(): return bras.construire((0, 0, PIEDS))
