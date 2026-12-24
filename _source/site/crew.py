# Team block: founder card + discipline tiles with live micro-illustrations (no stock faces).
VIS = {
 "ui": '<div class="cw cw--ui"><i class="s"></i><div class="m"><i class="h"></i><div class="k"><i></i><i></i><i></i></div><div class="ch"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div><svg class="cur" viewBox="0 0 20 20"><path d="M3 2l13 6.5-5.6 1.6L8 16 3 2z"/></svg></div>',
 "brand": '<div class="cw cw--brand"><div class="mk"><i></i><i></i></div><b>Aa</b><div class="sw"><i></i><i></i><i></i><i></i></div></div>',
 "webflow": '<div class="cw cw--wf"><div class="tr"><p style="--i:0"><i></i>Body</p><p style="--i:1" class="l1"><i></i>Hero</p><p style="--i:2" class="l2"><i></i>Heading</p><p style="--i:3" class="l2"><i></i>Button</p><p style="--i:4" class="l1"><i></i>CMS · Cases</p></div><div class="cm"><i></i><i></i><i></i></div></div>',
 "framer": '<div class="cw cw--fr"><svg viewBox="0 0 200 110" preserveAspectRatio="none"><path d="M10 100 H190 M10 10 H190" fill="none" stroke="rgba(235,235,235,0.153)" stroke-dasharray="3 4" vector-effect="non-scaling-stroke"/><path class="cv-curve" d="M10 100 C 90 100, 80 10, 190 10" fill="none" stroke="#FFFFFF" stroke-width="2" vector-effect="non-scaling-stroke"/></svg><i class="dot"></i><span>ease · spring</span></div>',
 "wp": '<div class="cw cw--wp"><i style="--i:0"></i><i style="--i:1" class="t"></i><i style="--i:2" class="i"></i><i style="--i:3" class="b"></i></div>',
 "shop": '<div class="cw cw--sh"><div class="pc"><i class="im"></i><i class="t"></i><i class="p"></i><span>Add to cart</span></div><b class="bd">1</b></div>',
}
ROLES = [
 ("ui", "Product &amp; UI design", "SaaS apps, dashboards and design systems that stay consistent.", "Figma"),
 ("brand", "Brand identity", "Logos, type and colour systems that hold up everywhere.", "Figma · Illustrator"),
 ("webflow", "Webflow development", "Clean classes, a CMS your team can edit, smooth interactions.", "Webflow"),
 ("framer", "Framer &amp; motion", "Fast marketing sites with motion that feels intentional.", "Framer"),
 ("wp", "WordPress development", "Custom themes and blocks, no bloated page builders.", "WordPress"),
 ("shop", "Shopify design", "Store UX and product pages designed to sell.", "Shopify"),
]

# real work shown on each card + the tool layer that floats in front of it
WORK = {"ui": "helix", "webflow": "9-intelligence", "framer": "135-machine", "wp": "entech", "shop": "college-classics"}
LAYER = {
 "ui": '<div class="orl orl--ui"><p>Button<i></i></p><p>Card<i></i></p><p class="on">Chart<i></i></p></div><div class="orl orl--cur"><svg viewBox="0 0 20 20"><path d="M3 2l13 6.5-5.6 1.6L8 16 3 2z"/></svg><span>Design</span></div>',
 "brand": '<div class="orl orl--pal"><i></i><i></i><i></i><i></i></div>',
 "webflow": '<div class="orl orl--nav"><p>Body</p><p class="a">Hero</p><p class="b">Heading</p><p class="b on">Button</p><p class="a">CMS list</p></div>',
 "framer": '<div class="orl orl--ease"><svg viewBox="0 0 120 80"><path d="M10 70H110M10 10H110" stroke-dasharray="3 4" opacity=".35"/><path d="M10 70C60 70 50 10 110 10"/></svg><i></i><span>Spring</span></div>',
 "wp": '<div class="orl orl--blk"><b>+</b><p>Heading</p><p class="on">Image</p><p>Button</p></div>',
 "shop": '<div class="orl orl--cart"><span>Added to cart</span><b>1</b></div>',
}
def crew(indent="        ", p=""):
    n = len(ROLES); cards = []; texts = []; tabs = []
    for i, (k, t, d, tag) in enumerate(ROLES):
        scr = f'<img src="{p}img/p/{WORK[k]}-m.webp?v=2" alt="" loading="lazy" decoding="async" width="960" height="600" draggable="false">' if k in WORK else '<div class="orb-b"><span class="t1"><i></i></span><span class="t2">Aa</span><span class="t3"></span><span class="t4">Grid<br>Type<br>Colour</span></div>'
        cards.append(f'<div class="orc" data-k="{k}"><div class="orc__s">{scr}</div>{LAYER[k]}</div>')
        texts.append(f'<article class="ort{" is-on" if not i else ""}"><p class="ort__k">{tag}</p><h3>{t}</h3><p>{d}</p></article>')
        tabs.append(f'<button type="button"{" class=is-on aria-pressed=true" if not i else " aria-pressed=false"}><span>{t}</span><i aria-hidden="true"></i></button>')
    J = "\n".join
    return f'''{indent}<div class="orb" data-orbit>
{indent}  <div class="orb__stage">
{indent}    <canvas aria-hidden="true"></canvas>
{indent}    <div class="orb__me"><i class="orb__disc"></i><img src="{p}img/team/mykola-cut.webp" width="844" height="844" alt="Mykola Tanasiichuk, founder of Sorvel" loading="lazy" decoding="async" draggable="false"></div>
{indent}    <div class="orb__cards" aria-hidden="true">
{J(indent + "      " + c for c in cards)}
{indent}    </div>
{indent}  </div>
{indent}  <div class="orb__info">
{indent}    <div class="orb__who"><h3>Mykola Tanasiichuk</h3><p>Founder · Design lead</p><blockquote>"I lead every project from the first brief to launch, and bring in the right senior specialist for each part of the build."</blockquote></div>
{indent}    <div class="orb__txt">
{J(indent + "      " + c for c in texts)}
{indent}    </div>
{indent}  </div>
{indent}  <div class="orb__tabs" role="group" aria-label="What the team does">{"".join(tabs)}</div>
{indent}</div>'''

def home_crew(root):
    import re
    f = root + "index.html"; s = open(f).read()
    s, k = re.subn(r'        <div class="(?:crew|orb)"(?: data-orbit)?>.*?(?=\n        <div class="sec__more")', lambda m: crew(), s, count=1, flags=re.S)
    assert k == 1; open(f, "w").write(s)

SIGN = '<svg class="sign" viewBox="0 0 220 60" aria-label="Mykola"><path d="M6 44c10-22 18-34 22-30s-6 30-2 30 14-30 18-30-4 26 0 28 10-16 16-16-2 14 4 14 8-12 12-12-2 10 2 10c6 0 10-18 16-18s-6 20-2 20c6 0 12-26 18-26s-8 28-2 28c5 0 9-10 14-10s-2 8 2 8 10-6 16-6 20-2 30-4"/></svg>'

def note(eyebrow, subject, title, paras, p=""):
    av = f'{p}img/team/mykola.webp'
    txt = "\n".join(f'            <p>{x}</p>' for x in paras)
    return f'''    <section class="sec note">
      <div class="wrap">
        <article class="letter" data-reveal>
          <i class="letter__q" aria-hidden="true">&ldquo;</i>
          <div class="letter__meta">
            <p class="eyebrow">{eyebrow}</p>
            <dl>
              <div><dt>From</dt><dd><img src="{av}" width="24" height="24" alt="" loading="lazy">Mykola Tanasiichuk</dd></div>
              <div><dt>Subject</dt><dd>{subject}</dd></div>
            </dl>
          </div>
          <h2 class="letter__title">{title}</h2>
          <div class="letter__text">
{txt}
          </div>
          <footer class="letter__foot">
            <div class="letter__me"><span class="letter__av"><img src="{av}" width="64" height="64" alt="Mykola Tanasiichuk" loading="lazy"></span><p><b>Mykola Tanasiichuk</b><span>Founder, Sorvel</span></p></div>
            {SIGN}
          </footer>
        </article>
      </div>
    </section>'''
