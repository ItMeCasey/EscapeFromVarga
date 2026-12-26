// Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
// Escape from Varga: SMWTI is off in a Raid world, so it cannot point out hidden enemies, and on in other worlds.
(() => {
  const RaidWorld = Java.loadClass('com.itmecasey.ot.RaidWorld');
  const SmwtiConfig = Java.loadClass('com.itmecasey.smwti.SmwtiConfig');
  const Minecraft = Java.loadClass('net.minecraft.client.Minecraft');
  let was = null; // whether the world of the last tick was a Raid world; null outside a world

  ClientEvents.tick(() => {
    if (Minecraft.getInstance().player == null) {
      was = null;
      return;
    }
    const raid = RaidWorld.current();
    if (raid) {
      if (SmwtiConfig.enabled()) SmwtiConfig.setEnabled(false);
    } else if (was !== false) {
      SmwtiConfig.setEnabled(true); // once, so the toggle key still works in a normal world
    }
    was = raid;
  });
})();
