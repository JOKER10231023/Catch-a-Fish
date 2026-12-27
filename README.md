# Catch a Fish! — FINAL v3 Roblox World

Static Roblox Studio map, prepared from the **Catch a Fish!** game design.

## Download

After the **Assemble FINAL v3 Roblox Studio map** GitHub Action succeeds, download `Catch_a_Fish_Map_FINAL_v3.rbxlx` from the root of this repository.

If the built file is not yet present, clone this repository and run:

```sh
python3 scripts/reassemble.py
```

The script reconstructs the **exact original** FINAL v3 file from the 70 checked-in text pieces and validates its length and SHA-256. No private services, Roblox credentials, or external packages required.

## Opening in Roblox Studio

In Studio use **File → Open from File** and select `Catch_a_Fish_Map_FINAL_v3.rbxlx`. Optionally save a separate copy as `.rbxl`.

## Scope

- 600×240 plaza with 6 residential plots, spawn locations and above-ground display aquariums
- 4 shop/facility buildings with interiors
- 300×24 fishing deck and 6 fishing stations
- 15 ocean regions, each 600 studs long and 300 studs wide (9,000 studs total)
- Landmark art, coastal terrain and static scenery

**Map only:** no functional fishing, inventory, aquariums, economy, UI, save system, or slot allocation logic. Roblox Studio runtime/visual validation has not been completed. This world is an independent Place: protect your existing project before merging.

## Integrity

FINAL v3 size: **4,333,811 bytes**  
SHA-256: `9835dce3fc9f25052d5ea39c7ecea0c7b80385345f604c73311fa2ac1074c655`

The files in `segments/final/` are transport fragments, not separate game assets.
