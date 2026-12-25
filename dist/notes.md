The biggest update so far, and it's about speed. The game needs far less processor time, so slower PCs and phones gain the most.

### Faster
- **The game no longer waits for the picture.** Game logic, 3D geometry and drawing now run side by side. Before, the game stopped at every frame until everything was drawn.
- **Much less work per frame.** In our tests, preparing the drawing takes about a third of the time it did in v1.7.0, 3D geometry about half, and game logic about a quarter less. How many more fps you get depends on your device.
- **Slow devices keep full game speed** down to 20 drawn frames a second. Below 30 the game used to slow down.
- **Very slow devices no longer get stuck** on "Starting the game".

### Smoother
- Late frames no longer make the next one disappear, which showed as small jumps of the camera at high frame rates.
- VSync no longer holds high-refresh displays to 83 fps.

### New: gameplay above 60 fps (beta)
- Pitching, batting and fielding can now run at your display's rate, up to 360 fps, with real motion in every frame instead of repeated or blended ones.
- It is **off by default**. Turn it on under Settings, choose a frame rate your device can hold, and start a new game.
- It's a beta: if something looks or sounds off, turn it off and tell us what you saw.

### Mac is back
- The first Mac version since v1.4.3, for Apple Silicon and macOS 11 or later. It has been checked by automatic tests only, not yet on a player's Mac, so please report anything odd.
- The app isn't signed by Apple, so macOS blocks it the first time. On macOS 15 or later, try to open it once, then choose **Open Anyway** under System Settings > Privacy & Security. On older versions, right-click the app and choose **Open**.

### Fixed
- **Controls:** remapped buttons stay remapped. Closing the game from the menu used to lose them, and changing one button could scramble others.
- **Live inset and stadium video board:** players no longer turn into black cutouts.
- **Textures** that sometimes showed what was there before.
- **Widescreen scoreboard:** the runners' diamond fits between the score plates again instead of overlapping them.
- **Faces in the field:** far players no longer have blank heads (Settings > Graphics > Player detail; off by default on phones).
- **Steadier motion:** a late frame no longer makes the camera and the ball jump ahead twice.
- **Mac and Android:** 3D geometry now comes out exactly as on a PC; before, tiny rounding differences crept in.
- **Android:** sharper picture by default, and the game's main work now stays on the fast processor cores.

## Updating
- **From v1.4.2 or later:** choose **Install** in the launcher when v2.0 appears, then **Restart**.
- **From v1.4.1 or earlier:** download the package for your system under **Assets** and extract it.
- **Android:** install the new APK over the old one.

Your disc, saves, settings and installed packs stay where they are.
