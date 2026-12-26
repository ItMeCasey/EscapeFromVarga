# Balance review

Written 2026-12-25 from Exchange's data in the working copy. Calculated, not played. No numbers were changed: none of these can be set from pack config except all prices together (`priceFactor`), which fixes none of them.

## Looks wrong
| # | What | Numbers | Suggested | Owner |
|---|---|---|---|---|
| 1 | Task scrip dwarfs the shops | 240 tasks pay 617,905 scrip; one full restock of every trader's Armory gear is about 155,000 | cut task scrip to about a third | Exchange `scripts/tasks.json` |
| 2 | Buying counts as standing (`Trading.java`: `earn(sold + cost + swapped)`) | levels need 4,000 / 20,000 / 60,000; all of one trader's tasks give about 54,500 standing and about 100,000 scrip to spend with them | count sales only, or raise the steps | Exchange |
| 3 | Weekly tasks | the third weekly of every trader pays 12,000 scrip and 4,000 standing; `collector_w3` asks one gemstone (900). Dailies plus weeklies of all six: 24,600 a day plus 91,800 a week | about 4,000 scrip, 1,500 standing | Exchange |
| 4 | Tasks that pay less than selling the goods | `collector_s4` 200 scrip for 465 of goods, `collector_s11` 620 for 1,400, `pawnbroker_s10` 620 for 1,120 (they add pens and XP) | raise the scrip to about the goods' value | Exchange |
| 5 | Containers: ammo box beats safe | expected value per search: ammo box 1,730, stash 1,050, weapon crate 950, supply crate 840, safe 510 | halve ammo box rounds, raise the safe | Exchange `finds.py` |
| 6 | Empty shelves at the top | level 4 sells only the Technician's five night and thermal items; the Collector sells nothing in a Raid world | see `GEAR_GAPS.md` | Armory, Exchange |
| 7 | Game XP rewards | about 39,000 vanilla XP across tasks, with nothing to spend it on in a Raid world | drop it, keep skill XP | Exchange |

## Looks fine
- Gear sells for 0.25 to 0.4 of its price and drops 10% per sale, so kits and loot cannot be farmed by buying back. Kit items are marked and cannot be sold.
- Level-line tasks 1 to 4 pay about 2,000 scrip in all per trader, about one basic gun.

## Not checked
Theater skill curves against task skill XP, loot placement per map, Infirmary item prices (not in the value files read), squad and insurance prices, anything in play.
