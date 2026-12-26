// Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
// Escape from Varga: BEI's item browser and project HUD are off in a Raid world, and back on in other worlds.
(() => {
  const RaidWorld = Java.loadClass('com.itmecasey.ot.RaidWorld');
  const BeiConfig = Java.loadClass('com.itmecasey.bei.BeiConfig');
  const Minecraft = Java.loadClass('net.minecraft.client.Minecraft');
  let was = null; // whether the world of the last tick was a Raid world; null outside a world

  ClientEvents.tick(() => {
    if (Minecraft.getInstance().player == null) {
      was = null;
      return;
    }
    const raid = RaidWorld.current();
    if (raid) {
      if (BeiConfig.showBrowser()) BeiConfig.setShowBrowser(false);
      if (BeiConfig.hudVisible()) BeiConfig.setHudVisible(false);
    } else if (was !== false) {
      BeiConfig.setShowBrowser(true); // once, so the toggle keys still work in a normal world
      BeiConfig.setHudVisible(true);
    }
    was = raid;
  });
})();
