import trimesh
from PIL import Image
import numpy as np
import io

def img_to_glb(img, output_path):
    img = img.convert('RGBA')
    width, height = img.size
    aspect = width / height
    
    rows, cols = 10, 10
    theta = np.linspace(-np.pi/6, np.pi/6, cols)
    y = np.linspace(1, -1, rows)
    
    vertices = []
    uvs = []
    for i in range(rows):
        for j in range(cols):
            x = np.sin(theta[j]) * aspect
            z = np.cos(theta[j]) * 0.3 - 0.3
            vertices.append([x, y[i], z])
            uvs.append([j/(cols-1), 1.0 - i/(rows-1)])
            
    faces = []
    for i in range(rows-1):
        for j in range(cols-1):
            v0 = i * cols + j
            v1 = v0 + 1
            v2 = (i+1) * cols + j
            v3 = v2 + 1
            faces.append([v0, v2, v1])
            faces.append([v1, v2, v3])
            
    mesh = trimesh.Trimesh(vertices=vertices, faces=faces)
    
    # simple material
    material = trimesh.visual.material.PBRMaterial(
        name='image_mat',
        baseColorTexture=img,
        roughnessFactor=0.8,
        metallicFactor=0.1
    )
    mesh.visual = trimesh.visual.TextureVisuals(uv=uvs, image=img, material=material)
    
    scene = trimesh.Scene(mesh)
    scene.export(output_path)

if __name__ == "__main__":
    img = Image.new('RGB', (256, 512), color='red')
    img_to_glb(img, "test_output.glb")
    print("Success! Created test_output.glb")
