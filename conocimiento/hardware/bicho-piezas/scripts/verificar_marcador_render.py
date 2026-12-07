# Render cenital (ortográfico) del Bicho armado sobre el marcador, para comprobar con OpenCV que el modelo lleva el ID 48
# sin espejar y con «arriba = frente». Uso: Blender -b blend/bicho-con-piezas.blend -P verificar_marcador_render.py -- <png>
import bpy, sys, math
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
for o in list(sc.objects):
    if o.type == 'CAMERA': bpy.data.objects.remove(o)
cam = bpy.data.objects.new("Cenital", bpy.data.cameras.new("Cenital")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 0.40
cam.location = (0.0, 0.0, 1.2); cam.rotation_euler = (0, 0, math.radians(-90))     # +X del robot hacia arriba en la imagen
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.film_transparent = False
sc.render.resolution_x = sc.render.resolution_y = 800; sc.eevee.taa_render_samples = 16
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
