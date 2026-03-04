import bpy
import math

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.scene.render.engine = 'CYCLES'
bpy.context.scene.cycles.samples = 16
bpy.context.scene.frame_end = 360

# सूर्योदय (Sky)
world = bpy.context.scene.world
world.use_nodes = True
nodes = world.node_tree.nodes
nodes.clear()
node_sky = nodes.new(type='ShaderNodeTexSky')
node_sky.sun_elevation = math.radians(-5)
node_sky.keyframe_insert(data_path="sun_elevation", frame=1)
node_sky.sun_elevation = math.radians(12)
node_sky.keyframe_insert(data_path="sun_elevation", frame=360)
node_output = nodes.new(type='ShaderNodeOutputWorld')
world.node_tree.links.new(node_sky.outputs['Color'], node_output.inputs['Surface'])

# नदी (Water)
bpy.ops.mesh.primitive_plane_add(size=100)
river = bpy.context.active_object
mat = bpy.data.materials.new(name="Water")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
bsdf.inputs['Base Color'].default_value = (0.005, 0.05, 0.1, 1)
river.data.materials.append(mat)

# कैमरा
bpy.ops.object.camera_add(location=(0, -20, 3), rotation=(math.radians(85), 0, 0))
bpy.context.scene.camera = bpy.context.active_object

# आउटपुट
bpy.context.scene.render.filepath = "nature_video.mp4"
bpy.context.scene.render.image_settings.file_format = 'FFMPEG'
