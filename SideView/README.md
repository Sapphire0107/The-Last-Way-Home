# 雾中归人 · Police station prototype 0.1

Open Play.html for the offline Chinese preview. Keep Scene.js beside it.
For UE 5.9 use Mist.uproject.
Allow the Python Script Plugin to initialize. Use Play > Selected Viewport and click the viewport. Escape stops PIE.
The side camera and movement start in Play. An empty editor view before Play can be reframed by selecting a station actor in World Outliner and pressing F.

Walk right with D, back with A. E answers the phone. After the call press F and walk right.
When the officer appears stop walking, face right and hold Space for two seconds with the light on.
Getting caught resets the encounter. Continue right to the photo. Press and release E three times to inspect, flip and put away. Follow the boy. R resets.

This is a short interaction test with placeholder voxel characters. The UE map uses perspective, movable lights and English text. Content/Python/init_unreal.py registers an editor tick. station.py binds actors and story.py handles progression. This approach requires Play In Editor and does not support standalone or packaged builds. The browser version adds rain, simple audio, a photo closeup and Chinese text. It is a separate Canvas implementation sharing Scene.js geometry with UE.

Check.py runs a scripted test in the Unreal Python commandlet against the saved level. It changes only in-memory actors and does not save. Run node CheckPreview.cjs for the browser logic test. Build.py is a one-time generator for an empty project with the same plugins. Scene.json is the exported Scene.js geometry. Existing map edits should be made directly in the editor. Keep the actor tags intact.

