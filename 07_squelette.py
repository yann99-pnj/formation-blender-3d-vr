"""Un squelette et la cinématique inverse : on tire la main, le bras suit."""
import bpy, math; from atelier import *
vider(); bpy.ops.object.armature_add(enter_editmode=True); a = bpy.context.active_object; E = a.data.edit_bones; E.remove(E[0]); L = [.5, .45]; z = 0; prec = None
for i, l in enumerate(L):
    b = E.new(f"Os{i + 1}"); b.head = (0, 0, z); z += l; b.tail = (.02 * (1 - i), 0, z); b.parent = prec; b.use_connect = prec is not None; prec = b          # un coude à peine plié : l'os sait de quel côté plier
bpy.ops.object.mode_set(mode="POSE"); cible = bpy.data.objects.new("Cible", None); bpy.context.collection.objects.link(cible); c = a.pose.bones["Os2"].constraints.new("IK"); c.target = cible; c.chain_count = 2; c.iterations = 200
print("cible demandée          bout atteint            écart"); 
for p in ((.6, 0, .3), (.3, 0, .7), (.5, .4, .4), (0, 0, .2), (1.2, 0, .5)):
    cible.location = p; bpy.context.view_layer.update(); t = a.evaluated_get(bpy.context.evaluated_depsgraph_get()).pose.bones["Os2"].tail; e = 1000 * (t - Vector(p)).length; print(f"  {str(p):22s}({t.x:5.2f}, {t.y:5.2f}, {t.z:5.2f})   {e:6.1f} mm{'   hors de portée' if Vector(p).length > sum(L) else ''}")
