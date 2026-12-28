# The philosophers beside Agora's board

Agora on its own page is unchanged. In a Concord window, `play/door.js` points Agora's `js/counsellor.js` at `philosophers/counsellor.js`, our copy of it. Delete that one line and Agora's own figures and podium come back. If one of our figures is missing or fails to load, Agora's own is seated instead.

## What is different

- **Two sides, two outfits.** Our philosopher keeps the clothes on his card. The rival's wears court black with crimson, after the Abbasid court, with a gold band on each sleeve. The bands are ornament, not writing.
- **Better made.** Folds in the robes, wool and linen that do not shine, softer shade in the creases.
- **On the sideline.** Further out, a tenth smaller, on a low step where the tall podium and its rail were. No ring of light when he is seated, and fewer gestures. Spells and the wins are still played.

`FIGURES` at the top of `counsellor.js` says which figures exist for which side. All six are built: Ibn Sina, Al-Farabi and Al-Ghazali, each in his own clothes for us and in court dress for the rival. `shell/ahead.json` fetches one of them early.

## Making a figure

The sources are the models Agora's own figures were made from, kept in the project's files under `philosophers/source/`. No credits are needed.

    python3 Agora/blender/spread-atlas.py ibnsina-rigged.glb spread.glb 24   # moves the pieces of the picture apart, or their colours bleed as specks
    EDGE=.012 python3 philosophers/build/drape.py spread.glb cloth.npz       # folds
    python3 philosophers/build/bake.py cloth.npz shade.npz                   # soft shade, in Blender
    python3 philosophers/build/dress.py ibnsina ours spread.glb cloth.npz shade.npz raw.glb
    node philosophers/build/pack.mjs raw.glb philosophers/ibnsina-ours.glb   # 36,000 triangles, small pictures

Needs bpy, numpy, scipy, opencv and pillow; gltf-transform, meshoptimizer and sharp for the last step (`PACK_FROM` says where they are installed).

Judge close-ups at the full level of detail: Agora picks a lighter one for its own camera.
