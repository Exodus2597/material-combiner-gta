"""Standalone GTA vertex color and Sollumz LOD tools."""

import bpy

from .gta_atlas import generate_lods, set_gta_vertex_colors


class SetGTAVertexColors(bpy.types.Operator):
    bl_idname = "smc.set_gta_vertex_colors"
    bl_label = "Set GTA Vertex Colors"
    bl_description = "Set Color 1 to orange and Color 2 to transparent black on selected meshes and displayed LODs"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.mode == "OBJECT" and any(obj.type == "MESH" for obj in context.selected_objects)

    def execute(self, context):
        changes = []
        try:
            for obj in context.selected_objects:
                if obj.type != "MESH":
                    continue
                if not obj.is_editable:
                    raise ValueError(f"{obj.name}: object is read only")
                if not obj.data.loops:
                    raise ValueError(f"{obj.name}: mesh has no face corners")
                mesh = obj.data.copy()
                mesh.use_fake_user = False
                changes.append((obj, obj.data, mesh))
                set_gta_vertex_colors(mesh)
            for obj, _, mesh in changes:
                obj.data = mesh
        except Exception as exc:
            for obj, original, mesh in changes:
                if obj.data == mesh:
                    obj.data = original
                if mesh.users == 0:
                    bpy.data.meshes.remove(mesh)
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}
        self.report({"INFO"}, f"Set GTA vertex colors on {len(changes)} mesh(es)")
        return {"FINISHED"}


def selected_models(context):
    return [obj for obj in context.selected_objects
            if obj.type == "MESH" and getattr(obj, "sollum_type", None) == "sollumz_drawable_model"]


class GenerateMediumLowLODs(bpy.types.Operator):
    bl_idname = "smc.generate_medium_low_lods"
    bl_label = "Generate Medium + Low LODs"
    bl_description = "Generate Medium at 60% of High and Low at 60% of Medium for selected Sollumz model meshes"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        if context.mode == "OBJECT" and selected_models(context):
            return True
        cls.poll_message_set("Select a Sollumz Drawable Model mesh in Object Mode")
        return False

    def invoke(self, context, event):
        if any(obj.sz_lods.medium.mesh or obj.sz_lods.low.mesh for obj in selected_models(context)):
            return context.window_manager.invoke_props_dialog(self)
        return self.execute(context)

    def draw(self, context):
        self.layout.label(text="Replace existing Medium and Low LODs on selected models?")

    def execute(self, context):
        models = selected_models(context)
        meshes = []
        changes = []
        applied = []
        try:
            for obj in models:
                if not obj.is_editable:
                    raise ValueError(f"{obj.name}: object is read only")
                source = obj.sz_lods.high.mesh
                if source is None or not source.polygons:
                    raise ValueError(f"{obj.name}: High LOD needs a mesh with faces")
                if source.shape_keys:
                    raise ValueError(f"{obj.name}: apply or remove shape keys before decimating High LOD")
                medium, low = generate_lods(context, obj, source, meshes)
                for lod, mesh in ((obj.sz_lods.medium, medium), (obj.sz_lods.low, low)):
                    changes.append((lod, lod.mesh, mesh))
            for lod, original, mesh in changes:
                applied.append((lod, original))
                lod.mesh = mesh
        except Exception as exc:
            for lod, original in reversed(applied):
                lod.mesh = original
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}
        finally:
            for mesh in meshes:
                if mesh.users == 0:
                    bpy.data.meshes.remove(mesh)
        self.report({"INFO"}, f"Generated Medium and Low LODs on {len(models)} model(s)")
        return {"FINISHED"}
