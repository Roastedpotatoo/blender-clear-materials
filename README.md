# Blender Clear Materials

A small Blender script that removes all materials from the selected objects in one run.

## Features

- Clears every material slot on all selected objects
- Handles both object-linked and data-linked materials
- Safe with shared mesh data: each mesh is only processed once
- Skips selected objects that cannot hold materials (cameras, lights, empties, etc.)
- Optional: purge materials that are no longer used by anything

## Requirements

- Tested with Blender 4.3 and 5.2

## Usage

1. Select the objects you want to clear in the 3D Viewport.
2. Open the **Scripting** workspace.
3. Click **Open** and load `clear_materials.py` (or paste the code into a new text block).
4. Click **Run Script** (or press `Alt + P`).

The Blender console prints how many objects were cleared.

## Options

At the top of the script:

```python
PURGE_UNUSED_MATERIALS = False
```

Set it to `True` to also delete materials that have no users left. By default the
materials stay in the .blend file as orphan data, so you can still recover them.

## Notes

- If several objects share the same mesh data, clearing one of them clears the
  materials for all of them, because the materials live on the shared mesh.
- This script changes your scene. Save your file or use Undo (`Ctrl + Z`) if
  you are unsure.

## License

MIT License. See the [LICENSE](LICENSE) file.
