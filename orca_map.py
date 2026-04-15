"""Generate an illustrative orca territory heat map as a standalone HTML file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_OUTPUT = "output/orca_territory_map.html"


def ensure_dir(path: str | Path) -> Path:
    """Create a directory if needed and return it as a Path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def build_argument_parser() -> argparse.ArgumentParser:
    """Build the CLI parser for the orca territory map."""
    parser = argparse.ArgumentParser(
        description="Generate an interactive HTML map showing illustrative orca territories."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="HTML file to write. Parent directories are created automatically.",
    )
    parser.add_argument(
        "--title",
        default="Orca Territory Heat Map",
        help="Map title shown in the exported HTML.",
    )
    return parser


def build_default_dataset() -> dict[str, object]:
    """Return a bundled, editable set of illustrative territories and heat points."""
    territories = [
        {
            "name": "Southern Resident Community",
            "type": "Resident",
            "color": "#0b6e4f",
            "notes": "Stylized summer core area around the Salish Sea.",
            "polygon": [
                [48.95, -124.95],
                [49.20, -124.30],
                [49.10, -123.20],
                [48.55, -122.60],
                [47.95, -122.70],
                [47.75, -123.55],
                [48.15, -124.55],
            ],
        },
        {
            "name": "Northern Resident Community",
            "type": "Resident",
            "color": "#2a9d8f",
            "notes": "Stylized territory spanning Johnstone Strait and nearby inlets.",
            "polygon": [
                [51.05, -128.50],
                [51.25, -127.10],
                [50.95, -126.00],
                [50.20, -125.45],
                [49.70, -126.10],
                [49.95, -127.90],
            ],
        },
        {
            "name": "Bigg's / Transient Coastal Corridor",
            "type": "Transient",
            "color": "#bc6c25",
            "notes": "Illustrative hunting corridor along the Pacific Northwest coast.",
            "polygon": [
                [56.50, -136.50],
                [55.20, -134.10],
                [52.40, -131.60],
                [49.60, -128.90],
                [46.90, -125.40],
                [44.70, -124.10],
                [43.50, -124.90],
                [45.60, -127.40],
                [49.00, -130.70],
                [52.50, -134.20],
                [55.40, -137.20],
            ],
        },
        {
            "name": "Offshore Feeding Range",
            "type": "Offshore",
            "color": "#6d597a",
            "notes": "Broad offshore range to show a less shore-bound grouping.",
            "polygon": [
                [50.50, -138.80],
                [51.80, -136.30],
                [50.90, -132.70],
                [48.70, -131.80],
                [46.80, -133.40],
                [46.20, -137.20],
                [48.20, -139.40],
            ],
        },
        {
            "name": "Patagonian Coastal Range",
            "type": "Seasonal",
            "color": "#386641",
            "notes": "Illustrative southern range inspired by coastal hunting grounds.",
            "polygon": [
                [-41.10, -65.90],
                [-42.10, -63.60],
                [-43.70, -63.10],
                [-45.20, -64.30],
                [-45.65, -66.80],
                [-44.20, -67.75],
                [-42.50, -67.20],
            ],
        },
    ]

    heat_points = [
        {"name": "Haro Strait", "lat": 48.58, "lon": -123.17, "intensity": 0.95},
        {"name": "San Juan Channel", "lat": 48.54, "lon": -123.01, "intensity": 0.92},
        {"name": "Boundary Pass", "lat": 48.73, "lon": -123.12, "intensity": 0.85},
        {"name": "Johnstone Strait", "lat": 50.50, "lon": -126.75, "intensity": 0.88},
        {"name": "Blackfish Sound", "lat": 50.55, "lon": -126.65, "intensity": 0.72},
        {"name": "Queen Charlotte Strait", "lat": 50.88, "lon": -127.25, "intensity": 0.69},
        {"name": "West Coast Vancouver Island", "lat": 49.10, "lon": -126.20, "intensity": 0.76},
        {"name": "Outer Washington Coast", "lat": 47.90, "lon": -125.05, "intensity": 0.61},
        {"name": "Southeast Alaska Corridor", "lat": 56.10, "lon": -135.40, "intensity": 0.73},
        {"name": "Gulf of Alaska Offshore", "lat": 53.90, "lon": -145.30, "intensity": 0.57},
        {"name": "Patagonia Hunting Area", "lat": -42.85, "lon": -64.30, "intensity": 0.82},
        {"name": "Valdes Peninsula Shelf", "lat": -42.35, "lon": -63.95, "intensity": 0.67},
    ]

    return {"territories": territories, "heat_points": heat_points}


def render_html(title: str, dataset: dict[str, object]) -> str:
    """Render the full standalone HTML map."""
    data_json = json.dumps(dataset, indent=2)
    title_json = json.dumps(title)
    return f"""<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
  <title>{title}</title>
  <link
    rel=\"stylesheet\"
    href=\"https://unpkg.com/leaflet@1.9.4/dist/leaflet.css\"
    integrity=\"sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=\"
    crossorigin=\"\"
  >
  <style>
    :root {{
      --bg-top: #083d77;
      --bg-bottom: #02111b;
      --panel: rgba(255, 255, 255, 0.9);
      --ink: #0f172a;
      --muted: #355070;
      --accent: #e76f51;
    }}

    * {{
      box-sizing: border-box;
    }}

    body {{
      margin: 0;
      font-family: Georgia, \"Times New Roman\", serif;
      color: white;
      background:
        radial-gradient(circle at top left, rgba(231, 111, 81, 0.18), transparent 25%),
        radial-gradient(circle at bottom right, rgba(42, 157, 143, 0.18), transparent 30%),
        linear-gradient(180deg, var(--bg-top), var(--bg-bottom));
      min-height: 100vh;
    }}

    .shell {{
      width: min(1200px, calc(100% - 32px));
      margin: 0 auto;
      padding: 24px 0 32px;
    }}

    .hero {{
      display: grid;
      gap: 16px;
      margin-bottom: 20px;
    }}

    h1 {{
      margin: 0;
      font-size: clamp(2rem, 4vw, 3.4rem);
      line-height: 0.95;
      letter-spacing: -0.03em;
    }}

    .deck {{
      max-width: 860px;
      color: rgba(255, 255, 255, 0.84);
      font-size: 1.02rem;
      line-height: 1.5;
    }}

    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 300px;
      gap: 18px;
      align-items: start;
    }}

    #map {{
      height: 72vh;
      min-height: 540px;
      border-radius: 22px;
      overflow: hidden;
      box-shadow: 0 24px 80px rgba(0, 0, 0, 0.35);
      border: 1px solid rgba(255, 255, 255, 0.18);
    }}

    .panel {{
      background: var(--panel);
      color: var(--ink);
      border-radius: 22px;
      padding: 18px;
      box-shadow: 0 24px 80px rgba(0, 0, 0, 0.2);
    }}

    .panel h2,
    .panel h3 {{
      margin: 0 0 10px;
      line-height: 1.1;
    }}

    .panel p {{
      margin: 0 0 14px;
      color: #334155;
      line-height: 1.45;
    }}

    .territory-list {{
      display: grid;
      gap: 10px;
      margin-top: 14px;
    }}

    .territory-card {{
      border-left: 6px solid var(--swatch);
      padding-left: 10px;
    }}

    .territory-card strong {{
      display: block;
      margin-bottom: 4px;
    }}

    .territory-card span {{
      color: var(--muted);
      font-size: 0.95rem;
    }}

    .footnote {{
      margin-top: 18px;
      padding-top: 14px;
      border-top: 1px solid rgba(15, 23, 42, 0.1);
      font-size: 0.92rem;
    }}

    @media (max-width: 920px) {{
      .layout {{
        grid-template-columns: 1fr;
      }}

      #map {{
        height: 60vh;
        min-height: 420px;
      }}
    }}
  </style>
</head>
<body>
  <div class=\"shell\">
    <section class=\"hero\">
      <h1>{title}</h1>
      <div class=\"deck\">
        This map blends density-style sighting hotspots with wolf-pack-inspired territory shapes so you can talk about
        orca communities as place-bound ranges rather than just isolated sightings.
      </div>
    </section>
    <section class=\"layout\">
      <div id=\"map\"></div>
      <aside class=\"panel\">
        <h2>Territory View</h2>
        <p>Each polygon is intentionally editable. The default shapes are illustrative starting zones, not strict scientific boundaries.</p>
        <div id=\"territory-list\" class=\"territory-list\"></div>
        <div class=\"footnote\">
          Heat intensity reflects relative concentration in this demo dataset. To redefine territories, edit the polygon coordinates in
          <code>orca_map.py</code> and regenerate the HTML.
        </div>
      </aside>
    </section>
  </div>

  <script
    src=\"https://unpkg.com/leaflet@1.9.4/dist/leaflet.js\"
    integrity=\"sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=\"
    crossorigin=\"\"
  ></script>
  <script src=\"https://unpkg.com/leaflet.heat/dist/leaflet-heat.js\"></script>
  <script>
    const MAP_TITLE = {title_json};
    const DATA = {data_json};

    const map = L.map("map", {{
      zoomControl: true,
      worldCopyJump: true,
    }}).setView([44.8, -129.4], 4);

    L.tileLayer("https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png", {{
      maxZoom: 12,
      attribution: "&copy; OpenStreetMap contributors",
    }}).addTo(map);

    const bounds = [];

    const heatData = DATA.heat_points.map((point) => {{
      bounds.push([point.lat, point.lon]);
      return [point.lat, point.lon, point.intensity];
    }});

    L.heatLayer(heatData, {{
      radius: 34,
      blur: 22,
      minOpacity: 0.35,
      gradient: {{
        0.2: "#4cc9f0",
        0.4: "#90be6d",
        0.6: "#f9c74f",
        0.8: "#f9844a",
        1.0: "#f94144",
      }},
    }}).addTo(map);

    const territoryList = document.getElementById("territory-list");

    DATA.territories.forEach((territory) => {{
      territory.polygon.forEach((coord) => bounds.push(coord));

      const polygon = L.polygon(territory.polygon, {{
        color: territory.color,
        fillColor: territory.color,
        fillOpacity: 0.2,
        weight: 2.5,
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

    if (bounds.length) {{
      map.fitBounds(bounds, {{ padding: [30, 30] }});
    }}

    document.title = MAP_TITLE;
  </script>
</body>
</html>
"""


def generate_map(output_path: str | Path, title: str = "Orca Territory Heat Map") -> Path:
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
