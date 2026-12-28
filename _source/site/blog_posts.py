# Blog articles. Each post: slug, title (search title), h1, desc, cat, date, lead, toc sections, faq, service link.
# Body HTML uses a few helpers from blog.py: [[cta:...]] markers are replaced with an inline call-to-action box.

POSTS = [
dict(
  slug="wordpress-to-webflow-migration-cost",
  title="WordPress to Webflow Migration Cost in 2026 | Sorvel",
  h1="What a WordPress to Webflow migration costs in 2026",
  card="What a WordPress to Webflow migration really costs, what moves the price, and the hidden costs of doing it cheaply.",
  desc="How much a WordPress to Webflow migration costs in 2026, what drives the price, the running costs after launch, and how to get an exact fixed quote.",
  cat="Migrations", date="2026-10-25", svc=("wordpress-to-webflow-migration", "WordPress to Webflow migration"),
  cover=("mig-cover", "A web developer working on a website migration at a desk late in the evening"),
  lead="Most quotes for moving a WordPress site to Webflow land somewhere between a few hundred and tens of thousands of dollars. Here is what sits behind those numbers, so you can tell a fair quote from a risky one.",
  sections=[
("short", "The short answer", """
<p>For a typical company site of 10 to 30 pages with a blog, a careful migration to Webflow costs <b>from $2,900</b> and takes <b>1 to 3 weeks</b>. That covers the content audit, the CMS setup, the content import, the template rebuild, a full 301 redirect map and checks after launch.</p>
<p>A migration combined with a redesign is a website project, not a migration, and usually starts around <b>$4,900</b>. Content-heavy sites with hundreds or thousands of posts are priced after an audit, because the work depends on how clean the content is, not only on how much there is.</p>
<div class="post-note"><b>Rule of thumb</b><p>You pay for the number of different page layouts and the state of your content, not for the number of pages. Fifty blog posts on one template cost far less to move than ten pages that are each built differently.</p></div>
"""),
("what", "What you are actually paying for", """
<p>A migration looks like copying pages from one tool to another. The copying is the easy part. The work that protects your traffic and your team's time is everything around it:</p>
<ul>
<li><b>Content and SEO audit.</b> Every page, post and template listed, with the ones that bring visits and links marked, so nothing that earns traffic gets lost.</li>
<li><b>CMS model.</b> Collections for posts, categories, authors, case studies or resources, with fields for SEO titles, descriptions and images, set up for how your team publishes.</li>
<li><b>Content import.</b> Posts, images and metadata moved as CMS items through a cleaned export, not pasted by hand.</li>
<li><b>Template rebuild.</b> Each page layout rebuilt natively in Webflow with a clean class system, so the site stays easy to edit.</li>
<li><b>Redirect map.</b> Every old URL pointed to its new home with a 301 redirect. This is the step that keeps your rankings.</li>
<li><b>Checks before and after launch.</b> Broken links, meta tags, speed, forms and indexing, then a few weeks of watching Search Console.</li>
</ul>
<p>When a quote is far below the market, one or more of these steps is usually missing. Most often it is the redirect map and the checks after launch, which are exactly the parts you only notice when traffic drops.</p>
"""),
("factors", "Six things that move the price", """
<h3>1. How many different layouts you have</h3>
<p>A home page, a services page, a blog post and a case study are four templates. Each one is designed or rebuilt once, then reused. A site with 40 pages on 6 templates is a smaller job than a site with 15 pages where every page was built differently in a page builder.</p>
[[fig:templates]]
<h3>2. How much content, and how clean it is</h3>
<p>A few hundred clean posts import quickly. Posts full of page builder markup, shortcodes, embedded galleries or custom fields take longer, because each pattern has to be cleaned or rebuilt before it fits Webflow's rich text.</p>
<h3>3. Your URL structure</h3>
<p>Webflow places CMS items under a collection folder, for example <code>/blog/post-name</code>. If your WordPress posts live at the root or under dates like <code>/2024/05/post-name</code>, every one of those URLs changes and needs a redirect. That is normal and safe when it is planned, but it adds work to the redirect map and testing.</p>
<h3>4. Plugins that need a replacement</h3>
<p>Forms, search, memberships, multilingual content, events or calculators often run on WordPress plugins. In Webflow some become native features, some need a small integration, and a few need a different approach. Each one is listed in the audit and priced, so there are no surprises later.</p>
<h3>5. Move as is, or redesign on the way</h3>
<p>Keeping today's design is the fastest route. Many teams use the move to fix the design as well, which makes sense because the templates are rebuilt anyway. Just know it turns a migration into a website project, with design rounds and a longer timeline.</p>
<h3>6. Integrations and tracking</h3>
<p>CRM forms, analytics, tag manager, cookie consent, chat widgets and ad pixels all need to be reconnected and tested on the new site. A typical company site has between three and eight of these.</p>
"""),
("ongoing", "Running costs after the move", """
<p>The migration is a one-off. After launch you pay Webflow for hosting instead of paying for WordPress hosting, premium plugins and the developer time that keeps them updated.</p>
<ul>
<li><b>Webflow site plan.</b> Billed per site, yearly or monthly. The plan you need depends mostly on how many CMS items you have. Webflow reworked its site plans in 2026, so check the current limits on <a href="https://webflow.com/pricing" target="_blank" rel="noopener">webflow.com/pricing</a> before you compare.</li>
<li><b>Workspace seats.</b> Only needed for people who build or design in Webflow. Content editors can usually publish without a paid seat.</li>
<li><b>Third-party tools.</b> Only if a plugin had no native replacement, for example an advanced site search.</li>
</ul>
<p>What usually disappears is the maintenance line: plugin updates, security patches, broken layouts after an update and the developer hours spent fixing them. For most marketing sites that is the real saving, and the reason teams move in the first place.</p>
"""),
("diy", "Doing it yourself, a freelancer or a studio", """
<p><b>Doing it yourself</b> works for a small blog with simple posts. You can export your content, convert it to CSV, import it into a Webflow collection and add redirects in the site settings. The risk is in the details: images still loading from the old server, missing meta descriptions, redirects that point to the wrong place, or a staging site that gets indexed by mistake.</p>
<p><b>A freelancer</b> is a good fit when the site is small and you already know what you want. Ask how they handle redirects and what they check after launch. If the answer is vague, the price is low for a reason.</p>
<p><b>A studio</b> makes sense when traffic matters, when the content is large or messy, or when you want a redesign at the same time. You get a written plan, one team responsible for design, build and SEO, and someone watching the numbers after launch.</p>
"""),
("cheap", "The hidden cost of a cheap migration", """
<p>The expensive migration is the one that has to be fixed later. These are the problems we are asked to repair most often:</p>
<ul>
<li><b>Lost rankings.</b> Old URLs return 404 errors instead of redirecting, and the pages that brought leads disappear from Google within weeks.</li>
<li><b>Images that vanish.</b> Images inside blog posts still point to the old WordPress server. Everything looks fine until the old hosting is cancelled.</li>
<li><b>Empty meta tags.</b> Titles and descriptions were not mapped to CMS fields, so every post now shares the same generic snippet in search results.</li>
<li><b>A site nobody can edit.</b> Classes named <code>div-block-42</code> and copied styles mean every change risks breaking a layout, which defeats the point of Webflow.</li>
</ul>
<p>Fixing these after launch usually costs more than doing them properly the first time, and lost traffic takes months to come back.</p>
[[cta]]
"""),
("quote", "How to get an exact quote", """
<p>You can get a precise, fixed price for a migration in a day if you share four things:</p>
<ol>
<li>Your current site address.</li>
<li>A rough count of pages and posts, or simply your <code>/sitemap.xml</code> link.</li>
<li>The plugins you rely on: forms, memberships, search, languages, anything custom.</li>
<li>Whether you want to keep the current design or refresh it during the move.</li>
</ol>
<p>With that, we can send a written plan with scope, timeline and a fixed price within 24 hours. No call needed.</p>
[[img:mig-plan|A laptop and a notebook with a hand-written migration plan on a desk|A good quote starts with a written plan: every page, template and plugin listed before a price is given.]]
"""),
  ],
  faq=[("Is moving from WordPress to Webflow worth it?", "For marketing sites, usually yes: your team edits pages visually, there are no plugins to update, and the site is easier to keep fast. For complex stores, membership sites or apps built on plugins, WordPress or Shopify can still be the better fit."),
       ("Will I lose my Google rankings?", "Not if every old URL is redirected to the right new page, meta tags are kept and Search Console is checked after launch. Rankings can move slightly for a few weeks, then settle."),
       ("Can I keep my current design?", "Yes. The layouts are rebuilt natively in Webflow to look the same. Many teams still use the move to fix things they never liked."),
       ("How long does a migration take?", "Usually 1 to 3 weeks for a company site. Large blogs or a redesign on top add time, and the written plan gives you the exact dates."),
       ("Do I need to pay for Webflow hosting?", "Yes. Hosting is a Webflow site plan billed per site. In most cases it replaces what you paid for WordPress hosting, premium plugins and maintenance.")],
),

dict(
  slug="migrate-wordpress-to-webflow-without-losing-seo",
  title="Migrate WordPress to Webflow Without Losing SEO | Sorvel",
  h1="How to migrate from WordPress to Webflow without losing SEO",
  card="A step-by-step checklist for moving to Webflow while keeping your rankings, links and traffic.",
  desc="Step-by-step checklist to move from WordPress to Webflow and keep rankings: inventory, content import, 301 redirects, meta tags and checks.",
  cat="Migrations", date="2026-11-03", svc=("wordpress-to-webflow-migration", "WordPress to Webflow migration"),
  cover=("seo-cover", "A desktop screen showing website traffic and search performance charts"),
  lead="Traffic rarely drops because of Webflow. It drops because URLs, meta tags or images were lost on the way. This is the checklist we follow on every migration, in the order we do it.",
  sections=[
("inventory", "1. List everything you have", """
<p>Before anything moves, get a complete list of URLs on the current site. Three sources together cover almost everything:</p>
<ul>
<li><b>A crawl</b> of the live site with a tool such as Screaming Frog, which lists every page, image and redirect it can reach.</li>
<li><b>Your WordPress sitemap</b>, usually at <code>/sitemap.xml</code> or <code>/sitemap_index.xml</code>, which also catches pages that are no longer linked from the menu.</li>
<li><b>Google Search Console</b>, Performance report, Pages tab, set to the longest date range. This shows which URLs actually get impressions and clicks.</li>
</ul>
<p>Put it all into one spreadsheet with a column for each URL's traffic and backlinks. This sheet becomes your redirect map later.</p>
"""),
("priorities", "2. Mark the pages that earn traffic", """
<p>Usually a small share of pages brings most of the visits and links. Mark them clearly. They need the closest attention: the same topic, the same heading, the same depth of content and, if possible, the same URL.</p>
<p>This is also the moment to decide what not to move. Thin tag pages, old event pages and duplicate posts with no traffic can be merged or redirected to a stronger page. Moving less is often better for SEO, as long as every removed URL still redirects somewhere useful.</p>
"""),
("urls", "3. Plan the new URL structure", """
<p>Static pages in Webflow can live at any path, so <code>/about</code> or <code>/services/design</code> stay exactly as they are. CMS items work differently: every item lives under its collection folder, for example <code>/blog/post-name</code>.</p>
<p>That means WordPress posts at the root, like <code>/post-name</code>, or under dates, like <code>/2024/05/post-name</code>, will get a new URL. That is fine. Choose the new pattern once, keep the slugs identical, and every change gets a redirect in step 7.</p>
<div class="post-note"><b>Keep the slugs</b><p>When the last part of the URL stays the same, Google connects the old and new page faster, and one pattern redirect can cover hundreds of posts at once.</p></div>
"""),
("cms", "4. Model the CMS before importing", """
<p>Create the collections first: usually posts, categories and authors, plus case studies or resources if you have them. For each post, plan fields for:</p>
<ul>
<li>name, slug and publish date;</li>
<li>the main content as rich text;</li>
<li>a featured image with alt text;</li>
<li>a separate SEO title and meta description;</li>
<li>references to the category and the author.</li>
</ul>
<p>Separate SEO fields matter. They let you bind the page title and description to each item, so every post keeps its own snippet in search results instead of sharing one generic line.</p>
"""),
("content", "5. Export, clean and import the content", """
<p>Export posts from WordPress with the built-in export tool or an export plugin that outputs CSV. Then clean the export before it touches Webflow:</p>
<ul>
<li>remove shortcodes and page builder markup that Webflow's rich text can't read;</li>
<li>convert galleries, embeds and tables into formats that work in rich text, or rebuild them as components;</li>
<li>check that every post has a slug, a title and a date.</li>
</ul>
<p>Import the CSV into the collection, then open a sample of posts and compare them side by side with the originals. Pay special attention to images inside the text. If they still load from the old WordPress domain, they will break when the old hosting is switched off. Move them to Webflow before launch.</p>
"""),
("onpage", "6. Rebuild templates and keep on-page SEO", """
<p>Rebuild each template natively, with one clear H1 per page and the heading structure the old pages used. Then go through the on-page details that rankings depend on:</p>
<ul>
<li>page titles and meta descriptions, bound to the CMS fields from step 4;</li>
<li>alt text on images;</li>
<li>Open Graph images for sharing;</li>
<li>structured data, such as Article or FAQ schema, added through the page settings;</li>
<li>internal links inside posts, updated to the new URLs so they don't go through redirects.</li>
</ul>
"""),
("redirects", "7. Build and test the 301 redirect map", """
<p>This step decides whether your rankings survive. Every old URL that changes must point to its new address with a permanent 301 redirect. In Webflow, redirects live in the site settings under Publishing, and they support patterns, so a single rule can move a whole folder:</p>
<pre><code>/2024/05/(.*)   →   /blog/%1
/category/(.*)  →   /blog/category/%1</code></pre>
[[fig:redirects]]
<p>Use your spreadsheet from step 1 as the source. Redirect each URL to the most relevant new page, not to the home page. Google treats mass redirects to the home page much like missing pages.</p>
<p>After publishing, test the full list: every old URL should answer with one 301 and land on a page that returns 200. Watch for chains, where one redirect leads to another.</p>
[[cta]]
"""),
("qa", "8. Check everything before switching the domain", """
<ul>
<li>Make sure the Webflow staging address is not indexed, so Google does not see two copies of your site.</li>
<li>Crawl the staging site for broken links and missing titles or descriptions.</li>
<li>Compare titles and descriptions of your top pages against the old site.</li>
<li>Test every form, integration and tracking tag.</li>
<li>Check speed and mobile layouts on real phones, not only in the browser.</li>
</ul>
"""),
("launch", "9. Launch and tell Google", """
<p>Connect the domain in Webflow, publish, and then:</p>
<ul>
<li>open your redirect list and spot-check the most important URLs live;</li>
<li>submit the new sitemap in Google Search Console;</li>
<li>use URL Inspection on your top pages to request indexing;</li>
<li>check that <code>robots.txt</code> allows crawling.</li>
</ul>
<p>Keep the old WordPress site available on a private address for a few weeks, in case you need to recover a page or an image.</p>
"""),
("watch", "10. Watch the numbers for 30 days", """
<p>Rankings often wobble for a week or two after a move while Google recrawls the site. That is normal. What is not normal is a steady drop. During the first month, check Search Console every few days:</p>
<ul>
<li><b>Pages report:</b> new "Not found (404)" errors mean a redirect is missing. Add it.</li>
<li><b>Performance report:</b> compare clicks for your top pages with the weeks before the move.</li>
<li><b>Sitemaps:</b> make sure the new sitemap is read without errors.</li>
</ul>
<p>Most issues show up in the first two weeks and take minutes to fix when someone is watching.</p>
[[img:seo-watch|A laptop on an office desk showing search traffic charts|The first 30 days after launch: watch clicks, 404 errors and the sitemap, and fix gaps as they appear.]]
"""),
("mistakes", "The mistakes we see most often", """
<ul>
<li>Redirecting every old URL to the home page.</li>
<li>Forgetting images inside blog posts that still load from the old server.</li>
<li>One shared meta description for the whole blog.</li>
<li>The staging site indexed alongside the live one.</li>
<li>Changing slugs and content at the same time on the pages that earn the most traffic.</li>
</ul>
"""),
("challenges", "Common challenges during a WordPress to Webflow migration", """
<p>Most migrations hit the same problems. Knowing them before you start saves days of fixing after launch.</p>
<div class="post-table" role="region" aria-label="WordPress to Webflow migration challenges" tabindex="0"><table>
<thead><tr><th>Challenge</th><th>Why it happens</th><th>How to solve it</th></tr></thead>
<tbody>
<tr><td><b>Page builder markup</b></td><td>Elementor, Divi or WPBakery wrap content in layers of extra code and shortcodes</td><td>Export clean content, strip shortcodes and rebuild layouts as Webflow templates</td></tr>
<tr><td><b>URLs change for CMS items</b></td><td>Webflow keeps every CMS item inside a collection folder, such as /blog/post-name</td><td>Plan the new pattern once and cover it with 301 redirects</td></tr>
<tr><td><b>Plugin features</b></td><td>Forms, search, comments, memberships and sliders came from plugins</td><td>List each one in the audit and replace it with a Webflow feature, a light embed or a simpler solution</td></tr>
<tr><td><b>Complex categories</b></td><td>WordPress allows nested categories and unlimited tags</td><td>Model them as reference and multi-reference fields, and flatten deep hierarchies</td></tr>
<tr><td><b>CMS limits</b></td><td>Webflow plans have limits on CMS items and fields</td><td>Count posts, authors and categories first and pick the plan before importing</td></tr>
<tr><td><b>Images in posts</b></td><td>Images inside articles still point to the old server</td><td>Re-upload them during import and check that no post loads files from WordPress</td></tr>
<tr><td><b>Tables, embeds and custom blocks</b></td><td>Rich text in Webflow is simpler than the WordPress block editor</td><td>Use custom code embeds or rebuild them as components</td></tr>
</tbody></table></div>
<p>None of these block a migration. They only need to be planned in the audit, not discovered after the old site is switched off.</p>
"""),
("diy-or-hire", "Do it yourself or hire help?", """
<p>A small site with 10 to 20 pages and a short blog can be moved by a confident in-house team with this checklist. Bring in help when the site has hundreds of posts, many plugin features, a store, several languages or pages that bring most of your leads. The cost of a careful migration is small next to a few months of lost organic traffic.</p>
<p>See what a migration usually costs in our <a href="../blog/wordpress-to-webflow-migration-cost.html">WordPress to Webflow migration cost guide</a>, or how we run it on our <a href="../services/wordpress-to-webflow-migration.html">WordPress to Webflow migration</a> page.</p>
"""),
  ],
  faq=[("What are the biggest challenges in a WordPress to Webflow migration?", "Page builder markup and shortcodes, CMS URLs that change, plugin features that need a replacement, nested categories, CMS item limits and images still loading from the old server. All of them can be planned in the audit."),
       ("How long does a WordPress to Webflow migration take?", "Usually 1 to 3 weeks for a company site. Large blogs, a redesign on top or many integrations take longer."),
       ("Will my rankings drop after moving to Webflow?", "A short wobble is common while Google recrawls the site. With a complete redirect map and the same on-page SEO, rankings usually settle within a few weeks, and faster pages often help."),
       ("Can I keep the same URLs in Webflow?", "Static pages, yes. CMS items always live under a collection folder, such as /blog/post-name, so root-level or date-based post URLs change and need 301 redirects."),
       ("How do I move hundreds of blog posts?", "Export them to CSV, clean the content, and import the file into a Webflow collection. Large or messy content is best cleaned with a script before import."),
       ("Do redirects slow the site down?", "No. A single 301 redirect is handled almost instantly. Avoid chains of several redirects in a row."),
       ("How long should I keep the old WordPress site?", "Keep it on a private address for a few weeks after launch, in case a page, an image or a file needs to be recovered.")],
),

dict(
  slug="saas-website-cost",
  title="How Much Does a SaaS Website Cost in 2026? | Sorvel",
  h1="How much does a SaaS website cost in 2026?",
  card="Realistic price ranges for a SaaS marketing site, what drives the cost, and how to avoid paying for the wrong things.",
  desc="Realistic 2026 prices for a SaaS marketing website, from templates to agencies: what drives the cost, pages you need and running costs.",
  cat="SaaS websites", date="2026-10-25", svc=("saas-website-design", "SaaS website design"),
  cover=("saas-cover", "A startup team reviewing their website design together on a large screen"),
  lead="A SaaS website can cost almost nothing or more than your first engineer. The difference is rarely the number of pages. It is how much thinking goes into what the site says, and how well it shows the product.",
  sections=[
("short", "The short answer", """
<p>For a custom-designed SaaS marketing site of 5 to 10 pages, built in Webflow or Framer so your team can edit it, expect to pay <b>from about $4,900</b> with a senior studio, delivered in <b>3 to 6 weeks</b>. Templates cost less but look like everyone else. Large agencies cost many times more and take months.</p>
<p>The rough ranges below come from the market as it looks in 2026. Your own quote depends on the factors further down.</p>
"""),
("options", "Four ways to get a SaaS website", """
<div class="post-table" role="region" aria-label="SaaS website options compared" tabindex="0"><table>
<thead><tr><th>Option</th><th>Typical cost</th><th>Time</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><b>Template, built in-house</b></td><td>Under $2,000 plus your team's time</td><td>1 to 4 weeks</td><td>Pre-launch, testing an idea</td></tr>
<tr><td><b>Freelancer</b></td><td>About $3,000 to $15,000</td><td>3 to 8 weeks</td><td>Small sites with a clear brief</td></tr>
<tr><td><b>Senior studio</b></td><td>From $4,900</td><td>3 to 6 weeks</td><td>Seed to Series B, redesign after a raise</td></tr>
<tr><td><b>Large agency</b></td><td>$40,000 and up</td><td>3 to 6 months</td><td>Big rebrands with research and many stakeholders</td></tr>
</tbody></table></div>
<p>The jump in price between options is mostly about who does the thinking. With a template, you write the story and make every decision. With a studio or agency, someone experienced shapes the messaging, the page structure and the product visuals with you.</p>
"""),
("drivers", "What drives the cost", """
<h3>Unique page layouts</h3>
<p>A home page, a product page, pricing, a use case, an integration page and a blog post are six layouts. Once each one exists, new pages on the same layout are cheap. Count layouts, not pages.</p>
[[fig:layouts]]
<h3>Product visuals</h3>
<p>Generic illustrations are cheap and forgettable. Clean, simplified scenes of your real interface take more work but explain the product in seconds, which is the main job of a SaaS homepage.</p>
<h3>Messaging and copy</h3>
<p>If you already know what to say and to whom, the project is faster. If positioning is still fuzzy, budget time for it. A beautiful site with an unclear headline converts worse than a plain one that is clear.</p>
<h3>CMS and content types</h3>
<p>Blog, changelog, customer stories, integrations directory, docs links, careers. Each content type is a collection and a template. Start with the ones you will actually update.</p>
<h3>Motion and interactions</h3>
<p>Subtle scroll and hover motion is affordable. Heavy custom animation, 3D or interactive product demos are where budgets grow quickly.</p>
<h3>Integrations</h3>
<p>Demo booking, CRM forms, product sign-up, analytics events and cookie consent. Each is small, but they add up and need testing.</p>
"""),
("pages", "Which pages you need at launch", """
<p>You don't need everything on day one. A SaaS site that converts well at launch usually has:</p>
<ul>
<li><b>Home</b>, which explains what the product does, for whom, and shows it;</li>
<li><b>Product or features</b>, the core workflows with real screens;</li>
<li><b>Pricing</b>, even if it says "talk to us";</li>
<li><b>One or two use cases</b> for your main types of buyer;</li>
<li><b>Demo or sign-up</b>, with as few fields as possible;</li>
<li><b>Legal pages</b> such as privacy and terms.</li>
</ul>
[[img:saas-team|A product team discussing their website pages around a laptop|Start with the pages that sell, then grow the site on the same building blocks.]]
<p>Blog, comparisons, integrations and customer stories can follow once the core pages work. Built on the same components, they are quick to add.</p>
[[cta]]
"""),
("running", "Running costs after launch", """
<ul>
<li><b>Hosting.</b> A Webflow or Framer site plan, from around $15 to $40 a month for most marketing sites, depending on the plan and CMS size. Check current prices on the platform's site, as plans changed in 2026.</li>
<li><b>Tools.</b> Analytics, forms or a CRM you probably already pay for.</li>
<li><b>Updates.</b> New landing pages, a pricing change, a feature launch. Your team can do most of it in the CMS. For regular design work, a monthly design plan is usually cheaper than one-off projects.</li>
</ul>
"""),
("overpay", "How not to overpay", """
<ul>
<li><b>Fix the message first.</b> Writing or briefing the homepage story before design saves rounds of revisions.</li>
<li><b>Count layouts, not pages.</b> Ask for a quote based on templates, then add pages yourself in the CMS.</li>
<li><b>Show the real product.</b> One accurate product scene beats ten abstract illustrations.</li>
<li><b>Pick a platform your team can use.</b> Webflow suits teams that publish a lot. Framer suits fast, motion-rich sites with fewer content types.</li>
<li><b>Get it in writing.</b> A fixed scope, timeline and price before work starts is the easiest way to avoid surprise invoices. Our list of <a href="../blog/best-saas-website-design-agencies.html">SaaS website design agencies</a> shows who publishes prices.</li>
</ul>
"""),
  ],
  faq=[("How long does it take to build a SaaS website?", "Usually 3 to 6 weeks for 5 to 10 pages with a senior studio, depending on how ready the content is and how fast feedback comes."),
       ("Webflow or Framer for a SaaS website?", "Webflow if marketing publishes a lot and needs a strong CMS for blog, changelog or integrations. Framer if you want a fast, motion-rich site with fewer content types."),
       ("Can we start small and grow the site later?", "Yes, and it is usually the smart way. Launch the core pages on a component system, then add pages on the same building blocks."),
       ("Do we need a brand before the website?", "It helps, but it is not required. A logo, colours and type can be designed together with the site so they match from the start."),
       ("Is it cheaper to use a template?", "Upfront, yes. But templates rarely fit your product story, and many teams pay for a redesign within a year. A template is a good choice before product-market fit.")],
),
dict(
  slug="webflow-vs-framer",
  title="Webflow vs Framer in 2026: Which Is Better? | Sorvel",
  h1="Webflow vs Framer: which one to choose in 2026",
  card="An honest comparison from a studio that builds on both: CMS, SEO, speed, editing, cost and which one fits your team.",
  desc="Webflow vs Framer compared by a studio that builds on both: CMS, SEO, design freedom, editing, cost and when to pick each one.",
  cat="Platforms", date="2026-10-31", svc=("saas-website-design", "SaaS website design"),
  cover=("c-webflow-vs-framer", "A designer working on a laptop in a studio"),
  lead="We design and build on both Webflow and Framer every month, so we have no reason to push one. Here is the short answer, then the details that should decide it for your team.",
  sections=[
("short", "The short answer", """
<p><b>Choose Webflow</b> if your marketing team publishes a lot: a blog, case studies, a changelog, integrations or hundreds of SEO pages. Its CMS, roles and structure scale better as the site grows.</p>
<p><b>Choose Framer</b> if you need a fast, motion-rich site with fewer content types, and your team wants to edit pages as easily as a design file. It is often quicker to launch.</p>
<div class="post-note"><b>Rule of thumb</b><p>Count your content types, not your pages. One or two content types: Framer is usually enough. Four or more, or a content team that publishes weekly: Webflow.</p></div>
"""),
("table", "Webflow vs Framer at a glance", """
<div class="post-table" role="region" aria-label="Webflow and Framer compared" tabindex="0"><table>
<thead><tr><th></th><th>Webflow</th><th>Framer</th></tr></thead>
<tbody>
<tr><td><b>Best for</b></td><td>Content-heavy marketing sites, SEO at scale</td><td>Launch sites, startups, design-led pages</td></tr>
<tr><td><b>CMS</b></td><td>Strong: many collections, references, filters</td><td>Good for simple collections like a blog</td></tr>
<tr><td><b>Design and motion</b></td><td>Full control, interactions take more setup</td><td>Very fast motion and effects, close to Figma</td></tr>
<tr><td><b>Editing by your team</b></td><td>Structured editor, safe for non-designers</td><td>Edit on the canvas, very easy, easier to break layout</td></tr>
<tr><td><b>SEO</b></td><td>Full control of meta, schema, redirects</td><td>Covers the basics well, less control for big sites</td></tr>
<tr><td><b>Speed to launch</b></td><td>Medium</td><td>Fast</td></tr>
<tr><td><b>Build cost with a studio</b></td><td>Usually a bit higher</td><td>Usually a bit lower</td></tr>
</tbody></table></div>
<p>Both host your site on a fast global network, both handle SSL and forms, and both can reach good Core Web Vitals when the build is clean. The real differences are content structure and how your team will work after launch.</p>
"""),
("webflow", "When Webflow is the better choice", """
<ul>
<li><b>You plan to grow through content.</b> Blog, guides, comparison pages, glossary, integrations directory. Webflow's CMS handles linked collections and filtering well.</li>
<li><b>Several people edit the site.</b> Roles and a structured editor keep content people away from the layout.</li>
<li><b>SEO is a main channel.</b> You get fine control over redirects, meta per item, schema and clean URL structures.</li>
<li><b>You are moving from WordPress.</b> Webflow is the most common target for content-rich WordPress sites. See <a href="../blog/migrate-wordpress-to-webflow-without-losing-seo.html">how to migrate without losing SEO</a>.</li>
</ul>
"""),
("framer", "When Framer is the better choice", """
<ul>
<li><b>You need to launch quickly.</b> A pre-seed or seed startup, a product launch, a waitlist or a campaign site.</li>
<li><b>Motion is part of the story.</b> Scroll effects, interactive product scenes and polished transitions are faster to build in Framer.</li>
<li><b>Your designer will own the site.</b> Framer feels like a design tool, so the person who designs can also update it.</li>
<li><b>The content is simple.</b> A handful of pages plus a blog fits Framer's CMS without workarounds.</li>
</ul>
[[cta]]
"""),
("cost", "What each one costs", """
<p>Both platforms charge a monthly site plan, and prices change, so check their current pricing pages. The bigger cost is the design and build. With our studio a website starts <b>from $4,900</b> and a single landing page <b>from $2,400</b>, on either platform. A Framer build is usually slightly cheaper for the same design; a Webflow build pays back when the site grows through content.</p>
"""),
("switch", "Can you switch later?", """
<p>Yes, but it is a rebuild, not an export. Pages have to be recreated and the CMS content moved with redirects in place. Picking the right platform first is cheaper than switching a year later, which is why we ask how your team will publish before we recommend one.</p>
"""),
('wf-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>Both are excellent. Framer is faster for launch sites and motion. Webflow is stronger for content, SEO at scale and larger teams. Count your content types and editors, and the choice usually becomes obvious.</p></div>
"""),
('wf-scenarios', 'Real scenarios', """
<div class="post-table" role="region" aria-label="Webflow or Framer by scenario" tabindex="0"><table>
<thead><tr><th>Scenario</th><th>Better fit</th></tr></thead>
<tbody>
<tr><td>Pre-seed startup, waitlist and 3 pages</td><td>Framer</td></tr>
<tr><td>Series A SaaS with blog, changelog and integrations</td><td>Webflow</td></tr>
<tr><td>Design studio portfolio with heavy motion</td><td>Framer</td></tr>
<tr><td>Fintech firm with gated pages and many editors</td><td>Webflow</td></tr>
<tr><td>Campaign landing page for paid ads</td><td>Either</td></tr>
</tbody></table></div>
"""),
('wf-editing', 'Editing and collaboration', """
<ul>
<li><b>Framer:</b> edit on the canvas like a design file. Quick for designers; non-designers can move things they should not.</li>
<li><b>Webflow:</b> a separate editor for content people, so copy and CMS items change without touching the layout. Better for larger teams.</li>
</ul>
"""),
('wf-performance', 'Speed and SEO in practice', """
<p>Both platforms host on fast global networks and can reach good Core Web Vitals. In practice, speed depends on image sizes, fonts and how much motion is used. For SEO, both handle titles, descriptions and sitemaps; Webflow gives more control over structured CMS pages, redirects and schema when the site grows into hundreds of pages.</p>
"""),
  ],
  faq=[("Is Framer better than Webflow for SEO?", "For small sites both are fine. For sites that grow through content, Webflow gives more control over CMS structure, redirects and schema, which matters at scale."),
       ("Is Framer cheaper than Webflow?", "The site plans are in a similar range. A Framer build is often a little cheaper and faster, while Webflow pays back on content-heavy sites."),
       ("Which is easier for a marketing team to edit?", "Framer is easier for designers and quick text changes. Webflow's editor is safer for larger teams because people edit content without touching the layout."),
       ("Can you build on both?", "Yes. We design in Figma and build in Webflow or Framer, and recommend one after looking at your content and team."),
       ("Should a SaaS startup use Webflow or Framer?", "Pre-launch or seed with a few pages: Framer. Series A and later with a blog, changelog and SEO plans: Webflow."),
       ('Can I start on Framer and move to Webflow later?', 'Yes, but it is a rebuild. If you expect to grow content quickly, starting on Webflow saves that cost.'),
       ('Which is better for a portfolio?', 'Framer, in most cases, thanks to its motion tools and fast editing.'),
  ],
),
dict(
  slug="webflow-vs-wordpress",
  title="Webflow vs WordPress in 2026: An Honest Comparison | Sorvel",
  h1="Webflow vs WordPress: which is better for a business website in 2026",
  card="Security, speed, editing, SEO, plugins and total cost: when Webflow wins, when WordPress is still the right call.",
  desc="Webflow vs WordPress for business websites: security, speed, SEO, editing, plugins, total cost and when to choose each one.",
  cat="Platforms", date="2026-10-31", svc=("wordpress-to-webflow-migration", "WordPress to Webflow migration"),
  cover=("c-webflow-vs-wordpress", "A developer working at a desktop computer"),
  lead="We build on both platforms and migrate sites in both directions. For most marketing websites the answer is clear, but there are cases where WordPress is still the better tool.",
  sections=[
("short", "The short answer", """
<p><b>Choose Webflow</b> for a marketing website that your team edits without a developer: no plugin updates, no security patches, hosting included and clean, fast pages.</p>
<p><b>Choose WordPress</b> if you need things a website builder does not do well: complex membership or LMS features, very large content libraries with custom logic, deep WooCommerce stores, or full control over your own server.</p>
<div class="post-note"><b>Rule of thumb</b><p>If your site is mainly pages, a blog and forms, Webflow costs less to run. If your site is really an application, WordPress (or custom code) gives you more room.</p></div>
"""),
("table", "Webflow vs WordPress at a glance", """
<div class="post-table" role="region" aria-label="Webflow and WordPress compared" tabindex="0"><table>
<thead><tr><th></th><th>Webflow</th><th>WordPress</th></tr></thead>
<tbody>
<tr><td><b>Hosting and security</b></td><td>Managed, included, no plugins to patch</td><td>Your responsibility: hosting, updates, backups</td></tr>
<tr><td><b>Speed</b></td><td>Fast by default with a clean build</td><td>Depends on theme, plugins and hosting</td></tr>
<tr><td><b>Editing</b></td><td>Visual editor on the live design</td><td>Block editor or page builder, varies by setup</td></tr>
<tr><td><b>SEO</b></td><td>Meta, schema, redirects, sitemap built in</td><td>Strong with plugins like Yoast or Rank Math</td></tr>
<tr><td><b>Plugins and features</b></td><td>Fewer, covered by integrations and code</td><td>Huge ecosystem for almost anything</td></tr>
<tr><td><b>E-commerce</b></td><td>Fine for small catalogues</td><td>WooCommerce for large, complex stores</td></tr>
<tr><td><b>Running cost</b></td><td>Predictable monthly plan</td><td>Low hosting, but maintenance time adds up</td></tr>
</tbody></table></div>
"""),
("webflow", "Why many teams move to Webflow", """
<ul>
<li><b>No maintenance work.</b> No plugin conflicts, no core updates breaking the layout, no security patches on a Friday night.</li>
<li><b>Marketing ships without developers.</b> New landing pages and posts are built from the existing components.</li>
<li><b>Design stays consistent.</b> The site keeps looking like the design, instead of drifting with every page builder edit.</li>
<li><b>Good Core Web Vitals.</b> Clean markup and global hosting make fast pages easier to keep.</li>
</ul>
[[cta]]
"""),
("wordpress", "When WordPress is still the right choice", """
<ul>
<li><b>Complex functionality.</b> Memberships, courses, bookings with custom rules, multi-language with many editors, or deep integrations with your own systems.</li>
<li><b>Large stores.</b> WooCommerce handles big catalogues and custom checkout logic better than a website builder.</li>
<li><b>You have a developer on hand.</b> With someone maintaining it, WordPress is flexible and cheap to host.</li>
</ul>
<p>We also build on WordPress, so if your project needs it, that is what we recommend.</p>
"""),
("cost", "Total cost of ownership", """
<p>WordPress looks cheaper because hosting can cost a few dollars a month. The real cost is maintenance: updates, plugin licences, security, fixes after updates and developer time for small changes. Webflow costs more per month but usually less per year once that time is counted. Moving an existing site from WordPress to Webflow with us starts <b>from $2,900</b>; see <a href="../blog/wordpress-to-webflow-migration-cost.html">what a migration costs</a>.</p>
"""),
('ww-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>For a marketing website your team edits itself, Webflow usually costs less to run and stays faster and more consistent. WordPress is still the right tool for complex functionality, large stores and teams with a developer on hand.</p></div>
"""),
('ww-team', 'How your team will work with each', """
<div class="post-table" role="region" aria-label="Team workflow on Webflow and WordPress" tabindex="0"><table>
<thead><tr><th>Task</th><th>Webflow</th><th>WordPress</th></tr></thead>
<tbody>
<tr><td><b>Publish a blog post</b></td><td>CMS editor, no developer</td><td>Block editor, no developer</td></tr>
<tr><td><b>Launch a new landing page</b></td><td>Built from existing components</td><td>Page builder or developer</td></tr>
<tr><td><b>Change the navigation</b></td><td>Designer in minutes</td><td>Theme settings or developer</td></tr>
<tr><td><b>Keep the site secure</b></td><td>Handled by Webflow</td><td>Your job: updates and backups</td></tr>
</tbody></table></div>
"""),
('ww-migrate', 'Moving from WordPress to Webflow', """
<p>A careful migration keeps your rankings: a content audit, a CMS model for posts and categories, content import, a full 301 redirect map, carried-over meta data and checks in Search Console after launch. It usually takes 1 to 3 weeks for a typical company site. Details in <a href="../blog/migrate-wordpress-to-webflow-without-losing-seo.html">how to migrate without losing SEO</a> and <a href="../blog/wordpress-to-webflow-migration-cost.html">what a migration costs</a>.</p>
"""),
('ww-checklist', 'Quick decision checklist', """
<ul>
<li>Do you need a store with many products or custom checkout? Choose WordPress or Shopify.</li>
<li>Do you need memberships, courses or bookings with custom rules? Choose WordPress.</li>
<li>Is your site mainly pages, a blog, case studies and forms? Choose Webflow.</li>
<li>Do you want no plugin updates and no security work? Choose Webflow.</li>
<li>Do you have a developer who maintains the site? WordPress becomes easier.</li>
</ul>
"""),
  ],
  faq=[("Is Webflow better than WordPress for SEO?", "Both can rank equally well. Webflow has the SEO basics built in and tends to be faster out of the box; WordPress reaches the same level with good plugins and hosting."),
       ("Is Webflow more expensive than WordPress?", "Per month, usually yes. Per year, often not, because there is no maintenance, plugin licences or developer time for routine changes."),
       ("Can I move from WordPress to Webflow without losing rankings?", "Yes, with a content audit, a full 301 redirect map, kept meta data and checks in Search Console after launch."),
       ("Is WordPress more secure than Webflow?", "WordPress can be secure, but security is your job. Webflow handles hosting, SSL and platform updates for you, so there are no plugins to patch."),
       ("Do you build on both?", "Yes. We design in Figma and build in Webflow, Framer or WordPress, and recommend the platform after looking at what your site needs to do."),
       ('How long does a WordPress to Webflow migration take?', 'Usually 1 to 3 weeks for a typical company site with a blog.'),
       ('Can I keep my blog posts when moving to Webflow?', 'Yes. Posts are imported into the Webflow CMS with their images, categories and metadata.'),
  ],
),
dict(
  slug="webflow-website-cost",
  title="How Much Does a Webflow Website Cost in 2026? | Sorvel",
  h1="How much a Webflow website costs in 2026",
  card="Real price ranges for a Webflow website, what moves the number, plan costs after launch and how to get a fixed quote.",
  desc="Webflow website cost in 2026: prices for templates, freelancers and studios, what drives the cost, plan fees and how to get a fixed quote.",
  cat="Pricing", date="2026-10-31", svc=("webflow-agency", "Webflow design and development"),
  cover=("c-webflow-website-cost", "A designer working at a desk in a creative office"),
  lead="A Webflow website can cost a few hundred dollars or well over $30,000. The difference comes down to a handful of things you can see in advance, so here they are.",
  sections=[
("short", "The short answer", """
<p>A custom-designed Webflow website for a startup or growing business usually costs <b>$5,000 to $20,000</b> with a professional team and takes <b>3 to 6 weeks</b>. With our studio a website starts <b>from $4,900</b>, a single landing page <b>from $2,400</b>, and moving an existing site to Webflow <b>from $2,900</b>.</p>
<div class="post-note"><b>Rule of thumb</b><p>Price follows the number of unique page layouts, the CMS structure and how much custom motion you need. The number of pages matters much less.</p></div>
"""),
("table", "Typical price ranges", """
<div class="post-table" role="region" aria-label="Webflow website price ranges" tabindex="0"><table>
<thead><tr><th>Option</th><th>Typical cost</th><th>Time</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><b>Template, set up yourself</b></td><td>$0 to $150 plus your time</td><td>1 to 3 weeks</td><td>Testing an idea</td></tr>
<tr><td><b>Template, customised by a freelancer</b></td><td>$1,000 to $4,000</td><td>1 to 3 weeks</td><td>Small sites on a tight budget</td></tr>
<tr><td><b>Custom design and build, studio</b></td><td>$5,000 to $20,000</td><td>3 to 6 weeks</td><td>Startups and growing companies</td></tr>
<tr><td><b>Large site, big agency</b></td><td>$30,000 and up</td><td>2 to 4 months</td><td>Enterprise, many teams and languages</td></tr>
</tbody></table></div>
"""),
("drivers", "What moves the price", """
<ul>
<li><b>Unique layouts.</b> Home, service, pricing, case study and blog templates each take design and build time. Extra pages on an existing layout are cheap.</li>
<li><b>CMS structure.</b> A blog is simple. Linked collections for case studies, integrations, team and resources take more planning.</li>
<li><b>Motion and interactions.</b> Scroll animations and interactive product scenes add days, not hours.</li>
<li><b>Content.</b> Ready copy and images keep the price down. Copywriting and imagery add to it.</li>
<li><b>Integrations and languages.</b> CRM forms, analytics, gated content and extra locales all add scope.</li>
</ul>
[[cta]]
"""),
("running", "Costs after launch", """
<p>Webflow charges a monthly site plan for hosting and the CMS, and a workspace plan if your team needs editing seats. Plan prices change, so check our <a href="../blog/webflow-pricing.html">Webflow pricing guide</a> for current numbers. Beyond that there is no plugin licence or server maintenance to pay for, which is where Webflow usually saves money compared with WordPress. See <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a>.</p>
"""),
("quote", "How to get an accurate quote", """
<ul>
<li>List the page types you need, not just the page count.</li>
<li>Say what content you already have and what needs writing.</li>
<li>Share two or three websites you like and why.</li>
<li>Ask for a fixed price with written scope and timeline before work starts.</li>
</ul>
"""),
('wc-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>The price of a Webflow website follows unique layouts, CMS structure and motion. Templates are cheap but limiting; a senior studio gives you a custom site your team can grow. Running costs are a monthly plan, with no plugins or servers to maintain.</p></div>
"""),
('wc-breakdown', 'Where the money goes', """
<div class="post-table" role="region" aria-label="Webflow website cost breakdown" tabindex="0"><table>
<thead><tr><th>Part</th><th>Typical share</th><th>Includes</th></tr></thead>
<tbody>
<tr><td><b>Discovery and structure</b></td><td>10 to 15%</td><td>Goals, sitemap, page outlines</td></tr>
<tr><td><b>Design in Figma</b></td><td>35 to 40%</td><td>Desktop and mobile, design system</td></tr>
<tr><td><b>Webflow build</b></td><td>30 to 35%</td><td>Clean classes, CMS, interactions</td></tr>
<tr><td><b>SEO and launch</b></td><td>10 to 15%</td><td>Meta, schema, redirects, QA, training</td></tr>
</tbody></table></div>
"""),
('wc-examples', 'Example scopes and prices', """
<div class="post-table" role="region" aria-label="Webflow website example scopes" tabindex="0"><table>
<thead><tr><th>Scope</th><th>Typical studio price</th><th>Time</th></tr></thead>
<tbody>
<tr><td>Single landing page</td><td>From $2,400</td><td>1 to 2 weeks</td></tr>
<tr><td>5 to 8 page startup site with blog</td><td>From $4,900</td><td>3 to 5 weeks</td></tr>
<tr><td>10 to 20 pages, several CMS collections</td><td>$10,000 to $20,000</td><td>5 to 8 weeks</td></tr>
<tr><td>WordPress to Webflow move, same design</td><td>From $2,900</td><td>1 to 3 weeks</td></tr>
</tbody></table></div>
"""),
('wc-process', 'How a Webflow project runs', """
<ol>
<li>Brief and a written plan with a fixed price within 24 hours.</li>
<li>Structure and messaging agreed.</li>
<li>Design in Figma for desktop and mobile.</li>
<li>Native Webflow build with a clean class system and CMS.</li>
<li>Launch, SEO checks and a short training for your team.</li>
</ol>
"""),
  ],
  faq=[("Is Webflow expensive?", "The plan is a monthly fee, but there is no hosting, plugin or maintenance bill on top. Over a year, many teams spend less than on a WordPress site they keep patching."),
       ("How long does a Webflow website take?", "Usually 3 to 6 weeks for 5 to 10 custom pages, depending on how ready the content is."),
       ("Can I edit the site myself after launch?", "Yes. Your team edits text, images and CMS items in the Webflow editor without touching the design."),
       ("Is a Webflow template good enough?", "For testing an idea, yes. Once the site has to sell a real product, a custom design usually converts better and is easier to grow."),
       ("Do you offer fixed prices?", "Yes. You get a written plan with scope, timeline and a fixed price within 24 hours."),
       ('Do I need a monthly plan after launch?', 'Webflow requires a site plan for hosting. Design support afterwards is optional.'),
       ('Can you build from our existing Figma design?', 'Yes. We build in Webflow from your designs, or design from scratch.'),
  ],
),
dict(
  slug="web-design-agency-vs-freelancer",
  title="Web Design Agency vs Freelancer: Which Should You Hire?",
  h1="Web design agency vs freelancer: which one to hire",
  card="Cost, speed, risk and quality compared, plus a third option most companies overlook: a small senior studio.",
  desc="Web design agency vs freelancer compared on cost, quality, speed and risk, with a third option, the small senior studio, and questions to ask before you hire.",
  cat="Hiring", date="2026-10-31", svc=("websites", "website design and development"),
  cover=("c-web-design-agency-vs-freelancer", "A freelance web designer working on a laptop"),
  lead="Hiring for a website usually comes down to three choices: a freelancer, a large agency or a small senior studio. Each one fits a different situation.",
  sections=[
("short", "The short answer", """
<p><b>Hire a freelancer</b> for a small, clearly defined job on a tight budget. <b>Hire a large agency</b> when you need many specialists at once: research, content, paid media and development. <b>Hire a small senior studio</b> when you want agency-level design and build quality with one person accountable and a price that fits a startup.</p>
"""),
("table", "Side by side", """
<div class="post-table" role="region" aria-label="Freelancer, agency and studio compared" tabindex="0"><table>
<thead><tr><th></th><th>Freelancer</th><th>Senior studio</th><th>Large agency</th></tr></thead>
<tbody>
<tr><td><b>Typical website cost</b></td><td>$1,000 to $8,000</td><td>$5,000 to $20,000</td><td>$30,000 and up</td></tr>
<tr><td><b>Speed</b></td><td>Fast if available</td><td>Fast, 3 to 6 weeks</td><td>Slower, more meetings</td></tr>
<tr><td><b>Who does the work</b></td><td>One person</td><td>Senior lead does the key work</td><td>Often junior staff</td></tr>
<tr><td><b>Range of skills</b></td><td>Usually one</td><td>Design, build, SEO basics</td><td>Everything</td></tr>
<tr><td><b>Main risk</b></td><td>Disappears or gets overloaded</td><td>Limited capacity</td><td>Cost and handovers</td></tr>
</tbody></table></div>
"""),
("checks", "What to check before you hire anyone", """
<ul>
<li><b>Live work, not only mockups.</b> Ask for links to sites they built that are online today.</li>
<li><b>Verified reviews.</b> Reviews on Upwork, Fiverr or Clutch are harder to fake than quotes on a website.</li>
<li><b>Who does the work.</b> Ask who designs and who builds your site day to day.</li>
<li><b>A written scope.</b> Pages, features, revisions, timeline and price on paper before you start.</li>
<li><b>What happens after launch.</b> Training, support and who owns the files and accounts.</li>
</ul>
[[cta]]
"""),
("us", "Where Sorvel fits", """
<p>Sorvel is a small senior studio. The founder, Mykola Tanasiichuk, has designed and built websites for more than 11 years, with 600+ completed projects and 600+ five-star reviews on Upwork and Fiverr Pro. You get one accountable lead, a fixed price and a site built in Webflow, Framer or WordPress. See <a href="../reviews.html">client reviews</a>.</p>
"""),
('af-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>Freelancers suit small, clear jobs. Large agencies suit big projects with many specialists. A small senior studio gives you agency-level quality, one accountable lead and a startup-friendly price. Whoever you hire, ask for live work, a written scope and ownership of everything.</p></div>
"""),
('af-risk', 'How to reduce the risk with any option', """
<ul>
<li><b>Pay in stages</b> tied to delivered work: design approved, site built, site launched.</li>
<li><b>Get a written scope</b> with pages, features, revisions and timeline.</li>
<li><b>Own your accounts:</b> domain, Webflow or hosting, Figma files, analytics.</li>
<li><b>Ask for a handover:</b> a short training and documentation.</li>
<li><b>Check verified reviews</b> on platforms with real transactions.</li>
</ul>
"""),
('af-when', 'Which to choose by situation', """
<div class="post-table" role="region" aria-label="Choosing by situation" tabindex="0"><table>
<thead><tr><th>Situation</th><th>Best fit</th></tr></thead>
<tbody>
<tr><td>One landing page, copy ready, tight budget</td><td>Freelancer</td></tr>
<tr><td>Startup or growing company, 5 to 20 pages, needs to look established</td><td>Senior studio</td></tr>
<tr><td>Enterprise rebrand with research, content and media</td><td>Large agency</td></tr>
<tr><td>Ongoing design and development every month</td><td>Studio on a monthly plan</td></tr>
</tbody></table></div>
"""),
('af-questions', 'Questions to ask before you hire', """
<p>Ask who does the work, what is included, how revisions work, who owns the files and what happens after launch. The full list is in <a href="../blog/how-to-choose-a-web-design-agency.html">how to choose a web design agency</a>.</p>
"""),
  ],
  faq=[("Is a freelancer cheaper than an agency?", "Usually yes, by half or more. The trade-off is capacity and range of skills, which matters more as the project grows."),
       ("What is a boutique web design studio?", "A small team led by a senior designer or developer who does the key work personally, with agency-level process and a smaller overhead."),
       ("How do I know a web designer is reliable?", "Look for live sites, verified platform reviews, a written scope and clear ownership of files and accounts."),
       ("How much should I budget for a business website?", "For a custom site with a professional team, plan $5,000 to $20,000 depending on pages, CMS and content."),
       ('Can a small studio handle a large site?', 'Yes, for most marketing sites. Very large projects with many workstreams may need a bigger agency.'),
       ('Is it safe to hire remotely?', 'Yes, with a written scope, staged payments, verified reviews and ownership of your accounts.'),
  ],
),
dict(
  slug="framer-vs-wordpress",
  title="Framer vs WordPress in 2026: Which Is Right for You?",
  h1="Framer vs WordPress: which is right for your website",
  card="Speed, design, editing, SEO, plugins and cost: when Framer is the smarter choice and when WordPress still wins.",
  desc="Framer vs WordPress in 2026: SEO, security, speed, design, languages, plugins and cost compared, plus a quick test to pick the right platform for your site.",
  cat="Platforms", date="2026-11-03", svc=("websites", "website design and development"),
  cover=("c-framer-vs-wordpress", "A designer working at a desk with app layout printouts"),
  lead="Framer and WordPress sit at opposite ends: one is a design tool that publishes websites, the other a flexible system that can become almost anything. Here is how to choose.",
  sections=[
("short", "The short answer", """
<p><b>Choose Framer</b> for a modern marketing or launch site where design and motion matter, the content is fairly simple and you want zero maintenance.</p>
<p><b>Choose WordPress</b> when the site needs complex features, a large store, memberships or deep custom logic, and you have someone to maintain it.</p>
"""),
("table", "Framer vs WordPress at a glance", """
<div class="post-table" role="region" aria-label="Framer and WordPress compared" tabindex="0"><table>
<thead><tr><th></th><th>Framer</th><th>WordPress</th></tr></thead>
<tbody>
<tr><td><b>Best for</b></td><td>Startup and launch sites, portfolios</td><td>Complex sites, stores, memberships</td></tr>
<tr><td><b>Design and motion</b></td><td>Excellent, close to Figma</td><td>Depends on theme and developer</td></tr>
<tr><td><b>Maintenance</b></td><td>None, hosting included</td><td>Updates, backups, security</td></tr>
<tr><td><b>Speed</b></td><td>Fast by default</td><td>Varies with plugins and hosting</td></tr>
<tr><td><b>CMS</b></td><td>Simple collections</td><td>Very flexible</td></tr>
<tr><td><b>Plugins</b></td><td>Small set</td><td>Huge ecosystem</td></tr>
<tr><td><b>E-commerce</b></td><td>Not a store platform</td><td>WooCommerce</td></tr>
</tbody></table></div>
"""),
("framer", "When Framer wins", """
<ul>
<li>You need to launch in weeks, not months.</li>
<li>The site is mostly pages, a blog and forms.</li>
<li>Your designer wants to update the site directly.</li>
<li>You never want to think about plugin updates or hosting again.</li>
</ul>
[[cta]]
"""),
("wordpress", "When WordPress wins", """
<ul>
<li>Online store with many products and custom checkout rules.</li>
<li>Memberships, courses, bookings or directories.</li>
<li>Large content libraries with custom fields and logic.</li>
<li>You want full control over code and hosting.</li>
</ul>
<p>If your content is growing fast but you do not need WordPress features, Webflow is often the middle ground. See <a href="../blog/webflow-vs-framer.html">Webflow vs Framer</a> and <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a>.</p>
"""),
('fw-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>Framer wins on speed of launch, design quality and zero maintenance. WordPress wins on functionality: stores, memberships, complex content and thousands of plugins. If you need neither extreme, Webflow is often the middle ground.</p></div>
"""),
('fw-cost', 'Total cost over a year', """
<div class="post-table" role="region" aria-label="Framer and WordPress yearly cost" tabindex="0"><table>
<thead><tr><th></th><th>Framer</th><th>WordPress</th></tr></thead>
<tbody>
<tr><td><b>Build</b></td><td>Often faster, so usually a bit cheaper</td><td>Varies widely with theme and plugins</td></tr>
<tr><td><b>Hosting</b></td><td>Included in the site plan</td><td>Separate, from cheap shared to managed hosting</td></tr>
<tr><td><b>Plugins and licences</b></td><td>Rarely needed</td><td>Often several paid plugins</td></tr>
<tr><td><b>Maintenance</b></td><td>None</td><td>Updates, backups, security, fixes</td></tr>
</tbody></table></div>
<p>WordPress looks cheaper per month, but maintenance time and plugin licences add up. Framer costs more per month and usually less per year for a marketing site.</p>
"""),
('fw-editing', 'Editing day to day', """
<ul>
<li><b>Framer:</b> edit text and images directly on the page, add CMS items such as blog posts in a simple panel. Very easy for designers and marketers.</li>
<li><b>WordPress:</b> the block editor or a page builder. Flexible, but layouts can drift as more people edit, and updates sometimes break things.</li>
</ul>
"""),
('fw-switch', 'Moving from WordPress to Framer', """
<ol>
<li>List the pages and posts that bring traffic and links.</li>
<li>Design the new site in Figma and rebuild it in Framer.</li>
<li>Import blog content into the Framer CMS.</li>
<li>Set up 301 redirects for every changed URL.</li>
<li>Check Search Console for a few weeks after launch.</li>
</ol>
<p>The same checklist as in our <a href="../blog/migrate-wordpress-to-webflow-without-losing-seo.html">WordPress to Webflow guide</a> applies.</p>
"""),
('fw-seo', 'Framer or WordPress for SEO?', """
<p>This is the question we hear most, and the honest answer is that <b>both can rank well</b>. Google does not prefer one platform. It ranks pages that load fast, answer the search and have a clean structure. The difference is in how much work it takes to get there.</p>
<div class="post-table" role="region" aria-label="Framer and WordPress SEO compared" tabindex="0"><table>
<thead><tr><th>SEO task</th><th>Framer</th><th>WordPress</th></tr></thead>
<tbody>
<tr><td><b>Titles and meta descriptions</b></td><td>Built in, per page and per CMS item</td><td>Usually through a plugin such as Yoast or Rank Math</td></tr>
<tr><td><b>Sitemap and robots.txt</b></td><td>Generated automatically</td><td>Generated by core or an SEO plugin</td></tr>
<tr><td><b>301 redirects</b></td><td>Set in site settings</td><td>Plugin or server rules</td></tr>
<tr><td><b>Structured data (schema)</b></td><td>Added as custom code per page</td><td>Plugins generate most of it automatically</td></tr>
<tr><td><b>Page speed</b></td><td>Fast out of the box, served from a CDN</td><td>Depends on hosting, theme, plugins and caching</td></tr>
<tr><td><b>Large content sites</b></td><td>Fine for a normal blog</td><td>More control over taxonomies, archives and filters</td></tr>
</tbody></table></div>
<p><b>Framer is the easier choice</b> for a company site with a blog: speed and clean markup come by default, and there is no plugin stack to slow pages down. <b>WordPress gives more control</b> when SEO depends on thousands of pages, complex categories, faceted filters or programmatic pages.</p>
<div class="post-note"><b>What actually moves rankings</b><p>On either platform, rankings come from useful content, a clear page structure, internal links and links from other sites. The platform only decides how easy the technical part is. A fast Framer page with thin content will not beat a slower WordPress page that answers the question better.</p></div>
"""),
('fw-security', 'Security: is Framer safer than WordPress?', """
<p>For a typical marketing site, <b>Framer carries far less security risk</b>, mostly because there is much less for you to manage.</p>
<ul>
<li><b>Framer</b> is a hosted platform. Framer runs the servers, SSL certificates and updates. There are no plugins or themes on your side to patch, and no admin login on your domain for bots to attack.</li>
<li><b>WordPress</b> core is well maintained, but most real-world problems come from outdated plugins, themes and weak admin passwords. Security depends on regular updates, backups, a good host and often a security plugin.</li>
</ul>
<p>That does not make WordPress unsafe. It means WordPress security is a job someone has to do every month. If nobody on your team owns that job, Framer or Webflow removes the risk instead of managing it.</p>
<p>One thing to weigh on the other side: with Framer your site lives on Framer's platform. You cannot move the code to your own server. WordPress is open source, so you can host it anywhere and take everything with you.</p>
"""),
('fw-speed', 'Speed and Core Web Vitals', """
<p>Framer publishes pre-built pages to a global CDN, compresses images and handles caching for you, so a well-built Framer site usually scores well on Core Web Vitals without extra work. Heavy animations and very large images can still slow it down, so they need the same care as anywhere else.</p>
<p>WordPress can be just as fast, but it takes deliberate choices: good managed hosting, a light theme, few plugins, a caching layer and optimised images. Many slow WordPress sites are slow because plugins were added over the years and never removed.</p>
"""),
('fw-languages', 'Multilingual sites', """
<ul>
<li><b>Framer</b> has built-in localization: you translate pages and CMS items inside the editor, and each language gets its own URL for search engines.</li>
<li><b>WordPress</b> uses plugins such as WPML or Polylang. They are powerful and handle complex setups, but they add another plugin to keep updated and can slow the editor down on big sites.</li>
</ul>
<p>For two to five languages on a company site, Framer is simpler. For many languages with different content per market, WordPress or Webflow give more room.</p>
"""),
('fw-design', 'Design freedom and animations', """
<p>Framer was built by people who make design tools, and it shows. Layouts, hover effects, scroll animations and page transitions are set visually, very close to how a designer works in Figma. What you approve in the design is what goes live.</p>
<p>On WordPress the result depends on the theme or page builder and on the developer. Anything is possible with custom code, but advanced motion takes more development time, and page builders often add extra code that slows the page down.</p>
"""),
('fw-choose', 'A quick way to decide', """
<p>Answer these five questions. If most answers point one way, that is your platform.</p>
<ol>
<li><b>Do you sell many products online?</b> Yes: WordPress with WooCommerce, or Shopify. No: Framer works.</li>
<li><b>Do you need logins, memberships, courses or bookings?</b> Yes: WordPress. No: Framer.</li>
<li><b>Will you publish more than a few hundred articles with complex categories?</b> Yes: WordPress or Webflow. No: Framer is enough.</li>
<li><b>Is there someone to update plugins and watch security every month?</b> No: Framer.</li>
<li><b>Is design and first impression the main goal of the site?</b> Yes: Framer.</li>
</ol>
<p>Still not sure? Send us a short brief and we will tell you which platform fits, even if the answer is the one we do not build on.</p>
"""),
  ],
  faq=[("Is Framer or WordPress better for SEO?", "Both can rank well. Framer is faster to set up correctly and fast by default; WordPress gives more control for very large content sites with complex categories."),
       ("Is a Framer website secure?", "Yes. Framer hosts the site and handles servers, SSL and updates, so there are no plugins or admin logins on your domain to attack. WordPress can be secure too, but it needs regular updates and backups."),
       ("Can I export my Framer site and host it myself?", "No. Framer sites are hosted by Framer. If owning and moving the code matters to you, WordPress or a custom build is the better fit."),
       ("Does Framer support multiple languages?", "Yes. Framer has built-in localization for pages and CMS content, with a separate URL for each language."),
       ("Is Framer good for SEO?", "Yes for most marketing sites: clean pages, fast loading, editable meta tags and sitemaps. Very large content sites get more control on Webflow or WordPress."),
       ("Is Framer cheaper than WordPress?", "Framer has a monthly plan but no maintenance costs. WordPress hosting is cheap, but updates, plugins and fixes add up over a year."),
       ("Can I move from WordPress to Framer?", "Yes. Pages are rebuilt in Framer, blog content is imported and old URLs get 301 redirects to keep rankings."),
       ("Do you build on both?", "Yes. We design in Figma and build in Framer, Webflow or WordPress depending on what the site needs."),
       ('How much does a Framer website cost?', 'Usually $3,000 to $15,000 with a professional team; see our Framer website cost guide for the breakdown.'),
       ('Is WordPress better for large blogs?', 'For very large content libraries with custom logic, yes. For a normal company blog, Framer or Webflow is enough.'),
  ],
),
dict(
  slug="website-redesign-cost",
  title="How Much Does a Website Redesign Cost in 2026? | Sorvel",
  h1="How much a website redesign costs in 2026",
  card="Redesign price ranges, what is included, signs you need one, and how to redesign without losing your search traffic.",
  desc="How much a website redesign costs in 2026: price ranges, what drives the cost, a redesign vs a refresh, timelines and how to keep your SEO during a redesign.",
  cat="Pricing", date="2026-10-31", svc=("websites", "website design and development"),
  cover=("c-website-redesign-cost", "A professional working on a website redesign at her desk"),
  lead="A redesign is a chance to fix what is not working, not just to change colours. What it costs depends on how much has to change underneath.",
  sections=[
("short", "The short answer", """
<p>A professional redesign of a small to mid-size business website usually costs <b>$5,000 to $20,000</b> and takes <b>3 to 8 weeks</b>. With our studio a full redesign and rebuild starts <b>from $4,900</b>. If only the look needs updating, a lighter refresh or a monthly design plan can cost much less.</p>

<p>Planning a hospitality project? Our <a href="../blog/restaurant-website-design.html">restaurant website design guide</a> covers menu editing, reservations and the scope to agree before hiring.</p>
"""),
("types", "Refresh, redesign or rebuild", """
<div class="post-table" role="region" aria-label="Types of website redesign" tabindex="0"><table>
<thead><tr><th>Type</th><th>What changes</th><th>Typical cost</th></tr></thead>
<tbody>
<tr><td><b>Refresh</b></td><td>Visual style, key pages, same platform and structure</td><td>$1,500 to $5,000</td></tr>
<tr><td><b>Redesign</b></td><td>New structure, messaging and design on the same platform</td><td>$5,000 to $15,000</td></tr>
<tr><td><b>Redesign and replatform</b></td><td>New design and a move, for example WordPress to Webflow</td><td>$7,000 to $25,000</td></tr>
</tbody></table></div>
"""),
("signs", "Signs you need a redesign", """
<ul>
<li>Visitors arrive but rarely enquire or sign up.</li>
<li>The site looks older than your product or service.</li>
<li>Your team needs a developer for simple changes.</li>
<li>Pages load slowly on phones or fail Core Web Vitals.</li>
<li>The message no longer matches who you sell to.</li>
</ul>
[[cta]]
"""),
("seo", "How to redesign without losing traffic", """
<ul>
<li>List the pages that bring visits and links before you change anything.</li>
<li>Keep URLs where you can, and 301-redirect every one that changes.</li>
<li>Carry over titles, descriptions and structured data.</li>
<li>Watch Search Console for a few weeks after launch.</li>
</ul>
<p>The full checklist is in <a href="../blog/migrate-wordpress-to-webflow-without-losing-seo.html">how to migrate without losing SEO</a>.</p>
"""),
('rd-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>A redesign costs more when the structure, message or platform changes, and less when only the look changes. Protect your SEO with redirects and kept metadata. Measure the current site first, so you know what the redesign must improve.</p></div>
"""),
('rd-breakdown', 'Where a redesign budget goes', """
<div class="post-table" role="region" aria-label="Redesign cost breakdown" tabindex="0"><table>
<thead><tr><th>Part</th><th>Typical share</th><th>Includes</th></tr></thead>
<tbody>
<tr><td><b>Audit and strategy</b></td><td>10 to 15%</td><td>Analytics review, content audit, goals</td></tr>
<tr><td><b>Structure and messaging</b></td><td>10 to 15%</td><td>Sitemap, page outlines, key messages</td></tr>
<tr><td><b>Design</b></td><td>30 to 35%</td><td>Desktop and mobile in Figma, components</td></tr>
<tr><td><b>Build</b></td><td>25 to 35%</td><td>Pages, CMS, integrations</td></tr>
<tr><td><b>SEO protection and launch</b></td><td>5 to 10%</td><td>Redirects, metadata, QA, monitoring</td></tr>
</tbody></table></div>
"""),
('rd-process', 'How a redesign runs', """
<ol>
<li><b>Audit:</b> what works today, what does not, and which pages bring traffic.</li>
<li><b>Plan:</b> structure, messaging and the scope, with a fixed price.</li>
<li><b>Design:</b> key pages first, then the rest on the same components.</li>
<li><b>Build:</b> on the same platform or a new one.</li>
<li><b>Launch:</b> redirects, checks and a few weeks of monitoring.</li>
</ol>
"""),
('rd-measure', 'How to measure success', """
<ul>
<li>Conversion rate on key pages: demo requests, inquiries, sales.</li>
<li>Organic traffic and rankings before and after.</li>
<li>Page speed and Core Web Vitals.</li>
<li>Time your team spends on updates.</li>
</ul>
"""),
  ],
  faq=[("How long does a website redesign take?", "Usually 3 to 8 weeks, depending on the number of layouts, content readiness and whether the platform changes."),
       ("Will a redesign hurt my SEO?", "Not if URLs are kept or redirected, metadata is carried over and indexing is checked after launch."),
       ("Should I redesign or just refresh?", "Refresh if the structure and message still work. Redesign if visitors do not convert or the site no longer fits the business."),
       ("Can you redesign my site on the same platform?", "Yes. We redesign on Webflow, Framer or WordPress, or move you to a better fit if it makes sense."),
       ('Should we redesign and change platform at the same time?', 'Often yes, as it saves building twice. Plan SEO carefully if URLs change.'),
       ('Can we redesign in stages?', 'Yes. Start with the homepage and key landing pages, then the rest on the same design system.'),
  ],
),
dict(
  slug="website-design-for-ai-startups",
  title="Website Design for AI Startups: What Converts in 2026",
  h1="Website design for AI startups: what actually works in 2026",
  card="How AI startups explain the product, show it working and earn trust on the website, with page structure, costs and timelines.",
  desc="Website design for AI startups: explain the product in seconds, show it working, answer trust questions, pages you need, platform and costs.",
  cat="Niches", date="2026-11-01", svc=("saas-website-design", "SaaS website design"),
  cover=("c-website-design-for-ai-startups", "A developer working with two monitors in a startup office"),
  lead="Every AI startup says it saves time with AI. Buyers have heard it hundreds of times. The websites that convert make the product concrete in the first few seconds and answer the trust questions before anyone asks. Here is how to do that.",
  sections=[
("ai-short", "The short answer", """
<p>A strong AI startup website does three things: it names the job your product does in plain words, it shows the product doing that job with real screens or a short demo, and it answers questions about data, accuracy and security on the page.</p>
<p>With our studio an AI startup website starts <b>from $4,900</b> and takes <b>3 to 6 weeks</b>. A single launch or waitlist page starts <b>from $2,400</b> and takes 1 to 2 weeks.</p>
<div class="post-note"><b>Key takeaways</b><p>Lead with the outcome, not the model. Show a real input becoming a real output. Give security and data handling their own section. Pick Framer for a fast launch and Webflow when you will publish a lot.</p></div>
<p>Want AI assistants to recommend you? Read <a href="../blog/get-cited-by-chatgpt.html">how to get your website cited by ChatGPT</a>.</p>
"""),
("ai-message", "Lead with the job, not the technology", """
<p>Visitors decide in a few seconds whether a site is for them. "AI-powered platform" tells them nothing. A headline that names the job and the audience does:</p>
<div class="post-table" role="region" aria-label="AI startup headline examples" tabindex="0"><table>
<thead><tr><th>Vague</th><th>Clear</th></tr></thead>
<tbody>
<tr><td>AI-powered customer experience platform</td><td>Answer support tickets in seconds, in your brand's voice</td></tr>
<tr><td>Next-generation AI for finance teams</td><td>Close the books three days faster with automatic reconciliation</td></tr>
<tr><td>Revolutionary AI assistant</td><td>Find the subscriptions you forgot you pay for</td></tr>
</tbody></table></div>
<p>Then support the headline with one line on how it works and one clear action: start a trial, book a demo or join the waitlist.</p>
"""),
("ai-show", "Show the product working", """
<p>AI products are hard to picture, so visitors trust what they can see. The strongest options, in order:</p>
<ol>
<li><b>A short looping demo</b> of an input turning into an output: a document into a summary, a question into an answer.</li>
<li><b>Real interface screens</b>, cropped to the part that matters, with short captions.</li>
<li><b>Before and after</b> examples that show the result, not the process.</li>
</ol>
<p>Avoid glowing brains, robots and abstract particles. They say "AI" without saying what your AI does. On the Skyli pre-launch site we showed a live subscription list with the monthly total and a "Skyli suggests" card, so the value was visible before anyone read a word.</p>
[[cta]]
"""),
("ai-trust", "Answer trust questions on the page", """
<p>Buyers of AI products worry about data, accuracy and control. Answer those concerns openly:</p>
<ul>
<li><b>Data:</b> where it goes, how long it is kept and whether it trains the model.</li>
<li><b>Security and compliance:</b> SOC 2, GDPR or ISO, if you have them, with a link to details.</li>
<li><b>Accuracy:</b> how the output is checked and how a human stays in control.</li>
<li><b>Integrations:</b> the tools the buyer already uses, shown as logos.</li>
</ul>
<p>A dedicated "Security" or "How it works" section often does more for demo requests than another feature grid. For German-speaking buyers we placed GDPR compliance and local partnership right under the hero of an AI agency site, because that is the first question they ask.</p>
"""),
("ai-pages", "Pages an AI startup website needs", """
<div class="post-table" role="region" aria-label="AI startup website pages" tabindex="0"><table>
<thead><tr><th>Page</th><th>Purpose</th><th>When</th></tr></thead>
<tbody>
<tr><td><b>Home</b></td><td>The job, the proof, one action</td><td>Always</td></tr>
<tr><td><b>Product or How it works</b></td><td>Show the workflow step by step</td><td>Always</td></tr>
<tr><td><b>Use cases</b></td><td>One page per audience or job</td><td>Once you sell to more than one segment</td></tr>
<tr><td><b>Pricing</b></td><td>Plans or "talk to us" with clear starting points</td><td>When you charge</td></tr>
<tr><td><b>Security</b></td><td>Data handling and compliance</td><td>Selling to companies</td></tr>
<tr><td><b>Changelog and blog</b></td><td>Show momentum, bring search traffic</td><td>After launch</td></tr>
</tbody></table></div>
"""),
("ai-stage", "What to build at each stage", """
<ul>
<li><b>Pre-launch:</b> one landing page with the problem, a preview of the product and a waitlist. Fast and cheap to change.</li>
<li><b>Seed:</b> 5 to 8 pages (often next to a <a href="../blog/pitch-deck-design-cost.html">pitch deck</a>): home, product, use cases, pricing, about, contact, blog.</li>
<li><b>Series A and later:</b> a CMS for use cases, integrations, customer stories and a changelog, built so marketing can publish without developers.</li>
</ul>
"""),
("ai-platform", "Webflow or Framer for an AI startup", """
<p>Pre-seed and seed teams with a handful of pages usually launch faster on Framer, and it handles motion-rich product scenes well. Teams that publish a changelog, docs links, integrations or a blog are better served by Webflow's CMS. See <a href="../blog/webflow-vs-framer.html">Webflow vs Framer</a> and <a href="../blog/framer-website-cost.html">what a Framer website costs</a>.</p>
"""),
("ai-mistakes", "Common mistakes", """
<ul>
<li>Leading with the model or the tech stack instead of the outcome.</li>
<li>Abstract AI visuals instead of the real product.</li>
<li>No answer to "what happens to my data?"</li>
<li>Five different calls to action on the homepage.</li>
<li>Claims like "10x productivity" with nothing behind them.</li>
</ul>
"""),
  ],
  faq=[("How long does an AI startup website take?", "Usually 3 to 6 weeks for 5 to 10 pages, or 1 to 2 weeks for a single launch page."),
       ("How much does an AI startup website cost?", "With a professional team usually $5,000 to $20,000; with our studio from $4,900, or from $2,400 for one page."),
       ("Should an AI startup use a template?", "Before product-market fit a template can be enough. Once you raise or sell to larger companies, a custom site that shows your real product usually converts better."),
       ("How do we show the product before it is finished?", "With designed product scenes based on your real flows. They can be updated as the product changes."),
       ("Do you design product UI as well?", "Yes. We design the product interface in Figma, so the website and the app look like one product."),
       ("Can the site be in several languages?", "Yes, in Webflow or Framer, with layouts checked for each language."),
  ],
),
dict(
  slug="b2b-website-design",
  title="B2B Website Design: Build a Site That Brings Leads (2026)",
  h1="B2B website design: how to build a site that generates leads",
  card="What B2B buyers look for, the pages every B2B site needs, proof that works and lead capture that turns visits into qualified leads.",
  desc="B2B website design guide: how buyers decide, the pages and proof you need, lead capture that works, platform choice, costs and timelines.",
  cat="Niches", date="2026-11-01", svc=("websites", "website design and development"),
  cover=("c-b2b-website-design", "A professional working at a computer in a busy office"),
  lead="B2B buyers rarely buy on their first visit. They come back several times, often with colleagues, and each time the website has to answer a different question. A good B2B site is built for that whole journey, not just the first impression.",
  sections=[
("b2b-short", "The short answer", """
<p>A B2B website that generates leads makes clear who you help and with what, proves it with case studies and named clients, and gives every type of visitor a next step, from a guide to download to a quote request.</p>
<p>A professional B2B website usually costs <b>$5,000 to $20,000</b> and takes <b>4 to 8 weeks</b>. With our studio it starts <b>from $4,900</b>.</p>
<div class="post-note"><b>Key takeaways</b><p>Write for the buying committee, not one person. Make proof specific. Offer two kinds of action: one for buyers who are ready and one for those still researching. Connect every form to your CRM.</p></div>
"""),
("b2b-buyers", "How B2B buyers actually decide", """
<p>A typical B2B purchase involves several people: a user who feels the problem, a manager who owns the budget and often someone from finance, IT or legal. Each of them visits your site with a different question:</p>
<div class="post-table" role="region" aria-label="B2B buyer questions" tabindex="0"><table>
<thead><tr><th>Who</th><th>Their question</th><th>Page that answers it</th></tr></thead>
<tbody>
<tr><td><b>User</b></td><td>Will this make my job easier?</td><td>Product and use cases</td></tr>
<tr><td><b>Manager</b></td><td>Will it pay off, and who else uses it?</td><td>Case studies, pricing</td></tr>
<tr><td><b>Finance or procurement</b></td><td>What does it cost and what are the terms?</td><td>Pricing, how we work</td></tr>
<tr><td><b>IT or legal</b></td><td>Is it secure and compliant?</td><td>Security, FAQ</td></tr>
</tbody></table></div>
"""),
("b2b-pages", "Pages every B2B website needs", """
<div class="post-table" role="region" aria-label="B2B website pages" tabindex="0"><table>
<thead><tr><th>Page</th><th>The question it answers</th></tr></thead>
<tbody>
<tr><td><b>Home</b></td><td>Is this for a company like mine?</td></tr>
<tr><td><b>Solutions or industries</b></td><td>Do they understand my situation?</td></tr>
<tr><td><b>Case studies</b></td><td>Have they done this before?</td></tr>
<tr><td><b>Pricing or how we work</b></td><td>What will it cost and what happens next?</td></tr>
<tr><td><b>About</b></td><td>Who will I actually work with?</td></tr>
<tr><td><b>Contact</b></td><td>How do I start with the least effort?</td></tr>
</tbody></table></div>
<p>On a recruitment firm's site we led with the firm's hiring numbers and gave founders and engineers separate paths through the same site, because they arrive with completely different goals.</p>
"""),
("b2b-message", "Messaging that works for B2B", """
<ul>
<li><b>Name the customer.</b> "For logistics companies with 50 to 500 drivers" beats "for businesses of all sizes".</li>
<li><b>Name the outcome.</b> Fewer violations, faster hiring, lower cost per lead.</li>
<li><b>Use their words.</b> The terms your buyers use in sales calls, not internal jargon.</li>
<li><b>Show, then tell.</b> A product screen or a process diagram before the paragraph.</li>
</ul>
[[cta]]
"""),
("b2b-proof", "Proof beats promises", """
<ul>
<li><b>Case studies with specifics:</b> the problem, what was done and what changed.</li>
<li><b>Named logos and quotes</b> from real people with their role and company.</li>
<li><b>Numbers you can stand behind,</b> such as clients served, years in business or response time.</li>
<li><b>Certifications and partners</b> that matter in your industry.</li>
</ul>
<p>Generic testimonials like "Great team, highly recommended" do little. A quote that mentions a specific result or moment is far more convincing.</p>
"""),
("b2b-leads", "Lead capture that works", """
<ul>
<li><b>A short contact form:</b> name, email, company and one question. Every extra field costs leads.</li>
<li><b>A softer option</b> for early researchers: a guide, checklist or pricing sheet.</li>
<li><b>A clear response time,</b> for example "reply within one business day".</li>
<li><b>CRM integration,</b> so no lead sits unseen in an inbox.</li>
<li><b>Analytics on every form,</b> so you know which pages bring qualified leads.</li>
</ul>
"""),
("b2b-platform", "Which platform for a B2B website", """
<p>Webflow is a strong default for marketing teams that publish case studies and articles often and want to edit without developers. WordPress fits when you need complex functionality or many integrations. For a fast, smaller site, Framer works well. See <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a>.</p>
"""),
("b2b-mistakes", "Common B2B website mistakes", """
<ul>
<li>A homepage that talks about the company instead of the customer.</li>
<li>No case studies, or case studies with no details.</li>
<li>Only one call to action: "Book a demo", with nothing for early researchers.</li>
<li>Forms that ask for budget, company size and phone before saying hello.</li>
<li>No clear prices or starting points, so buyers go to a competitor that has them.</li>
</ul>
"""),
  ],
  faq=[("How many pages does a B2B website need?", "Most start with 6 to 12 pages and grow through case studies, industry pages and articles."),
       ("How much does a B2B website cost?", "Usually $5,000 to $20,000 with a professional team; with our studio from $4,900."),
       ("Which platform is best for a B2B website?", "Webflow is a strong default for marketing teams; WordPress fits complex functionality."),
       ("How long does a B2B website take?", "Usually 4 to 8 weeks, depending on the number of layouts and content readiness."),
       ("Should we show prices on a B2B website?", "Starting prices or ranges help qualify leads and build trust, even if final pricing is custom."),
       ("Can you connect forms to our CRM?", "Yes: HubSpot, Salesforce, Pipedrive and most email tools."),
  ],
),
dict(
  slug="law-firm-website-design",
  title="Law Firm Website Design in 2026: What Clients Look For",
  h1="Law firm website design: what clients look for before they call",
  card="Trust signals, practice area pages, call-first design, local SEO and costs for law firm websites that turn visitors into consultations.",
  desc="Law firm website design: the trust signals clients look for, practice area pages, call-first mobile design, local SEO and what it costs.",
  cat="Niches", date="2026-11-01", svc=("websites", "website design and development"),
  cover=("c-law-firm-website-design", "A lawyer on the phone working on a laptop"),
  lead="People looking for a lawyer are often stressed and in a hurry. They compare a few firms on their phone and call the one that feels most trustworthy and easiest to reach. A good law firm website is built for exactly that moment.",
  sections=[
("law-short", "The short answer", """
<p>A law firm website that brings in consultations shows who you help and where, proves experience early, and puts a way to call or book on every screen, especially on mobile. Practice area pages and local SEO bring most of the search traffic.</p>
<p>A custom law firm website usually costs <b>$5,000 to $20,000</b>. With our studio it starts <b>from $4,900</b>, and a single call-first landing page for ads starts <b>from $2,400</b>.</p>
<div class="post-note"><b>Key takeaways</b><p>Calm the visitor, then make calling easy. Give every practice area its own page. Show real attorneys and real credentials. Design for phones first, because that is where most legal searches happen.</p></div>
"""),
("law-trust", "Trust signals clients look for", """
<ul>
<li><b>Real photos of the attorneys</b> with bar admissions, years of practice and education.</li>
<li><b>Results and reviews,</b> presented within the advertising rules of your bar.</li>
<li><b>Languages spoken,</b> if you serve more than one community.</li>
<li><b>Clear, calm language.</b> No legal jargon in the headlines.</li>
<li><b>Free consultation details:</b> how it works, how long it takes and that it is confidential.</li>
</ul>
"""),
("law-pages", "Practice area pages: the backbone of the site", """
<p>Each practice area deserves its own page. These pages rank for searches like "DUI lawyer in Houston" and give visitors confidence that you handle their exact situation. A strong practice area page includes:</p>
<ol>
<li>What the area covers, in plain words.</li>
<li>Typical situations clients come with.</li>
<li>How the process works and what happens next.</li>
<li>Relevant results or experience.</li>
<li>An FAQ with the questions clients ask on the first call.</li>
<li>A call or booking button, repeated.</li>
</ol>
[[cta]]
"""),
("law-mobile", "Call-first design on mobile", """
<p>Most people search for a lawyer on their phone, often in a stressful moment. A sticky call button, click-to-call numbers and a short contact form matter more than any animation. For a Houston criminal defense firm we designed a bilingual landing page with proof above the fold and a way to call from every single section, built in Webflow.</p>
"""),
("law-bilingual", "Bilingual and multilingual law firm sites", """
<p>If you serve Spanish-speaking or other communities, a real second-language version, not an automatic translation widget, builds far more trust. Plan for a language switcher, translated practice pages and staff who answer in that language. Medical and dental practices have similar needs; see our <a href="../blog/dental-website-design.html">dental website design guide</a>.</p>
"""),
("law-seo", "Local SEO for law firms", """
<ul>
<li>A Google Business Profile with the same name, address and phone as the website.</li>
<li>Practice area pages that mention the city or region you serve.</li>
<li>Reviews on Google and legal directories.</li>
<li>Structured data for your firm, attorneys and locations.</li>
<li>Helpful articles that answer common legal questions in your area.</li>
</ul>
"""),
("law-pages-list", "Pages a law firm website needs", """
<div class="post-table" role="region" aria-label="Law firm website pages" tabindex="0"><table>
<thead><tr><th>Page</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td><b>Home</b></td><td>Who you help, where, and how to reach you now</td></tr>
<tr><td><b>Practice areas</b></td><td>One page per area, for search and trust</td></tr>
<tr><td><b>Attorneys</b></td><td>Real people, credentials and experience</td></tr>
<tr><td><b>Results and reviews</b></td><td>Proof, within your bar's rules</td></tr>
<tr><td><b>Contact or free consultation</b></td><td>Short form, phone, map, hours</td></tr>
<tr><td><b>Blog or FAQ</b></td><td>Answers to common questions, for search traffic</td></tr>
</tbody></table></div>
"""),
("law-mistakes", "Common law firm website mistakes", """
<ul>
<li>Stock photos of gavels and handshakes instead of the real team.</li>
<li>One "Services" page for every practice area.</li>
<li>Phone numbers that are not clickable on mobile.</li>
<li>Long contact forms that ask for the whole story up front.</li>
<li>Slow pages, which hurt both rankings and patience.</li>
</ul>
"""),
  ],
  faq=[("How much does a law firm website cost?", "A custom site with a professional team usually costs $5,000 to $20,000; with our studio from $4,900, or from $2,400 for one landing page."),
       ("Which platform is best for a law firm?", "Webflow or WordPress. Both handle practice area pages, blogs and local SEO well."),
       ("How long does a law firm website take?", "Usually 4 to 6 weeks, depending on the number of practice areas and content."),
       ("Can the site be bilingual?", "Yes. We design and build sites in two or more languages."),
       ("Can you build a landing page for Google Ads?", "Yes. A call-first landing page for one practice area is often the fastest way to get calls from ads."),
       ("Do you write the legal content?", "We structure and design the pages. Legal content should come from or be reviewed by your attorneys."),
  ],
),
dict(
  slug="travel-website-design",
  title="Travel and Tourism Website Design: 2026 Guide | Sorvel",
  h1="Travel and tourism website design: a practical guide",
  card="How destination and tour websites inspire visitors, help them plan and turn interest into bookings and inquiries, with structure, platform and costs.",
  desc="Travel website design guide: experience finders, itineraries, booking and inquiry flows, mobile planning, platform choice and typical costs.",
  cat="Niches", date="2026-11-01", svc=("websites", "website design and development"),
  cover=("c-travel-website-design", "A person browsing a travel agency website on a laptop"),
  lead="Travel websites sell a feeling first and a plan second. The best ones move visitors from 'that looks amazing' to 'send me a quote' without friction. Here is how to design that journey for a destination, a tour operator or a travel brand.",
  sections=[
("tr-short", "The short answer", """
<p>A travel or tourism website needs big, honest imagery, a quick way to find the right experience, ready-made itineraries or tours with dates and prices, and a short inquiry or booking form. Most visitors plan on a phone, so mobile comes first.</p>
<p>A custom travel website usually costs <b>$5,000 to $20,000</b> with a professional team. With our studio it starts <b>from $4,900</b>.</p>
<div class="post-note"><b>Key takeaways</b><p>Inspire, then help people plan. Show dates, duration and price on every tour. Keep the inquiry form short. Use real photos of the place, and design for phones first.</p></div>
<p>Running holiday homes or villas? Our guide to <a href="../blog/vacation-rental-website-design.html">vacation rental websites with direct booking</a> covers booking engines and calendar sync.</p>
"""),
("tr-flow", "From inspiration to inquiry", """
<ol>
<li><b>Inspire:</b> a strong hero with a real photo or video, the place's story and a few key facts.</li>
<li><b>Explore:</b> filters by interest, such as diving, culture, family, adventure or wellness.</li>
<li><b>Plan:</b> itineraries or tours with duration, level, season and price.</li>
<li><b>Act:</b> a short inquiry or booking form with a clear reply time.</li>
</ol>
<p>For Visit Pemba, the travel guide to Pemba Island in Zanzibar, we built exactly this path: an aerial hero with four island facts, arched story cards inspired by Swahili doorways, an experience finder by interest and ready-made itineraries leading to a trip inquiry. It was designed in Figma and built in WordPress.</p>
"""),
("tr-pages", "Pages a travel website needs", """
<div class="post-table" role="region" aria-label="Travel website pages" tabindex="0"><table>
<thead><tr><th>Page</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td><b>Home</b></td><td>Inspire and route visitors to experiences</td></tr>
<tr><td><b>Experiences or tours</b></td><td>Browse and filter by interest</td></tr>
<tr><td><b>Itineraries</b></td><td>Ready-made trips with duration and price</td></tr>
<tr><td><b>Stay and eat</b></td><td>Accommodation and food options</td></tr>
<tr><td><b>Travel info</b></td><td>Best time to visit, how to get there, practical tips</td></tr>
<tr><td><b>Plan your trip</b></td><td>Inquiry or booking form</td></tr>
</tbody></table></div>
[[cta]]
"""),
("tr-details", "Details that build confidence", """
<ul>
<li>Best time to visit and what each season is like.</li>
<li>How to get there, with travel times.</li>
<li>Named reviews with the trip and date.</li>
<li>Clear cancellation and payment terms.</li>
<li>Responsible travel and local partners, if they matter to your audience.</li>
</ul>
"""),
("tr-booking", "Booking or inquiry?", """
<div class="post-table" role="region" aria-label="Booking vs inquiry" tabindex="0"><table>
<thead><tr><th></th><th>Online booking</th><th>Inquiry form</th></tr></thead>
<tbody>
<tr><td><b>Best for</b></td><td>Fixed-date tours, day trips, activities</td><td>Tailor-made trips, groups, premium travel</td></tr>
<tr><td><b>Setup</b></td><td>Booking system integration</td><td>Simple form connected to email or CRM</td></tr>
<tr><td><b>Conversion</b></td><td>Instant, but needs exact availability</td><td>Starts a conversation, higher value per lead</td></tr>
</tbody></table></div>
"""),
("tr-mobile", "Design for planning on a phone", """
<p>Travellers browse on their phones, often in short sessions. Use large images that load fast, swipeable cards for tours, sticky "Plan your trip" buttons and forms with as few fields as possible. Save details like dates and group size for a second step.</p>
"""),
("tr-platform", "Which platform", """
<p>WordPress suits content-rich destination sites with many pages, tours and booking plugins. Webflow suits design-led tour operators that want an easy CMS without plugin maintenance. Framer works for smaller, highly visual brands. See <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a>.</p>
"""),
("tr-mistakes", "Common travel website mistakes", """
<ul>
<li>Stock beach photos that could be anywhere.</li>
<li>Tours without dates, duration or price.</li>
<li>Long inquiry forms on mobile.</li>
<li>Heavy images that make pages slow on mobile networks.</li>
<li>No practical information, so visitors leave to find it elsewhere.</li>
</ul>
"""),
  ],
  faq=[("How much does a travel website cost?", "A custom design and build usually costs $5,000 to $20,000 with a professional team; with our studio from $4,900."),
       ("How long does a travel website take?", "Usually 4 to 8 weeks, depending on the number of tours, pages and integrations."),
       ("Can you add online booking?", "Yes, through booking integrations or a simple inquiry flow, depending on how you sell trips."),
       ("Should a tour operator show prices?", "Yes. Starting prices help visitors self-qualify and increase inquiries from the right travellers."),
       ("Can the site be multilingual?", "Yes, with real translated pages rather than an automatic widget."),
       ("Do you design for mobile first?", "Yes. Every page is designed for phones in Figma, not squeezed afterwards."),
  ],
),
dict(
  slug="landing-page-cost",
  title="How Much Does a Landing Page Cost in 2026? | Sorvel",
  h1="How much a landing page costs in 2026",
  card="Price ranges for landing pages from templates to studios, a line-by-line cost breakdown, hidden costs and how to get a fixed quote.",
  desc="Landing page cost in 2026: prices from DIY to studios, a breakdown by task, hidden costs, timelines and how to get a fixed quote.",
  cat="Pricing", date="2026-11-03", svc=("websites", "website design and development"),
  cover=("c-landing-page-cost", "An entrepreneur reviewing charts on a desktop computer"),
  lead="A landing page has one job: turn a specific visitor into a lead, a sign-up or a sale. What you pay depends on how much strategy, design, building and testing goes into that one job. Here is the full picture, with real numbers.",
  sections=[
("short", "The short answer", """
<p>A professionally designed and built landing page usually costs <b>$1,500 to $6,000</b> in 2026. A template you set up yourself can cost almost nothing, and a page from a conversion agency with ongoing testing can cost <b>$5,000 or more every month</b>.</p>
<p>With our studio a landing page starts <b>from $2,400</b>, each extra page on the same design <b>from $600</b>, and it is usually live in <b>1 to 2 weeks</b>.</p>
<div class="post-note"><b>Key takeaways</b><p>You pay for strategy and conversion work, not for the number of sections. A cheap page that does not convert is the most expensive option once you add up ad spend. Always ask what is included: copy, integrations, tracking and revisions.</p></div>
"""),
("table", "Landing page price ranges in 2026", """
<div class="post-table" role="region" aria-label="Landing page price ranges" tabindex="0"><table>
<thead><tr><th>Option</th><th>Typical cost</th><th>Time</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><b>Template or page builder, yourself</b></td><td>$0 to $300 plus your time</td><td>1 to 5 days</td><td>Quick tests, very small budgets</td></tr>
<tr><td><b>Freelancer</b></td><td>$500 to $3,000</td><td>1 to 3 weeks</td><td>Simple campaigns with ready copy</td></tr>
<tr><td><b>Senior studio</b></td><td>$2,400 to $6,000</td><td>1 to 2 weeks</td><td>Paid traffic, launches, lead generation</td></tr>
<tr><td><b>CRO agency with testing</b></td><td>$5,000+ per month</td><td>Ongoing</td><td>High ad spend, constant experiments</td></tr>
</tbody></table></div>
<p>The ranges overlap because "landing page" means very different things. A one-screen waitlist page and a long sales page for a $10,000 service are both landing pages, but the second needs far more thinking, writing and proof.</p>
"""),
("breakdown", "Where the money goes: a cost breakdown", """
<p>For a typical studio landing page, the budget is roughly split like this:</p>
<div class="post-table" role="region" aria-label="Landing page cost breakdown" tabindex="0"><table>
<thead><tr><th>Task</th><th>Share of budget</th><th>What it covers</th></tr></thead>
<tbody>
<tr><td><b>Strategy and structure</b></td><td>15 to 20%</td><td>Audience, offer, objections, section order, the one action</td></tr>
<tr><td><b>Copy and messaging</b></td><td>10 to 20%</td><td>Headline, proof points, calls to action (if not supplied)</td></tr>
<tr><td><b>Design</b></td><td>30 to 35%</td><td>Desktop and mobile layouts in Figma, visuals, product scenes</td></tr>
<tr><td><b>Build</b></td><td>25 to 30%</td><td>Webflow, Framer or WordPress, responsive, fast, editable</td></tr>
<tr><td><b>Integrations and QA</b></td><td>5 to 10%</td><td>Forms, CRM, analytics, ad pixels, testing on devices</td></tr>
</tbody></table></div>
<p>When a quote is much lower than the market, one of these lines is usually missing. Most often it is strategy and QA, which are exactly the parts that decide whether the page converts and whether your tracking works.</p>
"""),
("drivers", "What moves the price up or down", """
<ul>
<li><b>Copy.</b> Ready, tested copy keeps the price down. Writing from scratch adds time, especially for complex B2B offers.</li>
<li><b>Length and proof.</b> A short page for a free trial needs less than a long page that sells a high-ticket service with case studies, pricing and FAQ.</li>
<li><b>Custom visuals.</b> Product scenes, illustrations and motion take longer than photography and simple layouts.</li>
<li><b>Integrations.</b> HubSpot, Salesforce, booking tools, payment links and event tracking each add setup and testing.</li>
<li><b>Variants.</b> Different pages for each ad campaign or audience are cheaper when they share one design system.</li>
<li><b>Languages.</b> A second language means a second round of layout checks, not only translation.</li>
<li><b>Platform.</b> Framer and Webflow are usually faster to build than a custom WordPress theme.</li>
</ul>
[[cta]]
"""),
("hidden", "Hidden costs to plan for", """
<ul>
<li><b>Platform plan.</b> Webflow and Framer charge a monthly site plan. Check their current pricing pages.</li>
<li><b>Tools.</b> Form tools, schedulers, CRM seats and analytics can add a small monthly cost.</li>
<li><b>Ad spend.</b> The page is only half of a campaign. A page that converts at 4% instead of 2% halves your cost per lead.</li>
<li><b>Changes after launch.</b> New offers and tests are easier if the page is built on reusable components your team can edit.</li>
</ul>
"""),
("roi", "How to judge if a landing page is worth it", """
<p>Work backwards from your numbers. If you spend $3,000 a month on ads and the page converts at 2%, moving it to 3% gives you 50% more leads for the same budget. For most businesses running paid traffic, a well-built page pays for itself within the first one or two months.</p>
<p>If you have no traffic plan yet, start smaller: one strong page, a clear offer and basic tracking. Then improve it with real data instead of guessing.</p>
"""),
("process", "How a landing page project runs", """
<ol>
<li><b>Brief.</b> You share the offer, audience, traffic source and examples you like.</li>
<li><b>Structure.</b> A section-by-section outline, agreed before design starts.</li>
<li><b>Design.</b> Desktop and mobile layouts in Figma, with one round of feedback built in.</li>
<li><b>Build.</b> The page goes live in Webflow, Framer or WordPress with forms and tracking connected.</li>
<li><b>Launch and check.</b> Speed, forms, pixels and mobile tested before traffic arrives.</li>
</ol>
<p>A page built this way is a good base for A/B tests later. See our <a href="../services/landing-pages.html">landing pages service</a>.</p>
"""),
("checklist", "Checklist before you ask for quotes", """
<ul>
<li>What is the single action you want visitors to take?</li>
<li>Where will traffic come from: ads, email, social or search?</li>
<li>Do you have copy, or do you need it written?</li>
<li>Which tools must the form connect to?</li>
<li>Two or three landing pages you like, and why.</li>
<li>Your budget range and launch date.</li>
</ul>
<p>Need a starting point? Use our <a href="../blog/website-brief-template.html">website brief template</a>.</p>
"""),
("mistakes", "Common mistakes that waste budget", """
<ul>
<li>Sending ad traffic to the homepage instead of a page built for that offer.</li>
<li>Several competing calls to action on one page.</li>
<li>A desktop-only design when most ad clicks come from phones.</li>
<li>No conversion tracking, so nobody knows what works.</li>
<li>Choosing the cheapest quote and rebuilding the page three months later.</li>
</ul>
"""),
("rates", "Hourly rates vs a fixed price", """
<p>Many people search for landing page setup rates, because some designers quote by the hour. Typical rates in 2026 look like this:</p>
<div class="post-table" role="region" aria-label="Hourly rates for landing page work" tabindex="0"><table>
<thead><tr><th>Who</th><th>Typical hourly rate</th><th>Hours for one landing page</th></tr></thead>
<tbody>
<tr><td><b>Junior freelancer</b></td><td>$20 to $50</td><td>15 to 40</td></tr>
<tr><td><b>Senior freelancer</b></td><td>$50 to $120</td><td>20 to 40</td></tr>
<tr><td><b>Studio or agency</b></td><td>$90 to $200</td><td>25 to 60, including strategy and QA</td></tr>
</tbody></table></div>
<p>Hourly pricing looks flexible, but the final bill is hard to predict, and every round of changes adds hours. A <b>fixed price</b> agreed after the brief is easier to plan: you know the total, the scope and the timeline before work starts. That is how we quote every landing page.</p>
"""),
("setup", "What a landing page setup includes", """
<p>The design is only part of the job. A page that is ready for traffic also needs a technical setup. Check that your quote covers it:</p>
<ul>
<li><b>Domain or subdomain</b> connected, with SSL.</li>
<li><b>Hosting</b> on the platform plan, Webflow, Framer or WordPress.</li>
<li><b>Form</b> connected to your CRM, email tool or booking calendar.</li>
<li><b>Analytics and conversion tracking</b>: Google Analytics, Google Ads or Meta pixel, and events on every button that matters.</li>
<li><b>SEO basics</b>: title, description, social sharing image and a clean URL.</li>
<li><b>Speed and mobile checks</b> before launch, because most ad clicks come from phones.</li>
<li><b>Cookie banner</b> if you run ads to visitors in the EU or the UK.</li>
</ul>
<p>Setup on its own usually takes <b>half a day to two days</b>, so it adds a few hundred dollars when it is quoted separately. Ours is included in the price.</p>
"""),
("bytype", "Landing page cost by type", """
<div class="post-table" role="region" aria-label="Landing page cost by type" tabindex="0"><table>
<thead><tr><th>Type of page</th><th>Typical cost with a professional team</th><th>What makes it cost more</th></tr></thead>
<tbody>
<tr><td><b>Lead generation for a service</b></td><td>$1,500 to $4,000</td><td>Several forms, booking, CRM routing</td></tr>
<tr><td><b>SaaS sign-up or demo page</b></td><td>$2,500 to $6,000</td><td>Product visuals, pricing table, integrations</td></tr>
<tr><td><b>Product launch or waitlist</b></td><td>$2,000 to $5,000</td><td>Animation, video, referral mechanics</td></tr>
<tr><td><b>Event or webinar</b></td><td>$1,000 to $3,000</td><td>Registration tools, reusable templates</td></tr>
<tr><td><b>E-commerce product page</b></td><td>$1,500 to $5,000</td><td>Checkout, reviews, upsells, store integration</td></tr>
</tbody></table></div>
<p>If you plan several campaigns, ask for a reusable template. The first page costs more, and every next page on the same system costs a fraction of it.</p>
"""),
("diy", "Should you build it yourself?", """
<p>A template is fine to test an idea for a week. It stops being cheap when real ad money goes to it. If you spend $2,000 a month on ads and a better page lifts conversion from 2% to 3%, you get <b>50% more leads</b> for the same spend. Over a few months that pays for a professional page many times over.</p>
<p>Build it yourself when the budget is very small, the offer is still changing every week, or you only need a page for a short test. Hire help when the page carries real traffic, the brand matters or you need tracking you can trust.</p>
"""),
  ],
  faq=[("What are typical landing page setup rates?", "Freelancers usually charge $20 to $120 an hour and studios $90 to $200. A landing page takes 15 to 60 hours, which is why many teams prefer a fixed price agreed upfront."),
       ("What is included in a landing page setup?", "Domain and SSL, hosting, a connected form, analytics and conversion tracking, SEO basics, a cookie banner where needed, and speed and mobile checks before launch."),
       ("How much does a landing page cost?", "Usually $1,500 to $6,000 with a professional team in 2026. With our studio from $2,400, extra pages on the same design from $600."),
       ("How long does a landing page take?", "Usually 1 to 2 weeks from brief to launch, depending on copy and integrations."),
       ("Is a landing page cheaper than a website?", "Yes, usually. A full website with several layouts and a CMS starts around $4,900 with our studio."),
       ("Which platform is best for a landing page?", "Framer or Webflow for speed and easy edits; WordPress if the rest of your site already runs on it."),
       ("Do you write the copy?", "We shape the structure and messaging. Full copywriting can be added to the scope."),
       ("Can you connect the form to our CRM?", "Yes. HubSpot, Salesforce, Pipedrive, email tools and booking tools are all common."),
       ("Do you offer A/B testing?", "Yes, as a monthly optimisation plan after launch, when the page has enough traffic to test."),
  ],
),
dict(
  slug="framer-website-cost",
  title="How Much Does a Framer Website Cost in 2026? | Sorvel",
  h1="How much a Framer website costs in 2026",
  card="What a Framer site costs with templates, freelancers and studios, a cost breakdown, plan fees after launch and when Framer is the right choice.",
  desc="Framer website cost in 2026: template, freelancer and studio prices, plan fees, timelines, hidden costs and when to pick Framer over Webflow.",
  cat="Pricing", date="2026-11-01", svc=("websites", "website design and development"),
  cover=("c-framer-website-cost", "A designer sketching on a graphics tablet"),
  lead="Framer has become one of the fastest ways for startups and design-led brands to launch a polished, motion-rich website. Here is what it costs to do it properly, and what to watch for.",
  sections=[
("short", "The short answer", """
<p>A custom Framer website built by a professional team usually costs <b>$3,000 to $15,000</b> in 2026 and takes <b>2 to 5 weeks</b>. A single Framer landing page usually costs <b>$1,500 to $5,000</b>.</p>
<p>With our studio a Framer website starts <b>from $4,900</b> and a Framer landing page <b>from $2,400</b>. On top of that, Framer charges a monthly site plan; check Framer's pricing page for current fees.</p>
<div class="post-note"><b>Key takeaways</b><p>Framer is usually a little faster and cheaper to build than Webflow for the same design. The price follows the number of unique layouts and the amount of custom motion, not the number of pages.</p></div>
"""),
("table", "Framer website price ranges", """
<div class="post-table" role="region" aria-label="Framer website price ranges" tabindex="0"><table>
<thead><tr><th>Option</th><th>Typical cost</th><th>Time</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><b>Template, set up yourself</b></td><td>$0 to $150</td><td>Days</td><td>Testing an idea</td></tr>
<tr><td><b>Template, customised by a freelancer</b></td><td>$800 to $3,000</td><td>1 to 2 weeks</td><td>Small sites on a tight budget</td></tr>
<tr><td><b>Custom design and build, senior studio</b></td><td>$3,000 to $15,000</td><td>2 to 5 weeks</td><td>Startups, SaaS, design-led brands</td></tr>
<tr><td><b>Large site, big agency</b></td><td>$20,000+</td><td>1 to 3 months</td><td>Many languages, complex CMS, big teams</td></tr>
</tbody></table></div>
"""),
("breakdown", "What you pay for", """
<div class="post-table" role="region" aria-label="Framer project cost breakdown" tabindex="0"><table>
<thead><tr><th>Part of the project</th><th>Typical share</th><th>Includes</th></tr></thead>
<tbody>
<tr><td><b>Discovery and structure</b></td><td>10 to 15%</td><td>Goals, sitemap, page outlines</td></tr>
<tr><td><b>Design in Figma</b></td><td>35 to 40%</td><td>Desktop and mobile, components, style system</td></tr>
<tr><td><b>Framer build</b></td><td>30 to 35%</td><td>Pages, breakpoints, CMS, interactions</td></tr>
<tr><td><b>Motion and polish</b></td><td>5 to 15%</td><td>Scroll effects, hover states, transitions</td></tr>
<tr><td><b>SEO and launch</b></td><td>5 to 10%</td><td>Meta tags, redirects, analytics, domain, QA</td></tr>
</tbody></table></div>
<p>Some freelancers design directly in Framer and skip Figma. That can be cheaper for very small sites, but a Figma design makes it easier to agree on the look before the build and to reuse the design later.</p>
"""),
("drivers", "What drives the price", """
<ul>
<li><b>Unique layouts.</b> Home, product, pricing, about and blog post templates each take design and build time. Extra pages on an existing layout are cheap.</li>
<li><b>Motion.</b> Subtle fades are quick. Scroll-driven product stories and interactive components take days.</li>
<li><b>CMS.</b> A simple blog is easy. Several linked collections, such as case studies, team and integrations, take more planning.</li>
<li><b>Content.</b> Ready copy and images keep the price down. Copywriting, illustration and photography add to it.</li>
<li><b>Languages.</b> Framer supports localisation, but every language needs layout checks.</li>
</ul>
[[cta]]
"""),
("running", "Costs after launch", """
<ul>
<li><b>Framer site plan,</b> billed monthly or yearly, depending on traffic, CMS limits and features.</li>
<li><b>Domain,</b> usually a small yearly fee with your registrar.</li>
<li><b>Tools,</b> such as form handling, analytics or a scheduler, if you use paid versions.</li>
<li><b>Updates.</b> Your team can edit text, images and CMS items itself. New layouts or sections are usually a small paid task or part of a monthly plan.</li>
</ul>
<p>There are no plugins to update and no servers to maintain, which is where Framer and Webflow save money compared with WordPress over a year.</p>
"""),
("when", "When Framer is the right choice, and when it is not", """
<div class="post-table" role="region" aria-label="When to choose Framer" tabindex="0"><table>
<thead><tr><th>Choose Framer if</th><th>Consider Webflow or WordPress if</th></tr></thead>
<tbody>
<tr><td>You need to launch in weeks</td><td>You publish a lot of content every week</td></tr>
<tr><td>Motion and visuals are part of the story</td><td>You need complex CMS structures and filters</td></tr>
<tr><td>Your designer will update the site</td><td>Many editors with roles work on the site</td></tr>
<tr><td>The content is simple: pages plus a blog</td><td>You need memberships, a store or custom logic</td></tr>
</tbody></table></div>
<p>More detail in <a href="../blog/webflow-vs-framer.html">Webflow vs Framer</a> and <a href="../blog/framer-vs-wordpress.html">Framer vs WordPress</a>.</p>
"""),
("process", "How a Framer project runs with us", """
<ol>
<li><b>Brief and plan.</b> You send a short brief and get a written plan with scope, timeline and a fixed price within 24 hours.</li>
<li><b>Design.</b> Every page designed in Figma for desktop and mobile, on one set of components.</li>
<li><b>Build.</b> The design is built natively in Framer with breakpoints, CMS and motion.</li>
<li><b>Launch.</b> SEO basics, redirects, analytics and testing on real devices.</li>
<li><b>Handover.</b> A short guide so your team can edit the site on its own.</li>
</ol>
"""),
("mistakes", "Mistakes that make Framer sites expensive", """
<ul>
<li>Starting the build before the content and structure are agreed.</li>
<li>Adding heavy motion everywhere, which slows the site and the project.</li>
<li>Choosing Framer for a site that will soon need a large CMS.</li>
<li>Skipping mobile design and fixing it after launch.</li>
</ul>
"""),
  ],
  faq=[("How much does a Framer website cost?", "Usually $3,000 to $15,000 with a professional team. With our studio from $4,900, or from $2,400 for a single landing page."),
       ("Is Framer cheaper than Webflow?", "A Framer build is often a little cheaper and faster for the same design. Plan fees are in a similar range."),
       ("How long does a Framer site take?", "Usually 2 to 5 weeks for a custom multi-page site, 1 to 2 weeks for a landing page."),
       ("Can my team edit a Framer site?", "Yes. Text, images and CMS items can be edited without a designer."),
       ("Is Framer good for SEO?", "For most marketing sites, yes: fast pages, editable meta tags, sitemaps and clean URLs."),
       ("Can you move my site to Framer?", "Yes. Pages are rebuilt in Framer, blog content is imported and old URLs get 301 redirects."),
  ],
),
dict(
  slug="shopify-store-design",
  title="Shopify Store Design in 2026: What Makes Stores Convert",
  h1="Shopify store design: what makes a store convert in 2026",
  card="Homepage, collection and product page design that sells, mobile shopping, trust signals, costs and how a custom Shopify design project works.",
  desc="Shopify store design guide: homepage, collection, product and cart design that converts, mobile shopping, theme vs custom, typical costs.",
  cat="E-commerce", date="2026-11-01", svc=("shopify-design", "Shopify design and development"),
  cover=("c-shopify-store-design", "An online store owner preparing orders in her shop"),
  lead="Most Shopify stores start from the same themes, so they end up looking alike. The stores that sell more are designed around how their customers actually shop, page by page. Here is what that means in practice.",
  sections=[
("short", "The short answer", """
<p>A Shopify store converts when shoppers find the right product in a few taps, understand why it is worth the price and trust the store enough to buy. That comes down to clear navigation, strong product pages, visible trust signals and a smooth cart, all designed for mobile first.</p>
<div class="post-note"><b>Key takeaways</b><p>Design the product page first, because that is where the decision happens. Put reviews, delivery and returns next to the buy button. Most store traffic is mobile, so the phone layout is the main layout.</p></div>
"""),
("pages", "The pages that matter most", """
<div class="post-table" role="region" aria-label="Key Shopify pages" tabindex="0"><table>
<thead><tr><th>Page</th><th>What it must do</th><th>Common mistake</th></tr></thead>
<tbody>
<tr><td><b>Homepage</b></td><td>Say what you sell and for whom, and route shoppers to the right collection</td><td>A slideshow of banners with no clear path</td></tr>
<tr><td><b>Collection</b></td><td>Make filtering, sorting and comparing easy</td><td>Too many products with no filters on mobile</td></tr>
<tr><td><b>Product</b></td><td>Show the product well, answer questions, make variants clear</td><td>Small photos and key details hidden in tabs</td></tr>
<tr><td><b>Cart</b></td><td>Remove doubt with totals, delivery and returns</td><td>Surprise costs at the last step</td></tr>
<tr><td><b>About and FAQ</b></td><td>Build trust in a brand people do not know yet</td><td>Generic copy with no real people or story</td></tr>
</tbody></table></div>
"""),
("product", "Designing a product page that sells", """
<ul>
<li><b>Large, real photos</b> with zoom, plus at least one image that shows scale or the product in use.</li>
<li><b>A clear price and variants.</b> Colour swatches beat dropdowns when colour matters.</li>
<li><b>Benefits before specs.</b> Three short reasons to buy, then the details.</li>
<li><b>Delivery and returns</b> next to the button, not only in the footer.</li>
<li><b>Reviews with photos</b> close to the top.</li>
<li><b>A sticky add-to-cart button</b> on mobile.</li>
</ul>
<p>For a varsity jacket brand we linked 44 colourways with swatches on one product page, so shoppers could compare without leaving it.</p>
[[cta]]
"""),
("mobile", "Mobile first, not mobile later", """
<p>On most stores the majority of visits come from phones. Design decisions should start there: thumb-friendly buttons, filters that open in a drawer, short forms and fast-loading images. A store that looks great on desktop and awkward on a phone loses the majority of its shoppers.</p>
"""),
("trust", "Trust signals that sell", """
<ul>
<li>Reviews and ratings, ideally with customer photos.</li>
<li>Clear delivery times, costs and returns.</li>
<li>Secure checkout and familiar payment options shown before checkout.</li>
<li>Real people behind the brand: founders, makers, the team.</li>
<li>Press mentions or partner logos if you have them.</li>
</ul>
"""),
("theme", "Theme or custom design?", """
<div class="post-table" role="region" aria-label="Shopify theme vs custom design" tabindex="0"><table>
<thead><tr><th></th><th>Theme with custom sections</th><th>Fully custom design</th></tr></thead>
<tbody>
<tr><td><b>Typical cost</b></td><td>Lower</td><td>Higher</td></tr>
<tr><td><b>Time</b></td><td>1 to 3 weeks</td><td>4 to 8 weeks</td></tr>
<tr><td><b>Brand fit</b></td><td>Good, within the theme's limits</td><td>Built around your brand</td></tr>
<tr><td><b>Best for</b></td><td>New stores, small catalogues</td><td>Brands that need to stand out</td></tr>
</tbody></table></div>
<p>Many stores do well with a strong theme plus custom-designed key pages: homepage, product page and collection. That keeps the cost down where it matters less.</p>
"""),
("process", "How a Shopify design project works with us", """
<ol>
<li><b>Brief.</b> Your products, customers, competitors and stores you like.</li>
<li><b>Structure.</b> Navigation, collections and the homepage flow.</li>
<li><b>Design in Figma.</b> Homepage, collection, product, cart and content pages, for desktop and mobile.</li>
<li><b>Build.</b> A custom Shopify theme or custom sections in your current theme.</li>
<li><b>Launch.</b> Testing on real devices, speed checks and a handover.</li>
</ol>
<p>Recent examples include a store for personalised children's books where the child is the hero, and a fashion store with 44 colourways.</p>
"""),
("mistakes", "Common Shopify design mistakes", """
<ul>
<li>Too many apps that slow the store down.</li>
<li>Pop-ups that cover the product on mobile.</li>
<li>Hiding shipping costs until checkout.</li>
<li>Stock photos instead of real product photography.</li>
<li>A homepage that tries to show every product at once.</li>
</ul>
"""),
  ],
  faq=[("How much does Shopify store design cost?", "It depends on the number of page templates and whether you use a theme or a fully custom design. We quote a fixed price after a short brief."),
       ("How long does a Shopify store design take?", "Usually 2 to 4 weeks for the design, and a similar time for the build."),
       ("Do I need a custom theme?", "Not always. A good theme with custom key pages works for many stores; fully custom design suits brands that need to stand out."),
       ("Can you redesign my existing store?", "Yes. We keep your products, customers and SEO, and redesign the pages that matter most."),
       ("Do you design for mobile?", "Yes. Every template is designed for phones first."),
       ("Can you move my store from WooCommerce to Shopify?", "Yes, as part of a redesign, with products, customers and redirects moved over."),
  ],
),
dict(
  slug="webflow-vs-wix",
  title="Webflow vs Wix in 2026: Which Is Better for Business?",
  h1="Webflow vs Wix: which is better for a business website in 2026",
  card="Design freedom, SEO, speed, CMS and cost compared, with clear advice on when Wix is enough and when to move to Webflow.",
  desc="Webflow vs Wix for business websites in 2026: design freedom, SEO, speed, CMS, editing and cost compared, with advice on when to choose each.",
  cat="Platforms", date="2026-11-01", svc=("webflow-agency", "Webflow design and development"),
  cover=("c-webflow-vs-wix", "A business owner working on a laptop"),
  lead="Wix is easy to start with. Webflow is built for teams that want a professional, custom site they can grow. Here is how to choose.",
  sections=[
("short", "The short answer", """
<p><b>Choose Wix</b> if you are building a small site yourself and want the simplest setup. <b>Choose Webflow</b> if you want a custom design, clean code, strong SEO control and a CMS that scales as your business grows.</p>
"""),
("table", "Webflow vs Wix at a glance", """
<div class="post-table" role="region" aria-label="Webflow and Wix compared" tabindex="0"><table>
<thead><tr><th></th><th>Webflow</th><th>Wix</th></tr></thead>
<tbody>
<tr><td><b>Best for</b></td><td>Custom, professional sites</td><td>DIY small business sites</td></tr>
<tr><td><b>Design freedom</b></td><td>Full control</td><td>Template-based</td></tr>
<tr><td><b>CMS</b></td><td>Structured collections</td><td>Basic</td></tr>
<tr><td><b>SEO control</b></td><td>Fine control of meta, schema, redirects</td><td>Covers the basics</td></tr>
<tr><td><b>Learning curve</b></td><td>Steeper, usually built by a pro</td><td>Very easy</td></tr>
</tbody></table></div>
"""),
("move", "Signs it is time to move from Wix", """
<ul>
<li>The site looks like a template and no longer fits your brand.</li>
<li>You need more pages, a blog or case studies with structure.</li>
<li>SEO matters and you want more control.</li>
</ul>
[[cta]]
"""),
("how", "Moving from Wix to Webflow", """
<p>A move means rebuilding the design in Webflow, importing content and adding 301 redirects so you keep your rankings. The same principles apply as in our <a href="../blog/migrate-wordpress-to-webflow-without-losing-seo.html">WordPress to Webflow checklist</a>.</p>
"""),
('wx-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>Wix is the quicker start for a small site you build yourself. Webflow is the better base for a custom, professional site that has to grow, rank and be edited by a team. Most businesses outgrow Wix when content, SEO and brand start to matter.</p></div>
<p>Also weighing Squarespace? Read <a href="../blog/webflow-vs-squarespace.html">Webflow vs Squarespace</a>.</p>
<p>Already decided to switch? Read our step-by-step guide to <a href="../blog/wix-to-webflow-migration.html">Wix to Webflow migration</a>.</p>
"""),
('wx-cost', 'Cost over the first year', """
<div class="post-table" role="region" aria-label="Webflow and Wix first-year cost" tabindex="0"><table>
<thead><tr><th></th><th>Webflow</th><th>Wix</th></tr></thead>
<tbody>
<tr><td><b>Build</b></td><td>Usually a professional build, from a few thousand dollars</td><td>Often DIY, or a low-cost freelancer</td></tr>
<tr><td><b>Monthly plan</b></td><td>Site plan, plus editor seats if needed</td><td>Premium plan</td></tr>
<tr><td><b>Maintenance</b></td><td>None, hosting included</td><td>None, hosting included</td></tr>
<tr><td><b>Cost to grow</b></td><td>Low: new pages on existing components</td><td>Higher once the template limits you</td></tr>
</tbody></table></div>
<p>Plan prices change, so check both platforms' pricing pages. The bigger difference is what happens when the business grows: a custom Webflow site scales with you, while many Wix sites end up rebuilt.</p>
"""),
('wx-seo', 'SEO and speed compared', """
<ul>
<li><b>Webflow</b> gives full control over page titles, meta descriptions, Open Graph, schema markup, 301 redirects, canonical URLs and clean HTML structure.</li>
<li><b>Wix</b> covers the basics well for small sites, with guided SEO settings, but offers less control over structure and code.</li>
<li><b>Speed</b> depends mostly on the build. A clean Webflow build with optimised images usually reaches good Core Web Vitals; template-heavy Wix sites can be slower.</li>
</ul>
"""),
('wx-who', 'Which one fits your business', """
<div class="post-table" role="region" aria-label="Who should choose Webflow or Wix" tabindex="0"><table>
<thead><tr><th>You are</th><th>Better fit</th></tr></thead>
<tbody>
<tr><td>A sole trader building a simple site yourself</td><td>Wix</td></tr>
<tr><td>A startup or SaaS company that needs to look established</td><td>Webflow</td></tr>
<tr><td>A business that publishes articles, case studies or resources</td><td>Webflow</td></tr>
<tr><td>A marketing team that runs campaigns and landing pages</td><td>Webflow</td></tr>
<tr><td>Testing an idea for a few weeks</td><td>Wix</td></tr>
</tbody></table></div>
"""),
  ],
  faq=[("Is Webflow better than Wix for SEO?", "Webflow gives more control over structure, schema and redirects, which matters as a site grows."),
       ("Is Webflow more expensive than Wix?", "Plans cost more and a professional build is usually needed, but you get a custom site that scales."),
       ("Can you move my Wix site to Webflow?", "Yes, with a content import and redirect map to keep rankings."),
       ('How long does it take to move from Wix to Webflow?', 'Usually 2 to 5 weeks, depending on the number of pages and whether you redesign at the same time.'),
       ('Will I lose my Google rankings when moving from Wix?', 'Not if every changed URL gets a 301 redirect, metadata is carried over and indexing is checked after launch.'),
  ],
),
dict(
  slug="website-brief-template",
  title="How to Write a Website Brief (Free Template) | Sorvel",
  h1="How to write a website brief, with a free template",
  card="What to include in a website brief so you get accurate quotes, plus a copy-ready template.",
  desc="How to write a website design brief: the questions to answer, what to include so agencies can quote accurately, and a free copy-ready brief template.",
  cat="Hiring", date="2026-11-01", svc=("websites", "website design and development"),
  cover=("c-website-brief-template", "A person writing notes next to a laptop"),
  lead="A clear brief gets you accurate quotes, fewer revisions and a better website. It does not need to be long, just specific.",
  sections=[
("short", "The short answer", """
<p>A good website brief answers seven questions: who you are, who the site is for, what visitors should do, which pages you need, what content you already have, which sites you like and why, and your budget and deadline.</p>
"""),
("template", "Copy-ready brief template", """
<ol>
<li><b>About us:</b> what we do in one or two sentences.</li>
<li><b>Audience:</b> who we sell to and what they care about.</li>
<li><b>Goal:</b> the main action, such as demo requests, sales or calls.</li>
<li><b>Pages:</b> list of page types, for example home, services, pricing, case studies, blog, contact.</li>
<li><b>Content:</b> what is ready (copy, photos, logo) and what we need help with.</li>
<li><b>References:</b> two or three websites we like, and what we like about them.</li>
<li><b>Platform and integrations:</b> Webflow, Framer, WordPress or open; CRM, booking, analytics.</li>
<li><b>Budget and timeline:</b> a range and a launch date.</li>
</ol>
[[cta]]
"""),
("mistakes", "Common brief mistakes", """
<ul>
<li>Listing features without saying what the site should achieve.</li>
<li>No budget range, which makes quotes impossible to compare.</li>
<li>"Modern and clean" as the only design direction. Show examples instead.</li>
</ul>
"""),
('bt-takeaways', 'Summary', """
<div class="post-note"><b>In one minute</b><p>A brief does not need to be long. Answer the eight questions in the template, attach two or three reference sites and give a budget range. That is enough for any good team to give you an accurate fixed quote.</p></div>
"""),
('bt-example', 'A filled-in example', """
<ol>
<li><b>About us:</b> B2B software that helps restaurants track licences and staff training.</li>
<li><b>Audience:</b> owners and operations managers of restaurant groups in the US.</li>
<li><b>Goal:</b> demo requests.</li>
<li><b>Pages:</b> home, features, pricing, about, contact, blog.</li>
<li><b>Content:</b> logo and product screenshots ready; homepage copy needs help.</li>
<li><b>References:</b> two SaaS sites we like for their clear product screens.</li>
<li><b>Platform:</b> Webflow; HubSpot forms.</li>
<li><b>Budget and timeline:</b> $7,000 to $10,000; launch in six weeks.</li>
</ol>
"""),
('bt-content', 'What content to prepare', """
<ul>
<li>Logo files and brand colours, if you have them.</li>
<li>Product screenshots or photos.</li>
<li>Team photos and short bios.</li>
<li>Client logos, testimonials and case study notes.</li>
<li>Any existing copy, even rough, and the questions customers ask most.</li>
</ul>
"""),
('bt-next', 'What happens after you send a brief', """
<p>A good team replies with questions, then a written plan: scope, pages, timeline, price and what they need from you. With us you get that plan within 24 hours, with a fixed price. If the scope changes later, the price changes only with your approval.</p>
"""),
  ],
  faq=[("How long should a website brief be?", "One or two pages is plenty if it answers the key questions."),
       ("Should I include a budget?", "Yes. A range helps agencies suggest the right scope instead of guessing."),
       ("Can I send a brief to Sorvel?", "Yes. Use the brief form on the contact page and you get a written plan with a fixed price within 24 hours."),
       ("What if I don't know which pages I need?", 'List your goals and audience; a good team will suggest the pages.'),
       ('Do I need a sitemap before the brief?', 'No. A rough list of page types is enough.'),
  ],
),
dict(
  slug="how-to-choose-a-web-design-agency",
  title="How to Choose a Web Design Agency: 12 Questions to Ask",
  h1="How to choose a web design agency: 12 questions to ask",
  card="The questions that separate reliable web design partners from risky ones, how to compare proposals and the red flags to watch for.",
  desc="How to choose a web design agency: where to look, 12 questions to ask before you hire, how to compare proposals and red flags to avoid.",
  cat="Hiring", date="2026-11-01", svc=("websites", "website design and development"),
  cover=("c-how-to-choose-a-web-design-agency", "Two business partners reviewing a proposal on a laptop"),
  lead="Most website projects that go wrong could have been spotted before they started. A few good questions, asked early, show you who will deliver and who will disappear halfway. Here is how to choose with confidence.",
  sections=[
("short", "The short answer", """
<p>Choose the agency that shows relevant live work, explains a clear process, gives you a written fixed scope and price, and tells you exactly who will do the work. Price matters, but unclear scope is what usually makes a website project expensive.</p>
<div class="post-note"><b>Key takeaways</b><p>Shortlist two or three teams, send them the same brief, and compare written proposals line by line. Ask to see live sites, not only mockups. Make sure you own the domain, files and accounts.</p></div>

<p>Hiring for a building company? Our <a href="../blog/construction-website-design.html">construction website design guide</a> explains project portfolios, quote forms and the scope to compare between agencies.</p>
"""),
("where", "Where to find good options", """
<ul>
<li><b>Referrals</b> from founders or marketers you trust.</li>
<li><b>Directories with verified reviews,</b> such as Clutch or the Webflow Experts directory.</li>
<li><b>Freelance platforms</b> like Upwork and Fiverr Pro, where reviews come from real paid projects.</li>
<li><b>Sites you admire.</b> Many sites credit their studio in the footer.</li>
</ul>
"""),
("questions", "12 questions to ask before you hire", """
<ol>
<li><b>Can I see live websites you built?</b> Mockups are easy to polish. Live sites show real build quality and speed.</li>
<li><b>Have you worked in my industry or with similar buyers?</b> Not essential, but it shortens the learning curve.</li>
<li><b>Who designs and who builds my site day to day?</b> Make sure the senior person you talk to is involved in the work.</li>
<li><b>What exactly is included in the price?</b> Pages, copy, images, SEO setup, integrations, training.</li>
<li><b>How many revision rounds are included?</b> And what happens if you need more.</li>
<li><b>What is the timeline, and what do you need from us?</b> Most delays come from missing content and slow feedback.</li>
<li><b>Which platform do you recommend, and why?</b> A good answer depends on how your team will use the site.</li>
<li><b>Will my team be able to edit the site without you?</b> Ask to see the editor.</li>
<li><b>How do you handle SEO, speed and accessibility?</b> Especially redirects if you are replacing an existing site.</li>
<li><b>Who owns the design files, domain and accounts?</b> The answer should be: you.</li>
<li><b>What happens after launch?</b> Support, fixes, training and the cost of small changes.</li>
<li><b>Where can I read verified client reviews?</b> Reviews on platforms with real transactions are harder to fake.</li>
</ol>
[[cta]]
"""),
("compare", "How to compare proposals fairly", """
<div class="post-table" role="region" aria-label="Comparing website proposals" tabindex="0"><table>
<thead><tr><th>Check</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td><b>Same scope</b></td><td>A cheaper quote often has fewer pages or no copy, SEO or integrations</td></tr>
<tr><td><b>Fixed price or estimate</b></td><td>Estimates can grow; fixed prices protect your budget</td></tr>
<tr><td><b>Timeline with milestones</b></td><td>Shows the team has planned the work</td></tr>
<tr><td><b>Payment terms</b></td><td>Payments tied to delivered stages reduce risk</td></tr>
<tr><td><b>Ownership and handover</b></td><td>You should own everything at the end</td></tr>
</tbody></table></div>
"""),
("budget", "What a fair budget looks like", """
<p>For a custom business website with a professional team, plan roughly <b>$5,000 to $20,000</b>. A single landing page usually costs <b>$1,500 to $6,000</b>. Large sites with many teams and languages can cost much more. See <a href="../blog/webflow-website-cost.html">what a Webflow website costs</a> and <a href="../blog/landing-page-cost.html">what a landing page costs</a>.</p>
"""),
("flags", "Red flags", """
<ul>
<li>No written scope, or a price that changes after the first conversation.</li>
<li>Only mockups and no live sites.</li>
<li>Vague answers about who does the work.</li>
<li>Pressure to sign quickly with a big upfront payment.</li>
<li>Keeping your domain, hosting or accounts in their name.</li>
<li>No questions about your business, only about the design you want.</li>
</ul>
"""),
("type", "Agency, studio or freelancer?", """
<p>A large agency suits big projects that need many specialists. A freelancer suits small, clear jobs. A small senior studio sits in between: agency-level quality with one accountable lead. See <a href="../blog/web-design-agency-vs-freelancer.html">agency vs freelancer</a> for the full comparison.</p>
"""),
("same-brief", "Make it easy to compare: send the same brief", """
<p>The fastest way to get comparable quotes is to send every team the same short brief: goals, pages, content status, examples, budget and deadline. Use our <a href="../blog/website-brief-template.html">website brief template</a>. For shortlists, see our comparisons of <a href="../blog/best-saas-website-design-agencies.html">SaaS website agencies</a> and <a href="../blog/best-fintech-website-design-agencies.html">fintech website agencies</a>.</p>
"""),
  ],
  faq=[("How many agencies should I talk to?", "Two or three is usually enough to compare scope, price and fit."),
       ("Is the cheapest quote a risk?", "Often. Very low quotes usually leave out content, SEO, redirects or testing."),
       ("Should I choose a local agency?", "Not necessarily. Remote teams with a clear process and good reviews work well for most website projects."),
       ("What should a website contract include?", "Scope, timeline, price, payment stages, revisions, ownership and what happens after launch."),
       ("How long does choosing an agency take?", "One to two weeks is typical: shortlist, brief, proposals and a decision."),
       ("How does Sorvel quote?", "You send a short brief and get a written plan with scope, timeline and a fixed price within 24 hours."),
  ],
),
dict(
  slug="webflow-pricing",
  title="Webflow Pricing 2026: Plans, Seats and Real Costs | Sorvel",
  h1="Webflow pricing in 2026: plans, seats and what you will really pay",
  card="Every Webflow plan after the 2026 price change, how site plans and seats add up, and real yearly costs for five typical sites.",
  desc="Webflow pricing in 2026 explained: site plans, workspace seats, ecommerce, Localize and bandwidth, real yearly costs and how to pay less.",
  cat="Pricing", date="2026-11-04", svc=("webflow-agency", "Webflow design and development"),
  cover=("c-webflow-pricing", "An open laptop with a notebook, pencil and calculator on a wooden desk"),
  lead="Webflow changed its pricing in 2026: the CMS and Business plans are gone, there is a new Premium plan, and seats are billed separately. Here is what each plan costs, what you actually need, and what a real Webflow site costs per year.",
  sections=[
("wfp-short", "The short answer", """
<p>For most businesses, <b>Webflow costs $15 to $25 per month per site</b> when billed yearly. A site without a blog runs on the <b>Basic</b> plan at $15 a month; a site with a blog or any CMS content needs <b>Premium</b> at $25 a month. Paying month to month costs more: $25 and $39.</p>
<p>On top of the site plan you may pay for <b>seats</b> if several people edit the site ($15 to $39 per person per month), for <b>Localize</b> if the site has more than one language, and for <b>ecommerce</b> if you sell online. The design and build of the site is a separate, one-off cost.</p>
<div class="post-note"><b>Key takeaways</b><p>Basic for sites without a CMS, Premium for anything with a blog or collections. Always pay yearly if you plan to keep the site. A typical company site with a blog and one extra editor costs about $480 a year in Webflow fees. Prices below are in US dollars, before tax, as of November 2026.</p></div>
"""),
("wfp-plans", "Webflow site plans and prices in 2026", """
<p>A site plan pays for hosting, the custom domain, bandwidth and the CMS for one website. Every live site needs its own plan.</p>
<div class="post-table" role="region" aria-label="Webflow site plans 2026" tabindex="0"><table>
<thead><tr><th>Plan</th><th>Billed yearly</th><th>Billed monthly</th><th>What you get</th></tr></thead>
<tbody>
<tr><td><b>Starter</b></td><td>Free</td><td>Free</td><td>webflow.io address only, 2 pages, 50 CMS items, 1 GB bandwidth. For learning and drafts.</td></tr>
<tr><td><b>Basic</b></td><td>$15/mo</td><td>$25/mo</td><td>Custom domain, up to 300 static pages, 10 GB bandwidth, no CMS.</td></tr>
<tr><td><b>Premium</b></td><td>$25/mo</td><td>$39/mo</td><td>20,000 CMS items in 40 collections, 50 GB bandwidth that can be expanded.</td></tr>
<tr><td><b>Team</b></td><td>$2,500/mo</td><td>Yearly contract only</td><td>Premium limits and more, plus seats and Localize for larger marketing teams.</td></tr>
<tr><td><b>Enterprise</b></td><td>Custom</td><td>Custom</td><td>SSO, custom roles, uptime agreement and custom limits.</td></tr>
</tbody></table></div>
<p>The only real question for most companies is <b>Basic or Premium</b>. If the site has a blog, case studies, team profiles, job listings or anything else you add as items, you need Premium.</p>
"""),
("wfp-changes", "What changed in Webflow pricing in 2026", """
<p>Webflow reworked its plans in 2026. If you read an older guide, these are the differences:</p>
<ul>
<li><b>The CMS plan and the Business plan were retired.</b> Both were replaced by one plan, <b>Premium</b>.</li>
<li><b>CMS limits went up</b> to 20,000 items, and CMS item add-ons were removed.</li>
<li><b>Included bandwidth on the top plan went down</b>: Premium includes 50 GB, while the old Business plan included 100 GB. High-traffic sites buy bandwidth add-ons.</li>
<li><b>Basic went up slightly</b>, to $15 a month billed yearly.</li>
<li><b>A Team plan</b> was added for in-house marketing teams.</li>
</ul>
<p>New purchases moved to the new plans in May 2026. Most existing sites switch at their next renewal from 29 June 2026, and sites in Freelancer and Agency workspaces or on older legacy pricing from <b>16 November 2026</b>. If your site is still on a CMS or Business plan, check your billing page to see when your price changes.</p>
[[cta]]
"""),
("wfp-twice", "Site plans vs workspace plans: why you may pay twice", """
<p>Webflow has two kinds of plans, and they confuse almost everyone:</p>
<ul>
<li><b>Site plan</b>: pays for one live website. This is the plan above.</li>
<li><b>Workspace plan</b>: pays for the place where people design and manage sites, with seats, staging sites and team features.</li>
</ul>
<div class="post-table" role="region" aria-label="Webflow workspace plans 2026" tabindex="0"><table>
<thead><tr><th>Workspace</th><th>Billed yearly</th><th>Who it is for</th></tr></thead>
<tbody>
<tr><td><b>Starter</b></td><td>Free</td><td>Owners of one or two sites. Includes one Full seat.</td></tr>
<tr><td><b>Core</b></td><td>$19/mo</td><td>In-house teams: 10 staging sites, code export, shared libraries.</td></tr>
<tr><td><b>Growth</b></td><td>$49/mo</td><td>Bigger teams: unlimited staging sites, site-level roles.</td></tr>
<tr><td><b>Freelancer</b></td><td>$16/mo</td><td>Freelancers who build sites for clients.</td></tr>
<tr><td><b>Agency</b></td><td>$35/mo</td><td>Studios: unlimited staging, free client seats per site.</td></tr>
</tbody></table></div>
<p>If a studio builds your site and you just run it, you often need <b>only a site plan</b> and the free Starter workspace. The studio pays for its own workspace.</p>
"""),
("wfp-seats", "Webflow seats explained", """
<p>Seats decide who can do what inside the workspace. They are billed per person, per month:</p>
<div class="post-table" role="region" aria-label="Webflow seat prices 2026" tabindex="0"><table>
<thead><tr><th>Seat</th><th>Billed yearly</th><th>What the person can do</th></tr></thead>
<tbody>
<tr><td><b>Full</b></td><td>$39/mo</td><td>Design and build in the Webflow Designer, manage settings and publish.</td></tr>
<tr><td><b>Limited</b></td><td>$15/mo</td><td>Edit content and CMS items, publish changes. Typical for marketers and writers.</td></tr>
<tr><td><b>Free</b></td><td>$0</td><td>Review and comment only.</td></tr>
</tbody></table></div>
<p>Most small teams need one Full seat (often included) and one or two Limited seats for the people who update the blog. Monthly billing for seats costs a little more.</p>
"""),
("wfp-ecom", "Webflow ecommerce pricing", """
<div class="post-table" role="region" aria-label="Webflow ecommerce plans 2026" tabindex="0"><table>
<thead><tr><th>Plan</th><th>Billed yearly</th><th>Products</th><th>Webflow transaction fee</th></tr></thead>
<tbody>
<tr><td><b>Standard</b></td><td>$29/mo</td><td>500</td><td>2%</td></tr>
<tr><td><b>Plus</b></td><td>$74/mo</td><td>5,000</td><td>0%</td></tr>
<tr><td><b>Advanced</b></td><td>$212/mo</td><td>15,000</td><td>0%</td></tr>
</tbody></table></div>
<p>Card fees from Stripe or PayPal come on top. The 2% fee on Standard means Plus becomes cheaper once you sell more than about $2,250 a month. For large catalogues, subscriptions or complex checkout rules, Shopify is usually the better platform. See our <a href="../blog/shopify-store-design.html">Shopify store design guide</a>.</p>
"""),
("wfp-addons", "Add-ons: languages, bandwidth and more", """
<ul>
<li><b>Localize</b> (multilingual sites): Essential from $9 a month per extra language, up to 3 languages; Advanced from $29 a month per language, with translated URLs and more words. Your main language is free.</li>
<li><b>Bandwidth</b>: extra blocks from $20 a month for 50 GB on yearly billing. Most company sites never need them; video-heavy or high-traffic sites do.</li>
<li><b>Optimize and Analyze</b>: Webflow's own A/B testing and analytics, priced by traffic. Useful for high-traffic marketing teams, not needed for a typical company site.</li>
</ul>
"""),
("wfp-real", "What a Webflow site really costs per year", """
<p>Here is what five typical sites pay Webflow per year on yearly billing, not counting design and build:</p>
<div class="post-table" role="region" aria-label="Real yearly Webflow costs" tabindex="0"><table>
<thead><tr><th>Site</th><th>What it needs</th><th>Webflow cost per year</th></tr></thead>
<tbody>
<tr><td><b>Landing page or small site</b></td><td>Basic plan</td><td>$180</td></tr>
<tr><td><b>Company site with a blog</b></td><td>Premium plan</td><td>$300</td></tr>
<tr><td><b>Company site with a blog and one editor</b></td><td>Premium plus one Limited seat</td><td>$480</td></tr>
<tr><td><b>Bilingual company site</b></td><td>Premium, one Limited seat, Localize Essential for one extra language</td><td>About $590</td></tr>
<tr><td><b>Small online shop</b></td><td>Ecommerce Standard</td><td>$348 plus 2% of sales</td></tr>
</tbody></table></div>
<p>Compared with WordPress, there is no separate hosting, security plugin or maintenance contract to add. That is why Webflow often costs less per year even though the monthly fee looks higher. See <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a>.</p>
"""),
("wfp-build", "Webflow plan price vs the cost of building the site", """
<p>The plan is the small part. The design and build is the main investment, and it is a one-off cost:</p>
<ul>
<li><b>Landing page</b>: usually $1,500 to $6,000 with a professional team. With us from $2,400.</li>
<li><b>Company website</b> of 5 to 10 pages with a CMS: with us from $4,900.</li>
<li><b>WordPress to Webflow migration</b>: with us from $2,900.</li>
</ul>
<p>For full ranges and what drives them, read <a href="../blog/webflow-website-cost.html">how much a Webflow website costs</a>.</p>
"""),
("wfp-owner", "Who should pay for the plan: you or your agency?", """
<p>Put the site plan on <b>your own company account and card</b>, even when a studio builds the site. Then the domain, the hosting and the content stay yours if you ever change agency, and nobody can switch the site off over an unpaid invoice.</p>
<p>The usual setup looks like this: the studio designs and builds in its own workspace, then transfers the finished site to your workspace, and you buy the site plan there. On Agency and Freelancer workspaces the studio can also invite you as a free client, so you can edit content without buying a seat. Ask about this before the project starts, so there are no surprise seat costs after launch.</p>
"""),
("wfp-limits", "What happens when you hit a limit", """
<ul>
<li><b>Too many CMS items or pages</b>: you cannot add more until you move up a plan or clean up old items. 20,000 items on Premium is plenty for almost every company blog.</li>
<li><b>Too much bandwidth</b>: Webflow lets you go over for a short time, then asks you to buy a larger bandwidth block. Heavy images and self-hosted video are the usual cause.</li>
<li><b>Too many editors</b>: each extra person who edits needs a seat, or a free client seat if your agency's workspace includes them.</li>
</ul>
<p>Check your usage in the site settings every few months. It takes a minute and avoids an unexpected upgrade.</p>
"""),
("wfp-choose", "Which Webflow plan do you need?", """
<ol>
<li><b>Only a few pages, no blog?</b> Basic.</li>
<li><b>A blog, case studies, careers or any repeated content?</b> Premium.</li>
<li><b>More than one language?</b> Premium plus Localize.</li>
<li><b>Selling products?</b> An ecommerce plan, or Shopify for bigger stores.</li>
<li><b>A marketing team of five or more people editing every week?</b> Look at Team or Enterprise.</li>
</ol>
"""),
("wfp-save", "How to pay less for Webflow", """
<ul>
<li><b>Pay yearly.</b> Monthly billing costs 56 to 67% more on Premium and Basic.</li>
<li><b>Do not buy Premium for a site without a CMS.</b> Basic is enough.</li>
<li><b>Give writers Limited seats</b>, not Full seats.</li>
<li><b>Compress images and host long videos elsewhere</b> to stay inside your bandwidth.</li>
<li><b>Keep drafts on staging.</b> A site needs a paid plan only when it goes live on your domain.</li>
</ul>
<p>Prices change often. Always confirm the current numbers on Webflow's own pricing page before you buy.</p>
"""),
  ],
  faq=[("How much does Webflow cost per month?", "$15 a month for Basic and $25 a month for Premium when billed yearly, or $25 and $39 billed monthly. Seats, ecommerce and Localize are extra."),
       ("Is Webflow free?", "You can build on the free Starter plan, but it only publishes to a webflow.io address with 2 pages. A site on your own domain needs a paid site plan."),
       ("What happened to the Webflow CMS and Business plans?", "They were retired in 2026 and replaced by one Premium plan with 20,000 CMS items. Existing sites move to the new plans at renewal."),
       ("What is the difference between a site plan and a workspace plan?", "A site plan pays for one live website: hosting, domain, CMS. A workspace plan pays for the team space where people design and manage sites, including seats."),
       ("What is a Webflow seat?", "A paid place for one person in the workspace. A Full seat ($39 a month yearly) can design and publish; a Limited seat ($15) can edit content; a Free seat can only comment."),
       ("Does Webflow charge transaction fees?", "Only on the Standard ecommerce plan, at 2%. Plus and Advanced have no Webflow fee. Card processing fees from Stripe or PayPal apply on every plan."),
       ("Is Webflow more expensive than WordPress?", "Per month, usually yes. Per year, often not, because hosting, security and maintenance are included."),
       ("How much does it cost to build a Webflow website?", "A landing page usually costs $1,500 to $6,000 with a professional team, and a 5 to 10 page company site more. With Sorvel, websites start from $4,900 and landing pages from $2,400."),
  ],
),

dict(
  slug="restaurant-website-design",
  title="Restaurant Website Design: Scope, Menus & Booking | Sorvel",
  h1="Restaurant website design: what to include before you hire",
  card="A buying guide for restaurant owners: menus, reservations, local search and the scope to agree before a website redesign.",
  desc="Plan a restaurant website redesign with readable menus, clear booking paths and local search basics. Compare agency proposals and prepare a clear project brief.",
  cat="Hospitality", date="2026-11-06", svc=("websites", "website design and development"),
  cover=("c-restaurant-website-design", "A waiter carrying plates of salad and appetizers in a restaurant"),
  cover_credit=("Pixabay / Pexels", "https://www.pexels.com/photo/people-inside-restaurant-262978/"),
  lead="Commission a restaurant website around the decisions guests need to make: what to eat, where to go and how to book. This guide explains what to put in your brief and how to compare redesign proposals.",
  sections=[
("rwd-short", "The short answer", """
<p>A restaurant website design project should give guests a readable menu, accurate location details and a clear route to reservations or ordering. Before hiring an agency, agree who supplies the content, which booking system stays, what staff can edit and how launch will be checked.</p>
<div class="post-note"><b>Key takeaways</b><ul>
<li>Start with guest tasks, then choose the page structure and visual direction.</li>
<li>Ask for an editable text menu, with a downloadable version only as an extra.</li>
<li>Separate website work from booking subscriptions, photography and ongoing support.</li>
<li>Compare written deliverables rather than a homepage mockup or an unsupported promise of more bookings.</li>
</ul></div>
"""),
("rwd-scope", "What should a restaurant website include?", """
<p>Write down what you want guests to do before discussing colours. A neighbourhood restaurant might prioritise walk-ins and directions. A destination venue might need reservations and private dining enquiries. A takeaway business might make ordering its main action. Choose the main task for your venue and make the supporting information easy to find.</p>
<p>Use this example structure as a starting brief, then remove anything your team cannot keep current. These are suggested deliverables, not a required page count.</p>
<div class="post-table" role="region" aria-label="Suggested restaurant website scope" tabindex="0"><table>
<thead><tr><th>Page or section</th><th>Guest question</th><th>Ask the agency to deliver</th></tr></thead>
<tbody>
<tr><td>Home</td><td>Is this the right place?</td><td>Cuisine, atmosphere, location and the main action</td></tr>
<tr><td>Menus</td><td>What can I eat?</td><td>Editable dishes, descriptions, prices and menu categories</td></tr>
<tr><td>Reservations</td><td>Can I get a table?</td><td>Booking route, group policy and a contact fallback</td></tr>
<tr><td>Visit</td><td>How do I get there?</td><td>Address, service hours, directions and verified access details</td></tr>
<tr><td>Private dining</td><td>Can you host our event?</td><td>Approved room information and a routed enquiry form</td></tr>
</tbody></table></div>
<p>Keep your story and photography, but give them a job. Show the room to explain the atmosphere. Show dishes you actually serve. Stock photography can illustrate an editorial guide like this one; for your restaurant's sales pages, commission or supply photographs of the venue itself.</p>
<p>For example, brief a neighbourhood bistro around dinner menus, table reservations and finding the entrance. For a venue with an event room, add a separate enquiry route and approved room photographs. Treat these as planning examples, not a standard package: the right structure is the one your guests need and your staff can maintain.</p>
"""),
("rwd-menu", "Should your restaurant menu be a PDF or a web page?", """
<p>We recommend a text-based web menu as the main version. Let guests browse categories, read descriptions and check prices without interpreting a photograph of a printed sheet. Offer a PDF alongside it if guests need a download. Ask the designer to demonstrate the longest dish name and description on a narrow screen.</p>
<p>This recommendation follows two accessibility sources: the <a href="https://www.w3.org/WAI/tutorials/images/" target="_blank" rel="noopener">W3C Images Tutorial</a> and <a href="https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html" target="_blank" rel="noopener">WCAG guidance on non-text content</a>. Both explain that informative images need an equivalent text alternative. Do not make an image the only way to understand what you serve.</p>
<p>Agree a publishing process with the person who runs service. Who changes a dish, who approves its description, and who updates the printed menu? Ask for a demonstration using your content. Keep dietary statements under restaurant approval; a designer should never infer ingredients or make assurances about allergens.</p>
[[cta]]
"""),
("rwd-booking", "How should reservations and ordering work?", """
<p>Choose the booking or ordering workflow before approving the layout. Tell the agency which provider you already use and whether the project includes a link, an embedded widget or additional integration work. Ask the provider to confirm what your account supports. We would keep a working operational system unless there is a clear reason to replace it.</p>
<p>Make the handoff explicit. A reservation button should say what happens next. A private dining form should explain whether it sends an enquiry or confirms a booking. Decide how to handle large parties, unavailable dates and requests outside service hours. Do not present an enquiry receipt as a confirmed table.</p>
<p>Test a complete journey before launch: choose the venue, follow the booking route and check the confirmation. Include a visible phone or contact fallback when the external service is unavailable. Ask who owns troubleshooting after launch, especially where responsibility passes from the website team to the booking provider.</p>
"""),
("rwd-budget", "What changes the cost of restaurant website design?", """
<p>Ask for a quote against an agreed brief rather than a price for “a restaurant website.” We have not included market price ranges here because an unsupported benchmark would make different scopes look comparable. Use the <a href="../blog/website-redesign-cost.html">website redesign cost guide</a> to organise the discussion, then confirm the actual deliverables in your proposal.</p>
<div class="post-table" role="region" aria-label="Restaurant website proposal comparison" tabindex="0"><table>
<thead><tr><th>Scope item</th><th>Define in the quote</th><th>Confirm separately</th></tr></thead>
<tbody>
<tr><td>Menu management</td><td>Content entry, categories and staff editing</td><td>Who supplies and approves future changes</td></tr>
<tr><td>Reservations</td><td>Link, widget or agreed integration</td><td>Provider subscriptions and transaction terms</td></tr>
<tr><td>Photography and copy</td><td>Existing assets or commissioned content</td><td>Usage rights and approval responsibilities</td></tr>
<tr><td>Multiple locations</td><td>Shared templates and venue-specific content</td><td>Different hours, menus and booking accounts</td></tr>
<tr><td>Launch and support</td><td>Redirects, testing, training and handover</td><td>Hosting, maintenance and later changes</td></tr>
</tbody></table></div>
<p>Request the same scope from each supplier. Mark exclusions, revision arrangements, content responsibilities and recurring fees beside the project total. Ask what happens if the booking requirement changes after design approval. A useful quote should make that decision understandable before work starts.</p>
<p>Ask suppliers to identify optional work explicitly. A seasonal campaign page, translated menu or new location can become a later phase if it is not needed for launch. Have the agency explain what can reuse the agreed design and what would require a new layout. Keep those assumptions beside the quote so a lower total does not conceal a missing requirement.</p>
"""),
("rwd-platform", "Which platform should you ask the agency to use?", """
<p>Start with an editing test rather than a platform preference. Ask the proposed team to show how your manager would change opening hours, replace a menu and publish a new photograph. Decide who will hold the account and who can recover access if the original supplier is unavailable.</p>
<p>We would choose between a custom build and a template by testing your actual content and booking workflow. A template proposal should identify its limits and the changes included. A custom proposal should explain what the extra design work solves. Neither label replaces a practical demonstration.</p>
<p>Ask for ownership and handover terms in writing: domain access, site administration, content files, image rights and any continuing maintenance arrangement. Discuss portability before signing. Keep your restaurant's operational accounts under your control, with the agency given the access it needs to do the work.</p>
"""),
("rwd-search", "What should the brief say about local search and AI answers?", """
<p>Give each location a clear identity and keep its name, address, hours and menu information consistent. Ask for restaurant structured data that describes the visible content. <a href="https://developers.google.com/search/docs/appearance/structured-data/local-business" target="_blank" rel="noopener">Google's Local Business documentation</a> and the <a href="https://schema.org/Restaurant" target="_blank" rel="noopener">Schema.org Restaurant definition</a> both document restaurant information such as address, opening hours and menu URLs.</p>
<p>Write direct answers to real guest questions: where to park, how to request a group booking and which menu is served at lunch. Publish only details the restaurant can confirm. Put the answer beside the relevant menu or visit information, rather than hiding everything inside promotional copy.</p>
<p>Keep expectations realistic. Google's <a href="https://developers.google.com/search/docs/appearance/ai-features" target="_blank" rel="noopener">AI search guidance</a> and <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies" target="_blank" rel="noopener">structured data policies</a> do not guarantee search appearances. We would commission clear content and correct implementation, and reject a promise of guaranteed AI citations or rankings.</p>
"""),
("rwd-redesign", "How do you protect existing pages during a redesign?", """
<p>Give the agency a list of your existing pages before it proposes replacements. Identify menu links, location pages, event pages and campaign destinations that still matter. Decide which URLs should stay and which need a replacement. Include old PDF menus if guests or other websites still link to them.</p>
<p>When a URL permanently changes, ask for a direct permanent redirect to the relevant replacement. Google documents HTTP <b>301</b> and <b>308</b> for this purpose in both its <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes" target="_blank" rel="noopener">site move guide</a> and <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects" target="_blank" rel="noopener">redirect documentation</a>. Request a URL map and test it; do not accept “SEO included” as the whole handover.</p>
<p>Keep the current site available until the replacement is approved. Assign someone to verify menus and hours immediately before launch. After the switch, check representative old links, booking routes and contact messages again. A successful design review is only part of accepting the finished website.</p>
"""),
("rwd-checklist", "What should you check before accepting the website?", """
<p>Put acceptance checks in the brief so both sides know what “finished” means. Our suggested checklist is:</p>
<ol>
<li>Read the menu on a phone without sideways page scrolling.</li>
<li>Change a dish and opening hours using the staff account.</li>
<li>Complete a reservation through the agreed provider's test process.</li>
<li>Send an event enquiry and confirm the right person receives it.</li>
<li>Open the navigation and booking controls using a keyboard.</li>
<li>Check venue details, image descriptions and approved dietary wording.</li>
<li>Follow old links and confirm the agreed redirects.</li>
<li>Receive account access, training notes and support contacts.</li>
</ol>
<p>Agree how test bookings will be identified and removed. Use test details in forms, and ask staff to confirm receipt without creating real reservations or service work. Record issues in a shared list with an owner, then repeat affected checks after fixes. Keep that record with the handover.</p>
<p>Include the person who handles daily updates in the final review. Give them an ordinary task without talking them through each click. If the task needs a developer or an undocumented workaround, resolve that before accepting the handover. Training should use your real menu structure and the actual staff permissions.</p>
"""),
("rwd-hire", "How do you choose a restaurant website design agency?", """
<p>Ask each candidate to walk through a menu update, a mobile booking journey and a launch checklist. Discuss who will build the site and who will answer questions after handover. Use our <a href="../blog/how-to-choose-a-web-design-agency.html">agency selection questions</a> to compare the answers.</p>
<p>Send a brief with your current address, location list, menu files, booking provider, photographs and the staff member responsible for updates. Add what must stay and what is failing today. The <a href="../blog/website-brief-template.html">website brief template</a> can help organise those inputs.</p>
<p>For our <a href="../services/websites.html">website design and development service</a>, we would turn that brief into an agreed structure, design direction and build scope. Ask us to separate essentials from later additions. You should be able to explain what you are buying, who supplies each input and how you will know it is ready to launch.</p>
"""),
  ],
  faq=[
    ("What should a restaurant website include?", "We recommend an editable menu, accurate visit information and a clear reservation or ordering route. Add private dining and other sections when they support a real service your team can maintain."),
    ("How much does restaurant website design cost?", "Request a written quote against your menu, locations, booking workflow and content requirements. Compare recurring provider fees and support separately from the design and build."),
    ("Can we keep our existing reservation system?", "Ask the agency to scope a link, widget or integration with your current provider. Confirm the exact account capabilities with the provider before approving the work."),
    ("Should we use a PDF menu?", "We recommend a readable text menu as the main version, with a PDF download as an extra. Do not rely on a photograph as the only way to understand the menu."),
    ("Do different restaurant locations need separate pages?", "We recommend separate location pages when menus, hours, directions or booking routes differ. Ask for shared templates so each venue can publish accurate details without rebuilding the layout."),
    ("Can restaurant staff update the website?", "Make a staff editing demonstration an acceptance requirement. Ask the agency to show a menu change and an hours update using the permissions your team will actually receive."),
    ("Will a redesign guarantee more reservations?", "Do not treat a booking increase as a guaranteed outcome. Define the guest journeys you want to improve, agree the checks and evaluate results using your actual booking data."),
    ("What should we send an agency for a quote?", "Send your current website, menus, locations, booking provider and available content, together with the problems you need to solve. Identify who approves content and who will manage updates."),
  ],
),
dict(
  slug="dental-website-design",
  title="Dental Website Design 2026: Cost, Must-Haves and HIPAA",
  h1="Dental website design in 2026: what it costs and what it needs",
  card="What a dental practice website costs in 2026, the pages and features that bring in new patients, and how to handle forms and booking safely.",
  desc="Dental website design in 2026: real price ranges, the pages that win new patients, online booking, HIPAA-safe forms, local SEO and how to choose a designer.",
  cat="Healthcare", date="2026-11-08", svc=("websites", "website design and development"),
  cover=("c-dental-website-design", "A bright modern dental clinic with glass treatment rooms"),
  lead="A dental website has one job: turn a local search into a booked appointment. Here is what a good one costs in 2026, what it must include, and the mistakes that quietly cost practices new patients.",
  sections=[
("dw-short", "The short answer", """
<p>A professional dental website usually costs <b>$2,000 to $8,000</b> on a template from a dental marketing company, and <b>$10,000 to $30,000</b> for a custom design for one location. Multi-location groups often spend more. Running costs for hosting, forms, booking and updates add a monthly fee on top.</p>
<p>Whatever you spend, the site needs the same core: clear treatment pages, real photos of the practice and team, visible prices or insurance information, online booking, fast mobile pages, and forms that keep patient data safe.</p>
<div class="post-note"><b>Key takeaways</b><p>Patients choose a dentist on their phone in a few minutes, so mobile speed and a visible "Book" button matter more than effects. Never collect health information through a standard website form. A custom site pays off when you compete for high-value treatments such as implants, Invisalign or cosmetic work.</p></div>
<p>Running a therapy or counselling practice instead? See our guide to <a href="../blog/therapist-website-design.html">therapist website design</a>.</p>
"""),
("dw-cost", "How much does a dental website cost?", """
<div class="post-table" role="region" aria-label="Dental website cost by type" tabindex="0"><table>
<thead><tr><th>Option</th><th>Upfront cost</th><th>Good for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td><b>DIY builder</b></td><td>$0 to $500</td><td>A brand-new practice on a tight budget</td><td>Looks like every other DIY site; slow; no strategy</td></tr>
<tr><td><b>Dental marketing company template</b></td><td>$2,000 to $8,000</td><td>Single practices that want something fast</td><td>Monthly contracts, and often you do not own the site</td></tr>
<tr><td><b>Custom design, one location</b></td><td>$10,000 to $30,000</td><td>Practices growing implants, ortho or cosmetic work</td><td>Needs a clear brief and real photos</td></tr>
<tr><td><b>Multi-location or group</b></td><td>$30,000 and up</td><td>DSOs and groups with several clinics</td><td>Location pages, booking per clinic, many editors</td></tr>
</tbody></table></div>
<p>These are typical market ranges in 2026. With Sorvel, a custom practice website starts from $4,900, and a single landing page for one treatment, for example implants, starts from $2,400. You get a written plan and a fixed price within 24 hours.</p>
<p>Before you sign with a dental marketing company, ask one question: <b>who owns the website if we leave?</b> Many template packages are rented. When the contract ends, the site goes with it.</p>
[[cta]]
"""),
("dw-pages", "The pages a dental website needs", """
<ul>
<li><b>Home</b>: who you are, where you are, what you treat, and a booking button in the first screen.</li>
<li><b>One page per treatment</b>: cleaning and check-ups, whitening, implants, Invisalign or braces, veneers, emergency dentistry, children's dentistry. Separate pages rank for separate searches; one "Services" page with a list ranks for nothing.</li>
<li><b>Team</b>: real photos of each dentist with qualifications. People book with a person, not a logo.</li>
<li><b>Prices, insurance and finance</b>: even "from" prices or the insurers you accept remove the biggest doubt.</li>
<li><b>New patients</b>: what the first visit looks like, how long it takes, what to bring.</li>
<li><b>Location and contact</b>: map, parking, opening hours, phone number that can be tapped on mobile.</li>
<li><b>Reviews</b>: real patient reviews, ideally pulled from Google so they stay current.</li>
<li><b>Emergency page</b>: one of the most searched dental terms. Show same-day availability and a phone number.</li>
</ul>
"""),
("dw-booking", "Online booking: the feature that pays for the site", """
<p>Many patients look for a dentist in the evening, when the practice is closed. If the site only says "call us", a good share of them will book with the next practice that lets them pick a time online.</p>
<ul>
<li>Use the booking tool that connects to your practice management software, so the front desk does not retype appointments.</li>
<li>Put a "Book online" button in the header on every page, and repeat it at the end of each treatment page.</li>
<li>Let new patients choose the reason for the visit, so the right slot length is booked.</li>
<li>Keep a phone number next to the button. Older patients and emergencies still call.</li>
</ul>
"""),
("dw-hipaa", "Forms, patient data and HIPAA", """
<p>This is where many dental websites get it wrong. In the US, health information sent through your website is protected under HIPAA, and every vendor that handles it on your behalf needs a Business Associate Agreement (BAA) with you. Similar rules apply in other countries, such as GDPR in the EU and UK.</p>
<div class="post-table" role="region" aria-label="Which website forms are safe for patient data" tabindex="0"><table>
<thead><tr><th>Form</th><th>Safe for health details?</th><th>What to do</th></tr></thead>
<tbody>
<tr><td><b>Standard website form</b> (Webflow, Framer, basic WordPress plugins)</td><td>No</td><td>Use only for general questions; ask people not to share health details</td></tr>
<tr><td><b>HIPAA-ready form tool with a signed BAA</b></td><td>Yes, if set up correctly</td><td>Embed or link it for new-patient forms and medical history</td></tr>
<tr><td><b>Patient portal or booking system</b></td><td>Yes, if the vendor signs a BAA</td><td>Best place for records, documents and anything clinical</td></tr>
</tbody></table></div>
<p>Webflow's own terms say its platform should not be used for protected health information, so on a Webflow dental site we keep the marketing pages on Webflow and send intake forms and booking to a specialised tool. The same approach works on Framer and WordPress. Also check analytics and ad tracking scripts: they should not run on pages where patients enter health details.</p>
<p>This is not legal advice. Ask your compliance adviser to confirm your setup.</p>
"""),
("dw-local", "Local SEO: how patients find you", """
<p>Most dental searches are local: "dentist near me", "emergency dentist" plus a city, "Invisalign" plus a neighbourhood. To show up:</p>
<ol>
<li><b>Complete your Google Business Profile</b>: categories, hours, photos, booking link, and replies to every review.</li>
<li><b>Use the same name, address and phone number</b> on the website, Google and directories.</li>
<li><b>Write real treatment pages</b> that answer what patients ask: cost, pain, recovery time, how many visits.</li>
<li><b>Add a page per location</b> if you have more than one clinic, with its own address, team and photos.</li>
<li><b>Add structured data</b> for your practice (Dentist schema), opening hours and FAQs, so Google and AI assistants can read the key facts.</li>
</ol>
<p>Patients now also ask ChatGPT and Google's AI answers which dentist to choose. Clear, factual pages with prices, treatments and reviews are what those tools quote.</p>
"""),
("dw-design", "Design that builds trust", """
<ul>
<li><b>Real photography</b> of the clinic, team and equipment. Stock photos of perfect smiles make every practice look the same.</li>
<li><b>Calm, clean layouts</b> with plenty of space. Many patients feel anxious about the dentist; the site should feel reassuring, not loud.</li>
<li><b>Before and after galleries</b> for cosmetic treatments, with patient consent.</li>
<li><b>Accessible design</b>: readable text sizes, good contrast, keyboard-friendly forms. Aim for WCAG 2.1 AA, which also helps older patients.</li>
<li><b>Fast mobile pages</b>: compress photos and keep heavy video off the first screen.</li>
</ul>
"""),
("dw-platform", "Which platform: WordPress, Webflow or Framer?", """
<div class="post-table" role="region" aria-label="Platforms for dental websites" tabindex="0"><table>
<thead><tr><th>Platform</th><th>Best for</th><th>Keep in mind</th></tr></thead>
<tbody>
<tr><td><b>Webflow</b></td><td>A polished custom site the team can edit easily</td><td>Use external tools for intake forms and booking</td></tr>
<tr><td><b>WordPress</b></td><td>Large content sites and many plugins</td><td>Needs regular updates and security work</td></tr>
<tr><td><b>Framer</b></td><td>A fast, design-led site for one practice</td><td>Simpler CMS; external tools for forms</td></tr>
<tr><td><b>Dental marketing platforms</b></td><td>All-in-one packages</td><td>Usually rented, with long contracts</td></tr>
</tbody></table></div>
<p>More detail: <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a> and <a href="../blog/webflow-pricing.html">Webflow pricing in 2026</a>.</p>
"""),
("dw-running", "Running costs after launch", """
<p>Plan for a monthly budget as well as the build. The usual items are hosting (on Webflow, for example, $25 a month for a site with a CMS on yearly billing), a HIPAA-ready form or intake tool, the online booking tool, a review tool if you use one, and some design or content time for new treatments and offers. Template packages from dental marketing companies bundle these into one monthly fee, which is simpler but usually costs more over a few years.</p>
<p>Ask every vendor for the full yearly cost, not only the monthly price, and check what happens to your site, domain and content if you cancel.</p>
"""),
("dw-mistakes", "Common mistakes on dental websites", """
<ul>
<li>One "Services" page instead of a page per treatment.</li>
<li>No prices, no insurance information, no finance options.</li>
<li>A booking button hidden at the bottom of the contact page.</li>
<li>Collecting medical history through a normal contact form.</li>
<li>Stock photos instead of the real team.</li>
<li>A site rented from an agency, so the practice cannot move it or edit it.</li>
</ul>
"""),
("dw-hire", "How to brief a designer for a dental website", """
<p>Send a short brief with: the treatments that matter most to the business, your locations, the booking and practice software you use, the insurers you accept, three websites you like and why, and who will update the site. Our <a href="../blog/website-brief-template.html">website brief template</a> covers the rest. If your current site is the problem, read <a href="../blog/website-redesign-cost.html">what a website redesign costs</a>.</p>
<p>Legal and medical practices share many of the same needs, so our <a href="../blog/law-firm-website-design.html">law firm website guide</a> is useful too.</p>
"""),
  ],
  faq=[("How much does a dental website cost?", "Typically $2,000 to $8,000 for a template from a dental marketing company and $10,000 to $30,000 for a custom site for one location, plus monthly costs for hosting, booking and forms. With Sorvel, custom websites start from $4,900."),
       ("What pages should a dental website have?", "Home, one page per treatment, team, prices or insurance, new patients, emergency dentistry, reviews, and location and contact."),
       ("Can I use a normal contact form on a dental website?", "Only for general questions. Health details and medical history should go through a HIPAA-ready form or patient portal whose vendor signs a Business Associate Agreement."),
       ("Is Webflow HIPAA compliant?", "Webflow's terms say it should not be used for protected health information. Use Webflow for the public pages and an external HIPAA-ready tool for intake forms and booking."),
       ("Should a dental website show prices?", "Yes, at least starting prices or the insurers you accept. Price is one of the main questions patients have, and clear answers bring more bookings."),
       ("How long does it take to build a dental website?", "Usually 3 to 6 weeks for a custom single-location site, depending on content, photos and the booking setup."),
       ("Do I need online booking on my dental website?", "It is strongly recommended. Many patients search outside office hours and book with the first practice that lets them choose a time online."),
       ("How do dental practices rank on Google?", "A complete Google Business Profile, consistent name, address and phone number, a page per treatment and location, reviews, and fast mobile pages."),
  ],
),

dict(
  slug="construction-website-design",
  title="Construction Website Design: Cost, Pages & Hiring | Sorvel",
  h1="Construction website design: cost, scope and choosing an agency",
  card="What to commission for a construction company website: service pages, project proof, quote forms, costs and the checks to make before hiring an agency.",
  desc="Plan a construction company website that helps buyers assess your work and request a quote. Compare scope, costs, project pages and agency proposals.",
  cat="Construction", date="2026-11-10", svc=("websites", "website design and development"),
  cover=("c-construction-website-design", "Two construction workers in hard hats reviewing plans at a worksite"),
  cover_credit=("Anamul Rezwan / Pexels", "https://www.pexels.com/photo/two-man-holding-white-paper-1216589/"),
  lead="A construction website should help the right client understand your work, check your experience and send a useful enquiry. Here is what to commission, what affects the price and how to assess an agency before signing.",
  sections=[
("cwd-short", "The short answer", """
<p>Construction website design should connect your services, real project experience and service area to a clear enquiry route. At Sorvel, website design and build starts from <b>$4,900 USD as of November 2026</b>; your quote should define the pages, content, integrations and handover rather than promise a standard result for every contractor.</p>
<div class="post-note"><b>Key takeaways</b><ul>
<li>Brief the site around the projects you want, not every service you could deliver.</li>
<li>Use factual project pages to show your role, scope and working process.</li>
<li>Ask enquiry questions that help your team decide whether a project fits.</li>
<li>Compare agencies against the same content, launch and ownership requirements.</li>
</ul></div>
"""),
("cwd-buyers", "Who should your construction website help you win?", """
<p>Before asking for a homepage design, describe the buyer you want to hear from. A homeowner planning an extension needs different information from a facilities manager reviewing a commercial fit-out contractor. Trying to give both the same sales journey can leave neither with a clear next step.</p>
<p>For residential work, we would explain the work you take on, the areas you cover and what happens after an enquiry. Show relevant completed projects and describe how an initial conversation develops into an agreed scope. If you do not handle minor repairs, make that clear without sounding dismissive.</p>
<p>For commercial work, we would organise experience by sector and project type. Give procurement teams an easy route to company information and approved capability documents. Publish credentials only when they are current and yours to use. Do not invent certifications, safety records or contract values to make the business look larger.</p>
<p>Write a simple project filter for the brief: who the buyer is, what work fits, where it happens and what you need to learn before responding.</p>
<p>For example, a renovation contractor could organise the site around extensions and whole-home refurbishments, then state which enquiries belong with another trade. A commercial specialist could lead with occupied-building experience and its approach to coordination. These are planning examples, not claims about your business: replace them with the capabilities your team can explain and support.</p>
"""),
("cwd-pages", "Which pages should a construction company website include?", """
<p>Start with a structure you can support with accurate content. The table below is a suggested scope, not a mandatory page count. A focused contractor may combine sections; a company with distinct divisions may need separate journeys.</p>
<div class="post-table" role="region" aria-label="Suggested construction website pages" tabindex="0"><table>
<thead><tr><th>Page</th><th>Buyer question</th><th>Content to supply</th></tr></thead>
<tbody>
<tr><td>Home</td><td>Are you relevant to my project?</td><td>Specialism, coverage, selected work and the main contact route</td></tr>
<tr><td>Services</td><td>Do you handle this kind of work?</td><td>Scope, exclusions, process and relevant project links</td></tr>
<tr><td>Projects</td><td>Have you done comparable work?</td><td>Approved photographs, your role and factual project summaries</td></tr>
<tr><td>About</td><td>Who will I be working with?</td><td>Real team information and verifiable company details</td></tr>
<tr><td>Request a quote</td><td>What should I send?</td><td>Useful qualification questions and an honest next-step explanation</td></tr>
</tbody></table></div>
<p>Ask the agency to connect these pages. A service page should lead to related work; a project should lead to the relevant service and enquiry route. Do not leave visitors to assemble the connection from a gallery of unexplained photographs.</p>
"""),
("cwd-projects", "What makes a contractor project page convincing?", """
<p>Write a project page around evidence you have permission to publish. Explain the type of building, the client's requirement, your responsibility and the work completed. Distinguish the main contractor's role from a specialist package or subcontract. A clear, modest description is more useful than an unsupported claim that you transformed everything.</p>
<p>Choose photographs that explain the work: context, progress where appropriate, and the finished details. Get approval before showing private interiors, identifying a client or naming a location. Keep stock photographs out of your completed-project portfolio; the cover of an editorial article is a different use.</p>
<p>Ask for a reusable project template and an editing demonstration. Your team should be able to publish another approved project without commissioning a fresh layout. Agree who prepares the text and image descriptions, and who checks the information before publication.</p>
<p>A useful template can include the brief, your role, the agreed work, practical constraints and photographs of the result. Ask the agency to design it using your least polished approved project as well as your strongest one. That tests whether the system remains useful when the next job has fewer images or less material available.</p>
[[cta]]
"""),
("cwd-budget", "How much does construction website design cost?", """
<p>As of <b>November 2026</b>, Sorvel's website design and build starts from <b>$4,900 USD</b>, as published on our <a href="https://sorvel.agency/pricing">pricing page</a> and <a href="https://sorvel.agency/services/websites">website service page</a>. This is our starting price, not a construction-industry average or a promise that every requirement fits the base scope.</p>
<p>Ask for a written proposal that separates design and development from photography, copywriting, hosting and ongoing work. Describe the project templates, service content and enquiry workflow before comparing totals. For broader planning, our <a href="../blog/website-redesign-cost.html">website redesign cost guide</a> explains the distinction between a refresh and a rebuild.</p>
<div class="post-table" role="region" aria-label="Construction website cost and scope decisions" tabindex="0"><table>
<thead><tr><th>Cost item</th><th>Budget decision</th><th>Confirm in the proposal</th></tr></thead>
<tbody>
<tr><td>Sorvel design and build</td><td>From $4,900 USD</td><td>Exact agreed layouts, content and launch scope</td></tr>
<tr><td>Project portfolio</td><td>Reusable template or different layouts</td><td>Who writes and enters the initial projects</td></tr>
<tr><td>Photography and copy</td><td>Existing assets or new content</td><td>Production, approvals and usage rights</td></tr>
<tr><td>Enquiry workflow</td><td>Basic form or additional integration</td><td>Routing, testing and provider dependencies</td></tr>
<tr><td>After launch</td><td>Staff updates or retained support</td><td>Hosting, maintenance and change arrangements</td></tr>
</tbody></table></div>
<p>Request optional items as separate decisions. A recruitment section or additional sector page may be useful, but it should not distract from the initial buying journey. Agree how a new requirement affects the quote before design begins.</p>
<p>Compare the content-entry allowance carefully. Building a project template and preparing every historical project are different tasks. Decide which work will be ready for launch, who selects and captions the photographs, and what happens to unfinished material. Put that agreement beside the fee so missing content does not become an unexpected extra later.</p>
"""),
("cwd-form", "What should a request-a-quote form ask?", """
<p>We would begin with contact details, project type, location, a short description and preferred timing. Add an indicative budget question when your team will use the answer to assess fit. Explain whether the visitor is requesting a conversation, a site visit or a detailed estimate. Do not label an automated acknowledgement as a quotation.</p>
<p>Keep questions proportionate to that first step. If drawings or tender documents are needed, agree a suitable submission process rather than casually adding an upload field. Define where enquiries go, who monitors them and what the form should say when submission fails.</p>
<p>Require visible labels and instructions for information users need to supply. The <a href="https://www.w3.org/WAI/tutorials/forms/" target="_blank" rel="noopener">W3C forms tutorial</a> and <a href="https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html" target="_blank" rel="noopener">WCAG guidance on labels and instructions</a> support this approach. Ask the agency to test errors and keyboard use as part of the real enquiry journey.</p>
"""),
("cwd-search", "How should you brief local SEO and AI search?", """
<p>Write service pages that answer genuine buying questions: what you build, where you work, what is included and how a project starts. Put approved company details in readable text. If you have useful local project experience, describe it accurately; do not create near-identical pages that merely swap town names.</p>
<p>Ask the agency to choose the appropriate business markup and keep it consistent with visible content. <a href="https://schema.org/GeneralContractor" target="_blank" rel="noopener">Schema.org defines GeneralContractor</a> within its local-business hierarchy; <a href="https://developers.google.com/search/docs/appearance/structured-data/local-business" target="_blank" rel="noopener">Google's Local Business documentation</a> recommends using the most specific applicable subtype. The correct choice depends on what your business actually does.</p>
<p>Use short, direct answers for common buyer questions, followed by useful detail and supporting project links. Google's <a href="https://developers.google.com/search/docs/appearance/ai-features" target="_blank" rel="noopener">AI search guidance</a> stresses established SEO practices rather than special AI requirements. It and Google's <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies" target="_blank" rel="noopener">structured data policies</a> make clear that search appearances are not guaranteed.</p>
"""),
("cwd-hire", "How do you choose a construction website design agency?", """
<p>Ask the agency to explain how it would present your services and project evidence before evaluating visual style. A portfolio matters, but so does the ability to identify missing content and turn your team's knowledge into a useful structure. Ask who writes, designs, builds and checks the finished site.</p>
<p>Request a practical walkthrough: add a project, change a service description and send an enquiry to the intended recipient. Discuss account ownership, access recovery and what you receive at handover. If subcontractors or paid tools are involved, ask what you will depend on after the project ends.</p>
<p>Use the same brief with each candidate. Compare exclusions, content responsibilities, revisions, testing and support alongside the fee. Our <a href="../blog/how-to-choose-a-web-design-agency.html">agency selection guide</a> has questions you can bring to that discussion. Reject invented case studies and promised rankings, even when the proposal looks polished.</p>
"""),
("cwd-check", "What should you check before accepting the new site?", """
<p>Include an acceptance checklist in the proposal. Use your own service names, real project content and normal staff permissions rather than a carefully prepared demonstration:</p>
<ol>
<li>Find a relevant service and completed project on a phone.</li>
<li>Check coverage, company details and every published credential.</li>
<li>Submit a test enquiry and confirm the correct recipient receives it.</li>
<li>Test form labels, validation and keyboard navigation.</li>
<li>Publish an approved project using the staff account.</li>
<li>Check important old links and the agreed handling of changed URLs.</li>
<li>Confirm account access, training notes and support responsibilities.</li>
</ol>
<p>Keep a shared issues list, assign owners and retest the affected journey after fixes. Review the site with the person who will handle enquiries, not only the person who approved the design. Decide how you will distinguish suitable project requests from spam or work you do not take on.</p>
"""),
("cwd-brief", "What should you send us for a fixed website quote?", """
<p>Send your current site, the services and locations you want to promote, representative project material and the problems you want to solve. Identify who approves content and who will maintain it. Include any tender, CRM or recruitment workflow the new site must support.</p>
<p>Tell us what a useful enquiry looks like for your team. You might need a project location and outline before arranging a call, or an initial brief before deciding whether to review tender documents. Agree that first decision with the person who handles new business, then make the website support it. Keep confidential project information out of the initial public brief.</p>
<p>Use our <a href="../blog/website-brief-template.html">website brief template</a> if you need a starting document. A useful brief does not require finished copy or a complete design specification. It needs enough detail to separate launch essentials from later improvements.</p>
<p>For our <a href="../services/websites.html">website design and development service</a>, we would use those inputs to agree the structure, design direction, build requirements and acceptance checks. Send the work you want to win and what currently blocks the enquiry. That gives us a concrete problem to design around.</p>
"""),
  ],
  faq=[
    ("How much does a construction company website cost?", "Sorvel's website design and build starts from $4,900 USD as of November 2026. Request an exact scope for your service pages, portfolio, content and enquiry workflow; this is a Sorvel starting price, not an industry average."),
    ("What should a construction website include?", "We recommend clear service information, real project evidence, company details, coverage and a useful request-a-quote route. Add recruitment, sectors or tender resources when they serve an identified need."),
    ("Do contractors need separate service pages?", "We recommend separate pages when buyers need materially different information to assess the work. Each page should explain its scope and link to relevant projects rather than repeat the same generic sales copy."),
    ("Can a construction website help attract better enquiries?", "Design the content and form around the work you want, where you operate and what you need to assess fit. Evaluate the result using actual enquiry quality rather than treating higher traffic as proof of success."),
    ("Should we publish project budgets and client names?", "Publish them only when the information is accurate and approved for public use. A project page can still explain your role, scope and working process without disclosing confidential details."),
    ("Which platform is best for a contractor website?", "Ask the agency to demonstrate your portfolio editing and enquiry workflow on its proposed platform. Choose against staff needs, ownership and support requirements rather than a platform label alone."),
    ("Does SEO or AI optimisation guarantee leads?", "No agency should promise guaranteed search appearances or orders. Commission useful content, sound technical implementation and measurable enquiry journeys, then review actual performance."),
    ("What do you need to quote a construction website redesign?", "Send your current site, priority services, coverage, project content and required enquiry workflows. Identify who supplies and approves content, and which functions must work at launch."),
  ],
),
dict(
  slug="vacation-rental-website-design",
  title="Vacation Rental Website With Direct Booking (2026) | Sorvel",
  h1="Vacation rental website design: how to get direct bookings in 2026",
  card="What a direct booking website for vacation rentals costs, which booking engine to use, and how to turn Airbnb guests into direct repeat guests.",
  desc="How to build a vacation rental website that takes direct bookings in 2026: costs, booking engines, calendar sync, payments, SEO and what to avoid with Airbnb.",
  cat="Hospitality", date="2026-11-13", svc=("websites", "website design and development"),
  cover=("c-vacation-rental-website-design", "A turquoise swimming pool in a tropical garden at a holiday villa"),
  lead="Every booking that comes through your own website skips the platform fee and gives you the guest's email. Here is what a direct booking site for vacation rentals costs, which tools run it, and how to get guests to actually use it.",
  sections=[
("vr-short", "The short answer", """
<p>A vacation rental direct booking website has two parts: a <b>booking engine</b> that handles availability, prices and payments, and a <b>website</b> that makes guests trust you enough to book. The booking engine usually comes from your property management software (PMS) for a monthly fee. The website can be the PMS's built-in template, or a custom design that embeds the same booking engine.</p>
<p>Built-in templates cost little and launch fast. A custom site costs more upfront but looks like a real brand, ranks better for local searches and converts more of the guests you already have.</p>
<div class="post-note"><b>Key takeaways</b><p>Platforms charge hosts a large share of each booking (Airbnb has moved most hosts to a host-only fee of around 15%), so even a few direct bookings a month can pay for a site. Use a booking engine with two-way calendar sync so you never double-book. Your best source of direct bookings is past guests and people who search your property or area by name, so plan for repeat stays, not just Google traffic.</p></div>
<p>Selling or managing homes as well? See our guide to <a href="../blog/real-estate-website-design.html">real estate website design</a>.</p>
"""),
("vr-why", "Why direct bookings matter more in 2026", """
<p>Airbnb has been switching hosts to a single host-only service fee. For most hosts on that model the fee is about 15.5% of the booking, and the change rolled out region by region through 2025 and 2026. Guests now see one all-in price, and the host pays the whole platform fee.</p>
<p>That makes the maths of a direct booking site simple. If your average stay is $1,200 and you pay around 15% to a platform, every booking that comes direct saves you about $180. Ten direct stays a year saves $1,800, which covers the running costs of most booking engines. A good site also gives you something a platform never will: the guest's email address and the freedom to invite them back.</p>
<p>Direct bookings do not replace Airbnb, Vrbo or Booking.com. Those platforms still bring most first-time guests. The goal is to win the second stay, the referral and the guest who found you on Instagram or Google and wants to book with the owner.</p>
"""),
("vr-tools", "Which booking engine should you use?", """
<p>Most hosts should not build a booking system from scratch. Use the one in your PMS, because it already knows your calendars, rates and cleaning rules. These are common options for small and mid-size hosts. Prices are as of November 2026 and change often, so check before you sign.</p>
<div class="post-table" role="region" aria-label="Vacation rental booking engines compared" tabindex="0"><table>
<thead><tr><th>Tool</th><th>Typical starting price</th><th>Direct booking fee</th><th>Good for</th></tr></thead>
<tbody>
<tr><td><b>Lodgify</b></td><td>From about $23/month on annual billing</td><td>0% booking fees, payments through Stripe</td><td>Hosts who want a website builder and channel manager in one</td></tr>
<tr><td><b>OwnerRez</b></td><td>From about $40/month for one property, plus about $15/month for a hosted site</td><td>0% booking fees</td><td>Owners who want deep control of rates, rules and automation</td></tr>
<tr><td><b>Hospitable</b></td><td>Professional plan from about $59/month with a direct site</td><td>Small percentage, depending on the direct booking plan</td><td>Hosts already using it for guest messaging</td></tr>
<tr><td><b>Hostaway</b></td><td>Custom quote, usually per property</td><td>Depends on plan</td><td>Larger managers with many units</td></tr>
</tbody></table></div>
<p>What matters more than the logo: two-way sync with Airbnb, Vrbo and Booking.com (API connections are more reliable than basic iCal links), secure card payments with deposits and damage protection, automatic taxes, and a booking widget you can embed on any website. Several of these tools can also list your property on Google Vacation Rentals, which shows your direct price next to the platforms in Google search.</p>
[[cta]]
"""),
("vr-template", "Built-in template or custom website?", """
<p>Every PMS above offers a website template. It is the fastest way to get a booking page online. The trade-off is that it looks like thousands of other rental sites, you get limited control over pages and SEO, and you usually cannot move the design if you change PMS later.</p>
<div class="post-table" role="region" aria-label="Template vs custom vacation rental website" tabindex="0"><table>
<thead><tr><th>Option</th><th>Upfront cost</th><th>Launch time</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><b>PMS template</b></td><td>Included or a small monthly fee</td><td>Days</td><td>One or two units, testing direct bookings</td></tr>
<tr><td><b>Custom landing page with booking widget</b></td><td>From $2,400 with Sorvel</td><td>1 to 2 weeks</td><td>A single standout property or villa</td></tr>
<tr><td><b>Custom brand website</b></td><td>From $4,900 with Sorvel</td><td>3 to 6 weeks</td><td>Several properties, a local brand, or a management company that also wins owners</td></tr>
</tbody></table></div>
<p>A custom site makes sense when your property is the product: a design villa, a cabin with a story, a portfolio of apartments in one city. It also makes sense for property managers, because the same website can win new owner clients, not just guests.</p>
"""),
("vr-pages", "What a vacation rental website needs", """
<p>Guests decide fast and they decide on their phone. Each page should answer a question that would otherwise send them back to Airbnb to check.</p>
<ul>
<li><b>Home page with live availability.</b> Dates, guests and a clear "Check availability" button above the fold.</li>
<li><b>One page per property.</b> Large photos, a short honest description, sleeping layout, amenities, house rules, cancellation policy and the booking widget.</li>
<li><b>Real photos and a floor plan.</b> Light, wide shots of every room and the view guests will actually get. A floor plan answers the "who sleeps where" question.</li>
<li><b>Location and area guide.</b> Distance to the beach, centre, airport and ski lift; parking; local tips. These pages also rank for searches like "villa with pool near [town]".</li>
<li><b>Trust signals.</b> Your name and photo, how long you have hosted, a direct phone or WhatsApp, secure payment badges, and guest reviews you are allowed to show.</li>
<li><b>Clear total price.</b> Show cleaning fees and taxes before checkout. Surprise fees kill direct bookings faster than anything else.</li>
<li><b>Fast mobile pages.</b> Compress photos, use modern image formats and keep the booking widget light.</li>
</ul>
<p>For more on travel sites in general, see our guide to <a href="../blog/travel-website-design.html">travel and tourism website design</a>.</p>
"""),
("vr-rules", "How to get direct bookings without breaking platform rules", """
<p>Airbnb's off-platform rules do not allow you to push guests who booked on Airbnb to pay outside it, and messages that share contact details or links can be blocked. Do not try to move a live Airbnb booking. Build a direct relationship the honest way:</p>
<ol>
<li><b>Make your brand easy to find.</b> Use a clear property name, a matching domain and the same name on Instagram and Google Business Profile, so guests who search for you after their stay find your site.</li>
<li><b>Collect emails from direct and returning guests.</b> Offer a returning guest rate on your own site only.</li>
<li><b>Show up in Google.</b> Write area pages, add structured data for your properties, and connect to Google Vacation Rentals through your PMS if it supports it.</li>
<li><b>Use social and partners.</b> Local event organisers, wedding venues, remote work groups and corporate stays often prefer to book direct.</li>
<li><b>Make booking feel safe.</b> HTTPS, card payments through Stripe or your PMS, a written cancellation policy and a real contact person.</li>
</ol>
"""),
("vr-checklist", "Checklist before you launch", """
<ul>
<li>Two-way calendar sync tested with every channel, including a test booking and cancellation</li>
<li>Rates, minimum stays, cleaning fees and taxes match your platform listings</li>
<li>Deposit, damage protection and cancellation rules written on the site and in the confirmation email</li>
<li>Booking flow works on a phone in under a minute</li>
<li>Google Analytics or similar tracks booking starts and completed bookings</li>
<li>Each property page has a unique title, description and photos with alt text</li>
<li>Privacy policy and cookie consent in place for the countries you serve</li>
</ul>
<p>If you are also deciding on a platform for the site itself, our <a href="../blog/webflow-pricing.html">Webflow pricing guide</a> and <a href="../blog/webflow-vs-wix.html">Webflow vs Wix comparison</a> cover the trade-offs.</p>
"""),
("vr-seo", "How to rank a vacation rental website on Google and AI search", """
<p>Your own site will not outrank Airbnb for "holiday rentals in Lisbon". It can win the searches that are closer to a booking: your property name, specific features and specific places.</p>
<ul>
<li><b>Target specific searches.</b> "Villa with heated pool near Lake Como", "dog-friendly cabin in the Catskills with hot tub" or "family apartment walking distance to the beach in Split" are realistic targets for a small site.</li>
<li><b>Write one area guide per location.</b> Beaches, restaurants, transport, seasons and day trips, written by someone who knows the place. Guests read these, and AI assistants quote them.</li>
<li><b>Add structured data.</b> Mark up each property with its name, address area, amenities, capacity and reviews you are allowed to show, so search engines understand what you rent.</li>
<li><b>Keep facts consistent.</b> Same name, address area, capacity and amenities on your site, Google Business Profile and platform listings. AI tools trust facts they can confirm in several places.</li>
<li><b>Answer real questions.</b> A short FAQ per property (parking, check-in, Wi-Fi speed, pets, accessibility) wins long-tail searches and cuts guest messages.</li>
</ul>
<p>Expect Google to take a few months to trust a new site. Returning guests and social traffic will bring bookings sooner.</p>
"""),
("vr-mistakes", "Common mistakes that kill direct bookings", """
<ul>
<li><b>Higher prices than on Airbnb.</b> Guests compare. Your direct price should be the same or better, because you save the platform fee.</li>
<li><b>Hidden fees at checkout.</b> Show the full total, including cleaning and taxes, before the payment step.</li>
<li><b>A booking form instead of real availability.</b> "Send us a request and we will get back to you" loses guests who want to book now.</li>
<li><b>Tiny or dark photos.</b> Photos sell the stay. Shoot in daylight and show every room.</li>
<li><b>No reason to trust you.</b> Add your face, your story, clear policies and secure payment. A stranger's website asking for a card number needs more trust than a platform does.</li>
<li><b>Slow pages.</b> Heavy sliders and uncompressed photos make mobile guests give up before the calendar loads.</li>
</ul>
"""),
("vr-hire", "When to hire a designer", """
<p>Start with your PMS template if you have one unit and want to test demand. Hire a designer when your photos and story are strong but your site looks generic, when you manage several properties under one brand, or when you want the website to win owner clients as well as guests.</p>
<p>At Sorvel we design the site in Figma, build it in Webflow or Framer, and embed your existing booking engine, so guests get a fast branded site and you keep the PMS you already know. You get a written plan and a fixed quote within 24 hours. <a href="../services/websites.html">See our website design service</a>.</p>
"""),
  ],
  faq=[
    ("How much does a vacation rental website cost?", "A website template from your property management software is often included or costs a small monthly fee. A custom design that embeds your booking engine usually costs a few thousand dollars upfront; Sorvel landing pages start at $2,400 and full websites at $4,900."),
    ("Do I need a separate booking engine for my own website?", "Usually not. Use the direct booking engine in your property management software, because it already syncs your calendars, prices and payments with Airbnb, Vrbo and Booking.com."),
    ("Can I move guests from Airbnb to my own website?", "Not for bookings made on Airbnb: its rules ban steering those guests to pay off-platform. Build direct bookings through your brand name, returning guest offers for direct guests, Google, social media and partners."),
    ("How do I avoid double bookings with a direct booking site?", "Use a booking engine with two-way sync to every channel, ideally through API connections rather than basic iCal links, and test a booking and a cancellation before launch."),
    ("Will a direct booking website rank on Google?", "It can rank for your property name and for local searches such as a villa with a pool near a town, if it has unique property pages, area guides, fast mobile pages and structured data. Rankings take months, so do not rely on Google alone."),
    ("Is a website worth it if I only have one property?", "Often yes, if your average stay is high enough. At a platform fee of around 15%, a few direct stays a year can cover the running costs of a simple site."),
    ("Which website builder is best for vacation rentals?", "Any builder that lets you embed your booking widget works. Webflow and Framer give you full design control and fast pages; your PMS template is the cheapest way to start."),
  ],
),
dict(
  slug="therapist-website-design",
  title="Therapist Website Design 2026: Cost and Must-Haves | Sorvel",
  h1="Therapist website design: what a private practice site needs in 2026",
  card="What a therapist or psychologist website costs in 2026, the pages that turn searches into consultations, and how to handle booking and client data safely.",
  desc="Therapist website design for private practice in 2026: cost ranges, pages that win clients, booking, HIPAA-safe intake forms, directories and local SEO.",
  cat="Healthcare", date="2026-11-13", svc=("websites", "website design and development"),
  cover=("c-therapist-website-design", "A calm room with a teal armchair and a green plant"),
  lead="People looking for a therapist want to feel understood before they ever book. Here is what a private practice website costs in 2026, what it must say, and how to handle scheduling and intake without risking client privacy.",
  sections=[
("tw-short", "The short answer", """
<p>A therapist website usually costs anywhere from a low monthly fee on a template platform to <b>$2,000 to $10,000</b> for a custom design, depending on the number of pages, specialties and locations. Most solo practices need five to eight pages, a clear way to book a free consultation, and a link to a secure client portal for intake and scheduling.</p>
<p>Your website does not need to hold sensitive data itself. Let a practice management tool that signs a Business Associate Agreement (BAA) handle intake forms, records and payments, and use the website to build trust and explain how you work.</p>
<div class="post-note"><b>Key takeaways</b><p>Speak to one kind of client per specialty page, in their words, not in clinical jargon. Show your face, fees, insurance and availability, because uncertainty stops people from booking. Never collect health information through a standard contact form; route it through a HIPAA-compliant portal instead.</p></div>
"""),
("tw-cost", "How much does a therapist website cost?", """
<div class="post-table" role="region" aria-label="Therapist website cost by type" tabindex="0"><table>
<thead><tr><th>Option</th><th>Upfront cost</th><th>Good for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td><b>Directory profile only</b></td><td>Monthly fee (Psychology Today is $29.95/month)</td><td>New practices getting first referrals</td><td>You do not own the page; you sit next to competitors</td></tr>
<tr><td><b>Template from a therapist website platform</b></td><td>$0 to $1,000 plus a monthly fee</td><td>Solo practices that need to launch fast</td><td>Looks like many other practices; limited SEO control</td></tr>
<tr><td><b>Custom website, solo practice</b></td><td>$2,000 to $10,000</td><td>Therapists with a clear niche who want to stand out</td><td>Needs written content and real photos</td></tr>
<tr><td><b>Group practice website</b></td><td>$4,900 and up with Sorvel</td><td>Practices with several clinicians or locations</td><td>Clinician profiles, matching, booking per therapist</td></tr>
</tbody></table></div>
<p>Running costs sit on top: domain and hosting, your practice management software, and any directory listings. Prices for directories and software are as of November 2026.</p>
"""),
("tw-pages", "The pages every private practice website needs", """
<ul>
<li><b>Home page.</b> Who you help, where (in person, online, which states or countries you are licensed in) and one clear action: "Book a free 15-minute consultation".</li>
<li><b>About page.</b> Your photo, training, licence, approach and why you do this work. People choose a person, not a practice.</li>
<li><b>Specialty pages.</b> One page per focus area, such as anxiety, couples therapy, trauma or teen therapy. Describe what clients feel and what working with you looks like. These pages also rank for searches like "anxiety therapist in [city]".</li>
<li><b>Fees and insurance.</b> Session fee, sliding scale if you offer one, insurance you accept, superbills, and your cancellation policy. In the US, include the Good Faith Estimate notice if it applies to you.</li>
<li><b>How it works.</b> What happens from the first call to the first session, how long sessions last, and what online therapy looks like.</li>
<li><b>Contact and booking.</b> A link to your secure portal for booking, plus a simple contact option that asks for no clinical details.</li>
<li><b>Crisis notice.</b> A short line that you do not offer emergency services, with the local emergency number and crisis line.</li>
</ul>
[[cta]]
"""),
("tw-privacy", "Booking, intake forms and privacy", """
<p>In the US, HIPAA applies to most therapists who bill insurance electronically, and many others follow it as a standard. Any vendor that stores or handles client health information for you needs to sign a BAA. Most standard website form tools and email newsletters will not, so they are the wrong place for intake questions. Outside the US, rules such as GDPR treat health data as a special category with stricter requirements.</p>
<p>The safe pattern is simple: the website explains and invites, the portal collects.</p>
<div class="post-table" role="region" aria-label="Where therapist client data should live" tabindex="0"><table>
<thead><tr><th>Task</th><th>Where it belongs</th><th>Why</th></tr></thead>
<tbody>
<tr><td><b>Booking a consultation</b></td><td>Your practice software's booking widget</td><td>Real availability, reminders, no double booking</td></tr>
<tr><td><b>Intake and consent forms</b></td><td>Secure client portal from a vendor that signs a BAA</td><td>Health information stays in a compliant system</td></tr>
<tr><td><b>General questions</b></td><td>Simple website form or email</td><td>Ask for name, contact and preferred time only</td></tr>
<tr><td><b>Payments</b></td><td>Practice software or a compliant payment tool</td><td>Ties payments to sessions and superbills</td></tr>
</tbody></table></div>
<p>Practice management tools built for therapists, such as SimplePractice (plans from about $49/month as of late 2026), include a client portal and online booking you can link to or embed. Confirm the BAA in writing with any vendor you use. We are not lawyers, so ask your professional association or a compliance adviser if you are unsure.</p>
"""),
("tw-design", "Design that feels calm and safe", """
<p>A therapist site should lower anxiety, not add to it. In practice that means:</p>
<ul>
<li><b>Warm, real photos</b> of you and your office instead of generic stock images of people holding their heads.</li>
<li><b>Plain language.</b> "Feeling stuck in the same arguments" lands better than "relational dysfunction".</li>
<li><b>Calm colours and generous spacing</b>, with strong contrast so text stays readable.</li>
<li><b>One action per page.</b> Do not make a nervous visitor choose between five buttons.</li>
<li><b>Accessibility.</b> Readable font sizes, keyboard-friendly navigation and alt text for images.</li>
<li><b>Fast mobile pages.</b> Many people search for help late at night on their phone.</li>
</ul>
<p>The same principles show up in our guide to <a href="../blog/dental-website-design.html">dental website design</a>, which covers healthcare booking and forms in more detail.</p>
"""),
("tw-found", "How clients find therapists online", """
<p>Most private practices get clients from three places, and a website supports all of them.</p>
<ol>
<li><b>Directories.</b> Psychology Today, TherapyDen, GoodTherapy and local directories send referrals. Link each profile to your website so people can learn more before they book.</li>
<li><b>Google search and Maps.</b> Claim your Google Business Profile, keep your name, address and phone the same everywhere, and write specialty pages for your city. If you only work online, focus on the states or regions where you are licensed.</li>
<li><b>AI search.</b> People now ask ChatGPT, Claude and Google AI Overviews for therapist recommendations. Clear pages that say who you help, where, how much it costs and how to book are easier for these tools to understand and quote.</li>
</ol>
<p>Referrals from doctors, schools and other therapists also land on your website first, so it should confirm in seconds that you are the right fit.</p>
"""),
("tw-checklist", "Checklist before you launch", """
<ul>
<li>Licence, credentials and the regions you can practise in are stated clearly</li>
<li>Fees, insurance and cancellation policy are on the site</li>
<li>Booking and intake run through a portal from a vendor that has signed a BAA</li>
<li>The contact form asks for no clinical details</li>
<li>Crisis notice on the contact page and in the footer</li>
<li>Each specialty page has a unique title, description and local wording</li>
<li>Google Business Profile and directory profiles link to the website</li>
<li>Pages load fast on a phone and pass basic accessibility checks</li>
</ul>
"""),
("tw-copy", "How to write a therapist website that sounds like you", """
<p>The words on your site matter more than the design. Someone reading at 11pm is asking one question: "Will this person understand me?" Write for that reader.</p>
<ol>
<li><b>Start with the client's experience.</b> Open each specialty page with what the reader is living through, in plain words. Then explain how you help, then how to start.</li>
<li><b>Name who you work with.</b> "Adults with anxiety who look fine on the outside" is clearer than "individuals of all ages". A clear niche attracts the right clients and helps your pages rank.</li>
<li><b>Explain your approach simply.</b> Mention CBT, EMDR or psychodynamic work if you use them, and say in one sentence what that means in a session.</li>
<li><b>Show what the first session is like.</b> Fear of the unknown stops people from booking. Walk them through it.</li>
<li><b>Keep sentences short.</b> Read the page out loud. If it sounds like a journal article, rewrite it.</li>
</ol>
<p>Avoid testimonials from clients. Many professional codes of ethics discourage or ban them, and they raise confidentiality concerns. Credentials, a clear approach and a warm photo do the same job.</p>
"""),
("tw-online", "Online therapy and licence rules on your website", """
<p>If you offer online sessions, say where you can legally see clients. In the US that usually means the states where you hold a licence or where an interstate compact applies to you. In Europe and elsewhere, rules depend on your profession and country. Listing the regions clearly prevents enquiries you have to turn away and builds trust with the ones you can help.</p>
<p>Create a short page or section for online therapy: the video platform you use, what clients need, privacy steps you take, and the regions you serve. It also gives search engines and AI assistants a clear answer to "online therapist for anxiety in [state]".</p>
"""),
("tw-mistakes", "Common mistakes on therapist websites", """
<ul>
<li><b>Writing for other therapists.</b> Jargon makes visitors feel like a case file, not a person.</li>
<li><b>No photo of you.</b> Clients want to see who they will talk to.</li>
<li><b>Hiding fees.</b> Uncertainty about cost is one of the biggest reasons people delay booking.</li>
<li><b>Contact forms that ask for symptoms.</b> They create privacy risk and are rarely needed before a first call.</li>
<li><b>Too many choices.</b> One clear "Book a consultation" action beats five competing buttons.</li>
<li><b>An outdated site.</b> Old availability, closed offices or retired services make people doubt everything else on the page.</li>
</ul>
"""),
("tw-hire", "Template or custom: how to choose", """
<p>A template works when you are starting out and need to be bookable this month. Choose a custom site when you have a clear niche, run a group practice, want to rank for competitive local searches, or simply want a site that sounds and looks like you.</p>
<p>Sorvel designs calm, fast websites in Figma and builds them in Webflow, Framer or WordPress, with your existing booking and client portal linked in. Landing pages start at $2,400 and full websites at $4,900, and you get a written plan and fixed quote within 24 hours. <a href="../services/websites.html">See our website design service</a>, or compare <a href="../blog/web-design-agency-vs-freelancer.html">agency vs freelancer</a> first.</p>
"""),
  ],
  faq=[
    ("How much does a therapist website cost?", "From a small monthly fee on a template platform to about $2,000 to $10,000 for a custom solo practice site. Group practices with several clinicians usually cost more; Sorvel websites start at $4,900."),
    ("Does my therapy website need to be HIPAA compliant?", "The website itself should not collect health information. Use a practice management tool that signs a Business Associate Agreement for intake, records and payments, and keep the website form to name, contact and preferred time."),
    ("Is a Psychology Today profile enough?", "It is a good source of referrals, at $29.95 a month as of late 2026, but you do not own the page and you appear next to competitors. A website gives you your own space, ranks for your specialties and supports every directory profile."),
    ("What pages should a therapist website have?", "A home page, about page, one page per specialty, fees and insurance, how it works, and a contact or booking page with a crisis notice."),
    ("Should I list my fees on my website?", "Yes, in most cases. Clear fees, insurance details and a sliding scale if you offer one remove a major reason people hesitate to book."),
    ("Can I add online booking to my therapist website?", "Yes. Link to or embed the booking widget from your practice management software, so availability, reminders and intake stay in one secure system."),
    ("How long does it take to build a therapist website?", "A template can be live in days. A custom Sorvel landing page takes 1 to 2 weeks and a full website usually 3 to 6 weeks, depending on content."),
  ],
),
dict(
  slug="wix-to-webflow-migration",
  title="Wix to Webflow Migration: Steps, Cost and SEO (2026) | Sorvel",
  h1="Wix to Webflow migration: how to move without losing traffic",
  card="How to move a website from Wix to Webflow in 2026: what can and cannot be exported, the steps, the cost and how to keep your Google rankings.",
  desc="Wix to Webflow migration in 2026: what exports and what must be rebuilt, step-by-step process, redirects, cost, timeline and how to protect your SEO.",
  cat="Migrations", date="2026-11-13", svc=("migrations", "website migration"),
  cover=("c-wix-to-webflow-migration", "Two laptops facing each other on a turquoise desk"),
  lead="There is no button that converts a Wix site into Webflow. Here is what you can export, what has to be rebuilt, how long it takes, and the steps that keep your Google rankings intact.",
  sections=[
("wx-short", "The short answer", """
<p>A Wix to Webflow migration is a <b>rebuild, not an export</b>. Wix does not let you export your design, code or interactions, so the pages are recreated in Webflow. Some content can be moved with files: Wix CMS collections and store products can be exported as CSV, while blog posts, images and forms need manual work or a script.</p>
<p>Most small business sites take <b>2 to 6 weeks</b> to migrate. The step that decides whether you keep your Google traffic is the redirect map: every old URL must point to its new page before you switch the domain.</p>
<div class="post-note"><b>Key takeaways</b><p>Plan the migration as a chance to fix the design, not copy it pixel by pixel. Export what Wix allows, move the rest with care, and keep URLs the same where you can. Add 301 redirects for every URL that changes, then watch Search Console for a few weeks after launch.</p></div>
"""),
("wx-why", "Why businesses move from Wix to Webflow", """
<p>Wix is easy to start with. Businesses usually move when the site becomes important to sales and the limits start to show:</p>
<ul>
<li><b>Design control.</b> Webflow gives designers full control of layout, responsive breakpoints and animations.</li>
<li><b>Speed and clean code.</b> Webflow outputs lean HTML and CSS, which helps Core Web Vitals.</li>
<li><b>CMS and content.</b> Webflow's CMS handles structured content such as case studies, locations, team members and blog posts with custom fields.</li>
<li><b>SEO control.</b> Per-page meta tags, structured data, clean URLs and redirects are all in your hands.</li>
<li><b>Team editing.</b> Marketers can edit text and publish posts without breaking the layout.</li>
</ul>
<p>Not sure the move is right for you? Our <a href="../blog/webflow-vs-wix.html">Webflow vs Wix comparison</a> covers who should stay on Wix.</p>
"""),
("wx-export", "What you can export from Wix, and what you can't", """
<p>This is the part most people underestimate. Based on Webflow's own migration guidance and Wix's export options as of November 2026:</p>
<div class="post-table" role="region" aria-label="What exports from Wix to Webflow" tabindex="0"><table>
<thead><tr><th>Item</th><th>Can it be exported?</th><th>How it moves to Webflow</th></tr></thead>
<tbody>
<tr><td><b>Design, layout, code</b></td><td>No</td><td>Rebuilt in Webflow (often redesigned)</td></tr>
<tr><td><b>Animations and interactions</b></td><td>No</td><td>Recreated with Webflow Interactions</td></tr>
<tr><td><b>CMS collections</b></td><td>Yes, as CSV</td><td>Imported into Webflow CMS collections</td></tr>
<tr><td><b>Store products</b></td><td>Physical products yes, digital products no</td><td>CSV import into Webflow Ecommerce, or rebuilt</td></tr>
<tr><td><b>Blog posts</b></td><td>No direct export</td><td>Copied manually or moved with a script into a Blog collection</td></tr>
<tr><td><b>Images and media</b></td><td>Downloaded one by one or in batches</td><td>Uploaded to Webflow's asset manager, ideally as WebP</td></tr>
<tr><td><b>Fonts</b></td><td>No (Wix font licences cover Wix only)</td><td>Re-licensed or replaced, then uploaded</td></tr>
<tr><td><b>Forms and integrations</b></td><td>No</td><td>Rebuilt with Webflow forms or connected tools</td></tr>
</tbody></table></div>
<p>Your domain stays yours. If you bought it through Wix, you can keep it there and point the DNS records to Webflow, or transfer it to a registrar. Webflow itself is not a domain registrar.</p>
[[cta]]
"""),
("wx-steps", "Step-by-step: moving from Wix to Webflow", """
<ol>
<li><b>Crawl the current site.</b> List every URL, page title, meta description and heading. Export your top pages and queries from Google Search Console so you know what must not break.</li>
<li><b>Export what Wix allows.</b> CMS collections and products as CSV, plus every image and file you need.</li>
<li><b>Plan the structure.</b> Decide the new sitemap, keep proven URLs where possible, and design CMS collections for repeated content such as blog posts, services or locations.</li>
<li><b>Design in Figma.</b> Use the move to fix weak pages, simplify navigation and make calls to action clearer.</li>
<li><b>Build in Webflow.</b> Build components and a style system, then pages and CMS templates. Import CSV data and move blog posts.</li>
<li><b>Recreate SEO details.</b> Titles, meta descriptions, alt text, Open Graph images, canonical tags and structured data for every important page.</li>
<li><b>Write the redirect map.</b> Add a 301 redirect in Webflow for every old URL that changes. Wix blog URLs such as /post/your-title often change, so check them closely.</li>
<li><b>Test on staging.</b> Forms, mobile layouts, page speed, broken links and analytics events on the Webflow staging domain.</li>
<li><b>Switch the domain.</b> Lower your DNS TTL a day or two before, connect the domain in Webflow, publish, then update the DNS records.</li>
<li><b>Monitor after launch.</b> Submit the new sitemap in Search Console, watch for 404 errors and ranking changes for four to eight weeks, and fix any gaps quickly.</li>
</ol>
"""),
("wx-seo", "How to keep your Google rankings", """
<p>Rankings drop after a migration when Google cannot match old pages to new ones, or when the new pages say less than the old ones did. To avoid that:</p>
<ul>
<li><b>Redirect every changed URL</b> with a 301 to the closest matching page, not to the home page.</li>
<li><b>Keep the content that ranks.</b> Improve it, but do not delete sections that answer the queries you rank for.</li>
<li><b>Keep internal links working</b> and update them to the new URLs.</li>
<li><b>Match or beat the old speed.</b> Compress images and avoid heavy scripts.</li>
<li><b>Re-add tracking</b> so you can compare traffic before and after.</li>
</ul>
<p>A short, temporary wobble in rankings is normal for a few weeks. A lasting drop almost always points to missing redirects or missing content. The same rules apply to any platform move; our guide to <a href="../blog/migrate-wordpress-to-webflow-without-losing-seo.html">migrating WordPress to Webflow without losing SEO</a> goes deeper on redirects.</p>
"""),
("wx-cost", "How much does a Wix to Webflow migration cost?", """
<p>The cost depends on the number of pages, CMS items and whether you redesign. As a guide:</p>
<div class="post-table" role="region" aria-label="Wix to Webflow migration cost" tabindex="0"><table>
<thead><tr><th>Site size</th><th>Typical scope</th><th>Timeline</th><th>Sorvel price</th></tr></thead>
<tbody>
<tr><td><b>Small site</b></td><td>Up to about 10 pages, few CMS items</td><td>2 to 3 weeks</td><td>From $2,900</td></tr>
<tr><td><b>Business site with blog</b></td><td>10 to 30 pages, blog and CMS collections</td><td>3 to 5 weeks</td><td>Fixed quote after a site review</td></tr>
<tr><td><b>Full redesign and migration</b></td><td>New design, structure and content</td><td>4 to 8 weeks</td><td>Websites from $4,900</td></tr>
</tbody></table></div>
<p>Remember Webflow's own plan costs after launch: a Site plan for hosting, and an Ecommerce plan if you sell online. Our <a href="../blog/webflow-pricing.html">Webflow pricing guide</a> breaks those down.</p>
"""),
("wx-prep", "Before you start: the migration audit", """
<p>A one-hour audit before any design work saves days later. Collect these first:</p>
<ul>
<li><b>A full URL list</b> from a crawler or your Wix sitemap, including blog posts, product pages and hidden pages that still get traffic.</li>
<li><b>Your top 20 pages</b> by clicks in Google Search Console and by visits in analytics. These need the most care.</li>
<li><b>Every form and integration:</b> booking tools, email marketing, chat, payment and CRM connections, plus who receives each form.</li>
<li><b>Apps you rely on.</b> Wix apps for events, bookings, members or reviews need a Webflow-friendly replacement before launch.</li>
<li><b>Access details:</b> who controls the domain, DNS and Google accounts, so the cutover is not blocked on launch day.</li>
</ul>
<p>If your Wix site depends on Wix Bookings, members areas or a large Wix store, plan those replacements first. They usually take more time than the pages themselves.</p>
"""),
("wx-mistakes", "Common Wix to Webflow migration mistakes", """
<ul>
<li><b>Switching the domain before redirects are live.</b> Google finds broken URLs on day one and starts dropping them.</li>
<li><b>Redirecting everything to the home page.</b> Google treats this like a missing page. Map each URL to its closest match.</li>
<li><b>Forgetting image alt text and meta descriptions.</b> They do not move automatically and are easy to lose.</li>
<li><b>Copying the old design one to one.</b> You pay for a rebuild anyway; fix what did not work.</li>
<li><b>Using Wix fonts without a licence.</b> Fonts licensed for Wix cannot be uploaded to Webflow. Pick a replacement early so the design is built with it.</li>
<li><b>Not testing forms.</b> A broken contact form after launch is the most expensive bug a small business site can have.</li>
</ul>
"""),
("wx-after", "What changes for your team after the move", """
<p>Day to day, your team edits text, images and CMS items in Webflow's Editor, and the layout stays protected from accidental changes. Blog posts, case studies or team members are added as CMS items with set fields, so every new page looks consistent. Larger layout changes go through a designer or someone trained in Webflow's Designer.</p>
<p>Ask for a short handover: how to edit pages, add posts, update SEO fields and publish. A good handover means your team is not dependent on a developer for small edits.</p>
"""),
("wx-hire", "DIY or hire someone?", """
<p>You can migrate a five-page site yourself if you are comfortable in Webflow and careful with redirects. Hire help when the site brings in leads or sales, has a blog with many posts, uses a store, or needs a redesign at the same time. The cost of a botched migration is lost traffic for months.</p>
<p>Sorvel handles the full move: audit, redirect map, design in Figma, build in Webflow, content and SEO transfer, launch and post-launch checks. You get a written plan and a fixed quote within 24 hours. <a href="../services/migrations.html">See our website migration service</a>.</p>
"""),
  ],
  faq=[
    ("Can I export my Wix website to Webflow?", "Not directly. Wix does not export design, code or interactions, so the site is rebuilt in Webflow. CMS collections and physical store products can be exported as CSV and imported."),
    ("How long does a Wix to Webflow migration take?", "Most small business sites take 2 to 6 weeks, depending on the number of pages, blog posts, CMS items and whether you redesign at the same time."),
    ("Will I lose my SEO when moving from Wix to Webflow?", "Not if you keep ranking content, set up 301 redirects for every changed URL before switching the domain, and monitor Search Console after launch. A short wobble is normal; a lasting drop usually means missing redirects."),
    ("How much does it cost to move from Wix to Webflow?", "Sorvel migrations start at $2,900 for small sites. Larger sites with blogs or a full redesign get a fixed quote after a review; full websites start at $4,900."),
    ("Can I keep my domain if I bought it on Wix?", "Yes. You can keep it registered with Wix and point the DNS records to Webflow, or transfer it to another registrar. Webflow does not sell domains."),
    ("How do I move my Wix blog posts to Webflow?", "Wix blog posts cannot be exported directly, so they are copied manually or moved with a script into a Webflow Blog collection, keeping titles, dates, images and URLs where possible."),
    ("Is Webflow better than Wix?", "Webflow is better for design control, speed, structured content and SEO control. Wix is simpler for owners who want to drag and drop without a designer."),
  ],
),
dict(
  slug="get-cited-by-chatgpt",
  title="How to Get Your Website Cited by ChatGPT (GEO Guide)",
  h1="How to get your website cited by ChatGPT and AI search in 2026",
  card="A practical GEO guide: how ChatGPT, Perplexity, Claude and Google AI find sources, what to fix on your site, and how to measure AI search traffic.",
  desc="How to get cited by ChatGPT, Perplexity and Google AI Overviews in 2026: crawler access, Bing indexing, page structure, schema and how to measure it.",
  cat="AI search", date="2026-11-17", svc=("websites", "website design and development"),
  cover=("c-get-cited-by-chatgpt", "A laptop showing an AI chat assistant answer on screen"),
  lead="More buyers now ask ChatGPT or Perplexity which agency, tool or clinic to choose before they ever open Google. Here is how AI search picks its sources, and the concrete steps that make your website one of them.",
  sections=[
("geo-short", "The short answer", """
<p>AI assistants cite pages they can <b>crawl</b>, find in a <b>search index</b>, and <b>understand quickly</b>. To get cited, let the AI search crawlers in, make sure Google and Bing have indexed your pages, and write pages that answer one clear question with facts, prices and plain structure. Then make your business easy to confirm elsewhere on the web.</p>
<p>This work is often called GEO (generative engine optimisation) or AEO (answer engine optimisation). It is mostly good SEO done carefully, with a few extra steps that are specific to AI tools.</p>
<div class="post-note"><b>Key takeaways</b><p>Allow OAI-SearchBot, PerplexityBot and similar search crawlers in robots.txt. Get indexed in Bing as well as Google, because several AI tools lean on Bing's index. Open every page with a direct answer, use tables and FAQ, keep facts consistent across the web, and track AI referrals in Google Analytics.</p></div>
"""),
("geo-how", "How AI assistants choose which sites to cite", """
<p>When someone asks ChatGPT with search turned on, Perplexity, Claude or Google's AI Overviews a question that needs current information, the tool runs one or more web searches, reads a handful of pages and writes an answer with links. Your page can only be cited if three things are true:</p>
<ol>
<li><b>The crawler is allowed to read it.</b> Each AI company runs its own bots, and robots.txt rules decide what they can fetch.</li>
<li><b>The page is in an index the tool uses.</b> Google AI Overviews use Google's index. ChatGPT search and Microsoft Copilot rely heavily on Bing results alongside their own crawling. Perplexity runs its own index plus partners.</li>
<li><b>The page is easy to quote.</b> The tool favours pages that answer the question directly, early and specifically, from a source that looks trustworthy.</li>
</ol>
<p>Most sites fail on the second point without knowing it: they are in Google but barely in Bing, so they never show up in ChatGPT answers.</p>
"""),
("geo-crawlers", "Step 1: Let the right AI crawlers in", """
<p>Check your robots.txt. Many sites block AI bots by accident, through a security plugin, a CDN setting or a copied template. These are the bots that matter for being cited, as documented by each company as of November 2026:</p>
<div class="post-table" role="region" aria-label="AI crawlers and what they do" tabindex="0"><table>
<thead><tr><th>Bot</th><th>Company</th><th>What it does</th><th>Block it?</th></tr></thead>
<tbody>
<tr><td><b>OAI-SearchBot</b></td><td>OpenAI</td><td>Finds pages to show and link in ChatGPT search</td><td>No, if you want ChatGPT citations</td></tr>
<tr><td><b>ChatGPT-User</b></td><td>OpenAI</td><td>Opens a page when a user asks ChatGPT about it</td><td>No</td></tr>
<tr><td><b>GPTBot</b></td><td>OpenAI</td><td>Collects content that may train OpenAI models</td><td>Your choice; it does not affect ChatGPT search</td></tr>
<tr><td><b>PerplexityBot</b></td><td>Perplexity</td><td>Indexes pages for Perplexity answers</td><td>No</td></tr>
<tr><td><b>Bingbot</b></td><td>Microsoft</td><td>Bing index, used by Copilot and others</td><td>Never</td></tr>
<tr><td><b>Googlebot</b></td><td>Google</td><td>Google Search and AI Overviews</td><td>Never</td></tr>
</tbody></table></div>
<p>OpenAI states that the search and training bots are controlled separately, so you can opt out of training and still appear in ChatGPT search. Also check your firewall or bot protection: some CDN settings block AI crawlers even when robots.txt allows them.</p>
[[cta]]
"""),
("geo-index", "Step 2: Get indexed in Bing as well as Google", """
<p>Add your site to <b>Bing Webmaster Tools</b>. If you already use Google Search Console, Bing can import your site from it in a few minutes, with no separate verification. Then submit your sitemap and the most important pages.</p>
<p>Next, set up <b>IndexNow</b>. It is a free protocol supported by Bing, Yandex, Seznam and Naver: your site pings it whenever a page is added or changed, so new content is picked up in hours instead of weeks. Many hosts and plugins support it, or it can be added with a few lines of code.</p>
<p>Keep the basics clean too: one canonical URL per page, a current sitemap, no accidental noindex tags, and fast pages. AI tools fetch pages in a hurry; slow or script-heavy pages can be skipped or read only in part.</p>
"""),
("geo-content", "Step 3: Write pages AI tools can quote", """
<p>AI answers are built from short passages. Pages that answer the question in the first lines and then back it up with specifics get quoted far more often than long introductions.</p>
<ul>
<li><b>Start with the answer.</b> Put a two or three sentence answer under the first heading, then explain. A short "key takeaways" box works well.</li>
<li><b>Use question headings.</b> Match the way people ask: "How much does a dental website cost?", not "Our pricing philosophy".</li>
<li><b>Give concrete numbers with dates.</b> Prices, timelines, limits and ranges, marked "as of" a month and year. Vague pages give the AI nothing to cite.</li>
<li><b>Use tables and lists.</b> Comparisons and costs in a real HTML table are easy to extract.</li>
<li><b>Add a FAQ</b> with answers that stand alone in one or two sentences.</li>
<li><b>Write one page per intent.</b> A page that tries to rank for everything is rarely the best answer to anything.</li>
<li><b>Show who is behind it.</b> Author or company, experience, contact details and an updated date build trust with readers and with the tools.</li>
</ul>
"""),
("geo-schema", "Step 4: Add structured data and machine-readable signals", """
<p>Structured data (schema.org markup in JSON-LD) tells search engines exactly what a page is. It does not guarantee citations, but it removes guesswork.</p>
<div class="post-table" role="region" aria-label="Structured data to add" tabindex="0"><table>
<thead><tr><th>Markup</th><th>Where</th><th>Why it helps</th></tr></thead>
<tbody>
<tr><td><b>Organization</b> or <b>LocalBusiness</b></td><td>Home page</td><td>Name, logo, contact, social profiles in one place</td></tr>
<tr><td><b>Service</b> and <b>Offer</b></td><td>Service pages</td><td>What you sell and starting prices</td></tr>
<tr><td><b>Article</b></td><td>Blog posts</td><td>Author, publish and update dates</td></tr>
<tr><td><b>FAQPage</b></td><td>Pages with a FAQ</td><td>Clear question and answer pairs</td></tr>
<tr><td><b>BreadcrumbList</b></td><td>All pages</td><td>Site structure and topic context</td></tr>
</tbody></table></div>
<p>Some sites also publish an <b>llms.txt</b> file: a plain-text summary of the site and its key pages for language models. It is a community proposal, not an official standard, and no major AI company has confirmed it uses it. It takes ten minutes, so it is a reasonable extra, not a priority.</p>
"""),
("geo-offsite", "Step 5: Make your business easy to confirm elsewhere", """
<p>AI tools are cautious about recommending a business they can find in only one place. They look for the same facts repeated on sources they already trust.</p>
<ul>
<li><b>Claim your profiles.</b> Google Business Profile, Bing Places, LinkedIn, and the directories of your industry (for agencies: Clutch, Webflow and Framer partner directories; for clinics and therapists: professional directories).</li>
<li><b>Claim your business in ChatGPT.</b> In November 2026 OpenAI launched "Businesses in ChatGPT", a free way to verify a business, edit what ChatGPT shows about it and see how often it is mentioned. It is in beta and some business types are not supported yet, but it is worth checking.</li>
<li><b>Keep facts identical</b> everywhere: name, services, location or service area, prices you publish.</li>
<li><b>Earn mentions.</b> Guest articles, podcast appearances, partner pages and genuine reviews give AI tools independent sources to confirm you.</li>
</ul>
"""),
("geo-mistakes", "Common mistakes that keep sites out of AI answers", """
<ul>
<li><b>Blocking every AI bot "to be safe".</b> Blocking OAI-SearchBot or PerplexityBot removes you from those answers entirely. Decide per bot.</li>
<li><b>Content hidden behind scripts.</b> Text that only appears after JavaScript runs, inside tabs that load later, or in images can be missed by crawlers that do not render pages fully.</li>
<li><b>No prices or specifics.</b> "Contact us for a quote" gives an AI nothing to say about you. Even a starting price or a range makes you quotable.</li>
<li><b>Thin service pages.</b> One paragraph per service rarely answers the buyer's question. Explain who it is for, what is included, timeline, price range and next step.</li>
<li><b>Different facts in different places.</b> A different company name on LinkedIn, an old address on a directory, or outdated prices make AI tools less confident about you.</li>
<li><b>Ignoring Bing.</b> Still the most common gap for small businesses.</li>
<li><b>Chasing tricks.</b> Hidden text for bots, fake reviews or keyword stuffing can get a site ignored by search engines, and with them by AI tools.</li>
</ul>
"""),
("geo-measure", "Step 6: Measure AI search traffic", """
<p>You cannot see AI rankings the way you see Google positions, but you can measure the results:</p>
<ul>
<li><b>Google Analytics:</b> ChatGPT adds <code>utm_source=chatgpt.com</code> to many of its links. Also watch referrals from perplexity.ai, copilot.microsoft.com and gemini.google.com.</li>
<li><b>Bing Webmaster Tools:</b> indexed pages, crawl errors and IndexNow submissions.</li>
<li><b>A prompt list:</b> write 30 to 80 questions your buyers would ask, check them once a week in ChatGPT and Perplexity in a private window, and count how many answers name or link you.</li>
<li><b>Leads:</b> add "How did you find us?" to your contact form, with ChatGPT or AI search as an option.</li>
</ul>
<p>Expect weeks for indexing and months for steady citations. Niche, specific questions start sending traffic first; broad ones like "best web design agency" take the longest.</p>
"""),
("geo-checklist", "GEO checklist", """
<ul>
<li>robots.txt allows OAI-SearchBot, ChatGPT-User, PerplexityBot, Bingbot and Googlebot</li>
<li>CDN or firewall does not block AI crawlers</li>
<li>Site verified in Google Search Console and Bing Webmaster Tools, sitemap submitted</li>
<li>IndexNow set up for new and updated pages</li>
<li>Each key page opens with a direct answer and has tables, FAQ and dated facts</li>
<li>Organization, Service, Article and FAQPage schema in place</li>
<li>Business profiles claimed and facts consistent across the web</li>
<li>AI referrals tracked in analytics, prompt list checked weekly</li>
</ul>
<p>If your site also needs a redesign to get there, see our guides to <a href="../blog/website-redesign-cost.html">website redesign cost</a> and <a href="../blog/how-to-choose-a-web-design-agency.html">choosing a web design agency</a>.</p>
"""),
("geo-hire", "Do it yourself or get help", """
<p>Crawler access, Bing and analytics are an afternoon of work for most sites. The harder part is the content and structure: pages that answer real buyer questions, in the right format, on a fast site.</p>
<p>Sorvel designs and builds websites in Webflow, Framer and WordPress with SEO and GEO built in from the start: page structure, schema, crawler access, Bing indexing and AI traffic tracking. You get a written plan and a fixed quote within 24 hours. <a href="../services/websites.html">See our website design service</a>.</p>
"""),
  ],
  faq=[
    ("How do I get my website to show up in ChatGPT?", "Allow OAI-SearchBot in robots.txt, get your pages indexed in Bing and Google, and write pages that answer specific questions directly with facts, tables and FAQ. Citations usually start within weeks to a few months."),
    ("Does blocking GPTBot stop my site appearing in ChatGPT search?", "No. OpenAI controls search and training separately: OAI-SearchBot decides search visibility, GPTBot decides training use. You can block GPTBot and still be cited."),
    ("What is GEO?", "Generative engine optimisation is the work of making a website easy for AI assistants such as ChatGPT, Perplexity and Google AI Overviews to find, understand and cite. It builds on SEO with extra attention to crawler access, answer-first content and consistent facts."),
    ("Why does Bing matter for ChatGPT?", "ChatGPT search and Microsoft Copilot lean heavily on Bing's index alongside their own crawling, so a site that is missing from Bing is often missing from their answers too."),
    ("Does llms.txt help AI search?", "It is an optional community proposal, and no major AI company has confirmed using it. It is cheap to add but far less important than crawler access, indexing and good content."),
    ("How can I track traffic from ChatGPT?", "In Google Analytics, look for the source chatgpt.com, which ChatGPT adds to many links, plus referrals from perplexity.ai, copilot.microsoft.com and gemini.google.com."),
    ("How long does it take to get cited by AI tools?", "Indexing takes days to weeks; regular citations usually take one to three months for specific, niche questions and longer for broad, competitive ones."),
    ("Can I claim my business in ChatGPT?", "Yes. OpenAI launched Businesses in ChatGPT in November 2026, a free beta to verify a business and manage what ChatGPT shows about it. Some business types are not supported yet."),
  ],
),
dict(
  slug="webflow-vs-squarespace",
  title="Webflow vs Squarespace (2026): Which Is Better? | Sorvel",
  h1="Webflow vs Squarespace: which website builder is right for your business?",
  card="Webflow vs Squarespace compared on design control, CMS, SEO, ecommerce, pricing and ease of use, with a clear answer for who should pick which.",
  desc="Webflow vs Squarespace in 2026: design freedom, CMS, SEO, ecommerce, pricing and ease of use compared, plus who should choose which and when to switch.",
  cat="Comparisons", date="2026-11-17", svc=("webflow-agency", "Webflow design and development"),
  cover=("c-webflow-vs-squarespace", "A designer's desk with a laptop showing a page layout wireframe"),
  lead="Squarespace is the easiest way to get a good-looking site online. Webflow is the tool you pick when the website has to grow, rank and convert. Here is how they compare in 2026, and how to choose.",
  sections=[
("wsq-short", "The short answer", """
<p>Choose <b>Squarespace</b> if you want to build and run a simple, attractive site yourself, quickly, from a template: a portfolio, a small local business, a personal brand or a small shop. Choose <b>Webflow</b> if the website is a growth channel for the business and needs custom design, a structured CMS, strong SEO control and a team that publishes often.</p>
<p>In price they are close for a basic site. The real difference is control: Squarespace limits what you can change, and Webflow lets a designer build almost anything.</p>
<div class="post-note"><b>Key takeaways</b><p>Squarespace wins on ease and all-in-one simplicity. Webflow wins on design freedom, CMS, SEO control, speed tuning and scaling. If you plan to hire a designer or run content marketing, Webflow is usually the better long-term home. If you will build the site yourself in a weekend, Squarespace is hard to beat.</p></div>
"""),
("wsq-table", "Webflow vs Squarespace at a glance", """
<div class="post-table" role="region" aria-label="Webflow vs Squarespace comparison" tabindex="0"><table>
<thead><tr><th>Feature</th><th>Webflow</th><th>Squarespace</th></tr></thead>
<tbody>
<tr><td><b>Ease of use</b></td><td>Steeper learning curve; easy Editor for content once built</td><td>Very easy drag-and-drop with templates</td></tr>
<tr><td><b>Design freedom</b></td><td>Near full control of layout, breakpoints and animations</td><td>Limited to template sections and blocks</td></tr>
<tr><td><b>CMS</b></td><td>Custom collections with your own fields</td><td>Blog, portfolio, events and products; limited custom structure</td></tr>
<tr><td><b>SEO control</b></td><td>Per-page meta, schema, redirects, clean code</td><td>Good basics; less control over code and structure</td></tr>
<tr><td><b>Speed</b></td><td>Lean output, tunable by a designer</td><td>Fine for most sites; less room to optimise</td></tr>
<tr><td><b>Ecommerce</b></td><td>Good for small catalogues and custom-designed stores</td><td>Built in on most plans; simple to run</td></tr>
<tr><td><b>Team editing</b></td><td>Roles, Editor, staging and publishing control</td><td>Contributor roles; simpler workflow</td></tr>
<tr><td><b>Best for</b></td><td>Startups, B2B, SaaS, agencies, content-led growth</td><td>Portfolios, small local businesses, creators</td></tr>
</tbody></table></div>
"""),
("wsq-design", "Design and flexibility", """
<p>Squarespace gives you polished templates made of sections you can rearrange and restyle. That keeps sites looking good, but it also means your site looks like a Squarespace site, and some layouts are simply not possible without code workarounds.</p>
<p>Webflow works like a visual front-end tool. A designer controls every element, spacing, breakpoint and interaction, so a custom Figma design can be built as designed. That freedom is why agencies and in-house teams use Webflow, and also why it takes longer to learn.</p>
[[cta]]
"""),
("wsq-cms", "CMS, blogging and SEO", """
<p>For a simple blog, both work. The gap opens when content becomes structured: case studies with filters, locations, team members, job listings, resources or multi-author blogs. Webflow's CMS lets you define collections with your own fields and design templates for each, so a new case study or location page is consistent and quick to publish.</p>
<p>On SEO, Squarespace covers the basics well: titles, descriptions, clean URLs, sitemaps and SSL. Webflow adds finer control: custom schema markup, per-collection SEO fields, 301 redirect management, canonical tags, clean semantic HTML and code embeds where needed. If organic search or AI search is a key channel, that control matters. Our <a href="../blog/get-cited-by-chatgpt.html">GEO guide</a> explains what AI search needs from a site.</p>
"""),
("wsq-team", "Editing, teams and day-to-day work", """
<p>In Squarespace, the person who builds the site usually also edits it, in the same simple editor. That is ideal for a business owner running their own site, but there is little protection against breaking a layout, and no real staging step for bigger changes.</p>
<p>Webflow separates the two jobs. Designers work in the Designer, where layout and styles live. Marketers and content editors work in the Editor, where they can change text, images and CMS items but cannot accidentally break the design. Larger changes can be prepared and published when ready, and roles and permissions control who can publish. For teams that publish weekly, this saves a lot of back-and-forth.</p>
"""),
("wsq-speed", "Speed, reliability and AI search", """
<p>Both platforms host your site on a fast global network with SSL included, so uptime and security are handled for you. The difference is how much you can tune. In Webflow a designer controls exactly what loads on each page: image sizes and formats, fonts, scripts and animations. That makes it easier to hit good Core Web Vitals on mobile, which matters for Google rankings and for conversions.</p>
<p>AI search tools favour pages with clean structure, clear headings, tables and FAQ. Both platforms can produce that, but Webflow's custom code and schema options make it easier to add the structured data and page structure AI tools read best.</p>
"""),
("wsq-price", "Pricing compared (as of November 2026)", """
<p>Both charge a monthly plan for hosting. Prices are in US dollars on annual billing; monthly billing costs more on both. Squarespace raised and renamed its plans in 2026, so prices vary by region and signup date.</p>
<div class="post-table" role="region" aria-label="Webflow and Squarespace pricing" tabindex="0"><table>
<thead><tr><th>Need</th><th>Webflow</th><th>Squarespace</th></tr></thead>
<tbody>
<tr><td><b>Simple site, no blog</b></td><td>Basic: $15/mo</td><td>Basic: about $16 to $19/mo</td></tr>
<tr><td><b>Site with blog or CMS</b></td><td>Premium: $25/mo</td><td>Core: about $23 to $29/mo</td></tr>
<tr><td><b>Online store</b></td><td>Ecommerce plans, priced separately</td><td>Plus: about $39 to $49/mo; Advanced: $99/mo</td></tr>
<tr><td><b>Transaction fees</b></td><td>Depend on the ecommerce plan</td><td>Basic plan charges 2% on physical sales; Core and above 0% (digital products have separate fees)</td></tr>
<tr><td><b>Extra editors</b></td><td>Paid seats</td><td>Contributors included, with limits</td></tr>
</tbody></table></div>
<p>The bigger cost is usually the design and build, not the plan. A DIY Squarespace site can cost only the plan. A professionally designed Webflow site is a one-off project; Sorvel websites start at $4,900 and landing pages at $2,400. For a full breakdown, see our <a href="../blog/webflow-pricing.html">Webflow pricing guide</a>.</p>
"""),
("wsq-ecom", "Ecommerce: which is better for selling online?", """
<p>For a small shop that one person runs, Squarespace is simpler: products, inventory, payments and shipping are built into its commerce plans and easy to manage. Webflow ecommerce suits brands that want a fully custom shopping experience with a small catalogue, or a content-heavy site with a few products.</p>
<p>If selling online is the core of the business and the catalogue is large, neither is usually the best choice. Shopify is built for that; see our guide to <a href="../blog/shopify-store-design.html">Shopify store design</a>.</p>
"""),
("wsq-choose", "Who should choose which", """
<p><b>Pick Squarespace if:</b></p>
<ul>
<li>You will build and update the site yourself without a designer</li>
<li>The site is a portfolio, local business site or personal brand with a few pages</li>
<li>You want everything (domain, email campaigns, scheduling, shop) in one simple dashboard</li>
<li>Budget for design is close to zero</li>
</ul>
<p><b>Pick Webflow if:</b></p>
<ul>
<li>The website brings in leads or sales and needs to convert</li>
<li>You want a custom design that does not look like a template</li>
<li>You publish content often or need structured CMS pages</li>
<li>SEO, AI search visibility and page speed are priorities</li>
<li>A marketing team needs to edit safely without breaking the design</li>
</ul>
<p>Comparing other options too? See <a href="../blog/webflow-vs-wix.html">Webflow vs Wix</a>, <a href="../blog/webflow-vs-framer.html">Webflow vs Framer</a> and <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a>.</p>
"""),
("wsq-mistakes", "Mistakes to avoid when choosing", """
<ul>
<li><b>Choosing on the monthly plan price alone.</b> A few dollars a month matters far less than whether the site brings in customers.</li>
<li><b>Picking Webflow and then building it yourself in a rush.</b> Webflow rewards good structure. A messy first build is hard to maintain.</li>
<li><b>Picking Squarespace for a site you know will grow fast.</b> If you plan dozens of landing pages, a resource library or several languages, you may outgrow it within a year.</li>
<li><b>Forgetting the content.</b> On either platform, clear copy, real photos and a strong offer matter more than the builder.</li>
</ul>
"""),
("wsq-switch", "Moving from Squarespace to Webflow", """
<p>Squarespace does not export a complete site. Blog posts and some content can be exported, but design, layout and most page content are rebuilt in Webflow. The process looks like this:</p>
<ol>
<li>List every URL and your top pages in Google Search Console.</li>
<li>Export what Squarespace allows and download your images.</li>
<li>Design the new site in Figma and build it in Webflow, with blog posts moved into a CMS collection.</li>
<li>Set 301 redirects for every URL that changes, especially blog URLs.</li>
<li>Connect your domain, submit the sitemap, and watch Search Console for a few weeks.</li>
</ol>
<p>Sorvel handles migrations from Squarespace, Wix and WordPress to Webflow from $2,900, with a written plan and fixed quote within 24 hours. <a href="../services/webflow-agency.html">See our Webflow service</a>.</p>
"""),
  ],
  faq=[
    ("Is Webflow better than Squarespace?", "Webflow is better for custom design, structured content, SEO control and growing businesses. Squarespace is better for people who want to build a simple, attractive site themselves without a designer."),
    ("Is Webflow harder to use than Squarespace?", "Yes, building in Webflow takes longer to learn. Once a designer has built the site, editing text, images and blog posts in Webflow's Editor is about as easy as in Squarespace."),
    ("Which is cheaper, Webflow or Squarespace?", "Plans are similar: as of November 2026 Webflow starts at $15 a month on annual billing and Squarespace's Basic plan at about $16 to $19. The bigger cost difference is usually design and build."),
    ("Which is better for SEO, Webflow or Squarespace?", "Both cover the basics. Webflow offers more control over schema, redirects, CMS SEO fields and clean code, which helps competitive search and AI search."),
    ("Can I move my Squarespace site to Webflow?", "Yes, but the design is rebuilt rather than exported. Blog content can be moved into Webflow's CMS, and 301 redirects protect your rankings."),
    ("Is Squarespace good for ecommerce?", "It is good for small shops run by one person. For large catalogues Shopify is usually a better fit, and Webflow suits small, design-led stores."),
    ("Should a startup use Webflow or Squarespace?", "Most startups that plan to grow through content, SEO and paid campaigns are better served by Webflow, because the site can scale without a rebuild."),
  ],
),
dict(
  slug="real-estate-website-design",
  title="Real Estate Website Design 2026: Cost, IDX, Must-Haves",
  h1="Real estate website design: what it costs and what it needs in 2026",
  card="What a real estate agent or brokerage website costs in 2026, how IDX listings work, and the pages that turn buyers and sellers into leads.",
  desc="Real estate website design in 2026: costs for agents and brokerages, IDX and MLS listings, must-have pages, lead capture, local SEO and AI search tips.",
  cat="Real estate", date="2026-11-17", svc=("websites", "website design and development"),
  cover=("c-real-estate-website-design", "A modern two-storey family house under a blue sky"),
  lead="Portals own the listing traffic, so an agent's website has a different job: win sellers, capture buyers who already know your name, and prove you know the area. Here is what that costs and what to build.",
  sections=[
("re-short", "The short answer", """
<p>A real estate website for an agent or small brokerage usually costs <b>$2,000 to $15,000</b> upfront for a custom design, plus monthly fees for IDX listings ($50 to $200 per month is a common range) and hosting. Template platforms built for agents cost less upfront but more over time, and look like many other agent sites.</p>
<p>The best-performing sites focus on what portals cannot do: your local expertise, seller leads, area guides and a personal brand people trust.</p>
<div class="post-note"><b>Key takeaways</b><p>Use IDX for listings, but do not expect listing pages alone to rank against big portals. Invest in neighbourhood pages, a strong seller page with a home valuation request, and clear contact options. Make the site fast on mobile and consistent with your Google Business Profile.</p></div>
"""),
("re-cost", "How much does a real estate website cost?", """
<div class="post-table" role="region" aria-label="Real estate website cost by option" tabindex="0"><table>
<thead><tr><th>Option</th><th>Upfront</th><th>Monthly</th><th>Good for</th></tr></thead>
<tbody>
<tr><td><b>Agent template platform</b></td><td>$0 to $1,000</td><td>Often $50 to $300+</td><td>New agents who need listings online fast</td></tr>
<tr><td><b>Custom landing page + IDX search</b></td><td>From $2,400 with Sorvel</td><td>IDX fee plus hosting</td><td>Solo agents focused on one area or niche</td></tr>
<tr><td><b>Custom agent or team website</b></td><td>From $4,900 with Sorvel</td><td>IDX fee plus hosting</td><td>Established agents and teams building a brand</td></tr>
<tr><td><b>Brokerage website</b></td><td>$15,000 and up</td><td>Multiple feeds, agent pages, CRM</td><td>Brokerages with many agents and offices</td></tr>
</tbody></table></div>
<p>Industry guides for 2026 put IDX setup at roughly $200 to $2,000 one-off and $50 to $200 a month, depending on the provider and your MLS. IDX Broker, a common option in the US, lists a plan at about $55 a month. Your MLS may also charge its own data feed fees. Prices are as of November 2026.</p>
"""),
("re-idx", "IDX and MLS listings: how they work", """
<p>IDX (Internet Data Exchange) lets you show MLS listings on your own website. You need to be a member of the MLS, get approval for a data feed, and use an approved IDX provider that handles the feed, search and compliance rules such as required disclaimers and update frequency.</p>
<p>There are three common ways to add IDX to a site:</p>
<ul>
<li><b>Embedded search widgets</b> from the IDX provider on your pages. Easy, works with Webflow, Framer and WordPress, but listing pages often live on the provider's domain or inside a frame, so they add little SEO value to your site.</li>
<li><b>Subdomain listings</b> such as search.yourdomain.com, hosted by the provider and styled to match.</li>
<li><b>Plugin-based IDX</b> on WordPress, which can put listing pages on your own domain for more SEO value, at the cost of more maintenance.</li>
</ul>
<p>Our advice: pick the IDX provider your MLS supports best, then design the rest of the site to win the searches portals do not own.</p>
[[cta]]
"""),
("re-pages", "Pages every real estate website needs", """
<ul>
<li><b>Home page.</b> Who you are, which areas you serve, a property search bar and two clear paths: "Buying" and "Selling".</li>
<li><b>Seller page.</b> Your marketing plan for a listing, recent results you can show, and a "What is my home worth?" request form. Seller leads are the most valuable leads on the site.</li>
<li><b>Buyer page.</b> How you work with buyers, the process, financing basics and a search link.</li>
<li><b>Neighbourhood and area guides.</b> One page per area you serve: schools, transport, prices you can confirm, lifestyle, photos and local tips. These pages rank and get quoted by AI tools.</li>
<li><b>Featured listings and sold properties.</b> Your own listings with great photos, plus past sales you are allowed to show.</li>
<li><b>About and team.</b> Real photos, experience, licence details and a short story.</li>
<li><b>Reviews.</b> Genuine client reviews, ideally linked to your Google or Zillow profiles.</li>
<li><b>Contact.</b> Phone, WhatsApp or text, email and a short form, all easy to tap on mobile.</li>
</ul>
<p>In the US, include fair housing and equal housing opportunity statements and keep property and area descriptions free of language that could discriminate. Check your MLS and brokerage rules for required disclaimers.</p>
"""),
("re-leads", "How real estate websites capture leads", """
<div class="post-table" role="region" aria-label="Lead capture tools for real estate sites" tabindex="0"><table>
<thead><tr><th>Tool</th><th>Lead type</th><th>Tip</th></tr></thead>
<tbody>
<tr><td><b>Home valuation form</b></td><td>Sellers</td><td>Ask only for the address and contact first; follow up personally</td></tr>
<tr><td><b>Saved searches and alerts</b></td><td>Buyers</td><td>Ask for an email after a few searches, not on the first click</td></tr>
<tr><td><b>Area guide downloads</b></td><td>Relocating buyers</td><td>Offer a PDF guide in exchange for an email</td></tr>
<tr><td><b>Click-to-call and messaging</b></td><td>Ready buyers and sellers</td><td>Keep a sticky contact button on mobile</td></tr>
<tr><td><b>Open house sign-up</b></td><td>Local buyers</td><td>One simple form per listing</td></tr>
</tbody></table></div>
<p>Connect every form to your CRM so leads get a reply within minutes. Speed of response matters more than the number of forms.</p>
"""),
("re-seo", "Local SEO and AI search for agents", """
<p>You will not outrank the big portals for "homes for sale in [city]". You can rank, and get cited by ChatGPT and Google AI Overviews, for questions about your area and your services:</p>
<ul>
<li>"Best neighbourhoods in [city] for families"</li>
<li>"Cost of living in [suburb]"</li>
<li>"How to sell a house fast in [city]"</li>
<li>"[city] real estate agent for first-time buyers"</li>
</ul>
<p>Write one strong page per topic, keep your Google Business Profile complete and active, collect reviews, and use the same name, address and phone everywhere. Add local business and agent schema markup. Our <a href="../blog/get-cited-by-chatgpt.html">guide to getting cited by ChatGPT</a> covers the AI side in detail.</p>
"""),
("re-design", "Design tips that work for real estate", """
<ul>
<li><b>Photography first.</b> Large, bright photos and video tours sell homes and areas. Plan layouts around full-width images and compress them for fast mobile loading.</li>
<li><b>Maps that help.</b> Show listings and area guides on a map, with schools, transport and amenities nearby.</li>
<li><b>Search that is easy on a phone.</b> Location, price, bedrooms and property type are enough for the first step; filters can come later.</li>
<li><b>A personal brand.</b> People hire agents, not websites. Use your real photo, a clear tagline about who you help and where, and a consistent colour and type style.</li>
<li><b>Proof everywhere.</b> Recent sales, review snippets and years of experience near every call to action.</li>
<li><b>Accessible design.</b> Readable text, strong contrast, alt text on photos and forms that work with a keyboard.</li>
</ul>
"""),
("re-platform", "Which platform: Webflow, WordPress or Framer?", """
<p><b>WordPress</b> has the widest choice of IDX plugins and can keep listing pages on your own domain, which helps SEO. It needs regular updates and security care. <b>Webflow</b> gives the best design control and a clean CMS for area guides, agents and sold properties, with IDX added through the provider's widgets or a subdomain. <b>Framer</b> suits a fast, visual single-agent site or a landing page for one development, again with embedded IDX search.</p>
<p>For most solo agents and teams who want a strong brand and area content, Webflow plus a good IDX provider is a balanced choice. For brokerages that need listing pages on their own domain at scale, WordPress with an IDX plugin is often more practical. Our <a href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress comparison</a> goes deeper.</p>
"""),
("re-mistakes", "Common mistakes on agent websites", """
<ul>
<li><b>Only listings, no local content.</b> A site that is just an IDX feed looks like every portal and ranks for nothing.</li>
<li><b>Forcing sign-up before search.</b> Visitors leave. Let people browse first and ask for details when they want alerts.</li>
<li><b>No seller path.</b> Many agent sites speak only to buyers, even though seller leads are worth more.</li>
<li><b>Slow pages.</b> Heavy sliders and uncompressed photos kill mobile visits.</li>
<li><b>Outdated listings and sold data.</b> Old content makes visitors doubt everything else.</li>
</ul>
"""),
("re-checklist", "Checklist before you launch", """
<ul>
<li>IDX approved by your MLS, with required disclaimers and update rules in place</li>
<li>Buyer and seller paths visible on the home page</li>
<li>Home valuation form tested and connected to your CRM</li>
<li>A page for each main area you serve</li>
<li>Licence, brokerage and fair housing details where required</li>
<li>Fast mobile pages with compressed photos</li>
<li>Google Business Profile linked and consistent</li>
<li>Analytics tracking calls, forms and valuation requests</li>
</ul>
<p>Working in related fields? See our guides to <a href="../blog/construction-website-design.html">construction website design</a> and <a href="../blog/vacation-rental-website-design.html">vacation rental websites with direct booking</a>.</p>
"""),
("re-hire", "Template or custom website?", """
<p>A template platform makes sense for a new agent who needs listings online this week. A custom site makes sense when you want to stand out in a crowded market, win more seller leads, build a team brand, or rank for your area.</p>
<p>Sorvel designs real estate websites in Figma and builds them in Webflow, Framer or WordPress, with your IDX provider and CRM connected. Landing pages start at $2,400 and full websites at $4,900, with a written plan and fixed quote within 24 hours. <a href="../services/websites.html">See our website design service</a>.</p>
"""),
  ],
  faq=[
    ("How much does a real estate website cost?", "A template platform costs little upfront but $50 to $300 or more per month. A custom agent website usually costs $2,000 to $15,000 upfront plus IDX and hosting fees; Sorvel websites start at $4,900."),
    ("What is IDX on a real estate website?", "IDX is the system that lets MLS members show MLS listings on their own websites through an approved provider, with search, listing pages and required disclaimers."),
    ("How much does IDX cost per month?", "Commonly $50 to $200 a month, plus a possible setup fee and MLS data fees. IDX Broker lists a plan at about $55 a month as of November 2026."),
    ("Can I add IDX to a Webflow or Framer website?", "Yes, usually through the IDX provider's embedded search widgets or a styled subdomain. Plugin-based IDX on WordPress can keep listing pages on your own domain."),
    ("Will my real estate website rank above Zillow?", "Rarely for broad listing searches. Agent sites rank and get cited for local questions, neighbourhood guides, seller topics and their own name."),
    ("What pages should a real estate agent website have?", "A home page, seller page with a home valuation form, buyer page, area guides, featured and sold listings, about and team, reviews and contact."),
    ("How do real estate websites get leads?", "Through home valuation requests, saved search alerts, area guide downloads, open house sign-ups and easy click-to-call and messaging on mobile."),
  ],
),
{'slug': 'hire-a-webflow-developer',
 'title': 'How to Hire a Webflow Developer in 2027: Costs and Red Flags',
 'h1': 'How to hire a Webflow developer in 2027',
 'card': 'Where to find a good Webflow developer, what they cost, the questions to ask and the red flags that cost you money later.',
 'desc': 'How to hire a Webflow developer: freelancer vs agency, typical costs, what to put in the brief, interview questions and red flags to avoid.',
 'cat': 'Hiring',
 'date': '2026-12-21',
 'svc': ('webflow-agency', 'Webflow design and development'),
 'cover': ('c-hire-a-webflow-developer', 'A developer working on a website at a desk with two monitors'),
 'lead': 'A good Webflow developer gives you a site your team can edit without fear. A weak one gives you a site that looks fine on launch day and breaks the first time someone changes a heading. '
         'Here is how to tell them apart before you pay.',
 'sections': [('hw-short',
               'The short answer',
               '\n'
               '<p>Hire someone who can show you <b>live Webflow sites</b> (not only Dribbble shots), explains how they <b>structure classes and the CMS</b>, and gives you a <b>fixed scope with a '
               'clear price</b>. Ask for a short paid first step if the project is large. Most small business and SaaS marketing sites cost roughly <b>$3,000 to $15,000</b> to design and build, '
               'depending on page count, CMS and animation.</p>\n'),
              ('hw-who',
               'Do you need a designer, a developer or both?',
               '\n'
               '<p>Webflow blurs the line, but the skills are different:</p>\n'
               '<ul>\n'
               '<li><b>You already have a Figma design:</b> you need a Webflow developer who builds it pixel-accurate, responsive and editable.</li>\n'
               '<li><b>You have no design yet:</b> you need someone who designs first, then builds. Splitting this between two people works, but adds handover risk.</li>\n'
               '<li><b>You only need edits or new pages:</b> look for someone comfortable working inside an existing class system without rebuilding it.</li>\n'
               '</ul>\n'
               '<p>If you are unsure, hire one person or team that does both. Fewer handovers usually means fewer surprises.</p>\n'),
              ('hw-where',
               'Where to find Webflow developers',
               '\n'
               '<ul>\n'
               "<li><b>Webflow's own Experts directory:</b> vetted partners, usually agencies, often with higher minimum budgets.</li>\n"
               '<li><b>Freelance marketplaces (Upwork, Fiverr, Contra):</b> wide range of quality and price. Filter by verified reviews on Webflow projects and look at the sites themselves.</li>\n'
               '<li><b>Referrals and LinkedIn:</b> ask founders whose site you like who built it. Many sites credit the studio in the footer.</li>\n'
               '<li><b>Independent studios:</b> a middle ground between a solo freelancer and a large agency, with one point of contact and a fixed process.</li>\n'
               '</ul>\n'),
              ('hw-cost',
               'How much a Webflow developer costs',
               '\n'
               '<p>Prices vary a lot by region, experience and scope. As a rough guide:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Project</th><th>Typical range</th><th>What drives the price</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Landing page (design + build)</td><td>$1,500 – $5,000</td><td>Sections, copy, animation</td></tr>\n'
               '<tr><td>Small business site, 5–8 pages</td><td>$3,000 – $10,000</td><td>Page count, CMS, integrations</td></tr>\n'
               '<tr><td>SaaS marketing site with CMS</td><td>$7,000 – $25,000</td><td>Templates, blog, case studies, interactions</td></tr>\n'
               '<tr><td>Figma-to-Webflow build only</td><td>$1,000 – $8,000</td><td>Number of unique templates</td></tr>\n'
               '<tr><td>WordPress or Wix migration</td><td>$2,000 – $10,000</td><td>Content volume, redirects, SEO care</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Hourly rates for experienced Webflow developers commonly sit between about $40 and $150 per hour. For most projects a fixed price is easier to compare and budget. For reference, '
               "Sorvel's Webflow websites start at <b>$4,900</b> for a design and build with CMS and SEO setup.</p>\n"),
              ('hw-brief',
               'What to put in your brief',
               '\n'
               '<p>A good brief gets you accurate quotes and saves a week of back-and-forth:</p>\n'
               '<ol>\n'
               '<li>What the business does and who the site is for, in two sentences.</li>\n'
               '<li>The main action you want visitors to take (book a demo, request a quote, buy).</li>\n'
               '<li>A list of pages, and which ones repeat as CMS items (blog, case studies, team, locations).</li>\n'
               '<li>Whether you have a design, brand guidelines, copy and photos.</li>\n'
               '<li>Two or three sites you like, and what exactly you like about each.</li>\n'
               '<li>Integrations: forms, CRM, booking tool, analytics.</li>\n'
               '<li>Deadline and budget range.</li>\n'
               '</ol>\n'
               '<p>Our <a href="../blog/website-brief-template.html">website brief template</a> has all of this in one page.</p>\n'),
              ('hw-questions',
               'Questions to ask before you hire',
               '\n'
               '<ul>\n'
               '<li><b>"Can I see three live Webflow sites you built, and edit access to one demo?"</b> Live sites show real responsiveness and speed.</li>\n'
               '<li><b>"How do you name classes?"</b> Listen for a system (Client-First, a utility approach or their own documented one), not "it depends".</li>\n'
               '<li><b>"How will my team add a blog post or a case study?"</b> The answer should be CMS collections, not duplicating pages.</li>\n'
               '<li><b>"What happens to SEO if we are moving from another platform?"</b> They should mention a URL map and 301 redirects.</li>\n'
               '<li><b>"What is included after launch?"</b> Bug fixing window, training, documentation.</li>\n'
               '<li><b>"Who owns the site and the Webflow account?"</b> It should be you, from day one.</li>\n'
               '</ul>\n'),
              ('hw-red',
               'Red flags',
               '\n'
               '<ul>\n'
               '<li>Portfolio only on Dribbble or Behance, with no live links.</li>\n'
               '<li>No questions about your goals before sending a price.</li>\n'
               '<li>A price that is far below every other quote. Rebuilding a bad site later costs more than doing it once.</li>\n'
               '<li>Building the site in their own Webflow workspace with no plan to transfer it.</li>\n'
               '<li>Every page built as a static page, even blog posts and case studies.</li>\n'
               '<li>Heavy animations everywhere with no thought for load time on phones.</li>\n'
               '</ul>\n'),
              ('hw-process',
               'What a good process looks like',
               '\n'
               '<ol>\n'
               '<li><b>Discovery:</b> goals, pages, content and references agreed in writing.</li>\n'
               '<li><b>Design:</b> homepage first, then the remaining templates in Figma, with one or two rounds of feedback.</li>\n'
               '<li><b>Build:</b> responsive Webflow build with a clean class system and CMS collections.</li>\n'
               '<li><b>SEO and launch:</b> titles, descriptions, redirects, sitemap, analytics and forms tested.</li>\n'
               '<li><b>Handover:</b> a short video or guide so your team can edit content on their own.</li>\n'
               '</ol>\n'
               '<p>Most 5 to 10 page sites take three to six weeks from brief to launch.</p>\n'),
              ('hw-hire',
               'Hire Sorvel for your Webflow site',
               '\n'
               '<p>Sorvel designs and builds Webflow sites for SaaS, B2B and service businesses, with a fixed price, a clean class system your team can edit and SEO set up from the start. See <a '
               'href="../services/webflow-agency.html">Webflow design and development</a> or <a href="../contact.html">send a short brief</a> and get a quote.</p>\n')],
 'faq': [('How much does it cost to hire a Webflow developer?',
          'Most small business and SaaS marketing sites cost roughly $3,000 to $15,000 to design and build in Webflow. Larger sites with many templates and custom interactions cost more. Experienced '
          'Webflow developers commonly charge about $40 to $150 per hour.'),
         ('Is it better to hire a Webflow freelancer or an agency?',
          'A freelancer is usually cheaper and faster to talk to; an agency covers more skills and has more capacity. For most small and mid-size sites, an experienced freelancer or small studio '
          'with a clear process is the best value.'),
         ('How long does a Webflow website take to build?',
          'A landing page takes one to two weeks. A 5 to 10 page site with CMS usually takes three to six weeks, depending on how quickly content and feedback arrive.'),
         ('What should I ask a Webflow developer before hiring?',
          'Ask to see live Webflow sites, how they name classes, how your team will add CMS content, how they handle SEO and redirects, what support you get after launch and who owns the Webflow '
          'account.'),
         ('Can a Webflow developer build from my Figma design?',
          'Yes. A Figma-to-Webflow build is common. Make sure the Figma file has desktop and mobile versions, or agree that the developer will adapt the layout for tablet and mobile.'),
         ('Who should own the Webflow account?',
          'You should. Ask the developer to build in a workspace you own or transfer the site to your account before launch, and keep hosting billed to your business.')]},
{'slug': 'website-cost',
 'title': 'How Much Does a Website Cost in 2027? Real Prices | Sorvel',
 'h1': 'How much does a website cost in 2027?',
 'card': 'Real price ranges for DIY, freelancer, studio and agency websites, what drives the cost, and the running costs people forget.',
 'desc': 'How much a website costs in 2027: DIY, freelancer, studio and agency price ranges, costs by site type, monthly running costs and how to budget.',
 'cat': 'Pricing',
 'date': '2026-12-21',
 'svc': ('websites', 'website design and development'),
 'cover': ('c-website-cost', 'A business owner reading notes while planning on a laptop'),
 'lead': 'Ask ten web designers what a website costs and you will hear ten different numbers. They are not all wrong: the price depends on who builds it, how many pages it has and how much of the '
         'content you bring. Here are realistic ranges and what each one gets you.',
 'sections': [('wc-short',
               'The short answer',
               '\n'
               '<p>A professionally designed website for a small or mid-size business usually costs <b>$3,000 to $15,000</b> in 2027. A DIY site on a builder can cost under $500 a year, while custom '
               'sites from larger agencies often start at <b>$20,000</b> and can pass $100,000. On top of the build, plan for <b>$20 to $200 a month</b> in hosting, tools and maintenance.</p>\n'),
              ('wc-who',
               'Cost by who builds it',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Option</th><th>Typical cost</th><th>Best for</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>DIY builder (Wix, Squarespace, Framer templates)</td><td>$200 – $600 per year</td><td>Very early stage, tight budget, simple needs</td></tr>\n'
               '<tr><td>Freelancer</td><td>$1,000 – $8,000</td><td>Small sites with clear scope</td></tr>\n'
               '<tr><td>Independent studio</td><td>$4,000 – $20,000</td><td>Businesses that want strategy, design and build from one team</td></tr>\n'
               '<tr><td>Mid-size or large agency</td><td>$20,000 – $100,000+</td><td>Complex sites, many stakeholders, large content volumes</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The jump in price usually buys more strategy, more custom design, more people and more process, not just more pages.</p>\n'),
              ('wc-type',
               'Cost by type of website',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Website type</th><th>Typical range</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>One-page landing page</td><td>$1,500 – $5,000</td></tr>\n'
               '<tr><td>Small business site (5–8 pages)</td><td>$3,000 – $10,000</td></tr>\n'
               '<tr><td>SaaS or B2B marketing site with blog and case studies</td><td>$7,000 – $25,000</td></tr>\n'
               '<tr><td><a href="../blog/shopify-store-cost.html">E-commerce store (Shopify)</a></td><td>$4,000 – $30,000</td></tr>\n'
               '<tr><td>Website redesign of an existing site</td><td>$3,000 – $20,000</td></tr>\n'
               '<tr><td><a href="../blog/web-app-development-cost.html">Web app or customer portal</a></td><td>$15,000 and up</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>More detail by type: <a href="../blog/landing-page-cost.html">landing page cost</a>, <a href="../blog/saas-website-cost.html">SaaS website cost</a> and <a '
               'href="../blog/website-redesign-cost.html">redesign cost</a>.</p>\n'),
              ('wc-drivers',
               'What drives the price',
               '\n'
               '<ul>\n'
               '<li><b>Number of unique templates.</b> Ten blog posts on one template cost far less than ten pages that each look different.</li>\n'
               '<li><b>Custom design vs template.</b> A custom design costs more but fits your brand and your buyers. No brand yet? See <a href="../blog/brand-identity-cost.html">brand identity cost</a>.</li>\n'
               '<li><b>Content.</b> Writing copy, sourcing photos and producing illustrations can add as much as the design itself.</li>\n'
               '<li><b>CMS and integrations.</b> Blogs, case studies, booking tools, CRMs and payment flows all add build and testing time.</li>\n'
               '<li><b>Animation.</b> Subtle motion is cheap; complex scroll-driven interactions are not.</li>\n'
               '<li><b>SEO and migration.</b> Moving an existing site without losing rankings needs a URL map, redirects and checks.</li>\n'
               '<li><b>Languages.</b> Each extra language adds setup, translation and QA.</li>\n'
               '</ul>\n'),
              ('wc-running',
               'Running costs people forget',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Item</th><th>Typical cost</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Domain</td><td>$10 – $50 per year</td></tr>\n'
               '<tr><td>Hosting or builder plan</td><td>$15 – $80 per month for most business sites</td></tr>\n'
               '<tr><td>Email and tools (forms, booking, analytics)</td><td>$0 – $100 per month</td></tr>\n'
               '<tr><td>Maintenance and small updates</td><td>$0 – $500 per month, or hourly as needed</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Platform prices change often, so check the current plan pages before you budget. Our guides to <a href="../blog/webflow-pricing.html">Webflow pricing</a> and <a '
               'href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a> cover the running costs per platform.</p>\n'),
              ('wc-budget',
               'How to budget without overpaying',
               '\n'
               '<ol>\n'
               '<li><b>Start from the goal.</b> A site that needs to bring leads every week deserves more budget than a digital business card.</li>\n'
               '<li><b>List your pages and mark the repeating ones.</b> This alone makes quotes comparable.</li>\n'
               '<li><b>Bring your own content where you can.</b> Even rough copy lowers the price and speeds things up.</li>\n'
               '<li><b>Ask for a fixed price per phase.</b> Design, build and launch as separate milestones protects both sides.</li>\n'
               '<li><b>Compare scope, not only price.</b> Check what each quote includes: mobile design, CMS, SEO setup, training, support after launch.</li>\n'
               '</ol>\n'),
              ('wc-sorvel',
               'What Sorvel charges',
               '\n'
               "<p>Sorvel's website projects are fixed price, with design, build, CMS and SEO setup included:</p>\n"
               '<ul>\n'
               '<li><b>Landing page:</b> from $2,400</li>\n'
               '<li><b>Website, Starter:</b> $4,900</li>\n'
               '<li><b>Website, Growth:</b> $7,900</li>\n'
               '<li><b>Website, Custom:</b> from $10,500</li>\n'
               '</ul>\n'
               '<p>See the full <a href="../pricing.html">pricing</a> or <a href="../contact.html">send a short brief</a> for a quote within a day.</p>\n')],
 'faq': [('How much does a website cost for a small business?',
          'A professionally designed small business website with 5 to 8 pages usually costs $3,000 to $10,000. A DIY site on a builder can cost a few hundred dollars a year, but takes your own time '
          'and rarely converts as well.'),
         ('Why do website quotes vary so much?',
          'Quotes differ in who does the work, how much custom design and content is included, the number of unique page templates, CMS and integrations, SEO and migration work, and support after '
          'launch. Compare what is included, not only the total.'),
         ('How much does it cost to maintain a website?',
          'Most business sites cost $20 to $200 a month to run, covering hosting or a builder plan, domain, tools and small updates. Larger sites with regular changes may need a monthly retainer.'),
         ('Is a cheap website worth it?',
          'A cheap website can work for a very early business. If the site needs to bring in leads or sales, a poorly structured cheap site often costs more later in lost conversions and a rebuild.'),
         ('How long does it take to build a website?',
          'A landing page takes one to two weeks. A 5 to 10 page business site usually takes three to six weeks. Larger sites with many templates or integrations can take two to three months.'),
         ('Do I pay for a website all at once?',
          'Usually not. Most studios split payment into milestones, for example a deposit before design, a payment after design approval and the rest before or at launch.')]},
{'slug': 'best-website-builder-for-small-business',
 'title': 'Best Website Builder for Small Business in 2027',
 'h1': 'The best website builder for small business in 2027',
 'card': 'Webflow, Framer, WordPress, Wix, Squarespace and Shopify compared on cost, ease of editing, SEO, design freedom and who each one suits.',
 'desc': 'Best website builder for small business in 2027: Webflow, Framer, WordPress, Wix, Squarespace and Shopify compared on cost, editing, SEO and design.',
 'cat': 'Platforms',
 'date': '2026-12-21',
 'svc': ('websites', 'website design and development'),
 'cover': ('c-best-website-builder-for-small-business', 'A person working on a website on a desktop computer in an office'),
 'lead': 'There is no single best website builder. There is a best one for your business, your budget and the person who will edit the site every week. Here is an honest comparison from a studio '
         'that builds on all of them.',
 'sections': [('bb-short',
               'The short answer',
               '\n'
               '<ul>\n'
               '<li><b>Webflow:</b> best for service businesses, SaaS and B2B that want a custom design, strong SEO and a site the team can edit safely.</li>\n'
               '<li><b>Framer:</b> best for fast, visually rich marketing sites and startups that change pages often.</li>\n'
               '<li><b>WordPress:</b> best when you need a specific plugin, a very large content library or full control of hosting.</li>\n'
               '<li><b>Shopify:</b> best if selling products online is the main goal.</li>\n'
               '<li><b>Wix and Squarespace:</b> best for doing it yourself on a small budget.</li>\n'
               '</ul>\n'),
              ('bb-table',
               'Side-by-side comparison',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Builder</th><th>Design freedom</th><th>Ease of editing</th><th>SEO control</th><th>Best for</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Webflow</td><td>Very high</td><td>High once built</td><td>Very good</td><td>Service, SaaS, B2B sites built by a pro</td></tr>\n'
               '<tr><td>Framer</td><td>Very high</td><td>High</td><td>Good</td><td>Startups, landing pages, portfolios</td></tr>\n'
               '<tr><td>WordPress</td><td>High (theme-dependent)</td><td>Medium</td><td>Very good with plugins</td><td>Content-heavy sites, special plugins</td></tr>\n'
               '<tr><td>Shopify</td><td>Medium to high</td><td>High</td><td>Good</td><td>Online stores</td></tr>\n'
               '<tr><td>Squarespace</td><td>Medium</td><td>Very high</td><td>Basic to good</td><td>DIY sites for creatives and local services</td></tr>\n'
               '<tr><td>Wix</td><td>Medium</td><td>Very high</td><td>Basic to good</td><td>DIY sites on a small budget</td></tr>\n'
               '</tbody></table></div>\n'),
              ('bb-webflow',
               'Webflow',
               '\n'
               '<p>Webflow gives designers full control of layout while keeping a visual editor for the team. Its CMS handles blogs, case studies and locations cleanly, and hosting, SSL and speed '
               'are taken care of. The trade-off: it has a learning curve, and a badly structured Webflow build is hard to maintain. It pays off when a professional sets it up. Read more in <a '
               'href="../blog/webflow-vs-wordpress.html">Webflow vs WordPress</a> and <a href="../blog/webflow-vs-squarespace.html">Webflow vs Squarespace</a>.</p>\n'),
              ('bb-framer',
               'Framer',
               '\n'
               '<p>Framer is very fast to design and publish in, with smooth animations out of the box. It suits startups and marketing teams that update pages often. Its CMS and SEO controls have '
               'improved a lot but are still lighter than Webflow\'s for complex content sites. See <a href="../blog/webflow-vs-framer.html">Webflow vs Framer</a>.</p>\n'),
              ('bb-wp',
               'WordPress',
               '\n'
               '<p>WordPress runs a large share of the web and has a plugin for almost anything. That flexibility comes with upkeep: plugin updates, security and hosting are your responsibility. It '
               'is a good fit for large content libraries or when you depend on a specific plugin. See <a href="../blog/framer-vs-wordpress.html">Framer vs WordPress</a>.</p>\n'),
              ('bb-shop',
               'Shopify',
               '\n'
               '<p>If most of your revenue will come from online orders, start with Shopify. Payments, inventory, shipping and apps are built in, and a custom theme can look as premium as any brand '
               'site. See our <a href="../blog/shopify-store-design.html">Shopify store design guide</a>.</p>\n'),
              ('bb-diy',
               'Wix and Squarespace',
               '\n'
               '<p>Both are easy to start with and cheap to run, and they are fine for a simple site you build yourself. The limits show when you need custom layouts, a larger CMS or tighter SEO '
               'control. Many businesses outgrow them and move later; see <a href="../blog/wix-to-webflow-migration.html">Wix to Webflow migration</a>.</p>\n'),
              ('bb-choose',
               'How to choose in five minutes',
               '\n'
               '<ol>\n'
               '<li><b>Are you mainly selling products?</b> Choose Shopify.</li>\n'
               '<li><b>Will you build it yourself on a small budget?</b> Choose Squarespace or Wix.</li>\n'
               '<li><b>Do you need a specific plugin or have thousands of posts?</b> Choose WordPress.</li>\n'
               '<li><b>Do you want a fast, animated marketing site you update often?</b> Choose Framer.</li>\n'
               '<li><b>Do you want a custom, SEO-ready site that brings leads and is safe for your team to edit?</b> Choose Webflow.</li>\n'
               '</ol>\n'),
              ('bb-hire',
               'Not sure? Get a recommendation',
               '\n'
               '<p>Sorvel designs and builds on Webflow, Framer, WordPress and Shopify, so the recommendation follows your goals, not one platform. <a href="../contact.html">Send a short brief</a> '
               'and you will get a platform recommendation and a fixed quote.</p>\n')],
 'faq': [('What is the best website builder for a small business?',
          'It depends on the goal. Webflow suits service, SaaS and B2B businesses that want a custom, SEO-ready site. Shopify suits online stores. Squarespace and Wix suit do-it-yourself sites on a '
          'small budget. WordPress suits large content libraries or specific plugin needs.'),
         ('Is Webflow better than Wix for small business?',
          'Webflow gives more design freedom, cleaner code and stronger SEO control, and works best when a professional builds it. Wix is easier to start with on your own and cheaper, but becomes '
          'limiting for custom layouts and larger content.'),
         ('Which website builder is best for SEO?',
          'Webflow and WordPress give the most SEO control. Framer and Shopify are good for most needs. Wix and Squarespace cover the basics. Content quality and site structure matter more than the '
          'platform.'),
         ('Which website builder is cheapest?',
          'Wix and Squarespace are usually cheapest for a DIY site. Once you include professional design and build, the platform cost is a small part of the total; hosting for most business sites '
          'ranges from about $15 to $80 a month.'),
         ('Should I use Framer or Webflow?',
          'Choose Framer for fast, animated marketing sites that change often. Choose Webflow for larger sites with a structured CMS, many page types and stricter SEO needs.'),
         ('Can I switch website builders later?', 'Yes. Moving to another platform is common. Plan the move with a URL map and 301 redirects so you keep your search rankings.')]},
{'slug': 'lovable-app-production-ready',
 'title': 'Lovable App to Production: Checklist and Cost (2027)',
 'h1': 'How to get a Lovable, Bolt or v0 app ready for real users',
 'card': 'What usually breaks when an AI-built app meets real users, a launch checklist you can run yourself, and what it costs to have it fixed.',
 'desc': 'Is your Lovable, Bolt or v0 app ready to launch? A plain checklist for security, data, payments and design, plus what a professional cleanup costs.',
 'cat': 'AI apps',
 'date': '2026-12-23',
 'svc': ('ai-mvp-cleanup', 'AI MVP cleanup'),
 'cover': ('c-lovable-app-production-ready', 'A developer with headphones reviewing code on a monitor in a dark office'),
 'lead': 'You described an app, an AI builder made it, and the demo works. Then someone asks to sign up with a real card and real customer data. This is the gap between a prototype and a product, '
         'and it is smaller than most founders fear, as long as you fix the right things first.',
 'sections': [('lv-short',
               'The short answer',
               '\n'
               '<p>An app built with Lovable, Bolt, v0 or Cursor can go live, but not straight from the demo. Before launch, check five things in this order: <b>who can read your data, where your '
               'secret keys live, what happens when a payment fails, how the app behaves with a second user, and whether you can see errors</b>. A small app usually needs <b>one to four weeks</b> of '
               'cleanup. With Sorvel that starts at <b>$2,900</b>, and a full rebuild is rarely needed.</p>\n'),
              ('lv-why',
               'Why a working demo is not a working product',
               '\n'
               '<p>AI builders are good at the path you described. They are weaker at the paths you did not mention: the user who refreshes halfway through checkout, the customer who changes a '
               'number in the address bar, the table that was never meant to be public.</p>\n'
               '<p>The numbers back this up. Veracode tests how AI models write code, and its <a href="https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk/" target="_blank" '
               'rel="noopener">2026 report</a> found that roughly <b>44% of code generation tasks</b> introduced a risky security flaw. A separate public record, <a '
               'href="https://mattpalmer.io/posts/2025/05/CVE-2025-48757/" target="_blank" rel="noopener">CVE-2025-48757</a>, describes Lovable projects published with missing or weak database '
               'rules, so strangers could read tables directly.</p>\n'
               '<p>The tools have improved since. Lovable now runs automatic checks before you publish, yet its own <a href="https://docs.lovable.dev/features/security" target="_blank" '
               'rel="noopener">security documentation</a> says those checks cannot guarantee a secure app and that you stay responsible for it. For apps with sensitive data it suggests a review by a '
               'professional.</p>\n'),
              ('lv-test',
               'A ten-minute test you can run today',
               '\n'
               '<p>You do not need to read code for this. Use a test copy of your own app and two email addresses.</p>\n'
               '<ol>\n'
               '<li><b>Create two accounts.</b> In account A, add a record with an obvious name, such as "Private A".</li>\n'
               '<li><b>Copy the page address of that record</b> and open it while signed in as account B. If B can see it, your access rules are broken.</li>\n'
               '<li><b>Sign out and open the same address.</b> You should be sent to the login page.</li>\n'
               '<li><b>Submit every form empty,</b> then with a very long text. Look for blank screens.</li>\n'
               '<li><b>Open the app on a phone</b> and complete the main task with one thumb.</li>\n'
               '<li><b>Refresh in the middle of the main flow.</b> Check that nothing is lost or created twice.</li>\n'
               '</ol>\n'
               '<p>If step 2 or 3 fails, do not collect real customer data until it is fixed. Everything else on the list is annoying. That one is serious.</p>\n'),
              ('lv-list',
               'The production checklist',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Area</th><th>What to check</th><th>Why it matters</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td><b>Data access</b></td><td>Row level security is on for every table, and each rule limits people to their own records</td><td>Without it, anyone with the public key may read '
               'your database</td></tr>\n'
               '<tr><td><b>Secret keys</b></td><td>Payment, email and AI keys are stored on the server, never in browser code</td><td>A leaked key can be used at your expense</td></tr>\n'
               '<tr><td><b>Accounts</b></td><td>Password reset, email confirmation and roles work, including for a removed user</td><td>Broken login is the fastest way to lose a new '
               'customer</td></tr>\n'
               '<tr><td><b>Payments</b></td><td>Failed cards, refunds, cancellations and repeated webhooks are handled</td><td>The demo only ever showed the successful payment</td></tr>\n'
               '<tr><td><b>Errors</b></td><td>Error tracking and logs are connected, and users see a helpful message</td><td>Otherwise you learn about problems from angry emails</td></tr>\n'
               '<tr><td><b>Backups</b></td><td>Automatic backups are on, and you have tried restoring one</td><td>A backup you never restored is a guess</td></tr>\n'
               '<tr><td><b>Speed</b></td><td>Lists load in pages, images are compressed, the database has indexes</td><td>Ten test rows are fast, ten thousand are not</td></tr>\n'
               '<tr><td><b>Design</b></td><td>One set of buttons, colours and spacing, with empty and loading states</td><td>Buyers judge trust from what they see first</td></tr>\n'
               '<tr><td><b>Legal</b></td><td>Privacy policy, terms and a way to delete an account</td><td>App stores, payment providers and larger clients ask for it</td></tr>\n'
               '</tbody></table></div>\n'),
              ('lv-keep',
               'Clean up or rebuild?',
               '\n'
               '<p>Most AI-built apps are worth keeping. The screens, the flows and what you learned from testers are the valuable part, even when some code has to be replaced.</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Situation</th><th>Better choice</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>The main flow works, but security and edge cases are weak</td><td><b>Clean up</b></td></tr>\n'
               '<tr><td>The design is inconsistent, but the structure is clear</td><td><b>Clean up</b> with a small design system</td></tr>\n'
               '<tr><td>Every fix breaks two other things</td><td>Review first, then replace the worst parts</td></tr>\n'
               '<tr><td>The data model does not match how the business works</td><td><b>Rebuild</b> the back end, keep the screens</td></tr>\n'
               '<tr><td>You need something the platform cannot do</td><td>Move to custom code in stages</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>If you are only testing an idea with a few friendly users and no sensitive data, you may not need either yet. Keep learning, and pay for the cleanup when people start asking to '
               'buy.</p>\n'
               '[[cta]]\n'),
              ('lv-cost',
               'What it costs',
               '\n'
               '<p>Price depends on the size of the app and what the review finds. These are our starting prices:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Work</th><th>Price</th><th>Time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Review and critical security fixes</td><td>from $2,900</td><td>about 1 week</td></tr>\n'
               '<tr><td>Review, fixes and design cleanup</td><td>from $4,900</td><td>2 to 3 weeks</td></tr>\n'
               '<tr><td>Full refactor and launch</td><td>fixed quote</td><td>3 to 6 weeks</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>For comparison, building a first version from zero with us starts at $17,500. See <a href="../blog/web-app-development-cost.html">what a web app costs in 2027</a>.</p>\n'),
              ('lv-brief',
               'What to send when you ask for a quote',
               '\n'
               '<ul>\n'
               '<li>A link to the app and a test login</li>\n'
               '<li>The tool you used, and where the data lives (for example Supabase or Firebase)</li>\n'
               '<li>The one task a customer must be able to finish</li>\n'
               '<li>What already breaks, in your own words</li>\n'
               '<li>Your launch date, if there is one</li>\n'
               '</ul>\n'
               '<p>Never send passwords or secret keys in the first message. Read-only access to the code is enough for a review. If you are comparing teams, see <a href="../blog/best-agencies-to-fix-lovable-app.html">who fixes Lovable apps and what they charge</a>.</p>\n')],
 'faq': [('Can I launch a Lovable app to real customers?',
          'Yes, once data access rules, secret keys, accounts and payments have been checked. A demo that works for one person is not proof that data is protected when many people use the app.'),
         ('How much does it cost to fix a Lovable or Bolt app?',
          'With Sorvel, a review with critical security fixes starts at $2,900 and takes about a week. Adding a design cleanup starts at $4,900. Larger refactors get a fixed quote after the review.'),
         ('Do I have to rebuild my AI-generated app from scratch?',
          'Rarely. If the main flow works, it is usually cheaper to keep the app and fix security, data handling and design. A rebuild makes sense when the data model is wrong or every change breaks '
          'something else.'),
         ('What is row level security?',
          'It is a set of database rules that decides which rows each user can read or change. Without it, a person who has the public key of an app may be able to read records that belong to other '
          'users.'),
         ('Can I keep editing in Lovable after a developer cleans it up?',
          'Usually yes, if the project stays connected to its code repository. Agree on who edits what, because new AI changes can undo earlier fixes, and rerun the security checks after every '
          'larger change.')]},
{'slug': 'web-app-development-cost',
 'title': 'How Much Does It Cost to Build a Web App in 2027? | Sorvel',
 'h1': 'How much does it cost to build a web app in 2027?',
 'card': 'Real price ranges for an MVP, a customer portal and a SaaS product, what drives the cost, and how to get a first version for less.',
 'desc': 'Web app cost in 2027: price ranges for no-code, MVP, portal and SaaS builds, where the money goes, monthly running costs and how to cut scope.',
 'cat': 'Pricing',
 'date': '2026-12-23',
 'svc': ('web-app-development', 'web app development'),
 'cover': ('c-web-app-development-cost', 'Two designers sketching app wireframes on a glass board in a studio'),
 'lead': 'Search for the price of a web app and you will find everything from $500 to half a million. Both can be true, because "web app" covers a booking form with a login and a full trading '
         'platform. Here is how to find where yours sits before you ask anyone for a quote.',
 'sections': [('wa-short',
               'The short answer',
               '\n'
               '<p>Most first versions of a custom web app cost <b>$15,000 to $60,000</b> in 2027 and take two to four months. A no-code version to test demand costs <b>$5,000 to $25,000</b>. '
               'Complex platforms with many roles, integrations or compliance needs go well past $100,000. At Sorvel, a simple portal or internal tool starts at <b>$17,500</b> and a SaaS MVP with '
               'payments at <b>$28,000</b>, design included.</p>\n'),
              ('wa-range',
               'Price ranges by type of app',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>What you are building</th><th>Typical cost</th><th>Typical time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>No-code version to test an idea</td><td>$5,000 to $25,000</td><td>2 to 9 weeks</td></tr>\n'
               '<tr><td>Internal tool or simple client portal</td><td>$15,000 to $40,000</td><td>6 to 10 weeks</td></tr>\n'
               '<tr><td>SaaS MVP with accounts and payments</td><td>$25,000 to $80,000</td><td>2 to 4 months</td></tr>\n'
               '<tr><td>Marketplace or multi-sided platform</td><td>$50,000 to $150,000+</td><td>4 to 8 months</td></tr>\n'
               '<tr><td>Regulated product (finance, health)</td><td>$80,000 and up</td><td>6 months or more</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>These ranges are guides, not quotes, and published prices vary a lot. <a href="https://mvpwizards.com/data/mvp-development-cost/" target="_blank" rel="noopener">MVP Wizards</a> '
               'checked 92 builders who publish a project price in December 2026 and found a median <b>starting</b> price of $4,500. Another studio, <a href="https://pixelean.com/blog/mvp-cost/" '
               'target="_blank" rel="noopener">Pixelean</a>, puts a coded MVP at $25,000 to $120,000. The gap is mostly scope: a starting price buys the smallest possible version, while the higher '
               'figures cover design, testing and a back end built to grow.</p>\n'),
              ('wa-drivers',
               'What actually drives the price',
               '\n'
               '<ul>\n'
               '<li><b>User roles.</b> One type of user is simple. Admin, manager and client means three sets of screens and rules.</li>\n'
               '<li><b>The number of flows, not screens.</b> "Book, pay, reschedule, cancel, refund" is five flows on a handful of screens.</li>\n'
               '<li><b>Integrations.</b> A well documented payment API is quick. An old accounting system without one is not.</li>\n'
               '<li><b>Real-time features.</b> Chat, live maps and shared editing cost more than pages that refresh.</li>\n'
               '<li><b>Data you already have.</b> Cleaning and importing years of spreadsheets is real work.</li>\n'
               "<li><b>Rules and compliance.</b> Health, finance and children's data add reviews, logs and documents.</li>\n"
               '</ul>\n'),
              ('wa-split',
               'Where the money goes',
               '\n'
               '<p>On a typical first version, expect a split close to this:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Part of the work</th><th>Share of budget</th><th>What you get</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Discovery and UX</td><td>10 to 15%</td><td>Scope, user flows, wireframes</td></tr>\n'
               '<tr><td>UI design</td><td>15 to 20%</td><td>Key screens and a small design system</td></tr>\n'
               '<tr><td>Front end and back end</td><td>45 to 55%</td><td>The working product, accounts, database</td></tr>\n'
               '<tr><td>Testing and security</td><td>10 to 15%</td><td>Fewer surprises after launch</td></tr>\n'
               '<tr><td>Launch and fixes</td><td>5 to 10%</td><td>Hosting, monitoring, first corrections</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Be careful with quotes that show no line for testing. The work does not disappear, it moves to after launch, when your customers do it for you.</p>\n'),
              ('wa-run',
               'Monthly running costs',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Item</th><th>Typical cost per month</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Hosting and database</td><td>$20 to $300 for an early product</td></tr>\n'
               '<tr><td>Email, error tracking, analytics</td><td>$0 to $150</td></tr>\n'
               '<tr><td>AI features, if you have them</td><td>Depends on usage, so set a spending limit</td></tr>\n'
               '<tr><td>Maintenance and small updates</td><td>$300 to $3,000</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>A common rule of thumb is to keep <b>15 to 20% of the build cost per year</b> for maintenance. For a $30,000 app that is $4,500 to $6,000 a year.</p>\n'
               '[[cta]]\n'),
              ('wa-less',
               'How to get a first version for less',
               '\n'
               '<ol>\n'
               '<li><b>Write one sentence:</b> "A [person] can [do one thing] and [get one result]." Anything that does not serve it waits for version two.</li>\n'
               '<li><b>Start with one role.</b> You can be the admin yourself, directly in the database, for the first weeks.</li>\n'
               '<li><b>Buy the boring parts.</b> Login, payments and email have good ready services.</li>\n'
               '<li><b>Use the web before the app stores.</b> A web app that works well on a phone reaches people sooner and costs less than two native apps.</li>\n'
               '<li><b>Prototype with AI, then have it checked.</b> A Lovable or v0 version is a great brief. If it is close to what you need, <a '
               'href="../blog/lovable-app-production-ready.html">getting it ready for production</a> costs far less than a new build.</li>\n'
               '<li><b>Test demand with a page first.</b> If you are not sure anyone wants it, a <a href="../services/landing-pages.html">landing page</a> answers that for a fraction of the '
               'price.</li>\n'
               '</ol>\n'),
              ('wa-who',
               'Freelancer, studio or agency?',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Option</th><th>Good when</th><th>Watch out for</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Freelance developer</td><td>Scope is clear and you can manage the project</td><td>Design, testing and holidays depend on one person</td></tr>\n'
               '<tr><td>Independent studio</td><td>You want design and build from one team at a fixed price</td><td>Ask who does the work and see live products</td></tr>\n'
               '<tr><td>Large agency</td><td>Many stakeholders, formal process, big budget</td><td>A share of the budget goes to management</td></tr>\n'
               '<tr><td>Own hire</td><td>The app is your main business for years</td><td>Slow to start, and one hire rarely covers design and code</td></tr>\n'
               '</tbody></table></div>\n'),
              ('wa-quote',
               'How to compare two quotes',
               '\n'
               '<p>Two quotes for "the same app" often describe different products. Ask both teams the same questions:</p>\n'
               '<ul>\n'
               '<li>Which flows are included, and which are not?</li>\n'
               '<li>Is UX and UI design in the price, on desktop and mobile?</li>\n'
               '<li>Who owns the code, the design files and the accounts?</li>\n'
               '<li>What happens when we change our mind halfway?</li>\n'
               '<li>How long are bugs fixed for free after launch?</li>\n'
               '</ul>\n'
               '<p>Our answers: fixed scope and price for the first version, design included, and you own everything from day one. See <a href="../services/web-app-development.html">web app '
               'development</a> or <a href="../pricing.html">pricing</a>. Need a phone app instead? See <a href="../blog/mobile-app-development-cost.html">what a mobile app costs</a>.</p>\n')],
 'faq': [('How much does a simple web app cost?',
          'A simple custom web app, such as a client portal or an internal tool with one or two user roles, usually costs $15,000 to $40,000. With Sorvel it starts at $17,500, including UX, UI '
          'design and development.'),
         ('How much does a SaaS MVP cost in 2027?', 'A coded SaaS MVP with accounts and payments usually costs $25,000 to $80,000. A no-code version for testing demand can cost $5,000 to $25,000.'),
         ('How long does it take to build a web app?',
          'A simple tool takes 6 to 10 weeks. A SaaS MVP usually takes two to four months. Marketplaces and regulated products take longer because of extra roles, testing and compliance.'),
         ('Is it cheaper to build a web app with AI tools?',
          'For a prototype, yes. AI builders can produce a working demo in days. You still need to budget for security, testing and design before real customers use it, which is usually much cheaper '
          'than building from zero.'),
         ('What does it cost to maintain a web app?',
          'Plan about 15 to 20% of the build cost per year for updates and fixes, plus hosting and tools, which often run from $20 to $450 a month for an early product.'),
         ('Should I build a web app or a mobile app first?',
          'Start with a web app unless you need phone features such as offline use, Bluetooth or background location. It works on every device, needs no app store review and is quicker to change.')]},
{'slug': 'shopify-store-cost',
 'title': 'How Much Does a Shopify Store Cost in 2027? | Sorvel',
 'h1': 'How much does a Shopify store cost in 2027?',
 'card': 'Current Shopify plan prices, what design and build really cost, the fees people miss, and a full first-year budget for three kinds of store.',
 'desc': 'Shopify store cost in 2027: current plan prices, card fees, themes, apps, design and build ranges, plus a first-year budget for three store sizes.',
 'cat': 'E-commerce',
 'date': '2026-12-23',
 'svc': ('shopify-design', 'Shopify design and development'),
 'cover': ('c-shopify-store-cost', 'A store owner checking an online order on a laptop with a parcel in his hand'),
 'lead': 'Shopify shows you a price of $29 a month. That is true, and it is also the smallest number in your budget. Here is what a store costs once you add design, apps, card fees and the first '
         'year of running it.',
 'sections': [('sc-short',
               'The short answer',
               '\n'
               '<p>A do-it-yourself Shopify store costs about <b>$400 to $1,100</b> in the first year. A store set up by a professional on a ready theme costs <b>$1,500 to $6,000</b>. A custom '
               'designed store usually costs <b>$5,000 to $25,000</b>. On top of that, plan for the Shopify subscription (from <b>$29 a month</b>, paid yearly), apps and card fees. At Sorvel, custom '
               'design and build starts at <b>$4,900</b>.</p>\n'),
              ('sc-plans',
               'Shopify plans and fees',
               '\n'
               '<p>US prices from the <a href="https://www.shopify.com/pricing" target="_blank" rel="noopener">official Shopify pricing page</a>, checked on 23 December 2026:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Plan</th><th>Paid monthly</th><th>Paid yearly, per month</th><th>Online card rate</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Basic</td><td>$39</td><td>$29</td><td>2.9% + 30¢</td></tr>\n'
               '<tr><td>Grow</td><td>$105</td><td>$89</td><td>2.7% + 30¢</td></tr>\n'
               '<tr><td>Advanced</td><td>$399</td><td>$359</td><td>2.5% + 30¢</td></tr>\n'
               '<tr><td>Plus</td><td>from $2,300</td><td>from $2,300</td><td>from 2.25% + 30¢</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>If you use another payment provider instead of Shopify Payments, Shopify adds its own fee: <b>2% on Basic and 1% on Grow</b>. Prices differ by country, so check the page for '
               'yours.</p>\n'),
              ('sc-upgrade',
               'When does a bigger plan pay for itself?',
               '\n'
               '<p>Many shops upgrade too early. Here is the maths on card rates alone, with yearly billing:</p>\n'
               '<ul>\n'
               '<li><b>Basic to Grow</b> costs $60 more a month and saves 0.2% per sale. You break even at about <b>$30,000 in online sales a month</b>.</li>\n'
               '<li><b>Grow to Advanced</b> costs $270 more and saves another 0.2%. You break even at about <b>$135,000 a month</b>.</li>\n'
               "<li><b>With an outside payment provider</b> the 1% difference in Shopify's fee makes Grow worth it from about <b>$6,000 a month</b>.</li>\n"
               '</ul>\n'
               '<p>Below those numbers, upgrade only if you need a feature, such as staff accounts.</p>\n'),
              ('sc-build',
               'Design and build cost',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Option</th><th>Typical cost</th><th>Best for</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Free or paid theme, set up yourself</td><td>$0 to $400</td><td>Testing a product</td></tr>\n'
               '<tr><td>Theme set up by a freelancer</td><td>$1,500 to $6,000</td><td>A small catalogue and a clear brand</td></tr>\n'
               '<tr><td>Custom design on a custom theme</td><td>$5,000 to $25,000</td><td>Brands that spend on ads or have steady sales</td></tr>\n'
               '<tr><td>Shopify Plus or headless build</td><td>$25,000 and up</td><td>Large catalogues, several markets, B2B</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The jump to custom pays off when traffic already comes. If 10,000 people visit each month and 1.5% buy, moving to 2% means 50 more orders a month from the same ad budget. No '
               'designer can promise that result, but it shows why product pages deserve more of the budget than the home page.</p>\n'
               '<p>What a good store needs on each page is covered in our <a href="../blog/shopify-store-design.html">Shopify store design guide</a>.</p>\n'),
              ('sc-hidden',
               'Costs people forget',
               '\n'
               '<ul>\n'
               '<li><b>Apps.</b> Reviews, subscriptions, bundles and email often add $50 to $300 a month. They are the most common reason a "cheap" store becomes expensive.</li>\n'
               '<li><b>Card fees.</b> On a $50 order, Basic takes $1.75. At 200 orders a month that is $350.</li>\n'
               '<li><b>Product photos.</b> Weak photos lose more sales than a weak layout.</li>\n'
               '<li><b>Moving an old store.</b> Products, customers and redirects need care, or you lose search rankings.</li>\n'
               '<li><b>Returns and shipping.</b> Not a website cost, but it belongs in the same spreadsheet.</li>\n'
               '</ul>\n'
               '[[cta]]\n'),
              ('sc-year',
               'First-year budget for three stores',
               '\n'
               '<p>Subscription on yearly billing, before card fees, ads and stock:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Item</th><th>Testing an idea</th><th>Small brand</th><th>Growing brand</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Design and build</td><td>$0 to $400</td><td>$1,500 to $6,000</td><td>$5,000 to $25,000</td></tr>\n'
               '<tr><td>Shopify plan</td><td>$348</td><td>$348</td><td>$1,068</td></tr>\n'
               '<tr><td>Apps</td><td>$0 to $300</td><td>$600 to $1,800</td><td>$1,800 to $3,600</td></tr>\n'
               '<tr><td>Domain</td><td>about $15</td><td>about $15</td><td>about $15</td></tr>\n'
               '<tr><td><b>First year</b></td><td><b>about $400 to $1,100</b></td><td><b>about $2,500 to $8,200</b></td><td><b>about $7,900 to $29,700</b></td></tr>\n'
               '</tbody></table></div>\n'),
              ('sc-save',
               'How to spend less without hurting sales',
               '\n'
               '<ol>\n'
               '<li><b>Launch with your best 10 to 20 products.</b> Photos and descriptions for 300 items will delay you by months.</li>\n'
               '<li><b>Count your apps every quarter.</b> Many stores pay for apps that a theme section can replace.</li>\n'
               '<li><b>Put design money into the product page and cart.</b> That is where people decide.</li>\n'
               '<li><b>Stay on Basic</b> until the maths above says otherwise.</li>\n'
               '<li><b>Ask for a store your team can edit.</b> Paying a developer to change a banner adds up quickly.</li>\n'
               '</ol>\n'),
              ('sc-sorvel',
               'What Sorvel charges',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Work</th><th>Price</th><th>Time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Store design in Figma only</td><td>from $2,900</td><td>2 to 3 weeks</td></tr>\n'
               '<tr><td>Design and custom theme build</td><td>from $4,900</td><td>3 to 5 weeks</td></tr>\n'
               '<tr><td>Large catalogue or custom features</td><td>from $9,900</td><td>6 to 10 weeks</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>You get the price in writing before any work starts. See <a href="../services/shopify-design.html">Shopify design and development</a>, or a store we worked on: <a '
               'href="https://mutmachbuch.com" target="_blank" rel="noopener">mutmachbuch.com</a>.</p>\n')],
 'faq': [('How much does Shopify cost per month in 2027?',
          'In the US, Basic costs $39 a month or $29 when paid yearly, Grow costs $105 or $89, and Advanced costs $399 or $359. Shopify Plus starts at $2,300 a month. Prices were checked in December '
          '2026 and differ by country.'),
         ('How much does it cost to have a Shopify store built?',
          'A professional setup on a ready theme usually costs $1,500 to $6,000. A custom designed store usually costs $5,000 to $25,000. With Sorvel, custom design and build starts at $4,900.'),
         ('Does Shopify take a percentage of sales?',
          'You pay a card rate on each order, from 2.9% + 30 cents on Basic with Shopify Payments in the US. If you use another payment provider, Shopify adds a fee of 2% on Basic and 1% on Grow.'),
         ('Do I need a custom Shopify theme?',
          'Not at the start. A ready theme is fine for testing a product. A custom theme makes sense when you already get traffic, spend on ads, or your brand looks like every other store in the '
          'niche.'),
         ('How long does it take to build a Shopify store?',
          'A theme setup takes one to three weeks. Custom design and build usually takes three to six weeks, and large catalogues or custom features take six to ten weeks.'),
         ('Is Shopify cheaper than WooCommerce?',
          'WooCommerce itself is free, but you pay for hosting, plugins, security and updates. Shopify includes hosting and security in the plan. For most small teams the total is similar, and '
          'Shopify takes less time to look after.')]},
{'slug': 'best-fintech-website-design-agencies',
 'title': 'Best Fintech Website Design Agencies (2027) | Sorvel',
 'h1': '7 best fintech website design agencies, compared honestly',
 'card': 'Seven teams that design fintech websites, what each one is really good at, which publish prices, and how to pick without a month of sales calls.',
 'desc': 'Seven fintech website design agencies compared for 2027: what each is best for, published prices and timelines, proof you can check, and who should not hire them.',
 'cat': 'Hiring',
 'date': '2026-12-25',
 'svc': ('fintech-website-design', 'Fintech website design'),
 'cover': ('c-best-fintech-website-design-agencies', 'Three fintech and finance websites designed by Sorvel side by side'),
 'lead': 'Most lists of fintech agencies put seven logos in a row and leave you to guess. This one says who each team suits, what they publish about price and time, and when you should pick somebody '
         'else.',
 'sections': [('bf-short',
               'The short answer',
               '\n'
               '<p>There is no single best fintech website agency. For a <b>fixed price under $11,000 and one senior person on the work</b>, look at Sorvel. For a <b>Webflow site with a long-term '
               'growth team</b>, look at Flow Ninja or StanVision. For a <b>product and website together, with banking experience</b>, look at Humbleteam. For a <b>large rebrand</b>, look at '
               'Clay.</p>\n'
               '<p class="post-note"><b>Full disclosure:</b> Sorvel wrote this page and is on the list. The other teams did not pay to be here and were not asked. Everything about them comes from '
               'their own websites, read on 25 December 2026. Prices and offers change, so check before you decide.</p>\n'),
              ('bf-table',
               'The 7 agencies at a glance',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Agency</th><th>Best for</th><th>Price on their site</th><th>Fintech proof on their site</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td><b>Sorvel</b> (us)</td><td>A fixed-price site from one senior team</td><td>From $4,900, or $7,900 for 5 to 10 pages with CMS</td><td>Valhalla Capital Partners, private '
               'credit</td></tr>\n'
               '<tr><td>Arounda</td><td>Product, website and brand under one roof</td><td>Fixed monthly rate, amount not shown</td><td>MYSO Finance</td></tr>\n'
               '<tr><td>Clay</td><td>Brand and digital work for large companies</td><td>Not shown on the homepage</td><td>Earnin</td></tr>\n'
               '<tr><td>Finsweet</td><td>Technically complex Webflow builds</td><td>Not shown on the homepage</td><td>Steadily, insurance</td></tr>\n'
               '<tr><td>Flow Ninja</td><td>Webflow plus an ongoing website team</td><td>Terms agreed per contract</td><td>21.co, crypto</td></tr>\n'
               '<tr><td>Humbleteam</td><td>Apps and websites for banks and fintechs</td><td>Estimated per project</td><td>80 fintechs, 38 banks and institutions</td></tr>\n'
               '<tr><td>StanVision</td><td>Enterprise Webflow with SEO and AI search</td><td>From €15,000</td><td>Primer, Rillet</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The table is in alphabetical order after our own entry. It is not a ranking.</p>\n'),
              ('bf-how',
               'How we chose',
               '\n'
               '<p>We started with teams that appear again and again for this search, then kept those that show real finance work on their own site. For each one we asked four questions:</p>\n'
               '<ol>\n'
               '<li><b>Can you open the work?</b> A named client beats "a leading bank".</li>\n'
               '<li><b>Do they design websites, or only apps?</b> Many fintech design firms do product screens and treat the marketing site as an extra.</li>\n'
               '<li><b>Is there a number?</b> A price, a range or a timeline you can plan around.</li>\n'
               '<li><b>Who is it wrong for?</b> Every team is wrong for somebody.</li>\n'
               '</ol>\n'
               '<p>We did not score anyone. We have not hired these agencies, so we cannot tell you what they are like to work with. Their clients can.</p>\n'
               '[[cta]]\n'),
              ('bf-teams',
               'The agencies, one by one',
               '\n'
               '<h3>1. Sorvel</h3>\n'
               '<p><b>Best for:</b> fintech and investment firms that want a custom site at a price they can see before the first message.</p>\n'
               '<ul>\n'
               '<li>Websites start at $4,900 for up to 5 pages and $7,900 for 5 to 10 pages with a CMS. The full list is on our <a href="../pricing.html">pricing page</a>.</li>\n'
               '<li>Typical time is 3 to 6 weeks for a site of 5 to 10 pages.</li>\n'
               '<li>Finance work you can check: <a href="../work/valhalla-capital.html">Valhalla Capital Partners</a>, a private credit firm. We designed the system in Figma and built the site in '
               'Webflow, with a three-step check for accredited investors.</li>\n'
               '<li>Everything runs in writing. You approve each page before launch.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need a big team on calls every week, a full brand strategy, or agency reviews on Clutch. Our brand is new, and our reviews are from Upwork and Fiverr '
               'Pro.</p>\n'
               '<h3>2. Arounda</h3>\n'
               '<p><b>Best for:</b> startups that want interface, website and brand from one supplier.</p>\n'
               '<ul>\n'
               '<li>Working since 2016, with 350+ projects by their own count.</li>\n'
               '<li>Names MYSO Finance among its clients, and says the company raised $2.4M.</li>\n'
               '<li>Mentions flexible work at a fixed monthly rate.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you want a single fixed price for a small site. The homepage does not show one.</p>\n'
               '<p>Website: <a href="https://arounda.agency/" target="_blank" rel="noopener nofollow">arounda.agency</a></p>\n'
               '<h3>3. Clay</h3>\n'
               '<p><b>Best for:</b> established companies planning a brand and website as one investment.</p>\n'
               '<ul>\n'
               '<li>Based in San Francisco, working remotely across several regions.</li>\n'
               '<li>Covers brand identity, websites and digital products, with fintech as a named sector.</li>\n'
               '<li>Says Earnin secured over $100M after the app redesign.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you are an early startup with a small budget and one launch page to ship.</p>\n'
               '<p>Website: <a href="https://clay.global/" target="_blank" rel="noopener nofollow">clay.global</a></p>\n'
               '<h3>4. Finsweet</h3>\n'
               '<p><b>Best for:</b> teams already set on Webflow that need something difficult built well.</p>\n'
               '<ul>\n'
               '<li>Builds websites and web apps for B2B and enterprise companies.</li>\n'
               '<li>Makes tools that many Webflow developers use every day.</li>\n'
               '<li>Shows a review from Steadily, an insurance company, for both design and development.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you do not want Webflow, or you mainly need messaging and strategy.</p>\n'
               '<p>Website: <a href="https://finsweet.com/" target="_blank" rel="noopener nofollow">finsweet.com</a></p>\n'
               '<h3>5. Flow Ninja</h3>\n'
               '<p><b>Best for:</b> marketing teams that want the site improved every month after launch.</p>\n'
               '<ul>\n'
               '<li>Reports 200+ clients since 2019 and more than 50 people in-house.</li>\n'
               '<li>Webflow Enterprise Premium Partner, and lists ISO 27001 and SOC 2.</li>\n'
               '<li>Quotes a design lead at 21.co, a crypto company.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need one project done and handed over, without an ongoing contract.</p>\n'
               '<p>Website: <a href="https://www.flow.ninja/" target="_blank" rel="noopener nofollow">flow.ninja</a></p>\n'
               '<h3>6. Humbleteam</h3>\n'
               '<p><b>Best for:</b> fintechs and banks where the app matters as much as the website.</p>\n'
               '<ul>\n'
               '<li>Says it has designed for 80 fintechs and 38 banks and financial institutions.</li>\n'
               '<li>Names ING, SadaPay, NayaPay and Hyperliquid.</li>\n'
               '<li>Does websites too. For Abra it reports 2.6 times more visitors likely to download the app after the redesign.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you only need a marketing site on a tight budget.</p>\n'
               '<p>Website: <a href="https://humbleteam.com/fintech" target="_blank" rel="noopener nofollow">humbleteam.com/fintech</a></p>\n'
               '<h3>7. StanVision</h3>\n'
               '<p><b>Best for:</b> funded companies that want an enterprise Webflow site and search visibility.</p>\n'
               '<ul>\n'
               '<li>Webflow Enterprise Partner with 250+ projects by their own count.</li>\n'
               '<li>Shows fintech clients Primer and Rillet.</li>\n'
               '<li>Projects start from €15,000 and usually take 10 to 12 weeks, according to its site.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need to be live within a month or have less than €15,000.</p>\n'
               '<p>Website: <a href="https://www.stan.vision/" target="_blank" rel="noopener nofollow">stan.vision</a></p>\n'),
              ('bf-need',
               'What a fintech website needs that others do not',
               '\n'
               '<ul>\n'
               '<li><b>Trust before the pitch.</b> Licences, partners, security and real people should be visible early.</li>\n'
               '<li><b>Careful wording.</b> Words like "guaranteed" and "risk-free" can cause legal trouble. Your compliance person should read the copy before design is final.</li>\n'
               '<li><b>Gated flows.</b> Some offers are only for certain investors or countries, so the site has to ask first without feeling like a wall.</li>\n'
               '<li><b>Numbers explained.</b> Fees, rates and terms in plain language, with the date they were last updated.</li>\n'
               '<li><b>Edits without a developer.</b> Rates and disclosures change. Your team should be able to update them the same day.</li>\n'
               '</ul>\n'
               '<p>Ask each agency how they handled one of these on a past project. A good answer is specific.</p>\n'),
              ('bf-pick',
               'Which one should you pick?',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Your situation</th><th>Start with</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Seed stage, need a credible site in weeks</td><td>Sorvel</td></tr>\n'
               '<tr><td>Product, brand and site all at once</td><td>Arounda or Humbleteam</td></tr>\n'
               '<tr><td>Bank or large institution</td><td>Humbleteam or Clay</td></tr>\n'
               '<tr><td>Marketing team that ships pages weekly</td><td>Flow Ninja or StanVision</td></tr>\n'
               '<tr><td>Complex Webflow logic</td><td>Finsweet</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Send the same short brief to two or three teams, then compare the scope they send back, not only the price. Our <a href="../blog/website-brief-template.html">website brief '
               'template</a> takes about ten minutes, and <a href="../blog/how-to-choose-a-web-design-agency.html">these 12 questions</a> show quickly who has done this before.</p>\n')],
 'faq': [('What is the best agency for a fintech website?',
          'It depends on size and budget. Sorvel suits fixed-price sites from $4,900, Flow Ninja and StanVision suit ongoing Webflow programmes, Humbleteam suits fintechs and banks that also need an '
          'app, and Clay suits large rebrands.'),
         ('How much does a fintech website cost?',
          'With Sorvel, a fintech site starts at $4,900 for up to 5 pages and $7,900 for 5 to 10 pages with a CMS. StanVision says its projects start from €15,000. Most other agencies on this list quote per project.'),
         ('How long does a fintech website take?',
          'A site of 5 to 10 pages usually takes 3 to 6 weeks with Sorvel. StanVision says 10 to 12 weeks is usual for its projects. Legal review of the copy often adds time, so start it early.'),
         ('Is Webflow safe for a fintech website?',
          'Webflow works well for the marketing site. Account data, payments and identity checks should stay in your own product or with a regulated provider, and the website should only link to '
          'them.'),
         ('Should the same agency design our app and our website?',
          'It helps when both are being redesigned at once, because the design stays consistent. If the app is fine, a website team that can follow your design system is usually faster.'),
         ('How were these agencies chosen?',
          'We picked teams that show real finance work on their own websites and read those pages on 25 December 2026. Nobody paid to be listed. Sorvel wrote the page and is included.')]},
{'slug': 'best-saas-website-design-agencies',
 'title': 'Best SaaS Website Design Agencies (2027): 7 Compared | Sorvel',
 'h1': '7 best SaaS website design agencies for every budget',
 'card': 'From a fixed $4,900 to six-figure programmes: seven teams that build SaaS marketing websites, who each one suits, and how to compare their offers.',
 'desc': 'Seven SaaS website design agencies compared for 2027 by best fit, platform, published price and timeline, with honest notes on when to choose someone else.',
 'cat': 'Hiring',
 'date': '2026-12-25',
 'svc': ('saas-website-design', 'SaaS website design'),
 'cover': ('c-best-saas-website-design-agencies', 'SaaS website and dashboard designs by Sorvel'),
 'lead': 'A SaaS website has one hard job: explain a product nobody can touch, fast enough that a busy person asks for a demo. These seven teams do that work, at very different prices and speeds.',
 'sections': [('bs-short',
               'The short answer',
               '\n'
               '<p>For a <b>first or second SaaS website at a fixed price</b>, look at Sorvel. For an <b>AI startup with a launch date</b>, look at Bricx. For a <b>large content site on a headless '
               'CMS</b>, look at Webstacks. For a <b>brand and website rebuilt together</b>, look at Ramotion or Refokus. For <b>B2B lead generation</b>, look at Bop Design or Huemor.</p>\n'
               '<p class="post-note"><b>Full disclosure:</b> Sorvel wrote this page and is on the list. The other teams did not pay to be here and were not asked. Everything about them comes from '
               'their own websites, read on 25 December 2026. Prices and offers change, so check before you decide.</p>\n'),
              ('bs-table',
               'The 7 agencies at a glance',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Agency</th><th>Best for</th><th>Platform they mention</th><th>Price or time on their site</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td><b>Sorvel</b> (us)</td><td>Fixed-price SaaS sites and product UI</td><td>Webflow, Framer, WordPress, Next.js</td><td>From $4,900, 2 to 6 weeks</td></tr>\n'
               '<tr><td>Bop Design</td><td>B2B firms that sell through a sales team</td><td>Not stated on the homepage</td><td>Not shown</td></tr>\n'
               '<tr><td>Bricx</td><td>AI and SaaS startups with a deadline</td><td>Webflow, Framer, Next.js</td><td>Live in 4 to 6 weeks</td></tr>\n'
               '<tr><td>Huemor</td><td>B2B companies that want strategy first</td><td>Not stated on the homepage</td><td>Instant estimate tool on the site</td></tr>\n'
               '<tr><td>Ramotion</td><td>Brand and website as one system</td><td>WordPress, Webflow, Next.js and others</td><td>8 to 16 weeks for most projects</td></tr>\n'
               '<tr><td>Refokus</td><td>Startups whose site lags behind the company</td><td>Webflow</td><td>Not shown</td></tr>\n'
               '<tr><td>Webstacks</td><td>Large composable sites for AI companies</td><td>Sanity and other modern stacks</td><td>Not shown</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>After our own entry the order is alphabetical. It is not a ranking.</p>\n'),
              ('bs-two',
               'First, decide what you are buying',
               '\n'
               '<p>"SaaS design agency" means two different things, and mixing them up wastes weeks:</p>\n'
               '<ul>\n'
               '<li><b>The marketing website.</b> Home, features, pricing, use cases, blog. Its job is demos and sign-ups. That is what this page is about.</li>\n'
               '<li><b>The product itself.</b> Dashboards, onboarding, settings. Its job is keeping the customers you have. If that is your problem, see <a '
               'href="../services/product-design.html">SaaS product design</a>.</li>\n'
               '</ul>\n'
               '<p>Some teams do both. Ask to see a live example of the one you need.</p>\n'
               '[[cta]]\n'),
              ('bs-teams',
               'The agencies, one by one',
               '\n'
               '<h3>1. Sorvel</h3>\n'
               '<p><b>Best for:</b> SaaS companies that want a custom site without an agency-sized invoice.</p>\n'
               '<ul>\n'
               '<li>From $4,900 for up to 5 pages, $7,900 for 5 to 10 pages with a CMS, and $10,500 for larger sites. You can <a href="../pricing.html">build your own estimate</a> in a minute.</li>\n'
               '<li>Design in Figma, then a build in Webflow, Framer, WordPress or Next.js.</li>\n'
               '<li>Designs dashboards too, so product screens on the site look like the real product.</li>\n'
               '<li>A subscription example you can open is <a href="../work/ci-isac.html">CI-ISAC Australia</a>, a membership service presented the way a SaaS product would be.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need a large team with weekly calls, paid ads management, or a list of famous SaaS logos.</p>\n'
               '<h3>2. Bop Design</h3>\n'
               '<p><b>Best for:</b> B2B companies with long sales cycles and a sales team to feed.</p>\n'
               '<ul>\n'
               '<li>Covers branding, websites and content for B2B only.</li>\n'
               '<li>Lists software and SaaS, fintech and AI among its industries.</li>\n'
               '<li>Won a Spring 2026 Clutch Global Award, according to its site.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you sell to consumers or to very small teams.</p>\n'
               '<p>Website: <a href="https://www.bopdesign.com/" target="_blank" rel="noopener nofollow">bopdesign.com</a></p>\n'
               '<h3>3. Bricx</h3>\n'
               '<p><b>Best for:</b> AI and tech startups that launch around a raise or a release.</p>\n'
               '<ul>\n'
               '<li>Websites live in 4 to 6 weeks, with first design directions in 3 to 4 days.</li>\n'
               '<li>Says 70+ venture-backed teams have worked with them, and names Writesonic and Sybill.</li>\n'
               '<li>Also makes launch films and product demos.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> your site is mostly long-form content and documentation.</p>\n'
               '<p>Website: <a href="https://bricxlabs.com/" target="_blank" rel="noopener nofollow">bricxlabs.com</a></p>\n'
               '<h3>4. Huemor</h3>\n'
               '<p><b>Best for:</b> established B2B companies that want strategy before pixels.</p>\n'
               '<ul>\n'
               '<li>Names SaaS next to construction, engineering and manufacturing.</li>\n'
               '<li>Offers an instant website estimate on its homepage, which is rare and useful.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you want a team that works with software companies only.</p>\n'
               '<p>Website: <a href="https://huemor.rocks/" target="_blank" rel="noopener nofollow">huemor.rocks</a></p>\n'
               '<h3>5. Ramotion</h3>\n'
               '<p><b>Best for:</b> growing tech companies that want brand and site to match.</p>\n'
               '<ul>\n'
               '<li>More than 15 years in business and 120+ websites, by its own count.</li>\n'
               '<li>Shows work for Clearbit and Filecoin.</li>\n'
               '<li>Works with many platforms, from WordPress to Next.js.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need the site next month. Most projects take 8 to 16 weeks.</p>\n'
               '<p>Website: <a href="https://www.ramotion.com/agency/web-design/" target="_blank" rel="noopener nofollow">ramotion.com/agency/web-design</a></p>\n'
               '<h3>6. Refokus</h3>\n'
               '<p><b>Best for:</b> startups that have outgrown the site they launched with.</p>\n'
               '<ul>\n'
               '<li>Combines strategy, branding, 3D and Webflow development.</li>\n'
               '<li>Built positioning, brand and website for Meridian, an AI visibility product.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you already have a strong brand and only need pages built.</p>\n'
               '<p>Website: <a href="https://refokus.com/" target="_blank" rel="noopener nofollow">refokus.com</a></p>\n'
               '<h3>7. Webstacks</h3>\n'
               '<p><b>Best for:</b> larger companies with many pages, products and editors.</p>\n'
               '<ul>\n'
               '<li>Based in San Diego, with an office in London.</li>\n'
               '<li>Moved Gong from WordPress to a Sanity-powered site, and works with ServiceTitan.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you have ten pages and one person editing them.</p>\n'
               '<p>Website: <a href="https://www.webstacks.com/" target="_blank" rel="noopener nofollow">webstacks.com</a></p>\n'),
              ('bs-ask',
               'Five questions that separate good from expensive',
               '\n'
               '<ol>\n'
               '<li><b>What will my homepage say in the first five seconds?</b> Ask for a draft headline in the proposal.</li>\n'
               '<li><b>How will you show the product?</b> Real screens, simplified scenes or a short demo. Abstract shapes are a warning sign.</li>\n'
               '<li><b>What can my team change without you?</b> New landing pages should not need a developer.</li>\n'
               '<li><b>What happens to our search rankings?</b> If you have an old site, there must be a redirect plan.</li>\n'
               '<li><b>Who exactly does the work?</b> The people on the first call are not always the people on the project.</li>\n'
               '</ol>\n'),
              ('bs-cost',
               'What a SaaS website should cost',
               '\n'
               '<p>Published prices are rare, so here are ours as one reference point:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Scope</th><th>Sorvel price</th><th>Time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Landing page</td><td>from $2,400</td><td>1 to 2 weeks</td></tr>\n'
               '<tr><td>Up to 5 pages</td><td>from $4,900</td><td>2 to 3 weeks</td></tr>\n'
               '<tr><td>5 to 10 pages with CMS</td><td>from $7,900</td><td>3 to 6 weeks</td></tr>\n'
               '<tr><td>Large or custom site</td><td>from $10,500</td><td>6 to 10 weeks</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Our guide to <a href="../blog/saas-website-cost.html">SaaS website cost</a> explains what moves the price up and down, with ranges for other types of teams.</p>\n')],
 'faq': [('What is the best agency for a SaaS website?',
          'For a fixed price from $4,900, Sorvel. For AI startups with a launch date, Bricx. For large headless sites, Webstacks. For brand and website together, Ramotion or Refokus.'),
         ('How much does a SaaS website cost?',
          'With Sorvel, from $4,900 for up to 5 pages and from $7,900 for 5 to 10 pages with a CMS. Larger agencies usually quote per project and rarely publish a price.'),
         ('How long does it take to build a SaaS website?', 'Sorvel takes 2 to 6 weeks for most sites. Bricx states 4 to 6 weeks. Ramotion states 8 to 16 weeks for most projects.'),
         ('Webflow, Framer or Next.js for a SaaS website?',
          'Webflow suits teams that publish often. Framer suits smaller, motion-rich sites. Next.js makes sense when the site needs custom features or shares code with the product.'),
         ('Should we hire an agency or a freelancer?',
          'A freelancer is often enough for one page. For a full site with copy, design, build and search, one team that covers all of it saves you from managing the gaps.'),
         ('Is this list sponsored?', 'No. Sorvel wrote it and is included, and nobody else paid or was asked. Facts come from each agency website, read on 25 December 2026.')]},
{'slug': 'best-agencies-to-fix-lovable-app',
 'title': 'Best Agencies to Fix a Lovable App (2027): Prices Compared | Sorvel',
 'h1': '7 best agencies to fix a Lovable, Bolt or v0 app',
 'card': 'Seven teams that repair AI-built apps, with the prices they publish side by side, from a $499 check to a full rebuild.',
 'desc': 'Who can fix a Lovable, Bolt, v0 or Cursor app? Seven teams compared for 2027 by published price, speed, security and design, from $499 checks to full rebuilds.',
 'cat': 'AI apps',
 'date': '2026-12-25',
 'svc': ('ai-mvp-cleanup', 'AI MVP cleanup'),
 'cover': ('c-best-agencies-to-fix-lovable-app', 'Websites for AI products designed by Sorvel'),
 'lead': 'Your AI-built app works in the demo and falls over with real users. Good news: a whole group of teams now fixes exactly this, and unlike most of the industry, many of them publish prices.',
 'sections': [('fl-short',
               'The short answer',
               '\n'
               '<p>If you <b>only need to know what is unsafe</b>, a fixed audit costs $499 (Red Leg Dev, Triple Minds) or $1,000 (RapidDev). If the app needs <b>security fixes and a design that '
               'people understand</b>, Sorvel starts at $2,900. If it has real traction and needs a <b>full rebuild</b>, LOW/CODE Agency lists $25,000 to $120,000 and more.</p>\n'
               '<p class="post-note"><b>Full disclosure:</b> Sorvel wrote this page and is on the list. The other teams did not pay to be here and were not asked. Everything about them comes from '
               'their own websites, read on 25 December 2026. Prices and offers change, so check before you decide.</p>\n'),
              ('fl-table',
               'Published prices side by side',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Team</th><th>Best for</th><th>First step</th><th>Main work</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td><b>Sorvel</b> (us)</td><td>Fixing security and design together</td><td>Written plan and fixed quote in 24 hours, free</td><td>From $2,900, or $4,900 with design '
               'cleanup</td></tr>\n'
               '<tr><td>LOW/CODE Agency</td><td>Full rebuild of an app with traction</td><td>Audit, 1 to 2 weeks</td><td>$25K to $120K+</td></tr>\n'
               '<tr><td>Pfaff Digital</td><td>A free first opinion</td><td>Free assessment within 48 hours</td><td>Fixed price after the plan</td></tr>\n'
               '<tr><td>RapidDev</td><td>A Lovable security audit</td><td>$1,000, about 5 business days</td><td>Audit fee credited to the work</td></tr>\n'
               '<tr><td>Red Leg Dev</td><td>One senior engineer</td><td>$499 check in 3 business days, or $1,500 audit</td><td>Most rescues $15,000 to $50,000</td></tr>\n'
               '<tr><td>Triple Minds</td><td>A quick cleanup on a budget</td><td>$499 audit in 5 days</td><td>$4K to $8K, 2 to 4 weeks</td></tr>\n'
               '<tr><td>Wavect</td><td>Testing with a cost ceiling</td><td>Test pass €750, €150 per accepted finding</td><td>Repairs €600 to €1,200 each</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>After our own entry the order is alphabetical, not a ranking.</p>\n'),
              ('fl-which',
               'What kind of help do you need?',
               '\n'
               '<p>Most apps fall into one of three groups. Decide which one is yours before you ask for quotes.</p>\n'
               '<ul>\n'
               '<li><b>You do not know what is wrong.</b> Buy a small audit. You get a list ranked by risk, and you can take it to any developer.</li>\n'
               '<li><b>You know it is fragile, but the idea works.</b> Buy a cleanup. The team keeps what is good, fixes access rules, payments and errors, and tidies the screens.</li>\n'
               '<li><b>You have paying users and it cannot keep up.</b> Consider a rebuild. It costs far more, so ask for proof that a cleanup will not do.</li>\n'
               '</ul>\n'
               '<p>Our <a href="../blog/lovable-app-production-ready.html">production checklist for Lovable apps</a> includes a ten-minute test you can run yourself today.</p>\n'
               '[[cta]]\n'),
              ('fl-teams',
               'The teams, one by one',
               '\n'
               '<h3>1. Sorvel</h3>\n'
               '<p><b>Best for:</b> founders whose app is both unsafe and confusing.</p>\n'
               '<ul>\n'
               '<li>A review with critical security fixes starts at $2,900 and takes about a week.</li>\n'
               '<li>Review, fixes and design cleanup start at $4,900 and take 2 to 3 weeks.</li>\n'
               '<li>Design is our background, so screens, empty states and sign-up get the same care as the code.</li>\n'
               '<li>See what is included on the <a href="../services/ai-mvp-cleanup.html">AI MVP cleanup</a> page.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need a formal penetration test or a compliance certificate. Hire a security firm for that.</p>\n'
               '<h3>2. LOW/CODE Agency</h3>\n'
               '<p><b>Best for:</b> products with users and budget that have outgrown the tool.</p>\n'
               '<ul>\n'
               '<li>Rebuild tiers from $25K to $120K and above.</li>\n'
               '<li>Says a rescue and rebuild takes 10 to 20 weeks.</li>\n'
               '<li>Reports 450+ apps built.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you are still testing whether anybody wants the product.</p>\n'
               '<p>Website: <a href="https://www.lowcode.agency/services/ai-app-development/lovable-development" target="_blank" rel="noopener '
               'nofollow">lowcode.agency/services/ai-app-development/lovable-development</a></p>\n'
               '<h3>3. Pfaff Digital</h3>\n'
               '<p><b>Best for:</b> a second opinion before you spend anything.</p>\n'
               '<ul>\n'
               '<li>Free high-level assessment within 48 hours.</li>\n'
               '<li>Works with code from any AI tool, and offers care after launch.</li>\n'
               '<li>Based in Atlanta.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you want to see a price range before you talk.</p>\n'
               '<p>Website: <a href="https://pfaffdigital.com/services/ai/vibe-rescue" target="_blank" rel="noopener nofollow">pfaffdigital.com/services/ai/vibe-rescue</a></p>\n'
               '<h3>4. RapidDev</h3>\n'
               '<p><b>Best for:</b> Lovable apps that need a security check before launch.</p>\n'
               '<ul>\n'
               '<li>A fixed $1,000 audit in about 5 business days.</li>\n'
               '<li>Covers access rules, exposed keys, login and data leaks.</li>\n'
               '<li>The fee is credited if they do the fixes.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> design is your main problem.</p>\n'
               '<p>Website: <a href="https://rapidevelopers.com/lovable-security-audit" target="_blank" rel="noopener nofollow">rapidevelopers.com/lovable-security-audit</a></p>\n'
               '<h3>5. Red Leg Dev</h3>\n'
               '<p><b>Best for:</b> founders who want one experienced engineer, not a team.</p>\n'
               '<ul>\n'
               '<li>A $499 launch check in 3 business days, or a $1,500 audit in a week.</li>\n'
               '<li>Each fee is credited toward the next step.</li>\n'
               '<li>States clearly that the code is 100% yours. More than 18 years of experience.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you want the interface redesigned. The approach is to keep your screens as they are.</p>\n'
               '<p>Website: <a href="https://redleg.dev/vibe-coding" target="_blank" rel="noopener nofollow">redleg.dev/vibe-coding</a></p>\n'
               '<h3>6. Triple Minds</h3>\n'
               '<p><b>Best for:</b> a broad cleanup for a small, known sum.</p>\n'
               '<ul>\n'
               '<li>A $499 audit in 5 days, then cleanup from $4K to $8K in 2 to 4 weeks.</li>\n'
               '<li>Includes database work, tests for speed and security, and handover documents.</li>\n'
               '<li>Code and accounts are yours from day one.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you need the product rethought, not only repaired.</p>\n'
               '<p>Website: <a href="https://tripleminds.co/ai/vibe-coding-cleanup-services/" target="_blank" rel="noopener nofollow">tripleminds.co/ai/vibe-coding-cleanup-services</a></p>\n'
               '<h3>7. Wavect</h3>\n'
               '<p><b>Best for:</b> careful buyers who want a cap on the bill.</p>\n'
               '<ul>\n'
               '<li>A test pass costs €750 and each accepted finding €150. A pass with up to five findings is at most €1,500.</li>\n'
               '<li>Repairs cost €600 or €1,200 each.</li>\n'
               '<li>Rated 5.0 on Clutch, according to its site.</li>\n'
               '</ul>\n'
               '<p><b>Look elsewhere if:</b> you want everything handled in one package.</p>\n'
               '<p>Website: <a href="https://wavect.io/services/vibe-coding-rescue/" target="_blank" rel="noopener nofollow">wavect.io/services/vibe-coding-rescue</a></p>\n'),
              ('fl-before',
               'Before you hand over your code',
               '\n'
               '<ol>\n'
               '<li><b>Make a backup</b> and connect the project to your own GitHub account.</li>\n'
               '<li><b>Give read-only access first.</b> Nobody needs admin rights to write a quote.</li>\n'
               '<li><b>Never send passwords or secret keys in a message.</b> If a key was ever visible in the browser, replace it.</li>\n'
               '<li><b>Ask in writing who owns the result.</b> The answer should be you.</li>\n'
               '<li><b>Agree what "done" means.</b> For example: a new customer can sign up, pay, and see only their own data.</li>\n'
               '</ol>\n')],
 'faq': [('Who can fix my Lovable app?',
          'Sorvel, RapidDev, Red Leg Dev, Triple Minds, Wavect, Pfaff Digital and LOW/CODE Agency all offer this. Choose by need: a security audit, a cleanup with design, or a full rebuild.'),
         ('How much does it cost to fix a Lovable app?',
          'Audits cost about $499 to $1,500. Cleanups start at about $2,900 with Sorvel and $4,000 with Triple Minds. Full rebuilds start at about $25,000 with LOW/CODE Agency. Prices were read on '
          '25 December 2026.'),
         ('Should I fix the app or rebuild it?',
          'Fix it if the main flow works and people use it. Rebuild only when the structure cannot support what you need next. A small audit answers this for a few hundred dollars.'),
         ('How long does a cleanup take?', 'Usually one to four weeks. A rebuild often takes 10 to 20 weeks.'),
         ('Will I still be able to edit the app in Lovable?', 'Often yes, if the fixes stay inside the same project. Ask before work starts, because some teams move the code out of the builder.'),
         ('Do I keep the code?', 'You should. Red Leg Dev and Triple Minds state it on their sites. With any other team, including us, get it in the written agreement.')]},
{'slug': 'mobile-app-development-cost',
 'title': 'Mobile App Development Cost in 2027: Real Prices | Sorvel',
 'h1': 'How much does it cost to build a mobile app in 2027?',
 'card': 'What a first version, a marketplace and a complex app really cost, what Apple and Google charge, and how to spend less without shipping something weak.',
 'desc': 'Mobile app development cost in 2027: price ranges by app type, App Store and Google Play fees, yearly running costs, and seven ways to cut the budget.',
 'cat': 'Pricing',
 'date': '2026-12-28',
 'svc': ('mobile-app-development', 'Mobile app development'),
 'cover': ('c-mobile-app-development-cost', 'Three mobile app designs by Sorvel: shopping, fitness and food delivery'),
 'lead': 'Ask five teams for an app price and you will get five numbers that look like they belong to different projects. Here is what drives them, what each type of app usually costs, and which '
         'bills arrive after launch.',
 'sections': [('ma-short',
               'The short answer',
               '\n'
               '<p>A first version of a mobile app usually costs <b>$25,000 to $80,000</b> with a professional team. A very simple app can cost $10,000 to $25,000. Marketplaces, fintech and health '
               'apps often pass $80,000. With Sorvel, an iOS and Android app with design, back end and store release starts at <b>$24,500</b> and takes 8 to 14 weeks.</p>\n'
               '<div class="post-note"><b>Key takeaways</b><ul>\n'
               '<li>Features and the back end set the price. The number of screens matters much less.</li>\n'
               '<li>One shared codebase for iOS and Android costs less than two separate apps.</li>\n'
               '<li>On <a href="https://clutch.co/directory/mobile-application-developers/pricing" target="_blank" rel="noopener nofollow">Clutch</a>, most app projects cost $10,000 to $49,999, but '
               'the average is $90,780, because a few large builds pull it up.</li>\n'
               '<li>Plan for updates and hosting every year after launch.</li>\n'
               '</ul>\n'
               '</div>\n'),
              ('ma-type',
               'App cost by type',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Type of app</th><th>Typical budget</th><th>Typical time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Simple app: content, booking or a calculator, no accounts</td><td>$10,000 to $25,000</td><td>1 to 3 months</td></tr>\n'
               '<tr><td>First version with accounts, data and push notifications</td><td>$25,000 to $80,000</td><td>2 to 4 months</td></tr>\n'
               '<tr><td>Shopping or delivery app with payments and order tracking</td><td>$50,000 to $120,000</td><td>3 to 6 months</td></tr>\n'
               '<tr><td>Marketplace with two sides, chat and payouts</td><td>$60,000 to $150,000</td><td>4 to 8 months</td></tr>\n'
               '<tr><td>Fintech or health app with strict security rules</td><td>$80,000 to $300,000</td><td>6 to 12 months</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>These are planning ranges for professional teams, based on guides published for 2027 and our own quotes. Your price depends on the exact scope, so treat them as a starting point '
               'for a conversation, not as an offer.</p>\n'
               '<p>Not sure you need an app at all? If people will use it mostly at a desk, a <a href="../blog/web-app-development-cost.html">web app</a> is often cheaper and faster to change.</p>\n'
               '[[cta]]\n'),
              ('ma-need',
               'Do you need an app, or is a website enough?',
               '\n'
               '<p>An app has to earn its place on the phone. Choose an app when at least two of these are true:</p>\n'
               '<ul>\n'
               '<li>people will use it every week, not once a year;</li>\n'
               '<li>it needs the camera, location, notifications or offline access;</li>\n'
               '<li>your customers already ask for one;</li>\n'
               '<li>the app itself is the product.</li>\n'
               '</ul>\n'
               '<p>Choose a website or web app when people find you through search, visit once in a while, or work at a computer. There is no download, no store review, and every change is live at '
               'once. Many companies start with a good mobile website and build the app when regular customers appear. Our <a href="../blog/website-cost.html">website cost guide</a> shows what that '
               'first step costs.</p>\n'),
              ('ma-drivers',
               'What makes an app expensive',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Decision</th><th>Cheaper choice</th><th>More expensive choice</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Platforms</td><td>One codebase for both</td><td>Separate iOS and Android apps</td></tr>\n'
               '<tr><td>Accounts</td><td>Email or Apple and Google sign-in</td><td>Roles, teams and permissions</td></tr>\n'
               '<tr><td>Payments</td><td>One-time purchase or simple subscription</td><td>Split payouts, refunds, several currencies</td></tr>\n'
               '<tr><td>Data</td><td>Refreshes when opened</td><td>Live chat, tracking, offline mode</td></tr>\n'
               '<tr><td>Integrations</td><td>One or two well-documented services</td><td>Old internal systems without good documentation</td></tr>\n'
               '<tr><td>Design</td><td>Standard patterns, your brand</td><td>Unusual interactions and heavy animation</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>One hidden driver is the <b>admin panel</b>. Somebody on your team has to approve users, change content and answer support questions. If nobody mentions it in the quote, '
               'ask.</p>\n'),
              ('ma-native',
               'Cross-platform or native?',
               '\n'
               '<p>For most first versions, choose <b>cross-platform</b>. Tools such as React Native and Flutter let one team build for iPhone and Android from the same code. You pay for most of the '
               'work once and fix bugs once.</p>\n'
               '<p>Go <b>native</b> when the app depends on the device itself: advanced camera work, augmented reality, heavy games, or deep links with watches and sensors. Expect a longer schedule, '
               'because much of the work is done twice.</p>\n'),
              ('ma-who',
               'Freelancer, agency, no-code or your own team?',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Who builds it</th><th>Usual cost</th><th>Strong side</th><th>Weak side</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>You, with a no-code or AI builder</td><td>$0 to $2,000 plus your time</td><td>Fast way to test an idea</td><td>Hits limits with custom logic and heavy use</td></tr>\n'
               '<tr><td>One freelancer</td><td>$5,000 to $40,000</td><td>Direct contact, lower price</td><td>One person rarely covers design, app, back end and testing</td></tr>\n'
               '<tr><td>Agency or studio</td><td>$25,000 to $150,000</td><td>One team for everything, clear deadline</td><td>Costs more than a freelancer</td></tr>\n'
               '<tr><td>Your own team</td><td>Several salaries every month</td><td>Full control, best for the long run</td><td>Slow and expensive to start</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>A sensible path for many founders is to test the idea with something simple, pay a team for the first real version, and hire developers once the app earns money.</p>\n'
               '<p>Be careful with a price that is far below the others. It usually means that testing, the back end or the store release is missing from the list, and you will meet those costs '
               'later.</p>\n'),
              ('ma-example',
               'A worked example: a booking app',
               '\n'
               '<p>Imagine a chain of three fitness studios. Members should book a class, pay and get a reminder. The owner wants an app for iPhone and Android.</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Part</th><th>First version</th><th>Later</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Accounts</td><td>Email, Apple and Google sign-in</td><td>Family accounts</td></tr>\n'
               '<tr><td>Booking</td><td>Calendar, book, cancel, waiting list</td><td>Personal training packages</td></tr>\n'
               '<tr><td>Payments</td><td>Single class and monthly plan</td><td>Gift cards</td></tr>\n'
               '<tr><td>Messages</td><td>Push reminder two hours before</td><td>Chat with the trainer</td></tr>\n'
               '<tr><td>Admin panel</td><td>Classes, members, payments</td><td>Detailed reports</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The left column is a realistic first version at the lower end of the $25,000 to $80,000 range. Adding the right column before launch could double the work, and nobody knows yet '
               'whether members want chat. That is why the second column waits.</p>\n'),
              ('ma-time',
               'How the time and money are split',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Stage</th><th>Share of the budget</th><th>What you get</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Scope and user flows</td><td>5% to 10%</td><td>A list of features and a map of screens</td></tr>\n'
               '<tr><td>Design</td><td>15% to 25%</td><td>Every screen and a clickable prototype</td></tr>\n'
               '<tr><td>App and back end</td><td>50% to 60%</td><td>Test builds on your phone</td></tr>\n'
               '<tr><td>Testing</td><td>10% to 15%</td><td>Fixes on real devices</td></tr>\n'
               '<tr><td>Store release</td><td>About 5%</td><td>Listings, screenshots, submission</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>These shares are a rule of thumb. If a quote gives design or testing almost nothing, ask how they plan to do it.</p>\n'),
              ('ma-stores',
               'What Apple and Google charge',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Fee</th><th>App Store</th><th>Google Play</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Developer account</td><td>$99 per year</td><td>$25 once</td></tr>\n'
               '<tr><td>Share of digital sales, smaller developers</td><td>15% in the Small Business Program</td><td>10% on the first $1M a year in markets with the new fees, plus 5% if you use '
               'Google billing; 15% elsewhere</td></tr>\n'
               '<tr><td>Standard share</td><td>30%, or 15% for qualifying subscriptions</td><td>Depends on region and type of sale</td></tr>\n'
               '<tr><td>Physical goods and real-world services</td><td>No commission</td><td>No commission</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Sources: <a href="https://developer.apple.com/programs/whats-included/" target="_blank" rel="noopener nofollow">Apple membership details</a> and <a '
               'href="https://support.google.com/googleplay/android-developer/answer/16954621" target="_blank" rel="noopener nofollow">Google Play service fees</a>, checked in December 2026. Google '
               'is rolling out its new fees region by region, so check the page for your market.</p>\n'
               '<p>Open both accounts in your own company name. If a contractor owns the account, they also control your app.</p>\n'),
              ('ma-running',
               'Costs after launch',
               '\n'
               '<p>An app is never quite finished. Phones, systems and store rules change every year.</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Item</th><th>What to plan</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Hosting and database</td><td>$20 to $500 per month at the start, more as usage grows</td></tr>\n'
               '<tr><td>Updates and fixes</td><td>Often 15% to 20% of the build price per year</td></tr>\n'
               '<tr><td>Paid services: maps, SMS, email, analytics</td><td>From $0 to a few hundred dollars per month</td></tr>\n'
               '<tr><td>Store accounts</td><td>$99 a year for Apple, $25 once for Google</td></tr>\n'
               '</tbody></table></div>\n'),
              ('ma-save',
               'Seven ways to pay less for the same result',
               '\n'
               '<ol>\n'
               '<li><b>Write down one job.</b> "A customer can book a visit in under a minute" is a better brief than a list of 40 features.</li>\n'
               '<li><b>Cut the feature list in half.</b> Move everything that does not serve that job to version two.</li>\n'
               '<li><b>Design first.</b> A clickable prototype shows problems while they are still cheap to fix.</li>\n'
               '<li><b>Test the prototype with five people.</b> You will hear the same two or three problems again and again. Fix those before the build.</li>\n'
               '<li><b>Use ready services</b> for sign-in, payments, chat and notifications.</li>\n'
               '<li><b>Launch in one country and one language.</b></li>\n'
               '<li><b>Agree on a fixed price per stage,</b> with working builds you can open on your own phone.</li>\n'
               '</ol>\n'
               '<p>Built a prototype with an AI tool already? It can save weeks as a reference. See what usually needs work in our <a href="../blog/lovable-app-production-ready.html">production '
               'checklist for AI-built apps</a>.</p>\n'),
              ('ma-ask',
               'Questions to ask before you sign',
               '\n'
               '<ul>\n'
               '<li>Who owns the code, the designs and the store accounts? It should be you.</li>\n'
               '<li>Is the back end and the admin panel included?</li>\n'
               '<li>How often do we get a build to try?</li>\n'
               '<li>What happens if Apple or Google rejects the app?</li>\n'
               '<li>How long are bugs fixed for free after launch?</li>\n'
               '<li>What will the app cost us each month once it is live?</li>\n'
               '</ul>\n'
               '<p>Clear answers to these six questions tell you more than a long portfolio.</p>\n'),
              ('ma-sorvel',
               'What Sorvel charges',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Project</th><th>Price</th><th>Time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>App design only, key flows</td><td>from $4,800</td><td>2 to 4 weeks</td></tr>\n'
               '<tr><td>New app design, core flows</td><td>from $7,900</td><td>4 to 6 weeks</td></tr>\n'
               '<tr><td>Build from your ready designs</td><td>from $17,500</td><td>6 to 10 weeks</td></tr>\n'
               '<tr><td>New app, design and build</td><td>from $24,500</td><td>8 to 14 weeks</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Both platforms, testing and store release are included in the build prices. See <a href="../services/mobile-app-development.html">mobile app development</a> or <a '
               'href="../services/mobile-app-design.html">app design</a>, or <a href="../pricing.html#mobile">build your own estimate</a>.</p>\n')],
 'faq': [('How much does it cost to build an app in 2027?',
          'A first version with accounts, data and notifications usually costs $25,000 to $80,000 with a professional team. Simple apps start at about $10,000, and complex fintech or health apps can '
          'pass $300,000.'),
         ('Can I build an app for $5,000?',
          'For $5,000 you can get the design of the key screens and a clickable prototype, or a very basic app made with a no-code tool. A custom app with accounts and a back end costs more.'),
         ('How long does it take to build an app?', 'A focused first version usually takes 2 to 4 months. With Sorvel it is 8 to 14 weeks, including design and store release.'),
         ('How much does it cost to put an app in the stores?', 'Apple charges $99 per year for a developer account. Google charges $25 once.'),
         ('Is it cheaper to build for iPhone only?', 'A little. With a cross-platform build, adding Android costs far less than a second app, so most teams launch on both.'),
         ('How much does app maintenance cost?', 'A common rule is 15% to 20% of the build price per year for updates and fixes, plus hosting and paid services.'),
         ('Do Apple and Google take a share of my sales?',
          'Yes, for digital goods and subscriptions sold in the app. They do not take a share of physical goods or real-world services such as deliveries and appointments.')]},
{'slug': 'pitch-deck-design-cost',
 'title': 'Pitch Deck Design Cost in 2027: Prices per Deck | Sorvel',
 'h1': 'How much does pitch deck design cost?',
 'card': 'From a $15 slide to a $15,000 fundraising package: what each price buys, what to prepare, and when a template is honestly enough.',
 'desc': 'Pitch deck design cost in 2027: freelancer, per-slide and agency prices compared, what is included at each level, and how to prepare so you pay less.',
 'cat': 'Pricing',
 'date': '2026-12-28',
 'svc': ('pitch-deck-design', 'Pitch deck design'),
 'cover': ('c-pitch-deck-design-cost', 'A founder presenting a growth chart to investors in a meeting room'),
 'lead': 'You can pay for a pitch deck by the slide, by the hour or by the project, and the same 15 slides can cost $300 or $15,000. The difference is mostly about who does the thinking.',
 'sections': [('pd-short',
               'The short answer',
               '\n'
               '<p>Pitch deck design usually costs <b>$500 to $3,000 with a freelancer</b> and <b>$3,000 to $15,000 with a specialist agency</b>. Per-slide services start at about $16 a slide and '
               'only restyle what you send. With Sorvel, a redesign of an existing deck starts at <b>$1,900</b>, and a new investor deck with story and design starts at <b>$2,900</b>.</p>\n'
               '<div class="post-note"><b>Key takeaways</b><ul>\n'
               '<li>Design only is cheap. Story plus design costs more and usually helps more.</li>\n'
               '<li>Investors read quickly: <a href="https://www.docsend.com/blog/seed-pitch-deck-best-practices/" target="_blank" rel="noopener nofollow">DocSend</a> found an average of 3 minutes '
               'and 44 seconds on a seed deck.</li>\n'
               '<li>Always ask for an editable file. You will change the numbers many times.</li>\n'
               '<li>For a first friendly conversation, a clean template can be enough.</li>\n'
               '</ul>\n'
               '</div>\n'),
              ('pd-table',
               'Pitch deck prices compared',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Who does it</th><th>Typical price</th><th>Who writes the story</th><th>Good for</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>You, with a template</td><td>$0 to $50 a month</td><td>You</td><td>First talks, very early ideas</td></tr>\n'
               '<tr><td>Per-slide service</td><td>About $16 to $66 a slide</td><td>You</td><td>A quick visual clean-up</td></tr>\n'
               '<tr><td>Freelance designer</td><td>$500 to $3,000 a deck</td><td>Usually you</td><td>A finished story that looks weak</td></tr>\n'
               '<tr><td>Studio with fixed prices</td><td>$1,500 to $5,000 a deck</td><td>Shared</td><td>Pre-seed to Series A</td></tr>\n'
               '<tr><td>Specialist agency</td><td>$3,000 to $15,000 a deck</td><td>They do, with you</td><td>Larger rounds, complex stories</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Ranges come from prices that deck designers and agencies published in 2026. Rush work, long appendices and custom illustrations cost extra almost everywhere.</p>\n'
               '[[cta]]\n'),
              ('pd-drivers',
               'What you are really paying for',
               '\n'
               '<ul>\n'
               '<li><b>The order of ideas.</b> Somebody has to decide what goes first and what goes out. This is the hardest part.</li>\n'
               '<li><b>Charts.</b> A good chart makes one point. Turning a spreadsheet into that chart takes time.</li>\n'
               '<li><b>Product pictures.</b> Clean screens and simple diagrams explain faster than screenshots full of small text.</li>\n'
               '<li><b>Versions.</b> The deck you email and the deck you present are not the same. The first must work without you in the room.</li>\n'
               '<li><b>Speed.</b> A deck needed by Friday costs more than a deck needed next month.</li>\n'
               '</ul>\n'
               '<p>So when two quotes are far apart, compare the first item. One of them probably expects you to bring a finished story.</p>\n'),
              ('pd-slides',
               'Which slides you need',
               '\n'
               '<p>Most investor decks have 12 to 20 slides. This order works for most startups:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Slide</th><th>The question it answers</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Cover</td><td>What do you do, in one line?</td></tr>\n'
               '<tr><td>Problem</td><td>Who has it, and how much does it hurt?</td></tr>\n'
               '<tr><td>Solution</td><td>What changes for them?</td></tr>\n'
               '<tr><td>Product</td><td>What does it look like in use?</td></tr>\n'
               '<tr><td>Traction</td><td>What proof do you have already?</td></tr>\n'
               '<tr><td>Market</td><td>How big can it get, realistically?</td></tr>\n'
               '<tr><td>Business model</td><td>Who pays, how much and how often?</td></tr>\n'
               '<tr><td>Competition</td><td>Why you and not the others?</td></tr>\n'
               '<tr><td>Go to market</td><td>How will you reach the next customers?</td></tr>\n'
               '<tr><td>Team</td><td>Why are you the right people?</td></tr>\n'
               '<tr><td>Financials</td><td>What do the next 18 to 24 months look like?</td></tr>\n'
               '<tr><td>Ask</td><td>How much do you need, and for what?</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>If you have strong traction, move it closer to the front. Good news should not wait until slide nine.</p>\n'),
              ('pd-slide',
               'What a good slide looks like',
               '\n'
               '<p>Take a traction slide. Here is the same information, done badly and done well:</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th></th><th>Weak version</th><th>Strong version</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Headline</td><td>"Traction"</td><td>"Paying customers doubled in six months"</td></tr>\n'
               '<tr><td>Chart</td><td>Five lines, two axes, a legend</td><td>One line with the start and end labelled</td></tr>\n'
               '<tr><td>Text</td><td>A paragraph about the market</td><td>One sentence on why it grew</td></tr>\n'
               '<tr><td>Source</td><td>Missing</td><td>Small note: billing data, November 2026</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The strong version costs no more to design. It costs more thinking, because somebody had to decide what the slide proves. Try this test on your own deck: read only the headlines '
               'from first to last. If they tell the whole story, the structure is good. If they read like a table of contents, start there before paying anyone for design.</p>\n'),
              ('pd-save',
               'How to prepare and pay less',
               '\n'
               '<ol>\n'
               '<li><b>Write the story as 12 sentences,</b> one per slide. Do this before you open any design tool.</li>\n'
               '<li><b>Collect your numbers in one sheet,</b> with dates and sources. Investors will ask.</li>\n'
               '<li><b>Send three decks you like</b> and say what you like about each one.</li>\n'
               '<li><b>Name one person who decides.</b> Five people editing slides at once is a sure way to miss a deadline.</li>\n'
               '<li><b>Book two weeks before your first meeting,</b> not two days.</li>\n'
               '</ol>\n'),
              ('pd-template',
               'When a template is enough',
               '\n'
               '<p>Save the money if you are still testing the idea, talking to friends, or changing the business model every week. A plain deck with a clear story beats a beautiful deck with a '
               'vague one.</p>\n'
               '<p>Pay for design when one of these is true:</p>\n'
               '<ul>\n'
               '<li>You are starting a real round and will send the deck to people who do not know you.</li>\n'
               '<li>Your product is hard to explain in words.</li>\n'
               '<li>The deck looks older or smaller than the company does.</li>\n'
               '<li>Your sales team uses the same slides every day.</li>\n'
               '</ul>\n'),
              ('pd-send',
               'The deck you send and the deck you present',
               '\n'
               '<p>One file cannot do both jobs well, so decide which one you need first.</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th></th><th>Deck you send</th><th>Deck you present</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Read by</td><td>Somebody alone, on a phone or laptop</td><td>A room or a video call</td></tr>\n'
               '<tr><td>Text</td><td>Short sentences that explain</td><td>A few words, you do the talking</td></tr>\n'
               '<tr><td>Slides</td><td>12 to 20, with an appendix</td><td>10 to 15</td></tr>\n'
               '<tr><td>Numbers</td><td>Sources and dates on the slide</td><td>Only the ones you want to discuss</td></tr>\n'
               '<tr><td>Format</td><td>PDF or link</td><td>PowerPoint, Keynote or Google Slides</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>If the budget covers one version, make the deck you send. It travels without you and gets forwarded to people you have never met. A presenting version is easy to cut from it '
               'later.</p>\n'),
              ('pd-examples',
               'Three founders, three budgets',
               '\n'
               '<p>These examples are invented, but the situations are common.</p>\n'
               '<ul>\n'
               '<li><b>Anna has an idea and no customers yet.</b> She writes 12 sentences, uses a clean template and spends nothing but two evenings. Right choice: the story will change ten '
               'times.</li>\n'
               '<li><b>Ben has paying customers and is raising a first round.</b> The facts are strong, the slides look like a school project. A redesign for about $2,000, or a new deck with story '
               'for about $3,000, makes sense here.</li>\n'
               '<li><b>Carla runs a company with 60 people and is raising a large round.</b> The deck needs a financial model, several versions and quick changes for weeks. A specialist agency for '
               '$10,000 or more is reasonable.</li>\n'
               '</ul>\n'
               '<p>Compare the price with the size of the round. Spending $3,000 on the document that opens every conversation about a $1 million raise is modest. Spending it before you know what '
               'you sell is not.</p>\n'),
              ('pd-ask',
               'Questions to ask a pitch deck designer',
               '\n'
               '<ul>\n'
               '<li>Do you help with the story, or only with the look?</li>\n'
               '<li>Can I see a full deck, not only the three best slides?</li>\n'
               '<li>Which program will I get the file in, and can my team edit the charts?</li>\n'
               '<li>How many rounds of changes are included?</li>\n'
               '<li>What happens if we add five slides halfway?</li>\n'
               '<li>Will you keep our numbers confidential? Can we sign an NDA?</li>\n'
               '</ul>\n'
               '<p>Pay attention to the questions they ask you, too. A good designer wants to know who will read the deck and what you want them to do next.</p>\n'),
              ('pd-sales',
               'Sales decks cost less to own than you think',
               '\n'
               '<p>A sales deck is used every week, so it earns its price back faster than an investor deck. The structure is different: start with the customer and their problem, show the result, '
               'then explain how it works and what it costs.</p>\n'
               '<p>Ask for a master file with locked logos, colours and fonts, plus ready slides your team can mix. Then every salesperson can build a version for one customer in ten minutes, and it '
               'still looks like your company.</p>\n'),
              ('pd-mistakes',
               'Five expensive mistakes',
               '\n'
               '<ul>\n'
               '<li><b>Too much text.</b> If a slide needs a minute of reading, it will be skipped.</li>\n'
               '<li><b>Charts without a message.</b> The headline should say what the chart proves.</li>\n'
               '<li><b>Numbers that do not match</b> between slides, or between the deck and the model.</li>\n'
               '<li><b>A market slide that claims everybody.</b> A smaller, believable number is stronger.</li>\n'
               '<li><b>A locked file.</b> If only the designer can edit it, every small change becomes a bill.</li>\n'
               '</ul>\n'),
              ('pd-sorvel',
               'What Sorvel charges',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Project</th><th>Price</th><th>Time</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Redesign of an existing deck</td><td>from $1,900</td><td>1 week</td></tr>\n'
               '<tr><td>New investor deck, story and design</td><td>from $2,900</td><td>1 to 2 weeks</td></tr>\n'
               '<tr><td>Investor and sales deck system</td><td>Fixed quote</td><td>2 to 3 weeks</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>You get 12 to 20 slides in Figma, Google Slides, Keynote or PowerPoint, with a master template your team can edit. We rewrite the copy from your notes and never invent numbers. '
               'See <a href="../services/pitch-deck-design.html">pitch deck design</a>.</p>\n'
               '<p>Raising soon? Investors usually open your site right after the deck. Our guide to <a href="../blog/website-design-for-ai-startups.html">startup website design</a> shows what they '
               'look for, and <a href="../blog/brand-identity-cost.html">brand identity cost</a> helps if the logo needs work too.</p>\n')],
 'faq': [('How much does a pitch deck cost?',
          'Freelancers usually charge $500 to $3,000 a deck, and specialist agencies $3,000 to $15,000. With Sorvel, a redesign starts at $1,900 and a new deck with story and design at $2,900.'),
         ('How much does pitch deck design cost per slide?', 'Per-slide services charge about $16 to $66 a slide and work with the text you send. Freelancers often charge $50 to $150 a slide.'),
         ('How many slides should a pitch deck have?', 'Most investor decks have 12 to 20 slides. Keep the main story in the first ten and put details in an appendix.'),
         ('How long does it take to design a pitch deck?', 'One to two weeks is normal for 12 to 20 slides. Restyling a finished deck can be faster.'),
         ('Does the designer write the content?', 'Some do and some do not, so ask. Sorvel shapes the story and rewrites the copy from your notes and data.'),
         ('Which format is best: PowerPoint, Google Slides or Figma?', 'Choose the tool your team already uses, because you will edit the deck often. Send investors a PDF or a link.'),
         ('Can AI design a pitch deck?', 'AI tools are useful for a first draft. They do not know which of your facts matters most, so the story and the numbers still need a careful person.')]},
{'slug': 'brand-identity-cost',
 'title': 'Brand Identity Cost in 2027: Logo to Full Brand | Sorvel',
 'h1': 'How much does a brand identity cost?',
 'card': 'Logo only, starter identity or full system: what each one costs, what you should receive, and how to avoid paying twice.',
 'desc': 'Brand identity cost in 2027: logo, starter kit and full brand system prices, what files you should get, trademark fees, and when a rebrand is worth it.',
 'cat': 'Pricing',
 'date': '2026-12-28',
 'svc': ('brand-identity', 'Brand identity'),
 'cover': ('c-brand-identity-cost', 'Colour palette book, markers and design tools on a white desk'),
 'lead': 'A logo can cost $249 and a brand can cost $80,000, and both sellers will call it branding. This guide separates the levels, so you can buy the one you need and skip the rest.',
 'sections': [('bi-short',
               'The short answer',
               '\n'
               '<p>For a new business, a logo alone usually costs <b>$300 to $3,000</b>. A starter identity with logo, colours, fonts and a short guide costs <b>$1,500 to $8,000</b>. A full identity '
               'system costs <b>$5,000 to $25,000</b>, and strategy-led rebrands from large agencies go far beyond that. With Sorvel, a brand identity starts at <b>$3,900</b> and takes 2 to 4 '
               'weeks.</p>\n'
               '<div class="post-note"><b>Key takeaways</b><ul>\n'
               '<li>You pay for decisions and rules, not for the drawing of a logo.</li>\n'
               '<li>Most young companies need the middle level: a starter identity with clear rules.</li>\n'
               '<li>Designing the brand and the website together saves money and looks better.</li>\n'
               '<li>Check that you receive source files and full ownership.</li>\n'
               '</ul>\n'
               '</div>\n'),
              ('bi-table',
               'Prices by level',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Level</th><th>Typical price</th><th>Typical time</th><th>Who needs it</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Logo from a contest or marketplace</td><td>From $249</td><td>About a week</td><td>A side project or a test</td></tr>\n'
               '<tr><td>Logo from a designer</td><td>$300 to $3,000</td><td>1 to 3 weeks</td><td>A small local business</td></tr>\n'
               '<tr><td>Starter identity</td><td>$1,500 to $8,000</td><td>2 to 4 weeks</td><td>A new company before launch</td></tr>\n'
               '<tr><td>Full identity system</td><td>$5,000 to $25,000</td><td>4 to 8 weeks</td><td>A growing company with a team</td></tr>\n'
               '<tr><td>Strategy-led rebrand</td><td>$25,000 and up</td><td>2 to 6 months</td><td>An established company changing direction</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The lowest price is the logo price listed by <a href="https://99designs.com/brand-identity-pack" target="_blank" rel="noopener nofollow">99designs</a> in December 2026. The other '
               'ranges come from guides that designers and agencies published in 2026.</p>\n'
               '[[cta]]\n'),
              ('bi-words',
               'Logo, brand identity, brand strategy: what is what?',
               '\n'
               '<p>Sellers mix these words, so check what is behind them before you compare prices.</p>\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Word</th><th>What it means</th><th>The question it answers</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Logo</td><td>One mark or wordmark</td><td>How do people recognise us?</td></tr>\n'
               '<tr><td>Brand identity</td><td>Logo, colours, fonts, layout rules, templates</td><td>How do we look the same everywhere?</td></tr>\n'
               '<tr><td>Brand strategy</td><td>Audience, position, promise, tone of voice</td><td>Why should people choose us?</td></tr>\n'
               '<tr><td>Rebrand</td><td>A change to some or all of these</td><td>What should people think of us now?</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>A young company rarely needs a long strategy project. It does need one clear page: who you serve, what you do better, and how you want to sound. If you can write that page '
               'yourself, you save money, and the designer starts from facts instead of guesses.</p>\n'),
              ('bi-get',
               'What you should receive',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Item</th><th>Starter identity</th><th>Full system</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Main logo and a small version</td><td>Yes</td><td>Yes</td></tr>\n'
               '<tr><td>Colours with exact codes</td><td>Yes</td><td>Yes, with roles and contrast rules</td></tr>\n'
               '<tr><td>Fonts and text styles</td><td>Yes</td><td>Yes, for web, print and slides</td></tr>\n'
               '<tr><td>Guidelines</td><td>Short, a few pages</td><td>Detailed, with examples</td></tr>\n'
               '<tr><td>Templates</td><td>One or two</td><td>Social posts, deck, documents</td></tr>\n'
               '<tr><td>Icons, patterns or photo style</td><td>Sometimes</td><td>Yes</td></tr>\n'
               '<tr><td>Source files</td><td>Yes</td><td>Yes</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Ask for the logo in SVG and PDF, not only PNG. Vector files stay sharp on a favicon and on a truck.</p>\n'),
              ('bi-drivers',
               'Why quotes differ so much',
               '\n'
               '<ul>\n'
               '<li><b>Research.</b> Looking at competitors and talking to customers takes days, not hours.</li>\n'
               '<li><b>Number of directions.</b> Two considered directions beat ten quick ones, but some sellers charge by quantity.</li>\n'
               '<li><b>Number of uses.</b> A brand for a website is smaller than a brand for packaging, uniforms and shops.</li>\n'
               '<li><b>People who approve.</b> A founder decides in a day. A committee needs weeks, and those weeks cost money.</li>\n'
               '<li><b>Naming.</b> Finding and checking a name is a separate project in most studios.</li>\n'
               '</ul>\n'),
              ('bi-who',
               'Freelancer, studio or large agency?',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Who</th><th>Usual price for an identity</th><th>Strong side</th><th>Weak side</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Marketplace or contest</td><td>$250 to $600</td><td>Cheap and quick</td><td>Little research, similar ideas appear elsewhere</td></tr>\n'
               '<tr><td>Freelance designer</td><td>$1,500 to $5,000</td><td>Personal, flexible</td><td>Depends on one calendar</td></tr>\n'
               '<tr><td>Studio</td><td>$5,000 to $20,000</td><td>System thinking, more uses covered</td><td>Longer schedule</td></tr>\n'
               '<tr><td>Large agency</td><td>$20,000 to $100,000 and more</td><td>Strategy, research, rollout</td><td>Too much process for a young company</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>Look at how a past brand works two years later, not only at the presentation. If the client still uses it properly, the rules were clear.</p>\n'),
              ('bi-process',
               'What happens week by week',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Week</th><th>What happens</th><th>What we need from you</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>1</td><td>A look at your market and competitors, first directions</td><td>An hour for questions, examples you like and dislike</td></tr>\n'
               '<tr><td>2</td><td>Two directions shown on real items</td><td>One clear choice, not a mix of both</td></tr>\n'
               '<tr><td>3</td><td>The chosen direction refined: logo, colours, fonts</td><td>Quick feedback from one person</td></tr>\n'
               '<tr><td>4</td><td>Guidelines, templates and final files</td><td>A final check</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>This is how a starter identity runs with us. The usual cause of delay is feedback from many people at different times. Choose one person who decides, and let the others advise '
               'that person.</p>\n'),
              ('bi-examples',
               'Three budgets, three sensible choices',
               '\n'
               '<p>The companies are invented, the choices are real ones.</p>\n'
               '<ul>\n'
               '<li><b>A new bakery with $1,000.</b> A simple wordmark from a local designer, two colours and one good font. Spend the rest on photos and the shop sign.</li>\n'
               '<li><b>A software startup with $10,000.</b> A starter identity and a small website made together. Both will be seen by the first customers and investors in the same week.</li>\n'
               '<li><b>A company of 80 people with three product lines.</b> A full system for $20,000 or more, because sales, product and support all create material every day and need the same '
               'rules.</li>\n'
               '</ul>\n'
               '<p>Notice that the size of the company matters less than the number of people who will use the brand. More hands need clearer rules.</p>\n'),
              ('bi-extra',
               'Costs people forget',
               '\n'
               '<div class="post-table"><table>\n'
               '<thead><tr><th>Item</th><th>What to plan</th></tr></thead>\n'
               '<tbody>\n'
               '<tr><td>Trademark application in the US</td><td>$350 per class for a base application, before any lawyer</td></tr>\n'
               '<tr><td>Font licences</td><td>Free for many good fonts, up to hundreds of dollars a year for others</td></tr>\n'
               '<tr><td>Photos</td><td>Stock from a few dollars, or your own shoot</td></tr>\n'
               '<tr><td>Changing everything over</td><td>Website, signs, packaging, email signatures, social profiles</td></tr>\n'
               '</tbody></table></div>\n'
               '<p>The trademark fee is from the <a href="https://www.uspto.gov/trademarks/trademark-fee-information" target="_blank" rel="noopener nofollow">USPTO fee page</a>, checked in December '
               '2026. Other countries have their own fees. Search for similar names before you pay for design, because a name conflict can force you to start again. For legal questions, speak to a '
               'trademark lawyer.</p>\n'),
              ('bi-together',
               'Brand and website: together or separate?',
               '\n'
               '<p>Do them together if you can. The website is the first place where the brand has to work: small screens, buttons, forms, long text. Problems with a colour or a font show up there '
               'within a day.</p>\n'
               '<p>If the budget only allows one now, use this rule:</p>\n'
               '<ul>\n'
               '<li><b>Website first</b> if you already have customers and simply look dated online. See <a href="../blog/website-cost.html">website cost</a>.</li>\n'
               '<li><b>Brand first</b> if you have no name recognition yet and everything still needs to be made.</li>\n'
               '<li><b>One landing page plus a starter identity</b> if you need to launch this month. See <a href="../blog/landing-page-cost.html">landing page cost</a>.</li>\n'
               '</ul>\n'),
              ('bi-rebrand',
               'Is it time for a rebrand?',
               '\n'
               '<p>Not every tired logo needs replacing. Often better type, fewer colours and clear rules are enough. Consider a real rebrand when:</p>\n'
               '<ul>\n'
               '<li>you sell something different from what the name or look suggests;</li>\n'
               '<li>you are often confused with another company;</li>\n'
               '<li>two companies have merged;</li>\n'
               '<li>customers trust the product but are surprised by how the brand looks.</li>\n'
               '</ul>\n'
               '<p>If none of these is true, ask for a <b>brand refresh</b>. It costs less and keeps the recognition you already earned.</p>\n'),
              ('bi-cheap',
               'When cheap branding becomes expensive',
               '\n'
               '<p>A cheap logo is fine if you know what it is: a placeholder. It becomes expensive in three situations.</p>\n'
               '<ul>\n'
               '<li><b>You print it everywhere.</b> Changing a logo on a website takes minutes. Changing it on vans, packaging and uniforms takes a real budget.</li>\n'
               '<li><b>You cannot protect it.</b> A symbol from a stock library may belong to anyone, so you may not be able to register it.</li>\n'
               '<li><b>Every new item is invented again.</b> Without rules, each flyer, slide and post becomes a small design project. The hours add up quietly.</li>\n'
               '</ul>\n'
               '<p>A good middle way is to buy fewer items and better rules. One logo, three colours, one font family and five pages of guidance will carry a young company for years.</p>\n'),
              ('bi-check',
               'Checklist before you pay',
               '\n'
               '<ol>\n'
               '<li>See the logo in real places: phone, dark background, one colour, very small.</li>\n'
               '<li>Get the ownership of the final design in writing.</li>\n'
               '<li>Ask which fonts need a licence and who pays for it.</li>\n'
               '<li>Ask how many rounds of changes are included.</li>\n'
               '<li>Make sure somebody on your team can use the files without the designer.</li>\n'
               '</ol>\n'),
              ('bi-sorvel',
               'What Sorvel charges',
               '\n'
               '<p>A <a href="../services/brand-identity.html">brand identity</a> with Sorvel starts at <b>$3,900</b> and takes 2 to 4 weeks. It includes two directions, the final logo, colours, '
               'fonts, guidelines, templates and organised source files in your own Figma. Websites start at $4,900, and you can add both in our <a href="../pricing.html#brand">price '
               'estimator</a>.</p>\n'
               '<p>Raising money at the same time? The deck can be made from the same system. See <a href="../blog/pitch-deck-design-cost.html">pitch deck design cost</a>.</p>\n')],
 'faq': [('How much does a brand identity cost for a small business?',
          'A starter identity with logo, colours, fonts and a short guide usually costs $1,500 to $8,000. With Sorvel, it starts at $3,900 and takes 2 to 4 weeks.'),
         ('How much should a logo cost?', 'A designer usually charges $300 to $3,000 for a logo. Marketplaces start at about $249, but you get less research and fewer rules for using it.'),
         ('What is the difference between a logo and a brand identity?',
          'A logo is one mark. A brand identity also includes colours, fonts, layout rules and examples, so everything you make looks like it comes from the same company.'),
         ('How long does branding take?', 'A starter identity takes 2 to 4 weeks. A full system takes 4 to 8 weeks, and a large rebrand can take several months.'),
         ('Can I use an AI logo?',
          'For a quick test, yes. Before you build a business on it, check that nobody uses something similar and ask a lawyer about ownership, because rules for AI-made images differ by country.'),
         ('How much does it cost to trademark a logo?', 'In the US, the base application fee is $350 per class of goods or services as of December 2026. Legal help costs extra.'),
         ('Should I do the brand or the website first?', 'Together is best. If you must choose, start with the website when you already have customers, and with the brand when you are new.')]},
]
