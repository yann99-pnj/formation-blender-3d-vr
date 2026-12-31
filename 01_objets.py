"""Objets, parents, et le piège de l'échelle."""
import bpy, math; from atelier import *
vider(); studio(); orange, gris, noir = matiere("Orange", (.9, .25, .03), .35, vernis=.5), matiere("Gris", (.25, .28, .32), .4), matiere("Noir", (.02, .02, .025), .6)
corps = cube("Corps", (.6, .4, .18), (0, 0, .2), orange, arrondi=.03); cube("Capteur", (.1, .2, .08), (.2, 0, .13), noir, corps, .015)
for n, x, y in (("AvG", .2, .22), ("AvD", .2, -.22), ("ArG", -.2, .22), ("ArD", -.2, -.22)): cylindre("Roue " + n, .1, .06, (x, y, -.1), noir, corps, "Y", arrondi=.01)
bpy.context.view_layer.update(); r = bpy.data.objects["Roue AvG"]; print("Roue AvG, dans le repère du corps :", [round(v, 2) for v in r.location], "; dans le monde :", [round(v, 2) for v in r.matrix_world.translation])
corps.location.x = .5; corps.rotation_euler.z = math.pi / 2; bpy.context.view_layer.update(); print("on déplace et on tourne le corps :", [round(v, 2) for v in r.matrix_world.translation], ", la roue a suivi")
corps.location.x = 0; corps.rotation_euler.z = math.radians(-35); camera((1.3, -1.6, 1.1), (0, 0, .15), 55); rendre("robot.jpg", 640, 400)
bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.active_object; o.scale = (4, 1, 1); b = o.modifiers.new("A", "BEVEL"); b.width = .1; b.segments = 1
def coin(): m = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; v = [o.matrix_world @ p.co for p in m.vertices]; X = max(p.x for p in v); Y = max(p.y for p in v); return X - max(p.x for p in v if abs(p.y - Y) < 1e-4), Y - max(p.y for p in v if abs(p.x - X) < 1e-4)
bpy.context.view_layer.update(); print("arrondi de 0,1 sur un cube étiré 4 fois :", [round(c, 2) for c in coin()], "m, déformé"); bpy.ops.object.transform_apply(scale=True); bpy.context.view_layer.update(); print("après « Appliquer l'échelle » (Ctrl+A)    :", [round(c, 2) for c in coin()], "m")
