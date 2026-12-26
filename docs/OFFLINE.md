# Playing without the internet

Not built. This is the plan.

**What we have.** Yew already installs itself for offline play. Its `sw.js` looks after only `/yew/`: a worker like that only sees requests from pages inside its own folder.

**What makes Concord different.** Its door fetches a game's page, and then the window takes on the *game's* address. From then on requests belong to the game's folder, not to Concord's. So one worker in `/concord/` cannot keep all three games.

**The plan, smallest first**

1. A worker in `/concord/` that keeps Concord's own pages, scripts, fonts and maps. This can be done here with no change to any game.
2. Each game keeps itself. Yew does. Vassalia and Agora would each need a small worker and a list of files, in their own repos, so that needs a yes.
3. A button on Concord's page, "Keep for offline", that opens each game once so that each fills its own store, and then says so. It should show the size first, because the art, models and sound are large.

**Two rules.** Ask the network first for anything that is code, so nobody is stuck on an old version. Never touch a save when clearing old files.

**Until then,** everything runs from one computer with no internet: put the four folders side by side and run `node tools/serve.mjs`.
