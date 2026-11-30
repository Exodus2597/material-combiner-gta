# Import and merge

## Import Arma P3D or PBO

1. In Object Mode, open **N → MatCombiner → Import Arma P3D / PBO**.
2. Select a loose **.p3d** to import it directly. For a **.pbo**, select a model in the second dialog and click **Import Model**. The list shows full internal paths, including when two files share a filename.
3. Switch to **Material Preview** to see the imported maps. The imported mesh is selected and ready for **Merge Selected + DDS Atlas** and the usual Sollumz workflow.

The importer uses the highest-detail visual LOD and packs available PAA/PNG diffuse and normal maps. It checks the selected PBO for textures and materials. For a loose P3D, keep the unpacked texture and material paths beside the model, or set **Texture Folder** to the directory that contains those paths. Set that folder for a PBO when referenced textures have been unpacked separately. Missing or unsupported maps produce a warning and leave the mesh importable.

Supports Arma MLOD v257 and ODOL v73–75 on Windows x64. Model import is static: Arma rigging, animations, proxy references, collision LODs, procedural textures and complete game shaders are outside this workflow. Source PBOs and P3Ds are read only.

## Misc. Tools — Vertex Colors and LODs

- **Set GTA Vertex Colors** applies orange `#FF8000FF` to Color 1 and transparent black `#00000000` to Color 2 on selected mesh objects. For Sollumz models, it edits the displayed LOD. Run it on High before generating LODs to carry the colors into both new meshes.
- **Generate Medium + Low LODs** works on selected Sollumz Drawable Model meshes. It builds Medium from High at a 0.6 Decimate ratio, then Low from Medium at 0.6. Blender asks before replacing existing Medium or Low slots.

## Misc. Tools — Create Backfaces

1. In Object Mode, select the mesh objects to edit.
2. Open **N → MatCombiner → Misc. Tools → Create Backfaces**.
3. Set **Backface Offset** (default **0.0001 Blender world units**) and confirm. Zero is supported. Object transforms are retained, including nonuniform and mirrored scale.

The standalone tool appends reversed, slightly offset faces directly to the selected meshes. Each run doubles the face count. It retains UVs, colors, weights, custom normals, materials, material culling settings and modifiers; no DDS files, texture baking or material merging are involved. Unselected objects sharing the original mesh stay unchanged. Use **Undo** to revert. Shape-key meshes are rejected to protect their data. With unapplied modifiers, this edits the underlying base mesh.

For Sollumz models, only the current/displayed LOD is edited. Switch LODs before running it on another level. The merge-dialog backface option continues to cover High and generated Medium/Low together. The standalone tool works without Sollumz, Cobra or Pillow and accepts meshes without UVs/materials.

## Import OVL with textures

1. Install the add-on ZIP in Blender 5.2 on Windows x64. Cobra, its Planet Zoo 2 patches, texconv and required image libraries are bundled; Blender supplies Python 3.13/NumPy. No separate Cobra/Python install, pip command or first-run download is needed. See [installation requirements](INSTALLATION.md#ovl-requirements).
2. Open **N → MatCombiner → Import OVL + Textures** and select an `.ovl`. Leave matching `.ovs` and `.aux` files beside it. Source game files are read only; extraction uses a temporary folder.
3. **Source Game → Automatic** uses Cobra detection, including the original Planet Zoo 2 folder path. Choose the game explicitly if you moved an archive out of its game directory.
4. Leave **Shared Textures OVL** and **Shared Texture Folder** empty when all required textures are in the main archive. Otherwise select the second archive or a folder containing already extracted Cobra PNGs. FGM references choose the actual textures; ambiguous or missing required maps cancel import.
5. Leave **Invert Normal Green** off for Cobra-converted normal maps. Enable it only when the imported normals need the opposite green convention. BC5 X/Y maps receive a reconstructed Z channel before import.
6. Leave **Advanced Paths** unchanged for the bundled runtime. Oodle-compressed archives use the existing game's `oo2core_*_win64.dll`, found in game root/Win64 folders around `ovldata`. If the archive was copied elsewhere, select that game DLL under **Oodle Library**. **Cobra Tools Folder** and **Python Executable** remain optional overrides for compatible custom runtimes; the bundled dependencies require Python 3.13. No proprietary game DLL is distributed or copied.
7. After import, the highest-detail static mesh parts are selected in the current scene. Diffuse, normal and supported opacity maps are connected to Principled materials and packed into the blend. Use **Merge Selected + DDS Atlas** exactly as for GLB models.

Dedicated opacity maps retain graded transparency, including translucent fish fins. When merging these models, choose **Shader → Alpha** to retain that transparency in Sollumz. **Cutout** applies a hard alpha test and can hide translucent surfaces; **Opaque** ignores transparency.

Some PZ2 foliage stores `pOpacity` entirely in green, with an empty red channel. The importer uses green in that case; reading red would make every leaf transparent. Aquatic Seaweed Wrack and Aquatic Grass Eel are tested. Restart Blender and reimport after updating from 2.6.10 or earlier to replace affected imported materials.

Planet Zoo 2 format-54 static imports skip the separate bone block using its declared byte size. This avoids Cobra's vegetation bone-reader failure on Common Sea Fan without modifying Cobra or bypassing geometry decoding. The archive contains three model variants; all three import and are selected. Deselect or delete unwanted variants before merging. Vegetation's `pOpacity` map is supported; wind, collisions and skeletons are not imported.

PZ2's format-4, 32-byte foliage vertices are supported for static geometry. Magnificent Sea Anemone imports three variants, each with a body and tentacle mesh. Keep both parts of the variant you want selected before merging. Malformed/unsupported vertex data stops extraction with its decoder error. For PZ2 BC7 normals whose blue channel is entirely below neutral, the importer infers packed X/Y data and reconstructs positive Z. The anemone render was checked; this does not reproduce the game's complete material shader.

OVL import creates static geometry, not a skeleton or animation. It does not recreate fur, iridescence, material variants or every specialized game shader. Meshes without a referenced normal texture use their geometric normals. Unused unsupported maps are not extracted. Original archive data and existing scene objects/materials remain unchanged. The default OVL workflow also requires no separate Cobra or Python installation. Bundled files stay isolated from Blender and are removed with the temporary extraction folder.

## Import GLB with textures

1. Open **N → MatCombiner → Import GLB + Textures** and choose a `.glb` file.
2. Set **Texture Export Folder** to the export root containing the model, material JSON sidecars and texture directories. Leave it empty to infer the root from an Unreal-style `Content` directory.
3. Keep **Source Normal Convention: Automatic** for Unreal JSON exports, or select the actual source convention explicitly.
4. Enable **Pack Images into Blend** to keep imported textures with the blend file.
5. **Remove All Modifiers** is enabled by default. It removes modifiers, including Armature, from newly imported objects without applying them. Vertex groups, weights and armature objects remain. Turn this off to retain armature deformation, including when you intend to keep a working rig through the merge option.

JSON references identify diffuse and normal textures by their exported paths. Without JSON, external textures can match material names with `_B`, `_D`, `_Diffuse`, `_BaseColor`, `_Albedo`, `_N`, `_Normal` or `_Normals` suffixes. Missing explicitly referenced files and ambiguous matches cancel import and restore the previous scene. Ordinary GLB materials retain embedded textures.

Unreal DirectX normals have their green channel flipped for Blender's Normal Map node. Source diffuse textures use sRGB; source normal textures use Non-Color. Bone display widgets are excluded from selected meshes.

## Merge selected meshes

1. Switch to **Object Mode** and select the mesh objects to combine. The old material checklist applies only to the original PNG workflow.
2. Click **Merge Selected + DDS Atlas**.
3. Choose an existing output folder and a new lowercase `.dds` filename, using letters, digits and underscores, for example `my_prop.dds`.
4. Choose **Diffuse Size** and **Diffuse DDS Format**.
5. Enable **Export Normal DDS**, then choose **Normal Size** and **Normal DDS Format**. These controls are independent of diffuse settings.
6. Choose the UV layout:
   - **Pack Used UV Islands** reclaims unused sheet space. It scales materials by mesh surface area, then moves and rotates their existing islands without stretching them. Choose this for large texture sheets that only a few faces use. Disconnected stacked islands are packed separately for correct baking.
   - **Keep Material Texture Sheets** keeps each sheet and its island arrangement together for manual editing. **Flexible Material Rectangles** resizes sheets and UVs together to fill space. Turn it off to preserve whole-sheet aspect ratios.
   - **Unwrap Geometry** creates new islands with Smart UV Project. Use it if existing UVs are collapsed or folded over each other.
7. Choose a shader and padding. In **Pack Used UV Islands**, **Island Gutter** starts at 4 diffuse pixels. The layout can reserve a larger gap when the normal atlas is smaller. Increase the gutter if you see bleed at lower mip levels, or increase atlas resolution to retain detail on very small islands.
8. Choose the optional mesh settings in the same DDS save dialog:
   - **Keep Vertex Groups (Rigging)** retains source group names and weights in the merged copy. Compatible rigged inputs retain a copied armature; no retargeting or new weighting is performed. Disabled by default, which removes all output groups and weights.
   - **Set GTA Vertex Colors** creates byte color layers **Color 1: #FF8000FF** (orange) and **Color 2: #00000000** (transparent black). Values use sRGB bytes, including green = 128. Disabled by default, which retains the previous white Color 1 output.
   - **Generate Medium + Low LODs** uses Collapse Decimate at ratio **0.6** for Medium from High, then **0.6** for Low from Medium. Targets are approximately 60% and 36% of High's triangle count; actual counts depend on topology. High remains unchanged and active. Disabled by default.
   - **Create Backfaces (Two-Sided Mesh)** adds reversed copies behind the original faces so thin leaf cards render from either side with backface culling. **Backface Offset** defaults to **0.0001 Blender units**; choose a smaller value or zero when needed. Copies move opposite the original vertex normals and retain UVs, material, colors, weights and reversed custom normals. Backfaces are added after baking and LOD decimation to High and generated Medium/Low meshes. The atlas size stays unchanged; face count doubles. Disabled by default. It applies to every face in the selected output, so select the foliage you want to process. Source objects remain unchanged.
9. Run the operation. Baking uses CPU Cycles; larger textures need more memory and bake time.

Example settings:

| Setting | Value |
| --- | --- |
| Diffuse Size | 2048 × 2048 |
| Diffuse DDS Format | A8R8G8B8 |
| Export Normal DDS | Enabled |
| Normal Size | 512 × 512 |
| Normal DDS Format | DXT5 (BC3) |
| UV Layout | Keep Material Texture Sheets |
| Flexible Material Rectangles | Enabled |

With full mipmaps, a 2048 atlas is about 21.3 MiB in A8R8G8B8 or 5.3 MiB in DXT5. A 512 DXT5 normal atlas is about 341.5 KiB. DXT5 is lossy; it can introduce visible normal-map artifacts.

## Output

- `my_prop.dds`: sRGB base color with opacity in alpha.
- `my_prop_normal.dds`: optional linear tangent normals, GTA DirectX (-Y), opaque alpha.
- One merged model, one material and exactly one `UVMap 0`. Vertex groups and weights are removed unless **Keep Vertex Groups (Rigging)** is enabled.
- A Sollumz **Drawable → Drawable Model** hierarchy. `DiffuseSampler` and optional `BumpSampler` are marked embedded; BumpSampler uses Non-Color.
- White `Color 1` prevents source vertex colors already baked into the texture from applying a second tint. **Set GTA Vertex Colors** replaces this with the requested orange Color 1 and transparent black Color 2.
- Optional Medium and Low meshes appear in the model's Sollumz LOD slots, sharing its material and atlas UV layout. Retained weights and chosen vertex colors carry into both LODs. No Very High/Very Low meshes are generated. Very small meshes may not reduce further.

Normal export selects `normal.sps`, `normal_cutout.sps` or `normal_alpha.sps` for Opaque, Cutout or Alpha. Disabling normal export selects `default.sps`, `cutout.sps` or `alpha.sps`.

Both atlases share one normalized UV layout even when their resolutions differ. **Keep Material Texture Sheets** keeps existing overlaps within each material and expands the material rectangle for repeated UVs outside 0..1. **Pack Used UV Islands** resamples those same original coordinates into the new layout and leaves unused areas unbaked. Use **Unwrap Geometry** if a connected source island overlaps itself and needs unique pixels.

Source models keep their geometry, UVs, materials and weights. **Hide Source Models** controls whether successful merges hide originals in this view layer and renders. A successful merge replaces matching diffuse and normal DDS files. Blender Undo restores scene changes only. Exported files remain on disk.

## Export Compact RAGE

1. Enable **Sollumz with PyMateria**. Select a Drawable (YDR), Drawable Dictionary (YDD) or Fragment (YFT), or select a mesh inside one of those assets.
2. In **N → MatCombiner**, click **Export Compact RAGE**. Choose **Legacy (Gen8)** or **Enhanced (Gen9)** and an existing output folder.
3. Use the exported native files. Sollumz also writes any companion files it generates for the asset. A successful export replaces existing files with matching names.

The export reuses Sollumz's settings for transforms, skeletons and mesh domain. It reduces float precision on ordinary exported geometry before vertex deduplication, and tests alternate triangle ordering for opaque and cutout materials. It preserves face counts and winding, vertex colors, skin weights and texture settings. Savings depend on the model and the proportion of the file occupied by textures. Use Sollumz's standard export for CodeWalker XML and other asset types.

The vertex-buffer approach and cache ordering are adapted from [CRCK Workshop by productofmymind](https://github.com/productofmymind/CRCK-Workshop/blob/main/vehicle_hierarchy_tools/compactexport.py), licensed GPL-3.0-or-later.

Enable **Keep Vertex Groups (Rigging)** to retain imported GLB weights in the merged model and generated LODs. GTA skeleton compatibility and retargeting remain separate steps. When this option is off, merged output starts without weights. Sollumz exports the vertex color channels used by the selected shader; both requested color layers remain available on the Blender meshes.
