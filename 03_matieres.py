"""Une matière, c'est surtout deux nombres : la rugosité et le métal."""
import bpy, math; from atelier import *
vider(); studio((.32, .34, .37)); camera((0, -6.4, 1.9), (0, 0, .34), 41)
L = [("mat", dict(couleur=(.75, .12, .04), rugosite=.9)), ("plastique", dict(couleur=(.75, .12, .04), rugosite=.3)), ("peint verni", dict(couleur=(.75, .12, .04), rugosite=.5, vernis=1.)), ("alu brossé", dict(couleur=(.8, .81, .83), rugosite=.38, metal=1.)), ("cuivre poli", dict(couleur=(.95, .45, .28), rugosite=.08, metal=1.)), ("verre", dict(couleur=(.92, .97, .97), rugosite=.02, verre=1.))]
for i, (n, k) in enumerate(L):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.36, segments=64, ring_count=32, location=((i - 2.5) * .86, 0, .36)); bpy.ops.object.shade_smooth(); forme(n, matiere(n, **k)); print(f"{n:12s} couleur {k['couleur']}, rugosité {k['rugosite']}, métal {k.get('metal', 0)}, verre {k.get('verre', 0)}")
rendre("matieres.jpg", 900, 330, 96)
# De l'usure sans image : un bruit mélange deux rugosités et deux couleurs
m = matiere("Usé", (.9, .3, .03), .4); n = m.node_tree; p = n.nodes["Principled BSDF"]; b = n.nodes.new("ShaderNodeTexNoise"); b.inputs["Scale"].default_value = 7; b.inputs["Detail"].default_value = 8; r = n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .52; r.color_ramp.elements[1].position = .56; r.color_ramp.elements[0].color = (.85, .24, .02, 1); r.color_ramp.elements[1].color = (.32, .33, .35, 1); n.links.new(b.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], p.inputs["Base Color"]); s = n.nodes.new("ShaderNodeMath"); s.operation = "GREATER_THAN"; s.inputs[1].default_value = .54; n.links.new(b.outputs[0], s.inputs[0]); n.links.new(s.outputs[0], p.inputs["Metallic"])
for o in [o for o in bpy.data.objects if o.type == "MESH" and o.name != "Sol"]: bpy.data.objects.remove(o)
cube("Caisse", (1.1, .8, .7), (-.75, 0, .35), matiere("Neuf", (.9, .3, .03), .4), arrondi=.05); cube("Caisse usée", (1.1, .8, .7), (.75, 0, .35), m, arrondi=.05); bpy.data.objects["Caméra"].location = (0, -5.2, 2.3); bpy.data.objects["Caméra"].data.lens = 62; viser(bpy.data.objects["Caméra"], (0, 0, .33)); rendre("usure.jpg", 700, 330, 64)
