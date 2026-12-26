// Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
// Escape from Varga: Barely Heard's sound direction visualizer is forced off in Raid worlds and restored outside them.
(() => {
  const RaidWorld = Java.loadClass('com.itmecasey.ot.RaidWorld');
  const Scripts = Java.loadClass('com.itmecasey.barelyheard.script.Scripts');
  const Settings = Java.loadClass('com.itmecasey.barelyheard.core.Settings');
  const Minecraft = Java.loadClass('net.minecraft.client.Minecraft');

  let wasRaid = null; // whether the previous tick was a Raid world; null outside a world
  let savedVisualizer = null; // player's visualizer setting captured on entering Raid

  ClientEvents.tick(() => {
    if (Minecraft.getInstance().player == null) {
      if (wasRaid === true && savedVisualizer !== null) {
        Scripts.SETTINGS.load(Settings.ENABLED, savedVisualizer);
      }
      wasRaid = null;
      savedVisualizer = null;
      return;
    }

    const raid = RaidWorld.current();
    if (raid) {
      if (wasRaid !== true) {
        savedVisualizer = Scripts.SETTINGS.on(Settings.ENABLED);
      }
      if (Scripts.SETTINGS.on(Settings.ENABLED)) {
        Scripts.SETTINGS.load(Settings.ENABLED, false);
      }
    } else if (wasRaid === true && savedVisualizer !== null) {
      Scripts.SETTINGS.load(Settings.ENABLED, savedVisualizer);
      savedVisualizer = null;
    }
    wasRaid = raid;
  });
})();
