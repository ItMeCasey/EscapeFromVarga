<p align="center">
  <img src="branding/banners/banner.png" alt="Escape from Varga" width="100%">
</p>

# Escape from Varga

A NeoForge 26.3 extraction-shooter modpack built around the Operator's series (`OperatorsArmory`, `OperatorsExchange`, `OperatorsTheater`, and `OperatorsInfirmary`).

No mod jars are stored in this repository. See [`mods.json`](mods.json) for the full mod list and pinned versions, and [`PACK.md`](PACK.md) for setup details and instance layout.

## Build an instance

```bash
python scripts/build_instance.py
python scripts/build_instance.py --server
```

Add `--fetch` to download the pinned CurseForge dependencies listed in `mods.json` into `jars/`.
