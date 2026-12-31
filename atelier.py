"""La boîte à outils du cours : scène vide, matières, lumières, caméra, rendu. Marche dans Blender ou avec « pip install bpy »."""
import bpy, math, os, sys
from mathutils import Vector
def vider():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.samples = 48; s.cycles.use_denoising = True; s.view_settings.view_transform = "AgX"; w = bpy.data.worlds.new("Monde"); s.world = w; w.use_nodes = True; fond(.35); return s
def fond(force, couleur=(.75, .82, .9)): n = bpy.context.scene.world.node_tree.nodes["Background"]; n.inputs[0].default_value = (*couleur, 1); n.inputs[1].default_value = force
def matiere(nom, couleur, rugosite=.5, metal=0., verre=0., vernis=0.):
    m = bpy.data.materials.get(nom) or bpy.data.materials.new(nom); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"].inputs
    for k, v in (("Base Color", (*couleur, 1)), ("Roughness", rugosite), ("Metallic", metal), ("Transmission Weight", verre), ("Coat Weight", vernis)): p[k].default_value = v
    return m
def peindre(o, m): o.data.materials.clear(); o.data.materials.append(m); return o
def forme(nom, m=None, parent=None):
    """Range l'objet qu'on vient de créer : un nom, une matière, un parent."""
    o = bpy.context.active_object; o.name = nom
    if m: peindre(o, m)
    if parent: o.parent = parent
    return o
def cube(nom, taille, pos=(0, 0, 0), m=None, parent=None, arrondi=0.):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos); o = forme(nom, m, parent); o.scale = taille; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if arrondi: b = o.modifiers.new("Arrondi", "BEVEL"); b.width = arrondi; b.segments = 3
    return o
def cylindre(nom, r, h, pos=(0, 0, 0), m=None, parent=None, axe="Z", cotes=48, arrondi=0.):
    rot = {"X": (0, math.pi / 2, 0), "Y": (math.pi / 2, 0, 0), "Z": (0, 0, 0)}[axe]; bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=cotes, location=pos, rotation=rot); o = forme(nom, m, parent); bpy.ops.object.transform_apply(location=False, rotation=True, scale=False); bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    if arrondi: b = o.modifiers.new("Arrondi", "BEVEL"); b.width = arrondi; b.segments = 2; b.limit_method = "ANGLE"; o.modifiers.move(len(o.modifiers) - 1, 0)
    return o
def lampe(nom, pos, vers, force, taille=1., couleur=(1, 1, 1)): d = bpy.data.lights.new(nom, "AREA"); d.energy = force; d.size = taille; d.color = couleur; o = bpy.data.objects.new(nom, d); bpy.context.collection.objects.link(o); o.location = pos; viser(o, vers); return o
def viser(o, p): o.rotation_euler = (Vector(p) - o.location).to_track_quat("-Z", "Y").to_euler()
def camera(pos, vers, focale=50): d = bpy.data.cameras.new("Caméra"); d.lens = focale; o = bpy.data.objects.new("Caméra", d); bpy.context.collection.objects.link(o); o.location = pos; viser(o, vers); bpy.context.scene.camera = o; return o
def studio(sol=(.82, .84, .86)): cube("Sol", (30, 30, .1), (0, 0, -.05), matiere("Sol", sol, .6)); lampe("Principale", (3, -3, 4), (0, 0, .3), 260, 1.5, (1, .95, .88)); lampe("Remplissage", (-4, -2, 2), (0, 0, .3), 70, 3, (.85, .92, 1)); lampe("Contour", (0, 4, 3), (0, 0, .5), 170, 1)
def rendre(nom, l=600, h=400, qualite=48):
    r = bpy.context.scene.render; r.resolution_x, r.resolution_y = l, h; bpy.context.scene.cycles.samples = qualite; r.image_settings.file_format = "JPEG" if nom.endswith("jpg") else "PNG"; r.image_settings.quality = 90; r.filepath = os.path.abspath(nom)
    sortie = os.dup(1); nul = os.open(os.devnull, os.O_WRONLY); sys.stdout.flush(); os.dup2(nul, 1)                       # Blender est bavard : on le fait taire pendant le rendu
    try: bpy.ops.render.render(write_still=True)
    finally: sys.stdout.flush(); os.dup2(sortie, 1); os.close(nul); os.close(sortie)
def compter(o): d = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = d.to_mesh(); n = sum(len(p.vertices) - 2 for p in m.polygons); d.to_mesh_clear(); return n      # en triangles, modificateurs compris
def planche(noms, sortie, titres=None, colonnes=None):
    """Assemble plusieurs rendus en une image."""
    from PIL import Image, ImageDraw, ImageFont; I = [Image.open(n).convert("RGB") for n in noms]; w, h = I[0].size; c = colonnes or len(I); t = 34 if titres else 0; W = Image.new("RGB", (c * w + (c - 1) * 10, -(-len(I) // c) * (h + t)), "white"); d = ImageDraw.Draw(W)
    for k, i in enumerate(I):
        x, y = k % c * (w + 10), k // c * (h + t); W.paste(i, (x, y + t)); os.remove(noms[k])
        if titres: d.text((x + w / 2, y + 7), titres[k], fill="black", anchor="ma", font=next((ImageFont.truetype(f, 18) for f in ("DejaVuSans.ttf", "Arial.ttf") if _existe(f)), ImageFont.load_default(18)))
    W.save(sortie, quality=88)
def _existe(f):
    from PIL import ImageFont
    try: ImageFont.truetype(f, 10); return True
    except OSError: return False
