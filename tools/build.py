"""Build a reproducible static demonstration using only synthetic fixtures."""
import html
from pathlib import Path
from profile_data import profile

ROOT = Path(__file__).resolve().parents[1]


def main():
    sections = []
    for name in ("campaign_sample.csv", "research_sample.json"):
        result = profile(ROOT / "fixtures" / name)
        rows = []
        for f in result["fields"]:
            counts = f["counts"]
            rows.append("<tr><th scope='row'>" + html.escape(f["field"]) + "</th>" + "".join(
                f"<td>{counts[k]}</td>" for k in ("missing", "number", "boolean", "text", "nested", "nonfinite")) + "</tr>")
        sections.append(f"<section><h2>{html.escape(name)}</h2><p>{result['rows']} rows · {len(result['fields'])} fields</p><table><thead><tr><th>Field</th><th>Missing</th><th>Number</th><th>Boolean</th><th>Text</th><th>Nested</th><th>Nonfinite</th></tr></thead><tbody>{''.join(rows)}</tbody></table></section>")
    page = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Open Data Toolkit</title><style>
    :root{color-scheme:light}body{font:16px/1.55 system-ui,sans-serif;color:#20319a;background:#f2f5fb;margin:0}main{margin:auto;max-width:900px;padding:2rem}h1{font-size:2.4rem;margin:.3rem 0}section{padding:1rem;background:white;border:1px solid #dce3ef;border-radius:12px;margin:1.2rem 0;overflow:auto}table{border-collapse:collapse;width:100%;color:#25354b}td,th{text-align:right;padding:.6rem;border-bottom:1px solid #e1e7f1}td:first-child,th:first-child{text-align:left}thead{background:#edf0f9}code{background:#dce4ff;padding:0 .3rem}.note{color:#47556a}
    </style></head><body><main><h1>Open Data Toolkit</h1><p>Offline CSV and JSON structural validation and field completeness.</p><p class="note"><strong>Synthetic demonstration only.</strong> These fictional marketing and academic datasets are not real campaign performance, participant data, or research findings. CSV fields remain text to preserve identifiers and leading zeros.</p>""" + "".join(sections) + """<p>To profile your data offline: <code>python tools/profile_data.py your_file.csv</code></p><p>Checks structural shape; it does not establish accuracy, validity of measurement, or statistical significance.</p></main></body></html>"""
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
