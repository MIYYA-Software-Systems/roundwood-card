"""Build the website version (GitHub Pages repo) from the Claude artifact source.
Usage: python3 build_website.py <artifact index.html> <repo dir>
Adds a full <head> (manifest, icons, noindex), removes the company name (Melvin's choice 2026-12-03),
loads the on-phone text reader (vendor/tesseract) and registers the service worker."""
import sys
src=open(sys.argv[1]).read(); out=sys.argv[2]+'/index.html'
head='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#1f4d36">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Roundwood Card">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icon-180.png">
<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}*,*::before,*::after{box-sizing:inherit}body{margin:0;font:14px system-ui,-apple-system,sans-serif}img{max-width:100%}</style>
'''
i=src.index('</style>')+len('</style>')
pre,rest=src[:i],src[i:]
pre=pre.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
rest=rest.replace('<span class="co">Smurfit Westrock</span>','<span class="co">Mill roundwood card</span>')
assert 'Smurfit' not in rest and 'Westrock' not in rest
# barcode reader and text reader are served from this site, so they work offline and never depend on another server
zx='<script src="https://cdn.jsdelivr.net/npm/@zxing/library@0.21.3/umd/index.min.js" async></script>'
assert zx in rest
rest=rest.replace(zx,'<script src="vendor/zxing/zxing.min.js" async></script>\n<script src="vendor/tesseract/tesseract.min.js" defer></script>',1)
sw="\n<script>if('serviceWorker' in navigator){addEventListener('load',()=>navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>r.update()).catch(()=>{}))}</script>\n"
open(out,'w').write(head+pre+'\n</head>\n<body>'+rest+sw+'</body>\n</html>\n')
print('wrote',out)
