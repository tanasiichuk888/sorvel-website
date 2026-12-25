"""About page: turning wall of work, story lit by scroll, the 'leave it out' scene, principles, calendar."""
import html as H
import portfolio as PF
E = lambda x: H.escape(x, quote=False)
TURN = ["entech", "valhalla-capital", "vyra", "visit-pemba", "magnate", "metallkern", "helix"]
STORY = "Sorvel began with one designer, Mykola, building websites for clients in time zones he had to look up. They came back, and they sent their friends. More than 600 projects later, it is a team of senior designers and developers with the same rule: a clear plan, progress you can see, and work you are proud to show."
# clutter: class, inner html, fly-away x / rotation
JUNK = [
 ("tick", "TODAY ONLY! -20% on all pasta · Free delivery · Kids eat free · TODAY ONLY! -20% on all pasta", 0, -4),
 ("pop", "<b>WAIT! Don't go yet!</b><p>Join our newsletter and get 5% off</p><u>Your email here</u><em>SUBSCRIBE NOW</em>", -90, 16),
 ("burst", "NEW<br>MENU!", 240, 60),
 ("cook", "<p>We value your privacy. We and our 742 partners use cookies.</p><em>Manage</em><em>Accept all</em>", 60, -6),
 ("chat", "Hi! Can I help you? <b>1</b>", 200, 24),
 ("time", "<span>00</span><span>14</span><span>59</span>", -160, -20),
 ("soc", "<i></i><i></i><i></i><i></i><i></i>", -220, -14),
 ("cta2", "Download menu (PDF)", 120, 14),
 ("cta3", "Buy a gift card", 200, -18),
 ("app", "Get our app", 160, 26),
 ("mus", "Now playing: Volare", -140, 18),
 ("arr", "<i></i><i></i>", 0, 10),
 ("nav2", "Home&nbsp; Catering&nbsp; Events&nbsp; Blog&nbsp; Press&nbsp; Jobs&nbsp; FAQ", 80, -8),
 ("awd", "As seen on TV", -180, 30),
]
RULES = [("Taste over trends", "We design what fits your business and your buyers, not what is popular on Dribbble this month."),
 ("Seniors only", "The people you meet in the plan are the people who design and build. No juniors learning on your budget."),
 ("Fixed scope, fixed price", "You know what you get and what it costs before we start. No surprise invoices."),
 ("One team, start to finish", "Every project has its own designer and developer, so it moves fast and nothing slips between people."),
 ("Written, not spoken", "Plans, updates and decisions arrive in writing. Nothing gets lost in a call."),
 ("Yours to keep", "Clean files, a tidy CMS and a short video guide. You are never locked in.")]
MEET = [(0, 0, 2, "Kick-off"), (0, 4, 1, "Sync"), (0, 6, 2, "Review"), (1, 1, 1, "Stand-up"), (1, 3, 2, "Workshop"), (1, 6, 1, "Sync"), (2, 0, 1, "Stand-up"), (2, 2, 2, "Feedback call"), (2, 5, 2, "Alignment"),
 (3, 1, 2, "Design call"), (3, 4, 1, "Sync"), (3, 6, 2, "Dev call"), (4, 0, 1, "Stand-up"), (4, 3, 2, "Demo"), (4, 6, 1, "Recap")]

def page_body(btn_primary, btn_ghost, crew_html):
    by = {c["s"]: c for c in PF.P}
    shots = "".join(f'<li data-src="img/p/{s}.webp?v=2" data-n="{H.escape(by[s]["name"])}" data-l="{H.escape(by[s]["line"])}"></li>' for s in TURN)
    first = by[TURN[0]]
    words = " ".join(f"<span>{E(w)}</span>" for w in STORY.split(" "))
    junk = "".join(f'<div class="jk jk--{k}" data-x="{x}" data-r="{r}">{t}</div>' for k, t, x, r in JUNK)
    rules = "".join(f'<li data-reveal><h3>{t}</h3><p>{x}</p></li>' for t, x in RULES)
    meet = "".join(f'<i style="--c:{c + 1};--r:{r + 1};--h:{h};--i:{(c * 3 + r) % 11}">{t}</i>' for c, r, h, t in MEET)
    days = "".join(f"<b>{d}</b>" for d in ("Mon", "Tue", "Wed", "Thu", "Fri"))
    return f'''    <section class="sdo" id="top">
      <div class="wrap">
        <h1 data-intro style="--d:.08s">Good companies should look the part.</h1>
        <div class="sdo__r" data-intro style="--d:.25s"><p>Sorvel is a design and development studio. We make websites, online stores, web apps and mobile apps for companies that care how they come across.</p><div>{btn_primary("contact.html", "Start a project")}{btn_ghost("work.html", "See our work")}</div></div>
      </div>
      <div class="wrap" data-intro style="--d:.4s"><button type="button" class="tri" data-tri aria-label="Show the next project"><img src="img/p/{TURN[0]}.webp?v=2" alt="{H.escape(first["name"])} website" width="1728" height="1080" fetchpriority="high"></button>
        <div class="tri__c"><p><b>{E(first["name"])}</b><span>{E(first["line"])}</span></p><span class="tri__n">1 / {len(TURN)}</span></div><ul hidden class="tri__l">{shots}</ul></div>
    </section>

    <section class="sdl" data-chapter="Story"><div class="wrap">
      <p class="sdl__t" data-lit>{words}</p>
      <dl class="sdl__n"><div data-reveal><dt>years in design</dt><dd>11+</dd></div><div data-reveal style="--d:.08s"><dt>projects shipped</dt><dd>600+</dd></div><div data-reveal style="--d:.16s"><dt>client countries</dt><dd>22</dd></div></dl>
    </div></section>

    <section class="lo" data-leave data-chapter="Taste"><div class="lo__p">
      <div class="wrap lo__h"><h2><span class="lo__a">Anyone can make a page look busy.</span><span class="lo__b">The work is deciding what to leave out.</span></h2></div>
      <div class="lo__s" aria-hidden="true"><div class="lo__w">
        <img src="img/blog/c-restaurant-website-design.webp" alt="" loading="lazy" decoding="async" width="1600" height="900">
        <div class="lo__nav"><b>Osteria Nove</b><span>Menu</span><span>Visit</span></div>
        <div class="lo__c"><strong>Dinner,<br>done simply.</strong><em>Book a table</em></div>
        {junk}
      </div><p class="lo__n"><b>{len(JUNK) + 5}</b> things asking for attention</p></div>
    </div></section>

    <section class="sec sdr" data-chapter="Principles"><div class="wrap sdr__g">
      <header data-reveal><h2 class="h2">What we don't <span class="dim">compromise on.</span></h2></header>
      <ul>{rules}</ul>
    </div></section>

    <section class="sec" data-chapter="Team"><div class="wrap">
      <header class="sec__head" data-reveal><h2 class="h2">People who <span class="dim">do the work.</span></h2><p class="sec__lead">No account managers in the middle. You talk to the designers and developers who build your project.</p></header>
{crew_html}
    </div></section>

    <section class="sec cal" data-chapter="Calendar"><div class="wrap cal__g">
      <div class="cal__t" data-reveal><h2 class="h2">Respect for <span class="dim">your calendar.</span></h2>
        <p>Your week is already full of meetings, and a design project shouldn't add more. So we work in writing: a plan you can forward to your team, updates you can read in two minutes, and a place to leave feedback whenever it suits you.</p>
        <p class="cal__s">Mykola Tanasiichuk<span>Founder of Sorvel</span></p></div>
      <div class="cal__w" data-cal>
        <div class="cal__m" role="group" aria-label="Compare weeks"><button type="button" data-v="0" aria-pressed="false">With project calls</button><button type="button" data-v="1" class="is-on" aria-pressed="true">With Sorvel</button></div>
        <div class="cal__d">{days}</div><div class="cal__b">{meet}<em style="--c:2;--r:3">Update<span>2 min read</span></em><em style="--c:5;--r:5">Update<span>2 min read</span></em></div>
        <p class="cal__k"><b>4 min</b> of your time in this example week</p>
      </div>
    </div></section>
'''
