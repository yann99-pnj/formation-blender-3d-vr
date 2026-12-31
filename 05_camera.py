"""La focale ne « zoome » pas seulement : elle change la perspective, si l'on garde le sujet à la même taille."""
import bpy, math; from atelier import *; import bras
N = []
for f in (18, 50, 135):
    vider(); studio((.4, .42, .45)); b = bras.construire(); bras.poser(b, .5, -.25, .25); [cube(f"C{i}", (.3, .3, .5), (-1.2, 1.5 + 1.6 * i, .25), matiere("Bleu", (.05, .25, .5), .5), arrondi=.03) for i in range(4)]
    d = 2.3 * f / 50; v = Vector((.62, -.72, .30)).normalized(); camera(Vector((0, 0, .48)) + v * d, (0, 0, .48), f); N.append((f"_c{f}.png", f"{f} mm, à {d:.1f} m")); rendre(N[-1][0], 340, 340, 32); print(f"focale {f:3d} mm : champ horizontal {2 * math.degrees(math.atan(18 / f)):3.0f}°, caméra à {d:.1f} m")
planche([n for n, _ in N], "focales.jpg", [t for _, t in N])
