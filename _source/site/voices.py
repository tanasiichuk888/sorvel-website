"""Reviews page: globe with a quote per country, themes counted from the reviews, readable cards."""
import re, html as H
E = lambda x: H.escape(x, quote=False)
A = lambda x: H.escape(x, quote=True)
THEMES = [
 ("comm", "Communication", r"communicat|responsive|responded|responds|responding|response time|listen|feedback|\bcomments\b"),
 ("speed", "Speed", r"\b(fast|faster|quick|quickly|swift|swiftly|prompt|promptly|on time|in time|before the agreed|deadlines?|turnaround|turn around|timely|short period|desired timelines)\b"),
 ("design", "Design quality", r"stunning|modern|creativ|beautiful|visual|appealing|talent|quality|artistry|great design|good eye|nailed it"),
 ("again", "Coming back", r"\bagain\b|in the future|for future|future projects|next order|continu(e|ing) (to )?work|come back|coming back|second time|second order|another (project|superb)|20\+|return to him|not the first|next pages|more projects|as always"),
 ("easy", "Easy to work with", r"patien|polite|easy to|was easy|breeze|pleasure|seamless|smooth|nice to work|helped|flexib|accommodative"),
]
# country, lat, lon, verbatim quote, name
GLOBE = [
 ("United States", 39, -98, "Worth it and you won't be disappointed.", "raderin"),
 ("United Kingdom", 53, -2, "I can never fault working with Mykola - he is beyond excellent!", "claudia_orr"),
 ("Canada", 55, -105, "The quality of work speaks for itself.", "thrive2024"),
 ("Germany", 51, 10, "Another project we did together. Again very happy with the result.", "synoagmbh"),
 ("Australia", -25, 134, "I had a design in my head and he nailed it on his first try", "neoeon"),
 ("Netherlands", 52.2, 5.3, "I'm very happy with the website mockup.", "mvbeers"),
 ("Singapore", 1.35, 103.8, "He always completes his work on time and responds very quickly to feedback and revisions.", "ericaeym"),
 ("France", 46.5, 2.5, "He showed great professionalism and listened to every one of our comments and requests.", "comladesas"),
 ("Austria", 47.5, 14.5, "He has a very good eye for clean and modern design", "mehrconsulting"),
 ("United Arab Emirates", 24, 54, "I am super happy with the work you've produced.", "m_kamile"),
 ("Saudi Arabia", 24, 45, "Great outcome, quick and exactly what I wanted.", "Client from Saudi Arabia"),
 ("Italy", 42.8, 12.6, "He works fast, communicates well, and will continue working until you are satisfied with the result.", "bob_lux"),
 ("Spain", 40, -4, "I couldn't be more satisfied with the results.", "optident"),
 ("Ireland", 53.2, -8, "he had no problem doing it until it was perfect!", "markbarrettdev"),
 ("Brazil", -11, -52, "Very responsive and seller went above and beyond.", "thiagowehbe"),
 ("Uruguay", -33, -56, "what really stood out was the excellent communication throughout the project", "Client from Uruguay"),
 ("Hungary", 47.2, 19.4, "it's our second order from him, we are more than happy with the result.", "mrtonrsek"),
 ("Czech Republic", 49.8, 15.4, "Great designs as always!", "plondyr"),
 ("Ukraine", 49, 31.5, "The work was completed before the agreed deadline.", "max_yar"),
 ("Zimbabwe", -19, 29.5, "Great experience 10/10", "Client from Zimbabwe"),
 ("Hong Kong", 22.3, 114.2, "Very reliable, easy to communicate with, and always responded quickly", "Client from Hong Kong"),
 ("Iceland", 65, -18.5, "Very quick response time, and professional answers.", "Client from Iceland"),
]
HOWK = {"Mark R.": "Our agency has hired him for 20+", "Andrei B.": "The biggest reason", "mmmwyld": "The design is clean", "alexandrzakiyan": "He even recorded", "comladesas": "He showed great", "theborodin": "I worked with great"}

def split(t): return [x for x in re.split(r"(?<=[.!?…])\s+(?=[A-Z“…I])", t.strip()) if x]
def name(r):
    if r.get("n"): return r["n"]
    c = r.get("c", ""); return "Client from " + ("the " if c.startswith(("United", "Netherlands")) else "") + c
def themes_of(s): return [k for k, _, p in THEMES if re.search(p, s, re.I)]
def cap(q):
    q = q[0].upper() + q[1:]; return q

def key(r, ss):
    h = HOWK.get(r.get("n"))
    if h:
        for i, s in enumerate(ss):
            if s.startswith(h): return i
    def sc(s):
        n = len(s); v = 3 * min(len(themes_of(s)), 3) + (4 if 45 <= n <= 150 else 0) - max(0, n - 170) / 25 - (3 if n < 26 else 0)
        return v - (2 if re.match(r"(Highly recommend|Thank|Well done|Overall|First of all)", s) else 0)
    return max(range(len(ss)), key=lambda i: sc(ss[i]))

def card(r):
    ss = split(r["t"]); k = key(r, ss); all_t = sorted({t for s in ss for t in themes_of(s)})
    spans = " ".join(f'<span{" class=k" if i == k else ""} data-t="{" ".join(themes_of(s))}">{E(s)}</span>' for i, s in enumerate(ss))
    meta = " · ".join(x for x in [r.get("role", ""), r.get("c", "") if r.get("n") else "", r.get("d", "")] if x)
    src = f'<span>Verified on {r["src"]}</span>' if r.get("src") else ""
    tr = f'<span>Translated from {r["tr"]}</span>' if r.get("tr") else ""
    more = '<button type="button" class="vc__m" aria-expanded="false">Read full review</button>' if len(ss) > 1 else ""
    return f'''            <figure class="vc" data-g="{" ".join(all_t)}"{" data-r" if r.get("rep") else ""}><blockquote>{spans}</blockquote>{more}<figcaption><b>{E(name(r))}</b>{"<em>Repeat client</em>" if r.get("rep") else ""}<span>{E(meta)}</span>{src}{tr}</figcaption></figure>'''

def page_body(data, btn_primary, btn_ghost, pcards):
    text = " ".join(r["t"] for r in data)
    for c, _, _, q, n in GLOBE:
        assert q in text, ("not verbatim", q)
        assert any(q in r["t"] and r.get("c") == c for r in data), ("wrong country", c, q)
    assert {g[0] for g in GLOBE} == {r["c"] for r in data if r.get("c")}
    N = len(data); rep = sum(1 for r in data if r.get("rep")); cnt = {k: sum(k in themes_of(r["t"]) for r in data) for k, _, _ in THEMES}
    order = sorted(THEMES, key=lambda t: -cnt[t[0]])
    chips = "".join(f'<button type="button"{" class=is-on aria-pressed=true" if not i else " aria-pressed=false"} data-la="{la}" data-lo="{lo}" data-q="{A(cap(q))}" data-n="{A(n)}">{c}</button>' for i, (c, la, lo, q, n) in enumerate(GLOBE))
    filt = f'<button type="button" class="is-on" aria-pressed="true" data-f="all"><b>All reviews</b><i style="--v:1"></i><span>{N}</span></button>' + "".join(
        f'<button type="button" aria-pressed="false" data-f="{k}"><b>{t}</b><i style="--v:{cnt[k] / N:.3f}"></i><span>{cnt[k]}</span></button>' for k, t, _ in order)
    top = sorted(range(N), key=lambda i: (not data[i].get("top"), i)); cards = "\n".join(card(data[i]) for i in top)
    c0 = GLOBE[0]
    return f'''    <section class="vo" id="top">
      <div class="wrap vo__g">
        <div class="vo__c">
          <p class="eyebrow" data-intro style="--d:.05s">Client reviews</p>
          <h1 data-intro style="--d:.12s">Clients in {len(GLOBE)} countries say it best.</h1>
          <p class="vo__l" data-intro style="--d:.28s">Real words from Upwork and Fiverr Pro projects. Pick a country, or let the globe take you around.</p>
          <div class="vo__act" data-intro style="--d:.38s">{btn_primary("contact.html", "Start a project")}{btn_ghost("#voices", "Read the reviews")}</div>
          <dl class="vo__s" data-intro style="--d:.48s"><div><dt>Average rating</dt><dd>5.0</dd></div><div><dt>Five-star reviews</dt><dd>600+</dd></div><div><dt>Job Success on Upwork</dt><dd>100%</dd></div></dl>
        </div>
        <div class="vo__w" data-globe><canvas aria-hidden="true"></canvas>
          <figure class="vo__q" aria-live="polite"><blockquote>{E(cap(c0[3]))}</blockquote><figcaption><b>{E(c0[4])}</b><span>{c0[0]}</span></figcaption></figure>
        </div>
      </div>
      <div class="wrap"><div class="vo__n" role="group" aria-label="Show a review from">{chips}</div></div>
    </section>

    <section class="sec vth" id="voices" data-chapter="Reviews">
      <div class="wrap">
        <header class="sec__head" data-reveal><h2 class="h2">What clients <span class="dim">mention most.</span></h2></header>
        <div class="vth__g">
          <div class="vth__f" role="group" aria-label="Filter reviews by topic">{filt}<p>Counted in the {N} reviews on this page, picked from more than 600.</p></div>
          <div class="vth__r"><div class="vth__c">
{cards}
          </div><button type="button" class="btn btn--ghost btn--lg vth__more" hidden><span class="btn__fill" aria-hidden="true"></span><span class="btn__roll"><span data-text="Show more reviews">Show more reviews</span></span></button></div>
        </div>
      </div>
    </section>

    <section class="sec vb" data-chapter="Repeat clients"><div class="wrap"><div class="vb__b" data-reveal>
      <div class="vb__d" aria-hidden="true">{"".join(f'<i{" class=on" if i < rep else ""} style="--i:{i}"></i>' for i in range(N))}</div>
      <div><p class="vb__n">{rep} of {N}</p><p class="vb__t">reviews on this page were left by clients who came back for another project.</p>{btn_primary("contact.html", "Start your first one")}</div>
    </div></div></section>

    <section class="sec" data-chapter="Work">
      <div class="wrap">
        <header class="sec__head" data-reveal><h2 class="h2">See what they <span class="dim">were talking about.</span></h2></header>
        <div class="pcards">
{pcards}
        </div>
      </div>
    </section>
'''
