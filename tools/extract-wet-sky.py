from pathlib import Path
import bpy
root=str(Path(__file__).resolve().parents[1])
bpy.ops.wm.open_mainfile(filepath=root+r'\tools\generated\wet-road-source\scene\scene.blend')
image=next(i for i in bpy.data.images if 'rural_landscape' in i.name)
open(root+r'\public\textures\wet-road-sky.hdr','wb').write(image.packed_file.data)
