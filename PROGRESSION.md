# Trader progression

Written 2026-12-25 from Operator's Exchange's trader data (through its local commit `6b8fb9b`), Armory, Theater. Four levels chosen by Casey (2026-12-25); the rest is a proposal. Numbers are a first pass and not played.

The tasks and level gates are Exchange's own; there is no quest mod (Casey, 2026-12-25). The task data is `OperatorsExchange/scripts/tasks.json`.

## Levels

Four levels instead of three. A level needs **both** standing with that trader and that trader's level task. Player level is not used: Exchange has none, and Theater's skills would make a second gate on the same raids.

| Level | Standing (scrip traded) | Level task | Status |
|---|---|---|---|
| 1 | 0 | - | works today |
| 2 | 4,000 | 4th task of the trader | built in Exchange, not tried in game |
| 3 | 20,000 | 8th task | built in Exchange, not tried in game |
| 4 | 60,000 | 12th task | built in Exchange (no stock yet), not tried in game |

The Collector also needs the Pawnbroker's level 2, as now.

Standing from tasks (L1 2,000, L2 8,000, L3 20,000 per trader, half of each step) so that tasks and trading level a trader together.

## Tasks

168 tasks, 28 for each trader: a line of 12 (every 4th opens a level) and 16 side tasks (L1 3, L2 4, L3 4, L4 5). 19 can be done again after 6 or 20 hours, 22 ask for a kind of weapon, 53 give a choice of one reward, 8 ask for Infirmary items and are hidden without it.

| Goal | What it does |
|---|---|
| `hand`, `have` | give loot or enemy gear (some only found in raid), or hold a key |
| `kill` | a Theater enemy, boss or group, some with a named weapon |
| `extract` | leave a raid, on a map and after kills of a group if given |

28 side tasks are night only (none opens a level), with 1.5 times the scrip, XP and skill XP, 1.25 times the standing and a headlamp or focus pen. Exchange enforces it (local commits `bdc1b25`, `0f9529c`) with Theater `748aef5` or later; not run in game.

Rewards: scrip, items for the guns and dangers of that task (rounds, parts, armor, medicine; left out if their mod is absent), game XP, Theater skill XP (40, 90, 180, 300 by level) and standing.

Also 54 rotating tasks (per trader a pool of 6 daily and 3 weekly; 2 daily and 1 weekly shown, reset on real time; resets at local midnight and Monday; in Exchange `c06b133`, not run in game) and 18 Safehouse part tasks (hand in or be paid in station parts; need Theater `e23b730` or later, in local main). 240 tasks in all.

Still missing: placing an item, reaching a spot, headshots, range and named exits. Casey has not played any of it; Exchange's task code is compile and unit tested only.

## What each trader sells

"Now" is in Exchange today. "New" is in `GEAR_GAPS.md`. In the pack (a Raid world) no vanilla goods are sold.

| Trader | L1 | L2 | L3 | L4 | Thin |
|---|---|---|---|---|---|
| Peddler | now: caps, shirt, trousers, gloves, boots, sling bag, headlamp, old steel helmet | now: boonie, shemagh, glasses, knee guards, jacket, day pack, gas mask | now: goggles, thigh guards | new | L3 is two items; no L4 |
| Technician | now: iron sights, lights, red lasers, rails | now: dots, holo, reflex, magnifier, green/yellow lasers, ear protection | now: scopes, other lasers, combo, night vision | new | nothing after night vision |
| Pawnbroker | now: knives, baton, crowbar, machete, M9C | now: karambit, tomahawk, shovel, sledge, R6 parts | now: heavy cylinder, suppressors, walnut chassis, silenced M9K barrel | new | no new gun at L3 |
| Quartermaster | now: basic boxes and magazines, bump helmet, soft vest, light rig, grips | now: IW-4, ZK-47, M9K, G-12, SG-8, K-9, steel plates, carrier, flak vest, ballistic helmet, assault, gunner and marksman rigs, scout armored rig, assault pack | now: IW-10, AP-30, IW-60, MG-51, AP rounds, grenades, ceramic plates, assault vest, heavy and Bastion helmets, ballistic mask, armored rigs up to siege, rucksack | new | nothing at all at L4 |
| Lin Wen | now: LM-92, 5.8 FMJ, parts | now: LM-95, DH-2, special rounds | now: AP, rails, drum, long barrel | new | no armor at any level, no L3 swap, no gun at L3 or L4 |
| Collector | **nothing** | **nothing** | **nothing** | new | all his goods are vanilla, so in the pack his shop is empty |

No trader sells medicine or food for Infirmary yet (only two swaps). Ids are still `medical:` placeholders until Exchange moves them to `oi:`.
