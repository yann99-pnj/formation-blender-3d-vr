"""Une jante de roue sans sculpter : quatre modificateurs empilés, tous réglables après coup."""
import bpy, math; from mathutils import Matrix; from atelier import *
vider(); studio((.35, .37, .4)); alu, noir = matiere("Alu", (.7, .72, .75), .28, 1.), matiere("Gomme", (.02, .02, .022), .8); camera((1.2, -2.3, 1.2), (0, 0, .56), 68); N = []
def etape(o, titre): N.append((f"_e{len(N)}.png", titre)); print(f"{titre:24s}{len(o.data.polygons):4d} faces dessinées, {compter(o):6d} triangles affichés"); rendre(N[-1][0], 320, 300, 32)
j = cylindre("Jante", .42, .2, (0, 0, .57), alu, axe="Y", cotes=64); j.rotation_euler.z = math.radians(25); etape(j, "1. cylindre")
c = cylindre("Creux", .33, .12, (0, -.1, 0), None, j, "Y", 64); t = cylindre("Trou", .085, .6, (0, 0, 0), None, j, "Y", 32); t.data.transform(Matrix.Translation((0, 0, .2)))        # on décale la forme, pas l'origine : elle tournera autour du centre
for n, o in (("Creuser", c), ("Trou", t)): m = j.modifiers.new(n, "BOOLEAN"); m.object = o; m.operation = "DIFFERENCE"; m.solver = "EXACT"; o.hide_render = True; o.hide_set(True)
etape(j, "2. booléens")
pivot = bpy.data.objects.new("Pivot", None); bpy.context.collection.objects.link(pivot); pivot.parent = j; pivot.rotation_euler.y = math.radians(60); a = t.modifiers.new("Tourner", "ARRAY"); a.count = 6; a.use_relative_offset = False; a.use_object_offset = True; a.offset_object = pivot; etape(j, "3. répétition, 6 trous")
b = j.modifiers.new("Arrondi", "BEVEL"); b.width = .008; b.segments = 2; b.limit_method = "ANGLE"; bpy.ops.mesh.primitive_torus_add(major_radius=.47, minor_radius=.1, major_segments=64, minor_segments=20, location=(0, 0, .57), rotation=(math.pi / 2, 0, j.rotation_euler.z)); p = forme("Pneu", noir); p.scale = (1, 1, 1.2); bpy.ops.object.shade_smooth(); etape(j, "4. arrondis et pneu")
planche([n for n, _ in N], "jante.jpg", [t for _, t in N])
