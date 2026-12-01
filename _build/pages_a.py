from lib import *

# ── Stock photos (Unsplash ids) for care scenes. Photos of the actual home live in assets/img/home/. ──
HERO='1765896387398-1e1ae8d2eb85'
PERSONAL='1773227055624-07b515ba87c5'; MEDS='1563213126-a4273aed2016'; HEALTH='1631815590058-860e4f83c1e8'
MEALS='1790470743855-e7eba908d5c3'; MEMORY='1758691031158-8d19bc43fcf8'
COMFORT='1761692980299-2a09a152e6a5'; KNIT='1762955911769-d652ceaa94bb'; COLOR='1762955911431-4c44c7c3f408'
LAUGH='1765896387377-e293914d1e69'; HANDS='1773234005378-ceebf3c877b9'; NURSE='1765896387387-0538bc9f997e'
COUPLE='1758686254601-a47850cb2226'; HANDS2='1714640693995-43e8852ab6b5'
T_SMALL='1586324304780-c9a5031a3599'; T_FAMILY='1593100126453-19b562a800c1'
AB_MISSION='1766524555239-245d78f3b3a2'; AB_PROMISE='1595023986775-e3e9ce35ca2f'
S_CALL='1621525434111-87a99d170b0e'; S_ASSESS='1631815589968-fdb09a223b1e'; S_SIGN='1664463760781-f159dfe3af30'; S_MOVE='1742522450616-a2cf0cba1274'
PAY_HERO='1775163024488-e88e4a71179f'; P_MEDICAID='1450101499163-c8848c66ca85'; P_PRIVATE='1758518730327-98070967caab'
P_LTC='1562564055-71e051d33c19'; P_VA='1720796675394-4c52298f0fc4'

FRONT=H('01-front-garden'); RAMP=H('02-front-of-home'); LIVING=H('03-living-room'); LOUNGE=H('04-family-lounge')
DINING=H('05-dining-room'); KITCHEN=H('06-kitchen'); BEDROOM=H('07-bedroom'); PATIO=H('08-back-patio'); DECK=H('09-back-deck')
HOME1 = LIVING; HOME2 = FRONT

def owner_block(full=False):
    more = ('<p data-reveal="blur">Every story begins with a purpose. Ours started with a deep desire to bring comfort, dignity and heartfelt care to those who need it most. '
            'Winnie leads the home personally, knows every resident by name and routine, and keeps families close to every decision.</p>') if full else ''
    return f'''<div class="owner" data-reveal="up">
  <div class="owner-art">{house_hands()}<span class="mono">PRECIOUS GIFT</span></div>
  <div style="position:relative;z-index:1">
    <span class="eyebrow">Owner-led care</span>
    <h3 data-split>{S["owner"]}</h3>
    <p class="role">Owner &amp; Provider</p>
    <p class="quote" data-reveal="blur">&ldquo;At Precious Gift, every resident becomes family, and every moment is an opportunity to make life feel a little more like home.&rdquo;</p>
    <p data-reveal="blur">Precious Gift is not run from a distant office. Winnie is part of daily life in the home, alongside a team of trained, attentive caregivers, so residents enjoy familiar faces, steady routines and someone who truly knows them.</p>
    {more}
    <div class="btn-row" data-reveal="up">{btn("Our Story","about.html") if not full else btn("Schedule a Visit","contact.html")}{btn("Call Winnie","tel:"+S["tel"],"line","phone")}</div>
  </div>
</div>'''

def photo_strip():
    items = ''.join(f'<a class="ps-item" href="our-home.html">{img(p, t)}<span>{t}</span></a>' for p, t, c in home_photos())
    return f'<div class="pstrip" aria-label="Photos of our home"><div class="ps-track">{items}{items.replace("<a ", "<a aria-hidden=true tabindex=-1 ")}</div></div>'

PROGRAMS = [
 ("brain","Dementia &amp; Memory Care","Calm routines, gentle cues and patient redirection that help residents living with dementia feel safe and understood."),
 ("heart","Mental Health Support","Compassionate, stable care for adults living with mental health conditions, with respect for every individual's dignity."),
 ("shield","HIV/AIDS Management","Discreet, knowledgeable support with medications, health monitoring and coordination with each resident's medical team."),
 ("users","Developmental Disabilities","Person-centered support that builds on each resident's abilities and encourages independence every day."),
 ("walker","Rehabilitation &amp; Recovery","Structured support that helps residents regain strength, independence and confidence after illness or a hospital stay."),
 ("clock","24/7 Assistance","Attentive caregivers on site around the clock, so help is always right there, day and night."),
]
def programs():
    return '<div class="progs">' + ''.join(
        f'<div class="prog" data-reveal="up" data-draw style="--d:{(i%3)*0.1:.2f}s"><span class="pn">0{i+1}</span><div class="ico-badge">{icon(ic)}</div><h3>{t}</h3><p>{d}</p></div>'
        for i, (ic, t, d) in enumerate(PROGRAMS)) + '</div>'

COVER = [("shield","Long-term care insurance"),("check","Regence"),("check","Premera"),("coins","Medicaid waiver programs"),("flag","VA &amp; Vet-Assist programs"),("file","Private pay")]
def coverage():
    chips = ''.join(f'<span class="cv" data-reveal="zoom" style="--d:{i*0.07:.2f}s">{sicon(ic)}{t}</span>' for i, (ic, t) in enumerate(COVER))
    return f'''<div class="cover-band" data-reveal="up">{floaters(6)}
  <div class="cb-in"><span class="eyebrow light">Insurance &amp; payment</span>
  <h2 data-split>Our services can be covered by <em>your insurance provider</em></h2>
  <p class="lead">We accept major long-term care insurance, VA and Vet-Assist programs, private pay and more, serving Centralia and all of Washington.</p>
  <div class="cvs">{chips}</div>
  <div class="btn-row" data-reveal="up">{btn("Payment &amp; Admissions","payment.html","light")}{btn("Ask About Coverage","tel:"+S["tel"],"ghost","phone")}</div></div>
</div>'''

def get_started():
    steps = [("01","calendar","Schedule an Assessment",f"Call us at <a href=\"tel:{S['tel']}\">{S['phone']}</a> to book your assessment, or complete our contact form and we will reach out to schedule with you."),
             ("02","clipboard","Develop a Care Plan","Every individual is unique, and our services are tailored to meet your needs, with a wide range of help for daily living designed to enrich your life."),
             ("03","home","Support &amp; Settling","Home is where the heart is, and that's where we keep you safe and happy. Our caregivers are trained to uphold every household safety protocol.")]
    return '<div class="gs">' + ''.join(
        f'<div class="gs-step" data-reveal="up" data-draw style="--d:{i*0.15:.2f}s"><div class="gs-num"><svg viewBox="0 0 100 100" aria-hidden="true"><circle pathLength="1" cx="50" cy="50" r="46"/></svg><b>{n}</b></div><div class="ico-badge">{icon(ic)}</div><h3>{t}</h3><p>{d}</p></div>'
        for i, (n, ic, t, d) in enumerate(steps)) + '</div>'

# ───────────────────────── HOME ─────────────────────────
SLIDES = [(RAMP, "The front of Precious Gift Adult Family Home with a flowering dogwood and accessible ramp"),
          (LIVING, "The bright living room at Precious Gift"),
          (FRONT, "Rhododendrons in bloom in front of Precious Gift"),
          (DINING, "The family dining table at Precious Gift")]
slides = ''.join(f'<div class="slide{" on" if i == 0 else ""}">{img(p, a, eager=(i == 0), w=1100)}</div>' for i, (p, a) in enumerate(SLIDES))
dots = ''.join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(len(SLIDES)))

home = f'''
<section class="hero">
  <span class="blob b1"></span><span class="blob b2"></span>{ecg()}{floaters(10)}
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="hero-name" data-reveal="zoom">PRECIOUS GIFT<small>ADULT FAMILY HOME LLC</small></span>
      <span class="eyebrow" data-reveal="up" style="--d:.1s">Licensed Adult Family Home &middot; Centralia, WA</span>
      <h1 data-split style="--d:.15s">Your well-being is <em>our priority</em></h1>
      <p class="lead" data-reveal="blur" style="--d:.55s">Nestled in Centralia, Washington, Precious Gift is more than a place to live. It's a place to belong. We lovingly nurture each resident with personalized care, heartfelt compassion and unwavering dignity, in a true home where comfort, connection and peace fill every day.</p>
      <div class="btn-row" data-reveal="up" style="--d:.8s">{btn("Schedule a Tour","contact.html")}{btn("Tour Our Home","our-home.html","line","eye")}</div>
      <div class="trust">
        <span class="avail" data-avail hidden><i></i><span></span></span>
        <span class="chip" data-reveal="up" style="--d:1s">{sicon("shield")}DSHS Licensed</span>
        <span class="chip" data-reveal="up" style="--d:1.1s">{sicon("clock")}24/7 Caregivers</span>
        <span class="chip" data-reveal="up" style="--d:1.2s">{sicon("heart")}Dementia &amp; Mental Health</span>
      </div>
    </div>
    <div class="hero-visual" data-reveal="zoom" style="--d:.2s">
      <span class="arch-line"></span>
      <div class="arch slides" data-slides>{slides}<div class="dots">{dots}</div></div>
      <div class="hero-logo"><img src="assets/img/logo.png" alt="Precious Gift Adult Family Home LLC logo" width="784" height="572"></div>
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
    <div class="fact" data-draw><div class="ico-badge">{icon("clipboard")}</div><b>1:1</b><span>Personalized care plan</span></div>
    <div class="fact" data-draw><div class="ico-badge">{icon("heart")}</div><b><span data-count="100" data-suffix="%">100%</span></b><span>Treated like family</span></div>
  </div>
</div></section>

<section class="section"><div class="wrap feature">
  <div class="f-media" data-reveal="left">
    <div class="frame archy">{img(LIVING, "The bright living room at Precious Gift with power recliners and wide-plank floors")}</div>
    <div class="f-badge" data-reveal="up" data-draw style="--d:.4s"><div class="ico-badge">{icon("home")}</div><div><strong>Welcome home</strong><span>A true home, never an institution</span></div></div>
  </div>
  <div>
    <span class="eyebrow" data-reveal="up">Welcome to Precious Gift</span>
    <h2 data-split>Dedicated, professional care in a <em>warm, respectful</em> home</h2>
    <div class="divider" data-reveal="left"></div>
    <p class="lead" data-reveal="blur">Every resident receives personal attention and reliable support, so families can feel true peace of mind. We value every person in our care and make it our priority to see them thrive each day.</p>
    {checks(["<b>Personalized care plans</b> with 24/7 assistance and compassionate support",
             "<b>Medication management</b> and daily health monitoring",
             "<b>Fresh, balanced meals</b> cooked in our home kitchen",
             "<b>Cleanliness and safety</b> upheld to professional standards in every room"])}
    <div class="btn-row" data-reveal="up">{btn("About Us","about.html")}{btn("Our Services","services.html","line","hands")}</div>
  </div>
</div></section>

{marquee(["Comfort","Dignity","Compassion","Peace of mind","Safety","Family","Respect","Joy"])}

<section class="section tint" style="margin-top:-20px;padding-top:140px"><div class="wrap">
  {sec_head("Care options","Personalized care, <em>tailored to every resident</em>","Explore our range of services designed around the unique needs, routines and preferences of each person in our care.")}
  <div class="grid g3">
    {card("Personalized Care Plans","24/7 assistance and compassionate support with bathing, dressing, grooming and mobility, ensuring comfort and dignity every day.",PERSONAL,"Caregiver helping an elderly woman walk with her walker","hands","services.html#personal",d=0)}
    {card("Health &amp; Medical Support","Our team oversees medication routines and health monitoring to promote wellness and peace of mind for residents and families.",HEALTH,"Healthcare worker checking a woman's blood pressure","steth","services.html#health",d=.1)}
    {card("Rehabilitation &amp; Recovery","Structured support that helps residents regain strength, independence and confidence through attentive, personalized care.",COLOR,"Caregiver assisting an elderly couple with an activity","walker","services.html#rehab",d=.2)}
    {card("Specialized Care Programs","Expert care for people living with dementia, mental health challenges, developmental disabilities or HIV/AIDS.",MEMORY,"Seniors sharing coffee and working on a puzzle together","brain","services.html#specialized",d=0)}
    {card("Meals &amp; Nutrition","Fresh, balanced, home-cooked meals and snacks prepared around tastes, culture and doctor-ordered diets.",KITCHEN,"The spotless kitchen at Precious Gift","utensils","services.html#meals",d=.1)}
    {card("Companionship &amp; Activities","Conversation, music, crafts and quiet company, because every activity is a moment to connect and feel at home.",KNIT,"Caregiver helping two elderly women with knitting","users","services.html#social",d=.2)}
  </div>
  <div class="center" style="margin-top:46px" data-reveal="up">{btn("View All Services","services.html")}</div>
</div></section>

<section class="section wine"><div class="wrap">
  {sec_head("Specialized care","Expertise families <em>can rely on</em>","We maintain the highest standards of professionalism in managing dementia, mental health, HIV care and other personal care needs, with the utmost respect for every individual.")}
  {programs()}
</div></section>

<section class="section"><div class="wrap">
  {sec_head("Our home in pictures","A glimpse into the <em>warm spaces</em> we share","Bright living areas, a family dining room and peaceful bedrooms, all on a quiet street in Centralia.")}
</div>{photo_strip()}<div class="wrap"><div class="center" style="margin-top:40px" data-reveal="up">{btn("Open the Full Gallery","our-home.html","main","eye")}</div></div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Get started","Three simple steps to <em>peace of mind</em>","We guide you through each step and answer every question along the way.")}
  {get_started()}
  <div class="center" style="margin-top:46px" data-reveal="up">{btn("See the Full Process","how-it-works.html","line","compass")}</div>
</div></section>

<section class="section"><div class="wrap">{owner_block()}</div></section>

<section class="section" style="padding-top:0"><div class="wrap">{coverage()}</div></section>

<section class="section"><div class="wrap feature rev">
  <div class="f-media" data-reveal="right">
    <div class="frame archy">{img(RAMP, "The front ramp and blooming dogwood at Precious Gift")}</div>
    <div class="f-badge" data-reveal="up" data-draw style="--d:.4s"><div class="ico-badge">{icon("pin")}</div><div><strong>Centralia, WA</strong><span>{S["addr1"]}, Lewis County</span></div></div>
  </div>
  <div>
    <span class="eyebrow" data-reveal="up">Comfort assured</span>
    <h2 data-split>Amenities that balance <em>comfort and care</em></h2>
    <div class="divider" data-reveal="left"></div>
    <p class="lead" data-reveal="blur">Residents enjoy inviting common areas that encourage relaxation, connection and a genuine sense of home, plus an accessible ramp entrance, a covered patio and a secure, fenced back deck for fresh air on sunny days.</p>
    <div class="btn-row" data-reveal="up" style="margin-top:28px">{btn("Open the Gallery","our-home.html","main","eye")}{btn("Get Directions",S["maps"],"line","pin",ext=True)}</div>
  </div>
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Questions families ask","Quick <em>answers</em>")}
  {faq([("What is an adult family home?","An adult family home (AFH) is a residential house licensed by Washington State DSHS to provide room, board and personal care to a small number of adults. Residents get 24-hour supervision and help with daily living in a family-style setting."),
        ("What kind of care do you specialize in?","Alongside everyday personal care, we support residents living with dementia, mental health conditions, developmental disabilities and HIV/AIDS, as well as people recovering after illness or a hospital stay."),
        ("Do you accept insurance?","Yes. We accept major long-term care insurance, including Regence and Premera, as well as Medicaid waiver programs, VA and Vet-Assist programs and private pay. Call us to confirm your coverage."),
        ("Is someone there at night?","Yes. Caregivers are in the home 24 hours a day, seven days a week.")])}
  <div class="center" style="margin-top:36px" data-reveal="up">{btn("All FAQs","faqs.html","line","chat")}</div>
</div></section>

{cta("Let's find the right care, <em>together</em>","Call, WhatsApp or book a tour. We'll listen first, answer honestly and help you decide what's best for your family.",PATIO,"The covered back patio at Precious Gift")}
'''

# ───────────────────────── ABOUT ─────────────────────────
about = page_hero("About Us","Our story","Where every resident <em>becomes family</em>","Every story begins with a purpose. Ours started with a deep desire to bring comfort, dignity and heartfelt care to those who need it most.",LOUNGE,"The open lounge at Precious Gift") + f'''
<section class="section"><div class="wrap feature">
  <div class="f-media" data-reveal="left"><div class="frame archy">{img(DINING, "The family dining table at Precious Gift")}</div>
    <div class="f-badge" data-reveal="up" data-draw style="--d:.4s"><div class="ico-badge">{icon("heart")}</div><div><strong>Our name</strong><span>How we see every resident</span></div></div></div>
  <div>
    <span class="eyebrow" data-reveal="up">Who we are</span>
    <h2 data-split>A home first, <em>a care provider</em> second</h2>
    <div class="divider" data-reveal="left"></div>
    <p class="lead" data-reveal="blur">At Precious Gift Adult Family Home, every resident becomes family, and every moment is an opportunity to make life feel a little more like home.</p>
    <p data-reveal="blur">We chose our name because that is how we see each person in our care: a precious gift, with a lifetime of stories, skills and relationships. Our home offers a welcoming, supportive setting where quality care and comfort come first, and where each resident's own rhythm is respected, from when they like to wake to what makes them smile.</p>
    <div class="btn-row" data-reveal="up" style="margin-top:24px">{btn("Our Services","services.html")}{btn("Meet Us in Person","contact.html","line","calendar")}</div>
  </div>
</div></section>

<section class="section wine"><div class="wrap">
  {sec_head("What guides us","Our <em>values</em>","Six commitments that shape every shift, every meal and every conversation in our home.")}
  <div class="values">
    <div class="value" data-reveal="up" data-draw><div class="ico-badge">{icon("heart")}</div><h3>Compassion</h3><p>We lead with kindness and patience, especially on the hard days.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.1s"><div class="ico-badge">{icon("award")}</div><h3>Dignity</h3><p>Privacy, choice and respect in every task, from bathing to bedtime.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.2s"><div class="ico-badge">{icon("shield")}</div><h3>Safety</h3><p>Cleanliness and safety upheld with the utmost care, around the clock.</p></div>
    <div class="value" data-reveal="up" data-draw><div class="ico-badge">{icon("users")}</div><h3>Family</h3><p>Families are partners. We keep you informed and welcome you anytime.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.1s"><div class="ico-badge">{icon("sparkle")}</div><h3>Joy</h3><p>Music, laughter, good food and small celebrations make every day worth living.</p></div>
    <div class="value" data-reveal="up" data-draw style="--d:.2s"><div class="ico-badge">{icon("check")}</div><h3>Excellence</h3><p>Professional standards in care, cleanliness and communication, every day.</p></div>
  </div>
</div></section>

<section class="section"><div class="wrap">{owner_block(True)}</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Our promise","What you can <em>count on</em>")}
  <div class="grid g3">
    {card("Our Mission","To provide comfort, dignity and peace of mind through personalized attention and reliable support, in a true home setting.",AB_MISSION,"Two elderly women walking side by side on a path","flag")}
    {card("Our Vision","To be the adult family home in Lewis County that families recommend first, because their loved ones are known, cared for and content.",LAUGH,"Two women laughing together indoors","eye",d=.1)}
    {card("Our Promise to Families","We treat your loved one the way we would want our own parents treated, and we always tell you how they are really doing.",AB_PROMISE,"A man and a woman standing together, smiling","heart",d=.2)}
  </div>
</div></section>
''' + cta("Come and meet us","The best way to know if a home is right is to visit. We'd love to show you around and answer your questions.",FRONT,"Precious Gift Adult Family Home in bloom")

# ───────────────────────── SERVICES ─────────────────────────
def svc(id_, ico, title, intro, items, image, alt, rev=False):
    lis = ''.join(f'<li>{heart_svg()}<span>{t}</span></li>' for t in items)
    return f'''<div class="svc{' rev' if rev else ''}" id="{id_}">
  <div class="f-media" data-reveal="{'right' if rev else 'left'}"><div class="frame">{img(image, alt)}</div></div>
  <div data-draw><div class="ico-badge" data-reveal="zoom">{icon(ico)}</div><h3 data-split>{title}</h3><p data-reveal="blur">{intro}</p><ul data-reveal="up">{lis}</ul></div>
</div>'''

services = page_hero("Care &amp; Services","Care options","Personalized care, <em>tailored to every resident</em>","From 24/7 assistance and medication management to specialized programs for dementia, mental health and HIV/AIDS, all delivered in a warm family home.",COLOR,"Caregiver helping an elderly couple with an activity") + f'''
<section class="section" style="padding-bottom:40px"><div class="wrap">
  {sec_head("Our care","Everything your loved one needs, <em>under one roof</em>","Every resident has a written care plan based on their assessment, preferences and goals. These are the services that plan can include.")}
  {svc("personal","hands","Personalized Care Plans","24/7 assistance and compassionate support to ensure every resident's comfort, dignity and well-being in a safe, home-like environment.",["Bathing and showering","Dressing and grooming","Toileting and incontinence care","Safe transfers and mobility","Oral and skin care","Help with walkers and wheelchairs"],PERSONAL,"Caregiver walking beside an elderly woman with a walker")}
  {svc("health","steth","Health &amp; Medical Support","Our professional team oversees medication routines and health monitoring to promote wellness and peace of mind for residents and their families.",["Medication assistance and administration","Daily medication records","Vital signs and observations","Scheduling medical appointments","Coordination with physicians and pharmacies","Prompt updates to family"],HEALTH,"Healthcare worker checking a woman's blood pressure",True)}
  {svc("rehab","walker","Rehabilitation &amp; Recovery Support","Structured programs that help residents regain strength, independence and confidence through attentive, personalized care.",["Support after a hospital stay","Following therapy exercise plans","Safe mobility and fall prevention","Coordination with home health","Encouraging independence","Tracking progress with families"],COLOR,"Caregiver assisting an elderly couple")}
  {svc("specialized","brain","Specialized Care Programs","Expert care for individuals managing developmental disabilities, dementia, mental health challenges or HIV/AIDS, maintaining the highest standards of professionalism.",["Dementia and memory care","Mental health support","HIV/AIDS management","Developmental disabilities","Calm, consistent routines","Respect for every individual"],MEMORY,"Seniors sharing coffee and working on a puzzle",True)}
  {svc("meals","utensils","Meals &amp; Nutrition","Fresh, balanced meals cooked in our home kitchen and shared at the family table, planned around taste, culture and any special diet ordered by a doctor.",["Three meals a day plus snacks","Special and modified diets","Hydration reminders","Help with eating when needed","Favorite foods and family recipes","Meals shared together"],KITCHEN,"The spotless kitchen at Precious Gift")}
  {svc("social","users","Companionship &amp; Activities","Every activity is a moment to connect and feel at home. We fill the day with conversation, comfort and small joys.",["Music, games and crafts","Gentle exercise and stretching","Conversation and reminiscing","Celebrating birthdays and holidays","Time on the patio and deck","Quiet company when wanted"],KNIT,"Caregiver helping two women knit",True)}
  {svc("home","home","Housekeeping &amp; Laundry","Cleanliness and safety are upheld with the utmost care. Each room is maintained to professional standards for a healthy, comfortable environment.",["Daily cleaning and tidying","Personal laundry","Fresh linens","Clean, safe shared spaces","Fire-safety equipment and clear exits","Supplies kept stocked"],BEDROOM,"A serene bedroom at Precious Gift")}
  {svc("respite","moon","Respite &amp; Comfort Care","Short stays that give family caregivers a rest, and gentle comfort care that focuses on peace and dignity.",["Short-term respite stays","Comfort-focused care","Working alongside hospice teams","Emotional support for families","Flexible, caring presence","Peaceful surroundings"],COMFORT,"A caregiver holding the hand of an elderly person",True)}
</div></section>

<section class="section wine"><div class="wrap">
  {sec_head("At a glance","Looking for <em>personalized care?</em>")}
  {programs()}
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Daily rhythm","A day at <em>Precious Gift</em>","Every resident's day is their own, but here is what a typical day can look like.")}
  <div class="mini-steps">
    {mini("Morning","A gentle wake-up, help getting ready, medications and a warm breakfast.","sun",0)}
    {mini("Midday","Activities, time on the patio or a rest, then a home-cooked lunch together.","tea",.12)}
    {mini("Afternoon","Family visits, music, crafts or quiet time in a favorite recliner.","music",.24)}
    {mini("Evening","Dinner, a calm wind-down routine and caregivers awake through the night.","moon",.36)}
  </div>
</div></section>
''' + cta("Talk with us about your loved one's needs","Every family's situation is different. Tell us yours and we'll explain exactly how we can help.",NURSE,"Nurse smiling with an elderly resident")

# ───────────────────────── HOW IT WORKS ─────────────────────────
def step(n, ico, title, text, image, alt):
    return f'''<div class="step"><div class="dot" data-draw>{icon(ico)}</div>
  <div class="step-card" data-reveal="up"><div><span class="sn">Step {n}</span><h3>{title}</h3><p>{text}</p></div>{img(image, alt)}</div></div>'''

how = page_hero("How It Works","Get started","From first call to <em>feeling at home</em>","Clear steps, with our team beside you at each one. Most families are surprised by how simple we make it.",HANDS,"Two hands holding each other with care") + f'''
<section class="section tint"><div class="wrap">
  {sec_head("In short","Three steps to <em>peace of mind</em>")}
  {get_started()}
</div></section>
<section class="section"><div class="wrap">
  {sec_head("In detail","Six steps to a <em>gentle move</em>","Scroll through each stage to see what happens and how we help.")}
  <div class="timeline"><span class="tl-line"><i></i></span>
    {step("01","phone","Reach out","Call, WhatsApp or send the contact form. Tell us about your loved one, their needs and your timing. We'll answer your questions honestly, including about costs and coverage.",S_CALL,"Person holding a phone ready to call")}
    {step("02","home","Tour the home","Visit in person, see the rooms and shared spaces, meet our caregivers and ask anything. Bring your loved one if possible.",LIVING,"The living room at Precious Gift")}
    {step("03","clipboard","Assessment","We review the DSHS assessment (or help arrange one) and medical information to understand exactly what support is needed.",S_ASSESS,"A caregiver reviewing notes with a resident")}
    {step("04","file","Care plan &amp; paperwork","Together we write a personalized care plan, review our Disclosure of Charges and complete the admission agreement.",S_SIGN,"Signing paperwork at a table")}
    {step("05","key","Move-in day","We prepare the room, welcome your loved one warmly and help arrange familiar belongings so it feels like home from day one.",BEDROOM,"A prepared bedroom at Precious Gift")}
    {step("06","heart","Support &amp; settling","We check in with you often during the first weeks and adjust the care plan as we get to know your loved one better.",LAUGH,"Two women laughing together")}
  </div>
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Be prepared","What to <em>bring</em> on move-in day")}
  <div class="grid g3">
    {mini("Documents","ID, insurance cards, Medicare/Medicaid cards, POA or guardianship papers and advance directives.","file",0)}
    {mini("Health information","Current medication list, doctor contacts, recent medical records and any equipment.","steth",.1)}
    {mini("Personal touches","Favorite clothes, photos, a familiar blanket and anything that brings comfort.","heart",.2)}
  </div>
</div></section>
''' + cta("Ready for step one?","Call or message us today. No pressure, just an honest conversation about what your family needs.",RAMP,"The welcoming front entrance at Precious Gift")

# ───────────────────────── OUR HOME (gallery) ─────────────────────────
def gallery_html():
    return '<div class="ggrid">' + ''.join(
        f'''<figure class="g-item" tabindex="0" role="button" aria-label="Open photo: {html.escape(t)}" data-caption="{html.escape(t)} &mdash; {html.escape(c)}" data-reveal="up" style="--d:{(i%3)*0.1:.2f}s">
  <div class="g-img">{img(p, t + ". " + c)}<span class="zoom">{sicon("expand")}</span><span class="g-n">{i+1:02d}</span></div>
  <figcaption><b>{t}</b><span>{c}</span></figcaption></figure>'''
        for i, (p, t, c) in enumerate(home_photos())) + '</div>'

ourhome = page_hero("Our Home","Our home in pictures","A glimpse into the <em>warm spaces</em> we share","A beautifully kept single-story home on Bengal Court in Centralia, where every room is designed for comfort, safety and connection. Tap any photo to see it larger.",FRONT,"Precious Gift Adult Family Home in bloom") + f'''
<section class="section"><div class="wrap">
  {sec_head("Gallery","Comfort in <em>every corner</em>","From the garden at the front door to the fenced deck out back, take a room-by-room tour.")}
  {gallery_html()}
</div></section>

<section class="section tint"><div class="wrap">
  {sec_head("Inside the home","Designed around <em>safety and ease</em>")}
  <div class="grid g4">
    {mini("Single-level living","Everything on one floor with a ramp entrance, so moving around is easy and safe.","home",0)}
    {mini("Safety first","Marked exits, fire extinguishers and supervision that keeps residents secure 24/7.","shield",.1)}
    {mini("Family kitchen","Fresh, balanced meals cooked daily and shared at the dining table.","utensils",.2)}
    {mini("Outdoor spaces","A covered patio, fenced deck and lush lawn for fresh air on good days.","leaf",.3)}
  </div>
</div></section>

<section class="section"><div class="wrap">
  {sec_head("Find us","Where we <em>are</em>",f"{S['addr1']}, {S['addr2']}. Tours are by appointment, so please call ahead and we'll have the door open for you.")}
  <div class="map" data-reveal="zoom"><iframe title="Map of Precious Gift Adult Family Home, 710 Bengal Ct, Centralia WA" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{S['embed']}"></iframe></div>
  <div class="center" style="margin-top:30px" data-reveal="up">{btn("Get Directions",S["maps"],"main","pin",ext=True)}</div>
</div></section>
''' + cta("See it in person","Photos only tell part of the story. Visit, meet our caregivers and feel the atmosphere for yourself.",PATIO,"The covered back patio at Precious Gift")

# ───────────────────────── PAYMENT ─────────────────────────
def pay(title, text, image, alt, ico, d=0):
    return f'''<article class="pay" data-reveal="up" data-draw style="--d:{d:.2f}s">{img(image, alt)}<div class="pay-body"><div class="ico-badge">{icon(ico)}</div><h3>{title}</h3><p>{text}</p></div></article>'''

payment = page_hero("Payment &amp; Admissions","Insurance &amp; payment","Care that your <em>insurance can cover</em>","We accept major long-term care insurance, VA and Vet-Assist programs, private pay and more, serving Centralia and all of Washington.",PAY_HERO,"Two people going over documents at a table") + f'''
<section class="section"><div class="wrap">
  {sec_head("Ways to pay","Coverage we <em>accept</em>","Call us with your plan details and we'll confirm your coverage and walk you through the next steps.")}
  <div class="grid g2">
    {pay("Long-Term Care Insurance","We accept major long-term care insurance, including Regence and Premera. We provide the documentation your insurer needs.",P_LTC,"Two women reviewing paperwork","shield")}
    {pay("Medicaid Waiver Programs","For people who qualify, Washington's Medicaid home and community-based waiver programs can help pay for care in an adult family home. DSHS completes an assessment to determine eligibility.",P_MEDICAID,"A person filling out paperwork","coins",.1)}
    {pay("VA &amp; Vet-Assist Programs","Eligible veterans and surviving spouses may receive VA benefits such as Aid and Attendance to help cover the cost of care.",P_VA,"A man holding an American flag","flag")}
    {pay("Private Pay","Families can pay the monthly rate directly. Our Disclosure of Charges lists exactly what is included.",P_PRIVATE,"An advisor showing a document to a client","file",.1)}
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">{coverage()}</div></section>

<section class="section tint"><div class="wrap feature">
  <div>
    <span class="eyebrow" data-reveal="up">Admissions</span>
    <h2 data-split>What we need to <em>get started</em></h2>
    <div class="divider" data-reveal="left"></div>
    {checks(["A recent DSHS assessment, or help arranging one","Physician orders and a current medication list","Insurance, Medicare and Medicaid information","Power of attorney or guardianship papers, if any","A signed admission agreement and care plan"])}
    <div class="btn-row" data-reveal="up">{btn("See the Steps","how-it-works.html")}{btn("Ask a Question","contact.html","line","chat")}</div>
  </div>
  <div class="f-media" data-reveal="right"><div class="frame archy">{img(S_SIGN, "Signing admission paperwork at a table")}</div></div>
</div></section>
<section class="section" style="padding-bottom:0"><div class="wrap">{hint("Ask for our Disclosure of Charges","Every Washington adult family home must give families a Disclosure of Charges (DSHS form 15-449) listing rates, services and policies. Call or email and we'll send ours.")}</div></section>
''' + cta("Let's talk about coverage","Costs depend on care needs and coverage. Call us for a straightforward conversation about rates and insurance.",DINING,"The family dining table at Precious Gift")

PAGES_A = [
 ('index.html','Precious Gift Adult Family Home LLC | Centralia, WA','Precious Gift Adult Family Home LLC in Centralia, WA: 24/7 personalized care, medication management, dementia, mental health and HIV/AIDS care in a warm, licensed family home.',home),
 ('about.html','About Us','The story, values and people behind Precious Gift Adult Family Home LLC in Centralia, WA.',about),
 ('services.html','Care & Services','Personalized care plans, health and medical support, rehabilitation, dementia, mental health, HIV/AIDS and developmental disability care at Precious Gift in Centralia, WA.',services),
 ('how-it-works.html','How It Works','How to get started at Precious Gift Adult Family Home in Centralia, WA: assessment, care plan, move-in and settling.',how),
 ('our-home.html','Our Home','Photo gallery of Precious Gift Adult Family Home at 710 Bengal Ct, Centralia, WA: living room, dining, kitchen, bedrooms, patio and gardens.',ourhome),
 ('payment.html','Payment & Admissions','Long-term care insurance (Regence, Premera), Medicaid waiver programs, VA and Vet-Assist and private pay at Precious Gift in Centralia, WA.',payment),
]
