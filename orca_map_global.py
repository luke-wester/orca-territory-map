"""Generate a global orca territory map with hotspot-inspired territorial regions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_OUTPUT = "output/orca_global_territory_map.html"


def ensure_dir(path: str | Path) -> Path:
    """Create a directory if needed and return it as a Path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def build_argument_parser() -> argparse.ArgumentParser:
    """Build the CLI parser for the global orca territory map."""
    parser = argparse.ArgumentParser(
        description="Generate an interactive HTML map showing large global orca territory regions."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="HTML file to write. Parent directories are created automatically.",
    )
    parser.add_argument(
        "--title",
        default="Global Orca Territory Regions",
        help="Map title shown in the exported HTML.",
    )
    return parser


def build_default_dataset() -> dict[str, object]:
    """Return large illustrative territory regions and hotspot points."""
    territories = [
        {
            "name": "Northeast Pacific Core",
            "type": "Coastal stronghold",
            "color": "#00d4ff",
            "notes": (
                "A broad Alaska-British Columbia-Washington corridor where resident and transient "
                "populations could be imagined as occupying a shared macro-territory."
            ),
            "polygon": [
                [60.0, -154.0],
                [58.0, -147.0],
                [55.0, -140.0],
                [51.0, -133.0],
                [47.0, -127.0],
                [42.0, -124.0],
                [40.0, -128.0],
                [45.0, -136.0],
                [50.0, -145.0],
                [56.0, -154.0],
            ],
        },
        {
            "name": "Northwest Pacific Arc",
            "type": "Ocean basin territory",
            "color": "#ff00d4",
            "notes": (
                "A western North Pacific region spanning Kamchatka, the Kurils, Hokkaido, and the shelf edge."
            ),
            "polygon": [
                [61.0, 150.0],
                [57.0, 160.0],
                [52.0, 168.0],
                [46.0, 170.0],
                [40.0, 165.0],
                [37.0, 154.0],
                [40.0, 146.0],
                [47.0, 144.0],
                [55.0, 145.0],
            ],
        },
        {
            "name": "North Atlantic Nordic Belt",
            "type": "Migratory feeding region",
            "color": "#9cff00",
            "notes": (
                "A larger Iceland-Norway-Faroe zone for recurring high-use feeding waters in the North Atlantic."
            ),
            "polygon": [
                [74.0, -5.0],
                [72.0, 12.0],
                [69.0, 22.0],
                [64.0, 20.0],
                [60.0, 10.0],
                [60.0, -8.0],
                [63.0, -18.0],
                [68.0, -20.0],
                [72.0, -14.0],
            ],
        },
        {
            "name": "Patagonian Shelf Range",
            "type": "Seasonal coastal region",
            "color": "#ff3b30",
            "notes": (
                "A larger South Atlantic hunting and nearshore-use region centered on Peninsula Valdes and the Patagonian shelf."
            ),
            "polygon": [
                [-37.0, -66.0],
                [-40.0, -61.0],
                [-44.0, -58.0],
                [-49.0, -60.0],
                [-53.0, -65.0],
                [-51.0, -71.0],
                [-45.0, -73.0],
                [-39.0, -70.0],
            ],
        },
        {
            "name": "Southern Ocean Ring",
            "type": "Circumpolar macro-region",
            "color": "#ffd60a",
            "notes": (
                "A stylized circumpolar band representing Antarctic and subantarctic orca use around ice-edge and open-water systems."
            ),
            "polygon": [
                [-50.0, -180.0],
                [-57.0, -150.0],
                [-61.0, -110.0],
                [-64.0, -60.0],
                [-63.0, -10.0],
                [-61.0, 40.0],
                [-60.0, 90.0],
                [-58.0, 140.0],
                [-54.0, 180.0],
                [-49.0, 180.0],
                [-47.0, 130.0],
                [-46.0, 70.0],
                [-46.0, 10.0],
                [-47.0, -50.0],
                [-48.0, -110.0],
                [-49.0, -160.0],
            ],
        },
        {
            "name": "South African Convergence Zone",
            "type": "Pelagic-edge region",
            "color": "#ffffff",
            "notes": (
                "An Indian-Atlantic transition region off southern Africa where shelf-edge and offshore movement can be grouped into one large block."
            ),
            "polygon": [
                [-28.0, 10.0],
                [-31.0, 22.0],
                [-35.0, 30.0],
                [-40.0, 30.0],
                [-43.0, 20.0],
                [-40.0, 9.0],
                [-34.0, 5.0],
            ],
        },
        {
            "name": "Aotearoa Subantarctic Corridor",
            "type": "South Pacific corridor",
            "color": "#a855f7",
            "notes": (
                "A broad New Zealand-to-subantarctic region showing a distinct southern corridor rather than isolated sightings."
            ),
            "polygon": [
                [-33.0, 164.0],
                [-38.0, 176.0],
                [-44.0, 179.0],
                [-50.0, 177.0],
                [-54.0, 169.0],
                [-51.0, 160.0],
                [-43.0, 158.0],
                [-36.0, 160.0],
            ],
        },
    ]

    heat_points = [
        {"name": "Salish Sea", "lat": 48.6, "lon": -123.2, "intensity": 0.96},
        {"name": "Johnstone Strait", "lat": 50.5, "lon": -126.8, "intensity": 0.88},
        {"name": "Southeast Alaska", "lat": 56.2, "lon": -135.4, "intensity": 0.78},
        {"name": "Gulf of Alaska", "lat": 58.2, "lon": -149.0, "intensity": 0.58},
        {"name": "Kamchatka", "lat": 54.8, "lon": 159.5, "intensity": 0.81},
        {"name": "Kuril Islands", "lat": 47.5, "lon": 152.5, "intensity": 0.76},
        {"name": "Hokkaido Shelf", "lat": 43.6, "lon": 145.5, "intensity": 0.66},
        {"name": "Iceland", "lat": 65.0, "lon": -18.0, "intensity": 0.83},
        {"name": "Northern Norway", "lat": 69.5, "lon": 16.0, "intensity": 0.79},
        {"name": "Faroe-Shetland", "lat": 61.5, "lon": -4.5, "intensity": 0.61},
        {"name": "Peninsula Valdes", "lat": -42.5, "lon": -63.9, "intensity": 0.9},
        {"name": "Patagonian Shelf", "lat": -46.0, "lon": -65.5, "intensity": 0.72},
        {"name": "South Georgia Waters", "lat": -54.5, "lon": -36.5, "intensity": 0.64},
        {"name": "Ross Sea Edge", "lat": -74.0, "lon": 176.0, "intensity": 0.54},
        {"name": "Antarctic Peninsula", "lat": -64.0, "lon": -60.0, "intensity": 0.62},
        {"name": "Crozet-Kerguelen Sector", "lat": -47.5, "lon": 62.0, "intensity": 0.47},
        {"name": "South African Shelf Edge", "lat": -35.2, "lon": 20.5, "intensity": 0.67},
        {"name": "Marion-Prince Edward Waters", "lat": -46.9, "lon": 37.7, "intensity": 0.49},
        {"name": "New Zealand North", "lat": -35.8, "lon": 174.5, "intensity": 0.63},
        {"name": "Stewart Island", "lat": -47.1, "lon": 167.9, "intensity": 0.56},
    ]

    return {"territories": territories, "heat_points": heat_points}


def render_html(title: str, dataset: dict[str, object]) -> str:
    """Render the full standalone HTML map."""
    data_json = json.dumps(dataset, indent=2)
    title_json = json.dumps(title)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link
    rel="stylesheet"
    href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
    integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY="
    crossorigin=""
  >
  <style>
    :root {{
      --bg-top: #031524;
      --bg-bottom: #00111d;
      --panel: rgba(247, 250, 252, 0.95);
      --ink: #0f172a;
      --muted: #475569;
      --outline: rgba(255, 255, 255, 0.16);
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      color: white;
      font-family: Georgia, "Times New Roman", serif;
      background:
        radial-gradient(circle at 10% 15%, rgba(0, 212, 255, 0.18), transparent 22%),
        radial-gradient(circle at 85% 15%, rgba(255, 0, 212, 0.14), transparent 20%),
        radial-gradient(circle at 50% 95%, rgba(255, 214, 10, 0.14), transparent 24%),
        linear-gradient(180deg, var(--bg-top), var(--bg-bottom));
      min-height: 100vh;
    }}

    .shell {{
      width: min(1380px, calc(100% - 28px));
      margin: 0 auto;
      padding: 20px 0 28px;
    }}

    .hero {{
      display: grid;
      gap: 12px;
      margin-bottom: 18px;
    }}

    h1 {{
      margin: 0;
      font-size: clamp(2rem, 4.2vw, 4rem);
      line-height: 0.94;
      letter-spacing: -0.035em;
    }}

    .deck {{
      max-width: 980px;
      color: rgba(255, 255, 255, 0.82);
      font-size: 1.04rem;
      line-height: 1.55;
    }}

    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 340px;
      gap: 18px;
      align-items: start;
    }}

    #map {{
      height: 78vh;
      min-height: 620px;
      border-radius: 24px;
      overflow: hidden;
      border: 1px solid var(--outline);
      box-shadow: 0 28px 90px rgba(0, 0, 0, 0.38);
    }}

    .panel {{
      background: var(--panel);
      color: var(--ink);
      border-radius: 24px;
      padding: 18px;
      box-shadow: 0 24px 80px rgba(0, 0, 0, 0.24);
    }}

    .panel h2 {{
      margin: 0 0 10px;
      line-height: 1.05;
    }}

    .panel p {{
      margin: 0 0 12px;
      color: var(--muted);
      line-height: 1.48;
    }}

    .territory-list {{
      display: grid;
      gap: 12px;
      margin-top: 14px;
      max-height: 58vh;
      overflow: auto;
      padding-right: 4px;
    }}

    .territory-card {{
      border-left: 8px solid var(--swatch);
      padding-left: 12px;
    }}

    .territory-card strong {{
      display: block;
      margin-bottom: 4px;
    }}

    .territory-card span {{
      display: inline-block;
      margin-bottom: 6px;
      color: var(--muted);
      font-size: 0.93rem;
    }}

    .territory-card p {{
      margin: 0;
      font-size: 0.95rem;
    }}

    .footnote {{
      margin-top: 16px;
      padding-top: 14px;
      border-top: 1px solid rgba(15, 23, 42, 0.1);
      font-size: 0.92rem;
    }}

    code {{
      font-family: Menlo, Monaco, monospace;
      font-size: 0.9em;
    }}

    @media (max-width: 980px) {{
      .layout {{ grid-template-columns: 1fr; }}

      #map {{
        height: 62vh;
        min-height: 460px;
      }}

      .territory-list {{ max-height: none; }}
    }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <h1>{title}</h1>
      <div class="deck">
        This version is designed around the idea of wolf-pack-style space use: not just where orcas are seen, but where larger
        recurring ocean territories might emerge if hotspot clusters were grouped into broad global regions. These shapes are
        intentionally interpretive and meant as a starting framework for thinking about basin-scale territory.
      </div>
    </section>
    <section class="layout">
      <div id="map"></div>
      <aside class="panel">
        <h2>Global Regions</h2>
        <p>Each colored region is a large-scale territorial block built from clustered hotspot logic rather than a strict species-range claim.</p>
        <p>The goal is to ask: if orca space use looked more like persistent pack territory, where would the major ocean domains be?</p>
        <div id="territory-list" class="territory-list"></div>
        <div class="footnote">
          To reshape the regions, edit polygon coordinates in <code>orca_map_global.py</code> and rerun the script.
        </div>
      </aside>
    </section>
  </div>

  <script
    src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"
    integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo="
    crossorigin=""
  ></script>
  <script src="https://unpkg.com/leaflet.heat/dist/leaflet-heat.js"></script>
  <script>
    const MAP_TITLE = {title_json};
    const DATA = {data_json};

    const map = L.map("map", {{
      zoomControl: true,
      worldCopyJump: true,
      preferCanvas: true,
    }}).setView([8, 10], 2);

    L.tileLayer("https://{{s}}.basemaps.cartocdn.com/dark_all/{{z}}/{{x}}/{{y}}{{r}}.png", {{
      subdomains: "abcd",
      maxZoom: 10,
      attribution: "&copy; OpenStreetMap contributors &copy; CARTO",
    }}).addTo(map);

    const bounds = [];
    const territoryList = document.getElementById("territory-list");

    const heatData = DATA.heat_points.map((point) => {{
      bounds.push([point.lat, point.lon]);
      return [point.lat, point.lon, point.intensity];
    }});

    L.heatLayer(heatData, {{
      radius: 28,
      blur: 24,
      minOpacity: 0.32,
      gradient: {{
        0.15: "#00d4ff",
        0.35: "#7cff00",
        0.55: "#ffd60a",
        0.75: "#ff7b00",
        1.0: "#ff006e",
      }},
    }}).addTo(map);

    DATA.territories.forEach((territory) => {{
      territory.polygon.forEach((coord) => bounds.push(coord));

      const polygon = L.polygon(territory.polygon, {{
        color: territory.color,
        fillColor: territory.color,
        fillOpacity: territory.name === "Southern Ocean Ring" ? 0.12 : 0.19,
        weight: territory.name === "Southern Ocean Ring" ? 2.0 : 2.8,
      }}).addTo(map);

      polygon.bindPopup(`
        <strong>${{territory.name}}</strong><br>
        Type: ${{territory.type}}<br>
        ${{territory.notes}}
      `);

      const card = document.createElement("div");
      card.className = "territory-card";
      card.style.setProperty("--swatch", territory.color);
      card.innerHTML = `
        <strong>${{territory.name}}</strong>
        <span>${{territory.type}}</span>
        <p>${{territory.notes}}</p>
      `;
      territoryList.appendChild(card);
    }});

    DATA.heat_points.forEach((point) => {{
      const marker = L.circleMarker([point.lat, point.lon], {{
        radius: 3 + point.intensity * 5,
        color: "rgba(255,255,255,0.9)",
        weight: 1,
        fillColor: "rgba(255,255,255,0.75)",
        fillOpacity: 0.55,
      }}).addTo(map);
      marker.bindTooltip(`${{point.name}} | hotspot ${{(point.intensity * 100).toFixed(0)}}%`, {{ sticky: true }});
    }});

    if (bounds.length) {{
      map.fitBounds(bounds, {{ padding: [24, 24] }});
    }}

    document.title = MAP_TITLE;
  </script>
</body>
</html>
"""


def generate_map(output_path: str | Path, title: str = "Global Orca Territory Regions") -> Path:
    """Write the HTML map and return the output path."""
    path = Path(output_path)
    ensure_dir(path.parent)
    dataset = build_default_dataset()
    path.write_text(render_html(title=title, dataset=dataset), encoding="utf-8")
    return path


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for generating the HTML map."""
    args = build_argument_parser().parse_args(argv)
    generate_map(output_path=args.output, title=args.title)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
