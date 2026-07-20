"""Convert response_pack.md to a print-ready HTML file.

Open the resulting response_pack.html in a browser and use
Cmd+P -> Save as PDF to produce the final deliverable.
Layout is tuned to fit the 4-page assessment limit.
"""
import markdown

with open("response_pack.md", "r") as f:
    md_text = f.read()

html_body = markdown.markdown(md_text, extensions=["tables", "sane_lists"])

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Payments Routing Incident — Response Pack</title>
<style>
  @page {{ size: A4; margin: 10mm 11mm; }}
  body {{
    font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 8.6pt; line-height: 1.26; color: #1a1a1a; max-width: 100%; margin: 0;
  }}
  h1 {{ font-size: 14pt; border-bottom: 2px solid #d5192b; padding-bottom: 3px; margin: 0 0 2px; }}
  h2 {{ font-size: 10.5pt; color: #d5192b; margin: 11px 0 3px; border-bottom: 1px solid #eee;
       padding-bottom: 2px; page-break-after: avoid; }}
  table {{ border-collapse: collapse; width: 100%; margin: 4px 0; font-size: 7.6pt;
          page-break-inside: avoid; }}
  th, td {{ border: 1px solid #ccc; padding: 2.5px 4px; text-align: left; vertical-align: top; }}
  th {{ background: #f4f4f6; font-weight: 600; }}
  code {{ background: #f4f4f6; padding: 0 3px; border-radius: 3px; font-size: 7.6pt; }}
  strong {{ color: #111; }}
  hr {{ border: none; border-top: 1px solid #e5e5e5; margin: 8px 0; }}
  em {{ color: #555; }}
  p {{ margin: 3px 0; }}
  ul {{ margin: 3px 0; padding-left: 16px; }}
  li {{ margin: 1.5px 0; }}
</style>
</head>
<body>
{html_body}
</body>
</html>"""

with open("response_pack.html", "w") as f:
    f.write(html)

print("Wrote response_pack.html — open in browser, then Cmd+P -> Save as PDF")
