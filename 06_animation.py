"""Entre deux poses, tout est dans la courbe."""
import bpy, math; from atelier import *; import bras
s = vider(); s.render.fps = 24; o = cube("Boîte", (.2, .2, .2))
def animer(mode, facilite="AUTO"):
    o.animation_data_clear(); o.location.x = 0; o.keyframe_insert("location", index=0, frame=1); o.location.x = 1; o.keyframe_insert("location", index=0, frame=25)
    c = next(iter(courbes(o)))
    for k in c.keyframe_points: k.interpolation = mode; k.easing = facilite
    c.update(); return [c.evaluate(1 + i) for i in range(25)]
def courbes(o):
    a = o.animation_data.action
    return a.fcurves if hasattr(a, "fcurves") else a.layers[0].strips[0].channelbag(o.animation_data.action_slot).fcurves        # l'écriture a changé avec Blender 5
if __name__ == "__main__":
    print("un mètre en une seconde, 24 images            vitesse au départ   vitesse max   accélération max")
    for n, m, f in (("linéaire", "LINEAR", "AUTO"), ("Bézier, par défaut", "BEZIER", "AUTO"), ("sinus, doux aux deux bouts", "SINE", "EASE_IN_OUT"), ("rebond à la fin", "BOUNCE", "EASE_OUT")):
        x = animer(m, f); v = [(b - a) * 24 for a, b in zip(x, x[1:])]; a = [(q - p) * 24 for p, q in zip([0] + v, v + [0])]; print(f"  {n:42s}{v[0]:6.2f} m/s{max(v):11.2f} m/s{max(map(abs, a)):14.0f} m/s²")
    vider(); studio((.4, .42, .45)); b = bras.construire(); P = [(.55, -.35, .12), (.55, -.35, .4), (.35, .3, .5), (.3, .55, .15)]; N = []
    for k, p in enumerate(P):
        q = bras.poser(b, *p, .05 if k < 1 else .03); [e.keyframe_insert("rotation_euler", frame=1 + 20 * k) for e in b["j"]]; print(f"pose {k + 1}, image {1 + 20 * k:2d} : angles {[round(math.degrees(v)) for v in q]}, erreur au bout {1000 * (bout_ - Vector(p)).length:.2f} mm" if (bout_ := bras.bout(b)) else "")
    camera((2.1, -1.7, 1.25), (.2, .04, .42), 74)
    for f in (1, 11, 21, 41, 61): bpy.context.scene.frame_set(f); N.append(f"_a{f}.png"); rendre(N[-1], 300, 300, 24)
    bpy.context.scene.frame_set(31); m = bras.bout(b); print(f"à mi-chemin entre les poses 2 et 3, la pince est à {100 * m.z:.0f} cm de haut : le trajet n'est pas une ligne droite"); planche(N, "poses.jpg", [f"image {f}" for f in (1, 11, 21, 41, 61)])
