import os
from datetime import datetime, timezone

BASE_URL = "https://jmfdzu.com"
IGNORE_FILES = {"404.html", "google_verification.html"}

urls = []

for root, _, files in os.walk("."):
    if "/." in root or root.startswith("./."):
        continue
    for file in sorted(files):
        if file.endswith(".html") and file not in IGNORE_FILES:
            filepath = os.path.join(root, file)
            rel_path = os.path.relpath(filepath, ".").replace("\\", "/")
            
            # Convierte index.html a la ruta limpia de la carpeta o raíz
            if rel_path == "index.html":
                url_path = "/"
                priority = "1.0"
            elif rel_path.endswith("/index.html"):
                url_path = "/" + rel_path[:-10]
                priority = "0.8"
            else:
                url_path = "/" + rel_path
                priority = "0.8"

            mtime = os.path.getmtime(filepath)
            lastmod = datetime.fromtimestamp(mtime, tz=timezone.utc).strftime("%Y-%m-%d")

            urls.append(f"""  <url>
    <loc>{BASE_URL}{url_path}</loc>
    <lastmod>{lastmod}</lastmod>
    <priority>{priority}</priority>
  </url>""")

schema_url = "http://sitemaps.org" + "/schemas/sitemap/0.9"
xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="{schema_url}">
{chr(10).join(urls)}
</urlset>
"""

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(xml_content)

print(f"Sitemap actualizado con {len(urls)} URLs.")
