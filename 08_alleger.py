"""Rendre une scène assez légère pour un casque."""
import bpy, math, os; from atelier import *
s = vider(); m = matiere("Acier", (.6, .62, .65), .3, 1.); N = []
def exporter(nom): bpy.ops.export_scene.gltf(filepath=os.path.abspath(nom), export_format="GLB", export_apply=True, export_animations=False); t = os.path.getsize(nom); os.remove(nom); return t / 1024
def roue(cotes, niveaux):
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(); bpy.ops.mesh.primitive_torus_add(major_radius=.4, minor_radius=.12, major_segments=cotes, minor_segments=cotes // 3); o = forme("Pneu", m); bpy.ops.object.shade_smooth()
    if niveaux: d = o.modifiers.new("Lisser", "SUBSURF"); d.levels = d.render_levels = niveaux
    return o
def muet(f, *a):
    n = os.dup(1); z = os.open(os.devnull, os.O_WRONLY); sys.stdout.flush(); os.dup2(z, 1)
    try: return f(*a)
    finally: sys.stdout.flush(); os.dup2(n, 1); os.close(n); os.close(z)
import sys
print("un pneu                          triangles    fichier"); 
for n, c, k in (("48 côtés, lissé deux fois", 48, 2), ("48 côtés", 48, 0), ("24 côtés, ombrage lisse", 24, 0)): o = roue(c, k); print(f"  {n:30s}{compter(o):8d}{muet(exporter, '_t.glb'):8.0f} ko")
o = roue(48, 2); d = o.modifiers.new("Réduire", "DECIMATE"); d.ratio = .05; print(f"  {'le premier, réduit à 5 %':30s}{compter(o):8d}{muet(exporter, '_t.glb'):8.0f} ko")
o = roue(24, 0); t1 = muet(exporter, "_t.glb")
for i in range(1, 200): q = o.copy(); q.location = (i % 20, i // 20, 0); bpy.context.collection.objects.link(q)
lie = muet(exporter, "_t.glb")
for q in list(bpy.data.objects)[1:]: q.data = q.data.copy()
print(f"\n200 pneus qui partagent une forme (Alt+D) : {lie:5.0f} ko\n200 pneus dupliqués (Maj+D)               : {muet(exporter, '_t.glb'):5.0f} ko")
