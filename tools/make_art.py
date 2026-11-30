"""Builds the app icons and splash screens from www/logo.svg (needs rsvg-convert and the Anton font)."""
import re, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
svg = (root / 'www/logo.svg').read_text()
defs = re.search(r'<defs>.*?</defs>', svg, re.S).group(0)
art = svg[svg.index('<g id="art"'):svg.rindex('</svg>')]
BG = '<rect width="512" height="512" fill="url(#bg)"/>'

def render(body, out, size, view='0 0 512 512'):
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">{defs}{body}</svg>'
    tmp = root / 'assets/_tmp.svg'; tmp.write_text(doc)
    subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), str(tmp), '-o', str(root / out)], check=True)
    tmp.unlink()

render(BG + art, 'assets/icon-only.png', 1024)                                  # full-bleed, no transparency
render(BG, 'assets/icon-background.png', 1024)
render(f'<g transform="translate(256 256) scale(.6) translate(-256 -256)">{art}</g>', 'assets/icon-foreground.png', 1024)  # inside the 66% safe zone
render(BG + art, 'www/icon-512.png', 512)
# splash: logo + wordmark on the brand red
for name in ('splash', 'splash-dark'):
    body = ('<rect width="2732" height="2732" fill="#e3173e"/>'
            '<g transform="translate(1066 820) scale(1.172)">' + svg[svg.index('<rect width="512"'):svg.rindex('</svg>')] + '</g>'
            '<text x="1366" y="1720" text-anchor="middle" font-family="Anton" font-style="italic" font-size="260" fill="#3a0712" opacity=".35">FLICKFINGER</text>'
            '<text x="1366" y="1700" text-anchor="middle" font-family="Anton" font-style="italic" font-size="260" fill="#fff">FLICK<tspan fill="#ffd23f">FINGER</tspan></text>')
    render(body, f'assets/{name}.png', 2732, '0 0 2732 2732')
print('done')
