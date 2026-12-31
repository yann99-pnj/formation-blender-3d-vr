"""Un bras de robot à quatre axes, construit en hiérarchie : chaque pièce est l'enfant de la précédente."""
import bpy, math; from atelier import *
H, L1, L2, L3 = .34, .5, .45, .14                        # épaule, bras, avant-bras, outil vers le bas (m)
def construire(pos=(0, 0, 0)):
    o, g, n, a = matiere("Orange", (.9, .25, .03), .35, vernis=.4), matiere("Gris", (.22, .25, .29), .4), matiere("Noir", (.02, .02, .025), .5), matiere("Acier", (.6, .62, .65), .3, 1.)
    def axe(nom, p, parent): e = bpy.data.objects.new(nom, None); bpy.context.collection.objects.link(e); e.location = p; e.parent = parent; e.empty_display_size = .1; return e
    R = axe("Robot", pos, None); cylindre("Pied", .19, .05, (0, 0, .025), g, R, arrondi=.01); J1 = axe("J1 base", (0, 0, .05), R); cylindre("Tourelle", .14, .17, (0, 0, .085), o, J1, arrondi=.02); cube("Chape", (.17, .15, .2), (0, 0, .24), o, J1, .03)
    J2 = axe("J2 épaule", (0, 0, H - .05), J1); cylindre("Moteur 2", .085, .24, (0, 0, 0), n, J2, "Y", arrondi=.012); cube("Bras", (.12, .1, L1), (0, 0, L1 / 2), o, J2, .035)
    J3 = axe("J3 coude", (0, 0, L1), J2); cylindre("Moteur 3", .075, .21, (0, 0, 0), n, J3, "Y", arrondi=.012); cube("Avant-bras", (.09, .085, L2), (0, 0, L2 / 2), o, J3, .028)
    J4 = axe("J4 poignet", (0, 0, L2), J3); cylindre("Moteur 4", .055, .15, (0, 0, 0), n, J4, "Y", arrondi=.01); cylindre("Bride", .035, .07, (0, 0, .055), a, J4)
    P = axe("Pince", (0, 0, .085), J4); cube("Paume", (.05, .15, .025), (0, 0, .01), g, P, .006); D = [cube(n_, (.035, .014, .09), (0, s * .05, .062), n, P, .004) for n_, s in (("Doigt gauche", 1), ("Doigt droit", -1))]; return dict(robot=R, j=(J1, J2, J3, J4), pince=P, doigts=D)
def inverse(x, y, z):
    """Position du bout des doigts, outil vertical vers le bas → quatre angles."""
    r, zz = math.hypot(x, y), z + L3 + .05 - H; d = math.hypot(r, zz); c = (d * d - L1 ** 2 - L2 ** 2) / (2 * L1 * L2)
    if abs(c) > 1: raise ValueError(f"point hors de portée : {d:.2f} m pour {L1 + L2:.2f}")
    q3 = math.acos(c); q2 = math.atan2(r, zz) - math.atan2(L2 * math.sin(q3), L1 + L2 * math.cos(q3)); return math.atan2(y, x), q2, q3, math.pi - q2 - q3
def poser(b, x, y, z, ouverture=.05):
    q = inverse(x, y, z); b["j"][0].rotation_euler.z = q[0]
    for e, a in zip(b["j"][1:], q[1:]): e.rotation_euler.y = a
    for d, s in zip(b["doigts"], (1, -1)): d.location.y = s * ouverture
    return q
def bout(b): bpy.context.view_layer.update(); return b["pince"].matrix_world @ Vector((0, 0, L3 + .05 - .085))
