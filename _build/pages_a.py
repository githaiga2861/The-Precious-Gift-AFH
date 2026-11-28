from lib import *

# ── Stock photo library (Unsplash ids). Photos of the actual home come from assets/img/home/. ──
HERO='1765896387398-1e1ae8d2eb85'; WELCOME='1758686254563-5c5ab338c8b9'
PERSONAL='1773227055624-07b515ba87c5'; MEDS='1563213126-a4273aed2016'; HEALTH='1631815590058-860e4f83c1e8'
MEALS='1790470743855-e7eba908d5c3'; MEMORY='1758691031158-8d19bc43fcf8'; SOCIAL='1764173039543-f9f197744e1b'
HOUSEKEEP='1699797467199-6bdf301649e8'; RESPITE='1757417983938-2c2a931d41aa'; COORD='1631815590016-ebce183022ce'
COMFORT='1761692980299-2a09a152e6a5'; KNIT='1762955911769-d652ceaa94bb'; COLOR='1762955911431-4c44c7c3f408'
LAUGH='1765896387377-e293914d1e69'; HANDS='1773234005378-ceebf3c877b9'; NURSE='1765896387387-0538bc9f997e'
COUPLE='1758686254601-a47850cb2226'
T_SMALL='1586324304780-c9a5031a3599'; T_FAMILY='1593100126453-19b562a800c1'; T_MEALS='1758874960056-07aa3d0afa3b'; T_GARDEN='1769506551162-f56c343f0642'
AB_MISSION='1766524555239-245d78f3b3a2'; AB_VISION='1773227059780-5e865ce7fb13'; AB_PROMISE='1595023986775-e3e9ce35ca2f'
S_CALL='1621525434111-87a99d170b0e'; S_ASSESS='1631815589968-fdb09a223b1e'; S_SIGN='1664463760781-f159dfe3af30'; S_MOVE='1742522450616-a2cf0cba1274'
PAY_HERO='1775163024488-e88e4a71179f'; P_MEDICAID='1450101499163-c8848c66ca85'; P_PRIVATE='1758518730327-98070967caab'
P_LTC='1562564055-71e051d33c19'; P_VA='1720796675394-4c52298f0fc4'; P_WACARES='1488928553678-f09393d1ad6f'

HOME1 = home_photo(0, WELCOME)
HOME2 = home_photo(1, LAUGH)

def owner_block(full=False):
    more = ('<p data-reveal="blur">Winnie opened The Precious Gift with one simple belief: the people we care for are not tasks on a list. '
            'They are someone\'s mother, father, husband or wife, each with a lifetime of stories. She leads the home personally, '
            'knows every resident by name and routine, and keeps families close to every decision.</p>') if full else ''
    return f'''<div class="owner" data-reveal="up">
  <div class="owner-art">{house_hands()}<span class="mono">THE PRECIOUS GIFT</span></div>
  <div style="position:relative;z-index:1">
    <span class="eyebrow">Owner-led care</span>
    <h3 data-split>{S["owner"]}</h3>
    <p class="role">Owner &amp; Provider</p>
    <p class="quote" data-reveal="blur">&ldquo;Every person who comes through our door is a precious gift. Our job is to make sure they feel it, every single day.&rdquo;</p>
    <p data-reveal="blur">The Precious Gift is not run from a distant office. Winnie is part of daily life in the home, alongside a small team of trained caregivers, so residents get familiar faces, steady routines and someone who truly knows them.</p>
    {more}
    <div class="btn-row" data-reveal="up">{btn("Our Story","about.html") if not full else btn("Schedule a Visit","contact.html")}{btn("Call " + S["phone"],"tel:"+S["tel"],"line","phone")}</div>
  </div>
</div>'''

# ───────────────────────── HOME ─────────────────────────
home = f'''
<section class="hero">
  <span class="blob b1"></span><span class="blob b2"></span>{ecg()}{floaters(10)}
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="hero-name" data-reveal="zoom">THE PRECIOUS GIFT<small>ADULT FAMILY HOME</small></span>
      <span class="eyebrow" data-reveal="up" style="--d:.1s">Licensed Adult Family Home &middot; Centralia, WA</span>
      <h1 data-split style="--d:.15s">Caring for your loved one like the <em>precious gift</em> they are</h1>
      <p class="lead" data-reveal="blur" style="--d:.6s">A warm, state-licensed home in Centralia where a small group of residents receive round-the-clock personal care, home-cooked meals and the patience of people who know them by name.</p>
      <div class="btn-row" data-reveal="up" style="--d:.8s">{btn("Schedule a Tour","contact.html")}{btn("Explore Our Care","services.html","line","hands")}</div>
      <div class="trust" data-stagger=".1">
        <span class="chip" data-reveal="up" style="--d:1s">{sicon("shield")}DSHS Licensed</span>
        <span class="chip" data-reveal="up" style="--d:1.1s">{sicon("clock")}Caregivers 24/7</span>
        <span class="chip" data-reveal="up" style="--d:1.2s">{sicon("home")}Small, family setting</span>
      </div>
    </div>
    <div class="hero-visual" data-reveal="zoom" style="--d:.2s">
      <span class="arch-line"></span>
      <div class="arch">{img(HERO, "A smiling caregiver leaning in to talk with an elderly resident", eager=True, w=1100)}</div>
      <div class="hero-logo"><img src="assets/img/logo.png" alt="The Precious Gift Adult Family Home logo" width="414" height="328"></div>
      {seal()}
      <div class="float-stat">{heart_svg()}<div><b>24/7</b><span>caring hands,<br>day and night</span></div></div>
    </div>
  </div>
  {wave()}
</section>

<section class="section" style="padding:0 0 40px"><div class="wrap">
  <div class="facts" data-reveal="up">
    <div class="fact" data-draw><div class="ico-badge">{icon("clock")}</div><b><span data-count="24">24</span>/7</b><span>Awake, attentive care</span></div>
    <div class="fact" data-draw><div class="ico-badge">{icon("shield")}</div><b>DSHS</b><span>State-licensed home</span></div>
    <div class="fact" data-draw><div class="ico-badge">{icon("clipboard")}</div><b>1:1</b><span>Personal care plan</span></div>
    <div class="fact" data-draw><div class="ico-badge">{icon("heart")}</div><b><span data-count="100" data-suffix="%">100%</span></b><span>Treated like family</span></div>
  </div>
</div></section>

<section class="section"><div class="wrap feature">
  <div class="f-media" data-reveal="left">
    <div class="frame archy">{img(HOME1, "A warm, comfortable living space for residents")}</div>
    <div class="f-badge" data-reveal="up" data-draw style="--d:.4s"><div class="ico-badge">{icon("home")}</div><div><strong>A real home</strong><span>Not a facility. Shared meals, familiar faces.</span></div></div>
  </div>
  <div>
    <span class="eyebrow" data-reveal="up">Welcome to The Precious Gift</span>
    <h2 data-split>Where well-being comes <em>first</em>, every day</h2>
    <div class="divider" data-reveal="left"></div>
    <p class="lead" data-reveal="blur">Choosing care for a parent or spouse is one of the hardest decisions a family makes. We created The Precious Gift so that decision could feel right: a calm house in a quiet Centralia neighborhood, a small number of residents, and caregivers who notice the little things.</p>
    {checks(["<b>Personal care</b> with bathing, dressing, grooming and moving safely",
             "<b>Medication support</b> given on time and documented every day",
             "<b>Home-cooked meals</b> shaped around tastes and diets",
             "<b>A care plan written for one person</b>, reviewed as needs change"])}
    <div class="btn-row" data-reveal="up">{btn("About Us","about.html")}{btn("See Our Home","our-home.html","line","eye")}</div>
  </div>
</div></section>

{marquee(["Compassion","Dignity","Respect","Patience","Safety","Family","Joy","Peace of mind"])}

<section class="section tint" style="margin-top:-20px;padding-top:140px"><div class="wrap">
  {sec_head("What we offer","Care that wraps around <em>the whole day</em>","From the first cup of coffee to a settled night's sleep, our caregivers help with the everyday tasks that have become hard to manage alone.")}
  <div class="grid g3">
    {card("Personal Care","Gentle, respectful help with bathing, dressing, grooming, toileting and getting around, always at your loved one's pace.",PERSONAL,"Caregiver helping an elderly woman walk with her walker","hands","services.html#personal",d=0)}
    {card("Medication Management","Medications given as prescribed, logged every day and coordinated with pharmacies and physicians.",MEDS,"A weekly pill organizer being filled","pill","services.html#medication",d=.1)}
    {card("Meals &amp; Nutrition","Fresh, home-cooked meals and snacks prepared around preferences, appetite and doctor's orders.",MEALS,"Elderly woman enjoying a meal at a table by a sunny window","utensils","services.html#meals",d=.2)}
    {card("Memory Support","Calm routines, gentle reminders and patient redirection for residents living with memory loss.",MEMORY,"Seniors sharing coffee and working on a puzzle together","brain","services.html#memory",d=0)}
    {card("Health Coordination","Vital signs, appointment scheduling and clear updates between doctors, nurses and family.",HEALTH,"Healthcare worker checking a woman's blood pressure","steth","services.html#health",d=.1)}
    {card("Companionship","Conversation, music, crafts and quiet company, because feeling connected is part of good care.",KNIT,"Caregiver helping two elderly women with a knitting activity","users","services.html#social",d=.2)}
  </div>
  <div class="center" style="margin-top:46px" data-reveal="up">{btn("View All Services","services.html")}</div>
</div></section>

<section class="section"><div class="wrap">
  {sec_head("Why families choose us","A small home with <em>big attention</em>","An adult family home sits between living alone and a large facility. Here is what that difference feels like, day to day.")}
  <div class="grid g4">
    {tile("Fewer residents","With only a few residents, caregivers notice the small changes that matter: a skipped meal, a quiet mood, a new ache.",T_SMALL,"Two people holding hands","heart",0)}
    {tile("Family stays close","Visits, calls and holidays together. You remain part of every decision about your loved one's care.",T_FAMILY,"An elderly woman hugging a young child","users",.1)}
    {tile("Real home cooking","Meals made in a real kitchen and shared at one table, never a cafeteria line.",T_MEALS,"Elderly woman preparing a fresh salad","utensils",.2)}
    {tile("Calm surroundings","A peaceful residential street in Centralia, close to family, shops and medical care.",T_GARDEN,"A peaceful garden setting","leaf",.3)}
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">{owner_block()}</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("How it works","From first call to <em>moving in</em>","Four simple steps. We guide you through each one and answer every question along the way.")}
  <div class="mini-steps">
    {mini("Call or message","Tell us about your loved one and what you are looking for.","phone",0,"01")}
    {mini("Tour the home","Meet the caregivers, see the rooms and ask anything.","home",.12,"02")}
    {mini("Plan the care","We review the assessment and write a personal care plan together.","clipboard",.24,"03")}
    {mini("Settle in","A gentle, well-prepared move-in day, with check-ins for the family.","key",.36,"04")}
  </div>
  <div class="center" style="margin-top:44px" data-reveal="up">{btn("See the Full Process","how-it-works.html","line","compass")}</div>
</div></section>

<section class="section"><div class="wrap feature rev">
  <div class="f-media" data-reveal="right">
    <div class="frame">{img(HOME2, "Residents and caregivers sharing a happy moment at home")}</div>
    <div class="f-badge" data-reveal="up" data-draw style="--d:.4s"><div class="ico-badge">{icon("pin")}</div><div><strong>Centralia, WA</strong><span>{S["addr1"]}, Lewis County</span></div></div>
  </div>
  <div>
    <span class="eyebrow" data-reveal="up">Our home in Centralia</span>
    <h2 data-split>Comfortable rooms, a <em>quiet street</em>, and room to breathe</h2>
    <div class="divider" data-reveal="left"></div>
    <p class="lead" data-reveal="blur">The Precious Gift is a residential home on Bengal Court in Centralia. Shared living and dining spaces sit at the heart of the house, with private and comfortable bedrooms and a calm atmosphere throughout. Take a look around before you visit.</p>
    <div class="btn-row" data-reveal="up" style="margin-top:28px">{btn("Open the Gallery","our-home.html","main","eye")}{btn("Get Directions",S["maps"],"line","pin",ext=True)}</div>
  </div>
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Questions families ask","Quick <em>answers</em>")}
  {faq([("What is an adult family home?","An adult family home (AFH) is a regular house licensed by Washington State DSHS to provide room, board and personal care to a small number of adults. Residents get 24-hour supervision and help with daily living in a family-style setting."),
        ("How do families pay for care?","Families use private pay, Washington Medicaid programs, long-term care insurance and veterans' benefits. Call us and we will tell you which options we can accept for your situation. See Payment &amp; Admissions for details."),
        ("Can we visit before deciding?","Absolutely, and we encourage it. Call or send us a message to book a tour at a time that suits your family."),
        ("Is someone there at night?","Yes. Caregivers are in the home 24 hours a day, seven days a week.")])}
  <div class="center" style="margin-top:36px" data-reveal="up">{btn("All FAQs","faqs.html","line","chat")}</div>
</div></section>

<section class="section" style="padding-bottom:0"><div class="wrap">{hint("Helpful hint","When you tour any adult family home, ask to see its Disclosure of Charges (DSHS form 15-449). It lists the home's rates, services and policies. Ours is available on request: just call or email us.")}</div></section>
{cta("Let's find the right care, <em>together</em>","Call, text or book a tour. We will listen first, answer honestly and help you decide what's best for your family.",COUPLE,"An elderly couple smiling together")}
'''

# ───────────────────────── ABOUT ─────────────────────────
about = page_hero("About Us","Our story","Every resident is a <em>precious gift</em>","The Precious Gift Adult Family Home is a small, licensed home in Centralia, Washington, built on one promise: your loved one's well-being comes first.",AB_VISION,"Elderly residents enjoying a warm social gathering indoors") + f'''
<section class="section"><div class="wrap feature">
  <div class="f-media" data-reveal="left"><div class="frame archy">{img(HANDS, "Two hands holding each other with care")}</div>
    <div class="f-badge" data-reveal="up" data-draw style="--d:.4s"><div class="ico-badge">{icon("heart")}</div><div><strong>Our name</strong><span>A reminder of how we see every resident</span></div></div></div>
  <div>
    <span class="eyebrow" data-reveal="up">Who we are</span>
    <h2 data-split>A home first, <em>a care provider</em> second</h2>
    <div class="divider" data-reveal="left"></div>
    <p class="lead" data-reveal="blur">We chose the name The Precious Gift because that is how we see each person in our care. A long life holds countless stories, skills and relationships. Growing older, or living with an illness, never makes any of that less valuable.</p>
    <p data-reveal="blur">Our home gives residents a calm, safe and familiar place to live, with trained caregivers available around the clock. Because we care for only a few people at a time, we can follow each resident's own rhythm: when they like to wake, what they like to eat, and what makes them smile.</p>
    <div class="btn-row" data-reveal="up" style="margin-top:24px">{btn("Our Services","services.html")}{btn("Meet Us in Person","contact.html","line","calendar")}</div>
  </div>
</div></section>

<section class="section wine"><div class="wrap">
  {sec_head("What guides us","Our <em>values</em>","Six commitments that shape every shift, every meal and every conversation in our home.")}
  <div class="values">
    <div class="value" data-reveal="up" data-draw><div class="ico-badge">{icon("heart")}</div><h3>Compassion</h3><p>We lead with kindness and patience, especially on the hard days.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.1s"><div class="ico-badge">{icon("award")}</div><h3>Dignity</h3><p>Privacy, choice and respect in every task, from bathing to bedtime.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.2s"><div class="ico-badge">{icon("shield")}</div><h3>Safety</h3><p>Trained caregivers, careful routines and a home that is watched over 24/7.</p></div>
    <div class="value" data-reveal="up" data-draw><div class="ico-badge">{icon("users")}</div><h3>Family</h3><p>Families are partners. We keep you informed and welcome you anytime.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.1s"><div class="ico-badge">{icon("sparkle")}</div><h3>Joy</h3><p>Music, laughter, good food and small celebrations make a day worth living.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.2s"><div class="ico-badge">{icon("check")}</div><h3>Honesty</h3><p>Clear answers about care, costs and changes. No surprises.</p></div>
  </div>
</div></section>

<section class="section"><div class="wrap">{owner_block(True)}</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Our promise","What you can <em>count on</em>")}
  <div class="grid g3">
    {card("Our Mission","To provide safe, loving and person-centered care that protects each resident's health, dignity and happiness, in a true home setting.",AB_MISSION,"Two elderly women walking side by side on a path","flag")}
    {card("Our Vision","To be the adult family home in Lewis County that families recommend first, because their loved ones are known, cared for and content.",LAUGH,"Two women laughing together indoors","eye",d=.1)}
    {card("Our Promise to Families","We will treat your loved one the way we would want our own parents treated, and we will always tell you how they are really doing.",AB_PROMISE,"A man and a woman standing together, smiling","heart",d=.2)}
  </div>
</div></section>
''' + cta("Come and meet us","The best way to know if a home is right is to visit. We would love to show you around and answer your questions.",HOME1,"Inside The Precious Gift Adult Family Home")

# ───────────────────────── SERVICES ─────────────────────────
def svc(id_, ico, title, intro, items, image, alt, rev=False):
    lis = ''.join(f'<li>{heart_svg()}<span>{t}</span></li>' for t in items)
    return f'''<div class="svc{' rev' if rev else ''}" id="{id_}">
  <div class="f-media" data-reveal="{'right' if rev else 'left'}"><div class="frame">{img(image, alt)}</div></div>
  <div data-draw><div class="ico-badge" data-reveal="zoom">{icon(ico)}</div><h3 data-split>{title}</h3><p data-reveal="blur">{intro}</p><ul data-reveal="up">{lis}</ul></div>
</div>'''

services = page_hero("Care &amp; Services","Care &amp; services","Everything your loved one needs, <em>under one roof</em>","Personal care, medication support, nutritious meals and warm companionship, delivered by caregivers who are there around the clock.",COLOR,"Caregiver helping an elderly couple with a coloring activity") + f'''
<section class="section" style="padding-bottom:40px"><div class="wrap">
  {sec_head("Our care","Personal care, <em>planned around one person</em>","Every resident has a written care plan based on their assessment, preferences and goals. These are the services that plan can include.")}
  {svc("personal","hands","Personal Care","Respectful, hands-on help with the activities of daily living, offered in a way that protects privacy and encourages independence.",["Bathing and showering","Dressing and grooming","Toileting and incontinence care","Safe transfers and mobility","Oral and skin care","Help with walkers and wheelchairs"],PERSONAL,"Caregiver walking beside an elderly woman with a walker")}
  {svc("medication","pill","Medication Management","Medications are given as prescribed and recorded every day, with careful coordination between the home, pharmacy and doctors.",["Medication assistance and administration","Daily medication records","Refill tracking with pharmacies","Watching for side effects","Clear updates to family","Coordination with prescribers"],MEDS,"A weekly pill organizer",True)}
  {svc("meals","utensils","Meals &amp; Nutrition","Home-cooked meals served at the family table, planned around taste, culture, appetite and any special diet ordered by a doctor.",["Three meals a day plus snacks","Special and modified diets","Hydration reminders","Help with eating when needed","Favorite foods and family recipes","Meals shared together"],MEALS,"Elderly woman enjoying a meal by a window")}
  {svc("memory","brain","Memory Support","A calm, predictable environment for residents living with dementia or memory loss, with caregivers who respond with patience.",["Consistent daily routines","Gentle reminders and cues","Patient redirection","Safety supervision","Familiar, meaningful activities","Support for families"],MEMORY,"Seniors sharing coffee and working on a puzzle",True)}
  {svc("health","steth","Health Coordination","We keep an eye on health day to day and keep everyone involved in the loop, from doctors and nurses to family.",["Vital signs and observations","Scheduling medical appointments","Coordination with home health and hospice","Communication with physicians","Reporting changes promptly","Keeping care records current"],HEALTH,"Healthcare worker checking a woman's blood pressure")}
  {svc("social","users","Companionship &amp; Activities","Feeling connected matters as much as physical care. We fill the day with conversation, comfort and small joys.",["Music, games and crafts","Gentle exercise and stretching","Conversation and reminiscing","Celebrating birthdays and holidays","Time outdoors in good weather","Quiet company when wanted"],KNIT,"Caregiver helping two women knit",True)}
  {svc("home","home","Housekeeping &amp; Laundry","A clean, fresh and comfortable home, so residents and families never have to worry about the chores.",["Daily tidying and cleaning","Personal laundry","Fresh linens","Clean, safe shared spaces","Room organization","Supplies kept stocked"],HOUSEKEEP,"A neatly made bed with fresh linens")}
  {svc("respite","moon","Respite &amp; Comfort Care","Short stays that give family caregivers a rest, and gentle comfort care that focuses on peace and dignity.",["Short-term respite stays","Support after a hospital stay","Comfort-focused care","Working alongside hospice teams","Emotional support for families","Flexible, caring presence"],COMFORT,"A caregiver holding the hand of an elderly person",True)}
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Daily rhythm","A day at <em>The Precious Gift</em>","Every resident's day is their own, but here is what a typical day can look like.")}
  <div class="mini-steps">
    {mini("Morning","A gentle wake-up, help getting ready, medications and a warm breakfast.","sun",0)}
    {mini("Midday","Activities, a walk or rest, then a home-cooked lunch together.","tea",.12)}
    {mini("Afternoon","Visits from family, music, crafts or quiet time in a favorite chair.","music",.24)}
    {mini("Evening","Dinner, a calm wind-down routine and caregivers awake through the night.","moon",.36)}
  </div>
</div></section>
<section class="section" style="padding-bottom:0"><div class="wrap">{hint("Not sure what level of care is needed?","Call us. We will talk through your loved one's needs and explain how the DSHS assessment works, with no obligation.")}</div></section>
''' + cta("Talk with us about your loved one's needs","Every family's situation is different. Tell us yours and we'll explain exactly how we can help.",NURSE,"Nurse smiling with an elderly resident")

# ───────────────────────── HOW IT WORKS ─────────────────────────
def step(n, ico, title, text, image, alt):
    return f'''<div class="step"><div class="dot" data-draw>{icon(ico)}</div>
  <div class="step-card" data-reveal="up"><div><span class="sn">Step {n}</span><h3>{title}</h3><p>{text}</p></div>{img(image, alt)}</div></div>'''

how = page_hero("How It Works","Admissions","From first call to <em>moving in</em>","Six clear steps, with our team beside you at each one. Most families are surprised by how simple we make it.",HANDS,"Two hands holding each other with care") + f'''
<section class="section"><div class="wrap">
  {sec_head("The process","Six steps to a <em>gentle move</em>","Scroll through each stage to see what happens and how we help.")}
  <div class="timeline"><span class="tl-line"><i></i></span>
    {step("01","phone","Reach out","Call, text or send the contact form. Tell us about your loved one, their needs and your timing. We will answer your questions honestly, including about costs.",S_CALL,"Person holding a phone ready to call")}
    {step("02","home","Tour the home","Visit in person, see the rooms and shared spaces, meet the caregivers and ask anything. Bring your loved one if possible.",HOME1,"Inside The Precious Gift Adult Family Home")}
    {step("03","clipboard","Assessment","We review the DSHS assessment (or arrange one) and medical information to understand exactly what support is needed.",S_ASSESS,"A caregiver reviewing notes with a resident")}
    {step("04","file","Care plan &amp; paperwork","Together we write a personal care plan, review the Disclosure of Charges and complete the admission agreement.",S_SIGN,"Signing paperwork at a table")}
    {step("05","key","Move-in day","We prepare the room, welcome your loved one warmly and help unpack familiar belongings so it feels like home from day one.",S_MOVE,"Moving boxes being unpacked")}
    {step("06","heart","Settling in","We check in with you often during the first weeks and adjust the care plan as we get to know your loved one better.",LAUGH,"Two women laughing together")}
  </div>
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Be prepared","What to <em>bring</em> on move-in day")}
  <div class="grid g3">
    {mini("Documents","ID, insurance and Medicare/Medicaid cards, POA or guardianship papers and advance directives.","file",0)}
    {mini("Health information","Current medication list, doctor contacts, recent medical records and any equipment.","steth",.1)}
    {mini("Personal touches","Favorite clothes, photos, a familiar blanket or chair, and anything that brings comfort.","heart",.2)}
  </div>
</div></section>
''' + cta("Ready for step one?","Call or message us today. There's no pressure, just an honest conversation about what your family needs.",NURSE,"Nurse smiling with an elderly resident")

# ───────────────────────── OUR HOME (gallery) ─────────────────────────
PLACEHOLDERS = [("Front of the home","4/3"),("Living room","3/4"),("Dining area","4/3"),("Kitchen","1/1"),("Resident bedroom","4/5"),("Bathroom","4/3"),("Outdoor space","3/4"),("Shared spaces","4/3"),("Neighborhood","1/1")]

def gallery_html():
    photos = home_photos()
    if photos:
        return '<div class="gallery">' + ''.join(
            f'<figure class="g-item" tabindex="0" role="button" aria-label="Open photo: {html.escape(c)}" data-caption="{html.escape(c)}" data-reveal="up" style="--d:{(i%3)*0.08:.2f}s">{img(p, c)}<span class="zoom">{sicon("expand")}</span><figcaption>{c}</figcaption></figure>'
            for i, (p, c) in enumerate(photos)) + '</div>'
    return '<div class="gallery">' + ''.join(
        f'<div class="g-ph" style="--ar:{ar}" data-reveal="up"><div>{house_hands()}<b>{t}</b><span>Photo coming soon</span></div></div>'
        for t, ar in PLACEHOLDERS) + '</div>'

ourhome = page_hero("Our Home","Photo gallery","Take a look <em>inside</em>","A comfortable, welcoming home on Bengal Court in Centralia. Tap any photo to see it larger.",HOME1,"Inside The Precious Gift Adult Family Home") + f'''
<section class="section"><div class="wrap">
  {sec_head("Gallery","Rooms made for <em>comfort</em>","Shared living spaces, a family kitchen and comfortable resident rooms. Photos are the best preview, but nothing beats a visit.")}
  {gallery_html()}
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Inside the home","Designed around <em>safety and ease</em>")}
  <div class="grid g4">
    {mini("Comfortable rooms","Bedrooms set up for rest, with space for personal belongings and photos.","bed",0)}
    {mini("Safety in mind","Safe walkways, grab bars and supervision that keeps residents secure.","shield",.1)}
    {mini("Family kitchen","Meals cooked fresh in the home kitchen and shared at the table.","utensils",.2)}
    {mini("Quiet location","A residential street in Centralia, close to medical care and shops.","pin",.3)}
  </div>
</div></section>

<section class="section"><div class="wrap">
  {sec_head("Find us","Where we <em>are</em>",f"{S['addr1']}, {S['addr2']}. Tours are by appointment, so please call ahead and we'll have the door open for you.")}
  <div class="map" data-reveal="zoom"><iframe title="Map of The Precious Gift Adult Family Home, 710 Bengal Ct, Centralia WA" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{S['embed']}"></iframe></div>
  <div class="center" style="margin-top:30px" data-reveal="up">{btn("Get Directions",S["maps"],"main","pin",ext=True)}</div>
</div></section>
''' + cta("See it in person","Photos only tell part of the story. Visit, meet our caregivers and feel the atmosphere for yourself.",HOME2,"A happy moment at The Precious Gift")

# ───────────────────────── PAYMENT ─────────────────────────
def pay(title, text, image, alt, ico, d=0):
    return f'''<article class="pay" data-reveal="up" data-draw style="--d:{d:.2f}s">{img(image, alt)}<div class="pay-body"><div class="ico-badge">{icon(ico)}</div><h3>{title}</h3><p>{text}</p></div></article>'''

payment = page_hero("Payment &amp; Admissions","Paying for care","Clear answers about <em>cost and coverage</em>","Most families combine more than one way to pay. We will walk you through the options and tell you plainly what applies to your situation.",PAY_HERO,"Two people going over documents at a table") + f'''
<section class="section"><div class="wrap">
  {sec_head("Ways to pay","Options families <em>commonly use</em>","Call us to confirm which of these we can accept for your loved one. We are happy to explain each one.")}
  <div class="grid g2">
    {pay("Washington Medicaid (COPES)","For people who qualify medically and financially, Washington's Medicaid long-term care programs can pay for care in an adult family home. DSHS completes an assessment to determine eligibility.",P_MEDICAID,"A person filling out paperwork","coins")}
    {pay("Private Pay","Families pay the monthly rate directly from savings, income or the sale of a home. Our Disclosure of Charges lists what is included.",P_PRIVATE,"An advisor showing a document to a client","file",.1)}
    {pay("Long-Term Care Insurance","Many long-term care policies cover adult family homes. We can provide the documentation your insurer needs.",P_LTC,"Two women reviewing paperwork","shield")}
    {pay("Veterans' Benefits","Eligible veterans and surviving spouses may receive VA Aid and Attendance to help pay for care.",P_VA,"A man holding an American flag","flag",.1)}
    {pay("WA Cares Fund","Washington's long-term care benefit begins paying benefits from July 2026 for eligible workers who have contributed.",P_WACARES,"A couple talking over coffee","heart")}
    {pay("Not sure where to start?","Call us. We will explain the options in plain language and point you to the right offices and applications.",S_CALL,"Person holding a phone","phone",.1)}
  </div>
</div></section>

<section class="section tint"><div class="wrap feature">
  <div>
    <span class="eyebrow" data-reveal="up">Admissions</span>
    <h2 data-split>What we need to <em>get started</em></h2>
    <div class="divider" data-reveal="left"></div>
    {checks(["A recent DSHS assessment, or help arranging one","Physician orders and current medication list","Insurance, Medicare and Medicaid information","Power of attorney or guardianship papers, if any","A signed admission agreement and care plan"])}
    <div class="btn-row" data-reveal="up">{btn("See the Steps","how-it-works.html")}{btn("Ask a Question","contact.html","line","chat")}</div>
  </div>
  <div class="f-media" data-reveal="right"><div class="frame archy">{img(S_SIGN, "Signing admission paperwork at a table")}</div></div>
</div></section>
<section class="section" style="padding-bottom:0"><div class="wrap">{hint("Ask for our Disclosure of Charges","Every Washington adult family home must give families a Disclosure of Charges (DSHS form 15-449) that lists rates, services and policies. Call or email and we'll send ours.")}</div></section>
''' + cta("Let's talk about the numbers","Costs depend on care needs. Call us for a straightforward conversation about rates and payment options.",COUPLE,"An elderly couple smiling together")

PAGES_A = [
 ('index.html','The Precious Gift Adult Family Home | Centralia, WA','A Washington State licensed adult family home in Centralia, WA offering 24/7 personal care, medication management, home-cooked meals and memory support.',home),
 ('about.html','About Us','Learn about The Precious Gift Adult Family Home in Centralia, WA: our story, our values and the people behind the care.',about),
 ('services.html','Care & Services','Personal care, medication management, meals, memory support, health coordination, respite and comfort care at The Precious Gift in Centralia, WA.',services),
 ('how-it-works.html','How It Works','The six steps from your first call to move-in day at The Precious Gift Adult Family Home in Centralia, WA.',how),
 ('our-home.html','Our Home','Photo gallery and location of The Precious Gift Adult Family Home at 710 Bengal Ct, Centralia, WA.',ourhome),
 ('payment.html','Payment & Admissions','Medicaid, private pay, long-term care insurance, VA benefits and WA Cares: how families pay for care at The Precious Gift in Centralia, WA.',payment),
]
