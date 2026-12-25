"""Process page: one project carried from brief to launch on a pinned stage, a launch date planner and a ledger of promises."""
import json
import estimate as E
STEPS = [
 ("Day 0", "You send a brief", "What you're building, what it should do, any links or deadlines. A few lines are enough, and we can sign an NDA first.", "5 minutes of writing", "A reply, usually in about 10 minutes during working hours"),
 ("Within 24 hours", "You get a written plan", "What we'll make, in what order, how long it takes and one fixed price. You decide with everything in front of you.", "Read it, ask, approve", "Study your site and competitors, scope the work, fix the price"),
 ("Days 1 to 3", "We set everything up", "One shared board shows every task and its status. A short questionnaire covers your audience, voice and goals.", "About an hour for content and access", "Board, sitemap and first messaging draft"),
 ("Weeks 1 to 3", "Design takes shape", "Structure and copy first, then the look. Click any spot in Figma, leave a note, and see the change within 24 to 48 hours.", "15 to 30 minutes per review", "Desktop, mobile, a prototype and two rounds of changes per page"),
 ("Weeks 2 to 5", "The design becomes real", "Built in Webflow, Framer, WordPress or code, with a CMS you can edit yourself. A private link shows it coming together.", "Open the link whenever you like", "Build, animations, speed, SEO and accessibility checks"),
 ("Launch + 30 days", "You go live", "Tested on real devices, connected to your domain, ready for search. If anything breaks in the next 30 days, we fix it for free.", "Say go", "Redirects, analytics and a video guide to edit your site"),
]
RAIL = ["Brief", "Plan", "Kickoff", "Design", "Build", "Launch"]
# wireframe of the Visit Pemba first screen, in % of 1200 x 750
R = lambda x, y, w, h, c="": f'<i class="{c}" style="left:{x/12:.2f}%;top:{y/7.5:.2f}%;width:{w/12:.2f}%;height:{h/7.5:.2f}%"></i>'
WIRE = (R(83, 22, 98, 50) + "".join(R(x, 41, w, 10) for x, w in ((238, 55), (335, 128), (505, 64), (611, 116), (769, 65), (876, 84))) + R(997, 24, 144, 44, "r")
        + R(83, 317, 233, 30, "r") + R(83, 370, 414, 48, "k") + R(83, 436, 416, 48, "k") + R(83, 515, 412, 12) + R(83, 538, 410, 12) + R(83, 560, 140, 12) + R(83, 604, 185, 50, "r k"))
IMG = "img/p/visit-pemba"
PIC = f'<img src="{IMG}-m.webp?v=2" srcset="{IMG}-m.webp?v=2 960w, {IMG}.webp?v=2 1600w" sizes="(max-width: 1000px) 94vw, 760px" width="1600" height="1000" alt="{{}}" decoding="async">'
# pieces lifted off the page in the build step: x, y, w, h, depth, label
PARTS = [(0, 0, 1200, 92, 150, "Navigation"), (70, 304, 460, 194, 230, "Headline, editable in the CMS"), (70, 504, 460, 84, 120, "Copy"), (70, 594, 212, 70, 290, "Button")]
part = lambda x, y, w, h, z, t: f'<div class="pz__pt" style="--z:{z};left:{x/12:.2f}%;top:{y/7.5:.2f}%;width:{w/12:.2f}%;height:{h/7.5:.2f}%"><div style="background-image:url({IMG}-m.webp?v=2);background-size:{120000/w:.1f}% {75000/h:.1f}%;background-position:{(x/(1200-w)*100) if w < 1200 else 0:.2f}% {y/(750-h)*100:.2f}%"></div><span>{t}</span></div>'

FACES = f'''
              <div class="pz__f pz__f0"><div class="pz__pp"><header><b>New brief</b><span>to Sorvel</span></header><p class="pz__ty" data-t="Hi! We run trips to Pemba, a green island near Zanzibar. We need a website that shows how beautiful it is and brings in trip requests. We'd like to open before the season."></p><footer><span class="pz__sd">Send</span></footer></div></div>
              <div class="pz__f pz__f1"><div class="pz__pp"><header><b>Your plan</b><span>from Sorvel</span></header><dl><div><dt>Pages</dt><dd>Home, Tours, Stay, Culture, Travel info, Contact</dd></div><div><dt>Timeline</dt><dd><span class="pz__tl"><i style="--a:0;--b:3">Design</i><i style="--a:2;--b:5">Build</i><i style="--a:5;--b:6">Live</i></span></dd></div><div><dt>Price</dt><dd><strong>Fixed</strong> Split into two milestones</dd></div></dl><footer><span class="pz__ok">Approve</span></footer></div></div>
              <div class="pz__f pz__f2"><div class="pz__bd"><b>To do</b><b>In progress</b><b>Done</b>{"".join(f'<span data-k="{k}">{t}</span>' for k, t in enumerate(["Sitemap", "Brand files", "Photos from client", "Messaging draft", "Domain access"]))}</div></div>
              <div class="pz__f pz__f3"><div class="pz__wr">{WIRE}</div><div class="pz__ds">{PIC.format("Visit Pemba, a tourism website designed by Sorvel")}</div><div class="pz__cu"></div>
                <div class="pz__cm"><p><b>You</b> Can the headline be bigger?</p><p><b>Sorvel</b> Done, have another look.</p></div></div>
              <div class="pz__f pz__f4"><div class="pz__3d"><div class="pz__bg">{PIC.format("")}</div>{"".join(part(*q) for q in PARTS)}</div></div>'''

LEDGER = [
 ("You have a question", "A written answer, usually in about 10 minutes during working hours."),
 ("You want a change", "A new version within 24 to 48 hours. Two rounds per page are included."),
 ("You wonder where things stand", "Open the shared board, or read the weekly report: done, next, and what we need from you."),
 ("The project grows", "You get a price for the extra part first. Nothing is added to the bill without your yes."),
 ("Something breaks after launch", "Fixed free of charge for 30 days."),
 ("You decide to move on", "Figma, CMS and hosting are in your name from day one. Everything stays with you."),
]
KINDS = [("Landing page", "landing.0"), ("Website, up to 5 pages", "website.0"), ("Website, 5 to 10 pages", "website.1"), ("Online store", "store.1"), ("Product design", "product.0"), ("Web app", "webapp.0"), ("Mobile app", "mobile.1")]

def weeks():
    import re
    d = {i["id"]: i for _, xs in E.ITEMS for i in xs}; out = {}
    for n, c in KINDS:
        k, o = c.split("."); m = re.match(r"(\d+)(?: to (\d+))? week", d[k]["o"][int(o)][2]); out[c] = [int(m[1]), int(m[2] or m[1]), d[k]["o"][int(o)][1]]
    return out

def body():
    st = "".join(f'''
              <article class="pz__s{' is-on' if i == 0 else ''}"><p class="pz__w">{w}</p><h2>{h}</h2><p class="pz__d">{d}</p><dl><div><dt>You</dt><dd>{y}</dd></div><div><dt>Sorvel</dt><dd>{u}</dd></div></dl></article>''' for i, (w, h, d, y, u) in enumerate(STEPS))
    rail = "".join(f'<button type="button" data-go="{i}"><i></i><span>{t}</span></button>' for i, t in enumerate(RAIL))
    W = weeks()
    chips = "".join(f'<button type="button" data-kind="{c}" aria-pressed="{str(c == "website.1").lower()}"{" class=is-on" if c == "website.1" else ""}>{n}</button>' for n, c in KINDS)
    led = "".join(f'<li data-reveal><h3>{a}</h3><p>{b}</p></li>' for a, b in LEDGER)
    return f'''    <section class="pzh" id="top"><div class="wrap">
      <h1 data-intro style="--d:.05s">Watch a brief <br>become a launch.</h1>
      <div data-intro style="--d:.2s"><p>Six steps, one written plan, no meetings. You always know what happens next and when it lands.</p><a class="btn btn--primary" href="contact.html#brief"><span class="btn__roll"><span data-text="Send a brief">Send a brief</span></span></a><a class="pzh__l" href="#dates">See my launch date</a></div>
    </div></section>

    <section class="pz" data-pz aria-label="How a project runs"><div class="pz__k"><div class="wrap">
          <div class="pz__t">{st}
          </div>
          <div class="pz__a" aria-hidden="true"><div class="pz__o"><div class="pz__br"><i></i><i></i><i></i><span></span><em>Live</em></div><div class="pz__in">{FACES}
            </div></div><div class="pz__30"><span>30 days of free fixes</span><div>{"<i></i>" * 30}</div></div></div>
          <nav class="pz__r" aria-label="Steps">{rail}</nav>
    </div></div></section>
    <p class="pz__n wrap">Shown on Visit Pemba, a real Sorvel project. The brief, plan and comments are an illustration.</p>

    <section class="sec pdl" id="dates" data-pdl><script type="application/json">{json.dumps(W)}</script><div class="wrap"><div class="pdl__p" data-reveal>
      <h2>When could yours <br>be live?</h2>
      <div class="pdl__c" role="group" aria-label="What are you building?">{chips}</div>
      <label class="pdl__r"><span>I can send the brief <b data-when>today</b></span><input type="range" min="0" max="60" value="0" step="1" aria-label="Days until you send the brief"></label>
      <div class="pdl__x" aria-live="polite"><span>Live between</span><strong data-live>3 and 6 weeks from kickoff</strong></div>
      <div class="pdl__b" aria-hidden="true"></div>
      <dl class="pdl__d"><div><dt>Plan in your inbox</dt><dd data-d="plan">within 24 hours</dd></div><div><dt>Work begins</dt><dd data-d="kick">once you approve</dd></div><div><dt>Free fixes until</dt><dd data-d="fix">30 days after launch</dd></div><div class="pdl__go"><a class="btn btn--primary" href="contact.html?est=website.1#brief"><span class="btn__roll"><span data-text="Start with this date">Start with this date</span></span></a></div></dl>
      <p class="pdl__n">An estimate, based on typical timelines and a plan approved within two working days. Your written plan has the exact dates.</p>
    </div></div></section>

    <section class="sec led"><div class="wrap"><h2 data-reveal>What happens when</h2><ul>{led}</ul></div></section>

    <section class="sec pqt"><div class="wrap"><figure data-reveal><blockquote>He always completes his work on time and responds very quickly to feedback and revisions.</blockquote><figcaption><b>ericaeym</b> Singapore · Repeat client · Verified on Fiverr Pro</figcaption></figure></div></section>
'''
