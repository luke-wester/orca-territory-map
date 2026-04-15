# Orca Territory Map

This folder contains a standalone Python script that generates an interactive HTML map of illustrative orca territories and heat-map hotspots.

## Files

- `orca_map.py` - map generator and bundled territory dataset
- `orcas.py` - simple CLI entry point
- `output/orca_territory_map.html` - generated HTML map

## Run

Use this full bash command from anywhere:

```bash
python3 /Users/lukewester/Documents/orca_territory_map/orcas.py --output /Users/lukewester/Documents/orca_territory_map/output/orca_territory_map.html
```

## Global Version

This folder also contains a second version focused on larger global territory regions inspired by wolf-pack territory maps.

Use this full bash command from anywhere:

```bash
python3 /Users/lukewester/Documents/orca_territory_map/orcas_global.py --output /Users/lukewester/Documents/orca_territory_map/output/orca_global_territory_map.html
```

## Edit Territories

If you want to reshape where each orca group lives, edit the polygon coordinates in `orca_map.py`, then rerun the same command above.

For the global version, edit the polygon coordinates in `orca_map_global.py`, then rerun the global command above.
