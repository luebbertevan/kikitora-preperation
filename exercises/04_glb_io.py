import numpy as np
import trimesh
from pygltflib import GLTF2

"""
Task
- Create a simple mesh (cube) and export to GLB
- Load the GLB with pygltflib, print node/mesh counts
Note: This is a minimal IO exercise; full skinning/joints not covered here.
"""

if __name__ == "__main__":
    cube = trimesh.creation.box(extents=(1.0, 0.5, 0.3))
    cube.export("mini_cube.glb")
    print("Exported mini_cube.glb")

    glb = GLTF2().load("mini_cube.glb")
    num_nodes = len(glb.nodes) if glb.nodes else 0
    num_meshes = len(glb.meshes) if glb.meshes else 0
    print(f"Loaded GLB -> nodes: {num_nodes}, meshes: {num_meshes}")
