# 雾中归人 · Overhead study

Open Play.html in a desktop browser. Keep Layout.js alongside it.
To compare, open ../SideView/Play.html in a second tab.

For UE 5.9 use Overhead.uproject. Wait for editor Python initialization, press Play in Selected Viewport and click the viewport. Escape stops Play. This prototype depends on Play In Editor. Keep layout.json in the project root for collision data.

WASD moves around furniture. Press E by the ringing reception phone. After the call press F and head through the lower right door. Hold Space to focus the light on the officer. Collect the photo under the far window with E, then press E again to flip and once more to put it away. Follow the boy through the upper right opening and past the bench. R restarts.

The UE map has a 45 degree perspective camera, 3D blockout actors and English prompts. The offline Canvas study adds Chinese text, custom drawn characters, lighting overlays, rain, sound and photo inspection art. Both use the floor plan in Layout.js. Node Layout.js exports layout.json. Build.py is a one-time UE Python generator for an empty level. Check.py exercises the saved map in a UE Python commandlet. Run node CheckPreview.cjs for the browser simulation.

