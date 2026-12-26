// Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
// Escape from Varga: two kinds of world, Raid and Survival, picked with the World Type button.
// The Create World screen opens on minecraft:normal, so that one is Raid. Theater knows a Raid world by its
// biome, ot:raid_world. Keep the dimensions equal to Theater's data/ot/worldgen/world_preset/raid.json.
StartupEvents.worldTypes(event => {
  // Survival is vanilla's normal world, copied before the line below changes it.
  event.add('varga:survival', { name: 'Survival' });
  event.addRaw('minecraft:normal', {
    dimensions: {
      'minecraft:overworld': {
        type: 'minecraft:overworld',
        generator: {
          type: 'minecraft:flat',
          settings: { biome: 'ot:raid_world', features: false, lakes: false, layers: [], structure_overrides: [] }
        }
      }
    }
  }, 'Raid');
  event.hide('ot:raid'); // the same as Raid above
});
