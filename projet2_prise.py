"""Projet 2 : prendre une caisse sur le convoyeur, la poser sur la table. Trajectoire calculée, puis animée."""
from cellule import *
IPS = 24; PRISE, POSE = (.62, 0, .621), (-.12, .72, .56)     # centre de la caisse
def rampe(u): u = min(1, max(0, u)); return 10 * u ** 3 - 15 * u ** 4 + 6 * u ** 5       # départ et arrivée sans à-coup
# étape : durée (s), point visé (x, y, z), ouverture des doigts en fin d'étape
E = [(.6, (.62, 0, .85), .085), (.6, PRISE, .085), (.3, PRISE, .067), (.6, (.62, 0, .95), .067), (1.3, "arc", .067), (.6, POSE, .067), (.3, POSE, .085), (.6, (-.12, .72, .9), .085), (1.3, "retour", .085)]
def trajectoire():
    """Rend, image par image : position des doigts, ouverture, caisse tenue ou non."""
    T, p, o = [], Vector((.5, -.3, .95)), .085; dep = p.copy()
    for k, (d, v, ov) in enumerate(E):
        n = round(d * IPS); a = p.copy()
        for i in range(1, n + 1):
            u = rampe(i / n)
            if v in ("arc", "retour"):                   # autour de la base, en cylindrique : une ligne droite passerait dans le robot
                f = Vector((-.12, .72, .9)) if v == "arc" else dep; r0, r1 = a.xy.length, f.xy.length; t0, t1 = math.atan2(a.y, a.x), math.atan2(f.y, f.x); r, t = r0 + (r1 - r0) * u, t0 + (t1 - t0) * u; q = Vector((r * math.cos(t), r * math.sin(t), a.z + (f.z - a.z) * u))
            else: q = a.lerp(Vector(v), u)
            T.append((q, o + (ov - o) * u, 2 <= k <= 5 and not (k == 2 and i < n)))
        p, o = q, ov
    return T
def animer():
    s = bpy.context.scene; s.render.fps = IPS; T = trajectoire(); s.frame_end = len(T); b = robot(); c = caisse("Caisse", 0); Q = []; ec = 0
    for f, (p, o, tenue) in enumerate(T, 1):
        Q.append(bras.poser(b, p.x, p.y, p.z - PIEDS, o)); ec = max(ec, (bras.bout(b) - p).length); [e.keyframe_insert("rotation_euler", frame=f) for e in b["j"]]; [d.keyframe_insert("location", frame=f) for d in b["doigts"]]
        if tenue: c.location = p; c.rotation_euler.z = Q[-1][0]
        c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_euler", frame=f)
    return b, c, Q, ec
if __name__ == "__main__":
    s = vider(); decor(True); b, c, Q, ec = animer(); V = [[abs(y - x) * IPS for x, y in zip(p, q)] for p, q in zip(Q, Q[1:])]; print(f"{len(Q)} images, {len(Q) / IPS:.1f} s ; écart entre la pince et la trajectoire : {1000 * ec:.3f} mm"); print("vitesse maximale de chaque axe, en °/s :", [round(math.degrees(max(v[i] for v in V))) for i in range(4)]); print("caisse posée à :", [round(v, 3) for v in c.location])
    eclairer(); camera((2.5, -2.3, 1.75), (.18, .2, .72), 42); N = []
    from PIL import Image; I = []
    for f in range(1, len(Q) + 1, 3): s.frame_set(f); rendre("_p.png", 400, 300, 20); I.append(Image.open("_p.png").convert("RGB"))
    os.remove("_p.png"); I[0].save("prise.webp", save_all=True, append_images=I[1:], duration=3000 // IPS, loop=0, quality=62, method=5); print("animation :", os.path.getsize("prise.webp") // 1024, "ko")
