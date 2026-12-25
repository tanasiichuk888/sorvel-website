"""Pricing page: build-your-price estimator with a printed receipt. All prices are the ones used on the service pages."""
import json, html as H
import pricing as P
B = {o["id"]: o for o in P.PROJECTS}; B.update({o["id"]: o for _, it in P.PLANS for o in it})
G = lambda i: [t for t, _ in B[i]["get"]]
# id, name, one line, need tick, included, options (label, price, weeks), extra = (price per extra, label)
ITEMS = [
 ("Websites", [
  dict(id="website", n="Website", d="Designed in Figma, built in Webflow, Framer or WordPress", need="Website", inc=G("website"), o=[("Up to 5 pages", 4900, "2 to 3 weeks"), ("5 to 10 pages + CMS", 7900, "3 to 6 weeks"), ("Large or custom", 10500, "6 to 10 weeks")]),
  dict(id="landing", n="Landing page", d="One page with one job: demos, sign-ups or sales", need="Landing page", inc=G("landing"), o=[("", 2400, "1 to 2 weeks")], x=600),
  dict(id="store", n="Online store", d="Shopify, designed around your products", need="Online store", inc=["Store UX and structure", "Product and collection pages", "Custom OS 2.0 theme", "Mobile-first checkout path", "Handover guide"], o=[("Design only", 2900, "2 to 3 weeks"), ("Design + build", 4900, "3 to 5 weeks"), ("Large catalogue", 9900, "6 to 10 weeks")]),
  dict(id="migration", n="Migration", d="Move platforms without losing rankings", need="Migration", inc=G("migration"), o=[("", 2900, "1 to 3 weeks")]),
 ]),
 ("Apps", [
  dict(id="product", n="App or product design", d="Dashboards, web apps and mobile apps in Figma", need="Product design", inc=G("product"), o=[("Key flows", 4800, "2 to 4 weeks"), ("New product", 7900, "4 to 6 weeks")]),
  dict(id="webapp", n="Web app, design + build", d="Portals, internal tools and SaaS products", need="Web or mobile app", inc=["Discovery", "UX and UI design", "Production build", "The code is yours"], o=[("Tool or portal", 17500, "6 to 8 weeks"), ("SaaS with payments", 28000, "8 to 12 weeks")]),
  dict(id="mobile", n="Mobile app, iOS + Android", d="One cross-platform build, released in both stores", need="Web or mobile app", inc=["Cross-platform build", "Back end", "Release in both stores", "The code is yours"], o=[("From your designs", 17500, "6 to 10 weeks"), ("Design + build", 24500, "8 to 14 weeks")]),
  dict(id="mvp", n="AI-built app cleanup", d="For products made with Lovable, Bolt, v0 or Cursor", need="Web or mobile app", inc=["Written code and UX review", "Security fixes first", "Clean, maintainable code"], o=[("Critical fixes", 2900, "1 week"), ("Fixes + design", 4900, "2 to 3 weeks")]),
 ]),
 ("Brand and first steps", [
  dict(id="brand", n="Brand identity", d="Logo, colour, type and clear rules", need="Brand identity", inc=G("brand"), o=[("", 3900, "2 to 4 weeks")]),
  dict(id="deck", n="Pitch deck", d="12 to 20 slides, fully editable", need="Brand identity", inc=["Story, slide by slide", "Charts and product visuals", "Figma, Slides, Keynote or PowerPoint"], o=[("Redesign", 1900, "1 week"), ("Story + design", 2900, "1 to 2 weeks")]),
  dict(id="audit", n="UX audit", d="Ranked issues and one redesigned section", need="UX audit", inc=G("audit"), o=[("", 750, "3 to 5 days")], exact=1),
 ]),
]
PLANS = [
 ("Pick one plan", [
  dict(id="plan-full", n="Design + Development", d="2 active requests: one in design, one in build", need="Monthly plan", inc=G("plan-full"), o=[("", 7000, "Pause or cancel anytime")], exact=1, r=1),
  dict(id="plan-design", n="Design", d="1 active request, for teams with developers", need="Monthly plan", inc=G("plan-design"), o=[("", 4200, "Pause or cancel anytime")], exact=1, r=1),
  dict(id="plan-dev", n="Development", d="1 active request, for teams with designs", need="Monthly plan", inc=G("plan-dev"), o=[("", 4200, "Pause or cancel anytime")], exact=1, r=1),
  dict(id="hours", n="25-hour pack", d="Any design or development task, valid for one month", need="", inc=G("hours"), o=[("", 2250, "No contract")], exact=1, r=1),
 ]),
 ("Add growth", [
  dict(id="cro", n="Conversion optimisation", d="One tested improvement a month", need="Monthly plan", inc=G("cro"), o=[("", 1500, "Cancel anytime")]),
  dict(id="seo", n="SEO and AI search", d="Google rankings and AI answers, reported monthly", need="SEO and AI search", inc=["Technical audit and fixes", "Schema, Bing and AI search setup", "Answer-first content", "Monthly report"], o=[("", 1500, "No minimum term")], exact=1),
 ]),
]
SETS = [("New website", "website.0"), ("Brand + website", "website.0,brand.0"), ("Online store", "store.1"), ("SaaS launch", "webapp.1,website.0"), ("Mobile app", "mobile.1"), ("Not sure yet", "audit.0")]

def data():
    out = {}
    for m, src in (("p", ITEMS), ("m", PLANS)):
        for _, xs in src:
            for i in xs: out[i["id"]] = dict(n=i["n"], m=m, need=i["need"], o=[[a, b, c] for a, b, c in i["o"]], **({"x": i["x"]} if i.get("x") else {}), **({"e": 1} if i.get("exact") else {}), **({"r": 1} if i.get("r") else {}))
    return json.dumps(out, separators=(",", ":"), ensure_ascii=False)

def row(i, on=False):
    f = "" if i.get("exact") else "<small>from</small> "; mo = i["id"] in ("plan-full", "plan-design", "plan-dev", "cro", "seo")
    opts = "".join(f'<button type="button"{" class=is-on aria-pressed=true" if k == 0 else " aria-pressed=false"} data-o="{k}">{a}<span>${b:,}</span></button>' for k, (a, b, c) in enumerate(i["o"])) if len(i["o"]) > 1 else ""
    if i.get("x"): opts = f'<span class="es__qty"><button type="button" data-q="-1" aria-label="One page less">−</button><b>1 page</b><button type="button" data-q="1" aria-label="One more page">+</button><em>${i["x"]} for each extra page</em></span>'
    inc = "".join(f"<li>{x}</li>" for x in i["inc"])
    return f'''              <div class="es__i{" is-on" if on else ""}" id="{i["id"]}" data-id="{i["id"]}">
                <button type="button" class="es__h" aria-pressed="{str(on).lower()}"><i aria-hidden="true"></i><span><b>{i["n"]}</b><em>{i["d"]}</em></span><strong>{f}${i["o"][0][1]:,}{"<small>/mo</small>" if mo else ""}</strong></button>
                <div class="es__b"><div>{f'<div class="es__o">{opts}</div>' if opts else ""}<ul class="es__l">{inc}</ul></div></div>
              </div>
'''

def groups(src, first=None): return "".join(f'            <h3 class="es__g">{g}</h3>\n' + "".join(row(i, i["id"] == first) for i in xs) for g, xs in src)

def page_body(faq_html):
    sets = "".join(f'<button type="button" data-set="{c}">{n}</button>' for n, c in SETS)
    return f'''    <section class="es" id="top" data-est>
      <script type="application/json" id="est-data">{data()}</script>
      <div class="wrap">
        <div class="es__w">
          <div class="es__c">
        <header class="es__t"><h1 data-intro style="--d:.05s">Build your own price.</h1>
          <p data-intro style="--d:.2s">Pick what you need and watch it add up. Send it to us and get a fixed quote in writing within 24 hours.</p></header>
        <div class="es__m" role="group" aria-label="Pricing type" data-intro style="--d:.3s"><button type="button" class="is-on" aria-pressed="true" data-m="p">One-time project</button><button type="button" aria-pressed="false" data-m="m">Monthly plan</button></div>
            <div class="es__s" data-set-row><span>Start from</span>{sets}</div>
            <div data-mode="p">
{groups(ITEMS, "website")}            </div>
            <div data-mode="m" hidden>
{groups(PLANS)}            </div>
          </div>
          <aside class="rc" aria-label="Your estimate"><div class="rc__k">
            <div class="rc__slot" aria-hidden="true"></div>
            <div class="rc__v"><div class="rc__p">
              <div class="rc__h"><img src="img/brand/logo.svg?v=2" alt="Sorvel" width="296" height="94"><span>Estimate</span></div>
              <ul class="rc__l"></ul>
              <div class="rc__s"><span class="rc__tl">Total from</span><b class="rc__n" aria-live="polite"></b></div>
              <p class="rc__w"></p>
              <a class="btn btn--primary rc__go" href="contact.html?plan=website#brief"><span class="btn__roll"><span data-text="Get a fixed quote">Get a fixed quote</span></span></a>
              <button type="button" class="rc__cp">Copy a link to this estimate</button>
              <div class="rc__bar" aria-hidden="true"></div>
            </div></div>
          </div><p class="rc__x">Free, no obligation. 5.0 average from 600+ client reviews.</p></aside>
        </div>
      </div>
      <div class="es__dock"><div><span class="es__dn"></span><b class="es__dt"></b></div><a class="btn btn--primary" href="contact.html?plan=website#brief"><span class="btn__roll"><span data-text="Get a quote">Get a quote</span></span></a></div>
    </section>

    <section class="sec pfx"><div class="wrap"><div class="pfx__b" data-reveal>
      <h2>The price you approve is the price you pay.</h2>
      <ul><li><b>Fixed in writing</b><span>Scope, timeline and price are agreed before any work begins.</span></li><li><b>Two milestones</b><span>The first when we start, the second before launch.</span></li><li><b>Nothing ships unapproved</b><span>Every page goes live only after your sign-off.</span></li><li><b>You own everything</b><span>Figma files, code, CMS and assets, in your own accounts.</span></li></ul>
    </div>
    <figure class="pfx__q" data-reveal><blockquote>Worth it and you won't be disappointed.</blockquote><figcaption><b>raderin</b> United States · Webflow · Verified on Fiverr Pro</figcaption></figure></div></section>

    <section class="sec pmv"><div class="wrap">
      <header class="sec__head" data-reveal><h2 class="h2">What moves <span class="dim">the final price.</span></h2></header>
      <dl><div data-reveal><dt>Number of pages</dt><dd>The base price covers a typical scope. Extra unique page templates are added at a fixed rate per page.</dd></div><div data-reveal><dt>Copy and content</dt><dd>We polish your text as standard. Writing every page from scratch is quoted separately.</dd></div><div data-reveal><dt>Integrations</dt><dd>Forms and analytics are included. CRMs, payments, memberships or custom code add to the scope.</dd></div><div data-reveal><dt>Languages</dt><dd>A second language adds layouts to check and content to set up, so it is priced per language.</dd></div></dl>
    </div></section>
''' + faq_html
