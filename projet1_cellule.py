"""Projet 1 : l'image d'une cellule robotique, prête pour un dossier."""
from cellule import *
vider(); decor(); b = robot(); [caisse(f"Caisse {i}", y) for i, y in enumerate((-.95, -.5, .75))]; c = caisse("Caisse prise", 0); c.location = (.45, -.2, .85); bras.poser(b, .45, -.2, .85 - PIEDS, .069); eclairer(); k = camera((2.9, -3., 1.9), (.12, .05, .62), 47); k.data.dof.use_dof = True; k.data.dof.focus_object = b["pince"]; k.data.dof.aperture_fstop = 4
O = [o for o in bpy.data.objects if o.type == "MESH"]; print(len(O), "objets,", sum(map(compter, O)), "triangles,", len(bpy.data.materials), "matières"); rendre("cellule.jpg", 960, 600, 96)
