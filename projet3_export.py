"""Projet 3 : la même cellule, allégée et exportée pour le navigateur et le casque."""
from cellule import *; from projet2_prise import animer
s = vider(); decor(True); b, c, Q, _ = animer(); M = [o for o in bpy.data.objects if o.type == "MESH"]; print(len(M), "objets,", sum(map(compter, M)), "triangles")
a = os.dup(1); z = os.open(os.devnull, os.O_WRONLY); sys.stdout.flush(); os.dup2(z, 1)
bpy.ops.export_scene.gltf(filepath=os.path.abspath("cellule.glb"), export_format="GLB", export_apply=True, export_animations=True, export_animation_mode="SCENE", export_force_sampling=True, export_yup=True)
sys.stdout.flush(); os.dup2(a, 1); d = open("cellule.glb", "rb").read(); import json, struct; j = json.loads(d[20:20 + struct.unpack("<I", d[12:16])[0]]); print(f"cellule.glb : {len(d) // 1024} ko, {len(j['nodes'])} nœuds, {len(j['meshes'])} formes, {len(j['materials'])} matières, animations : {[(x['name'], len(x['channels'])) for x in j['animations']]}")
