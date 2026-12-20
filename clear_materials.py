"""Clear all materials from the selected objects.

Usage:
  1. Select the objects in Blender
  2. Open this file in the Scripting workspace and click Run (Alt+P)
"""

import bpy

PURGE_UNUSED_MATERIALS = False


def clear_materials_on_selected():
    selected = list(bpy.context.selected_objects)
    if not selected:
        return 0

    processed_data = set()
    cleared_objects = 0

    for obj in selected:
        if not hasattr(obj.data, "materials"):
            continue

        for slot in obj.material_slots:
            slot.material = None

        if obj.data.name not in processed_data:
            obj.data.materials.clear()
            processed_data.add(obj.data.name)

        cleared_objects += 1

    if PURGE_UNUSED_MATERIALS:
        for mat in list(bpy.data.materials):
            if mat.users == 0:
                bpy.data.materials.remove(mat)

    print(f"Cleared materials from {cleared_objects} object(s)")
    return cleared_objects

if __name__ == "__main__":
    clear_materials_on_selected()
