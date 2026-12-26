# What blocks a first beta (read 2026-12-25 from the repos; nothing was built or run)

## All four
- [ ] Casey has played it and said it is good (`modflow.py played`). Every later stage waits on this.
- [x] Icon picked and sized (`ICON_PICKS.md`).
- [ ] `banner.png`, `h_*.png`, Diorama gallery, `branding/LISTING.md`, `curseforge/description.yml` rendered with `MF describe` (the drafts here are plain Markdown; move them into the yml). HUD and screen captures with `MF shots` where the mod has them.
- [ ] CurseForge project (`project_id` is 0 in every `.github/mod.json`), page settings, GitHub link, Issues link.
- [ ] Wiki: copy `wiki/<id>/` into the site, add `images/icon.png`, add to `wiki/mods.json`, run `seo_build.py`, preview, push (needs Casey's yes).
- [ ] CI: no `.github/workflows` in any repo. `MF ci`, then Casey sets the secrets.
- [ ] Settle every `[UNVERIFIED]` tag in the description and every "not run" row on the wiki.
- [ ] Release itself: CurseForge type and GitHub "Latest" per Casey's current rule; only on "release it".
- [ ] The all-four-together dedicated server test (series plan) does not exist yet.

## Order
Armory first (`oa-api`), then Theater (needs Armory and `ot-api`), Exchange and Infirmary alongside. CurseForge "requires" relations need Arc Effects and Barely Core to be live projects, and Theater needs Armory's.

## Operator's Armory (`oa` 2026.12.1; stage: tested)
- [ ] Self test and smoke are stale: run at `922679f`, 63 commits before HEAD `aabd8ec`.
- [ ] No review recorded by modflow.
- [ ] Working tree has about a thousand uncommitted changes (another session); 10 commits not pushed.
- [ ] `oa-api`: the classes exist (`com.itmecasey.oa.api`), but there is no publishing and nothing on the Maven (404). Needs `maven_api` in `mod.json` and `imc-maven-allow oa-api` on the droplet.
- [ ] Not run in game: SG-8, K-9, MG-51; bigger workbench screen; new armor, rigs, masks; night gear views. Asian platforms have one client look.
- [ ] Casey has not approved grenades, melee, movement.
- [ ] KubeJS bridge never run (no 26.3 build).

## Operator's Exchange (`oe` 2026.12.1; stage: tested)
- [ ] Self test and smoke are stale: run at `fcfd8b6`, 19 commits before HEAD `8be236a` (tasks, levels, night tasks, Armory night gear came after).
- [ ] No review recorded. 38 commits not pushed.
- [ ] Tasks and level gates not played. `PROJECT_STATUS.md` says "five traders"; there is a sixth with Armory, and four levels while `PLAN.md` still lists thresholds for three: settle before the description is final.
- [ ] ModJS not run with the real ModJS. "Wiki pages open" in status.

## Operator's Theater (`ot` 2026.12.1; stage: created)
- [ ] Gates not run: lint, review, test, smoke.
- [ ] Armory is not required anywhere: `neoforge.mods.toml` and `.github/mod.json` list neither `oa` nor Arc Effects, though the plan requires both and the draft description says Armory is required. Needs `oa-api` and direct `MobGuns` calls.
- [ ] `ot-api`: `com.itmecasey.ot.api` exists, not published (404).
- [ ] Much is compiled only: Black Guard, six bosses, Hunters, faction pick, skills, found-in-raid, raid map, after-raid screen, weather, locked rooms, Raid world, night, marker tool, compatibility with viewers and scripting.
- [ ] Gear vault: a killed server is untested; a known item duplication case stays.
- [ ] Safehouse is on the unmerged branch `safehouse`; left out of the description and wiki. Decide whether the first beta ships without it (series plan says yes).
- [ ] 25 commits not pushed.
- [ ] Faction key and Armory's Worn Gear key both default to **K**.

## Operator's Infirmary (`oi` 2026.12.1; stage: created)
- [ ] Open review items and the smoke gate (status file); `test` not recorded by modflow.
- [ ] Armory features need Armory's release with the calls, then `oa-api` in place of reflection.
- [ ] Theater raid rules and skills not tried in game; ModJS events not tried with a player; KubeJS not run.
- [ ] `PROJECT_STATUS.md` still lists the wiki Compatibility and Scripting pages as open (drafted here).
- Pushed and clean.
