#!/usr/bin/env python3
"""Gera index.html autocontido a partir de index.src.html.

Embute style.css, main.js e todas as imagens (base64) num único arquivo
que abre em qualquer navegador sem servidor.
"""
import base64
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))


def main():
    html = open(os.path.join(ROOT, "index.src.html")).read()
    css = open(os.path.join(ROOT, "assets/css/style.css")).read()
    js = open(os.path.join(ROOT, "assets/js/main.js")).read()

    html = html.replace(
        '<link rel="stylesheet" href="assets/css/style.css">',
        "<style>\n" + css + "\n</style>",
    )
    html = html.replace(
        '<script src="assets/js/main.js"></script>',
        "<script>\n" + js + "\n</script>",
    )

    def img_to_data(m):
        path = os.path.join(ROOT, m.group(1))
        data = base64.b64encode(open(path, "rb").read()).decode()
        return f'src="data:image/jpeg;base64,{data}"'

    html = re.sub(r'src="(assets/img/[^"]+\.jpg)"', img_to_data, html)

    out = os.path.join(ROOT, "index.html")
    open(out, "w").write(html)
    print(f"index.html gerado: {os.path.getsize(out) // 1024} KB")


if __name__ == "__main__":
    main()
