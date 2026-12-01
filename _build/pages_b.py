from lib import *
from pages_a import (HOME1, HOME2, S_CALL, MEMORY, NURSE, LAUGH, COUPLE, KNIT, HANDS, PERSONAL, FRONT, RAMP, LIVING, LOUNGE, DINING, KITCHEN, BEDROOM, PATIO, DECK)

FAQ_HERO='1581579438930-a0269719fde7'; RES_HERO='1782248411973-c7b0ed450f5a'
A_AFH='1658632302217-984d432b4d38'; A_CHOOSE='1603796846097-bee99e4a601f'; A_PAY='1521791055366-0d553872125f'
A_DEM='1580869318757-a6c605b061ed'; A_MEDS='1584308666744-24d5c474f2ae'; A_MOVE='1761839257513-a921710a4291'
CAR_HERO='1765896387387-0538bc9f997e'; C_WHY1='1543333995-a78aea2eee50'; C_WHY2='1773227060484-41de85f93a08'; C_WHY3='1773227059522-acc3ae46abdc'
CONTACT_HERO='1773227054096-2857c73ef2da'

GUIDES = [
 ('guide-what-is-an-adult-family-home.html','What is an adult family home?','How adult family homes work in Washington, who they serve and how they compare with assisted living and nursing homes.',A_AFH,'Two people talking in a comfortable living room','home','5 min'),
 ('guide-choosing-an-adult-family-home.html','How to choose an adult family home','A practical checklist: what to look for on a tour, what to ask, and what to check before you decide.',A_CHOOSE,'A person writing notes on paper','clipboard','6 min'),
 ('guide-paying-for-care-in-washington.html','Paying for care in Washington','Medicaid, private pay, long-term care insurance, VA benefits and WA Cares, explained in plain language.',A_PAY,'A person writing on a paper form','coins','6 min'),
 ('guide-supporting-a-loved-one-with-dementia.html','Supporting a loved one with dementia','Everyday communication tips and why a calm, predictable routine helps people living with memory loss.',A_DEM,'Three pairs of hands held together in support','brain','5 min'),
 ('guide-medication-safety.html','Medication safety for older adults','Simple habits that prevent the most common medication mistakes, at home or in care.',A_MEDS,'A blister pack of medication','pill','4 min'),
 ('guide-making-the-move.html','Making the move: the first 30 days','How to help a parent or spouse settle into a new home, and what families can expect in the first month.',A_MOVE,'Two women admiring flowers in a garden','heart','5 min'),
]

# ───────────────────────── RESOURCES ─────────────────────────
gcards = ''.join(card(t, d, im, alt, ic, slug, 'Read guide', tag=mins + ' read', d=(i % 3) * 0.1) for i, (slug, t, d, im, alt, ic, mins) in enumerate(GUIDES))
links = [
 ("DSHS Adult Family Home Locator","Look up any licensed adult family home in Washington, including inspection reports.","https://fortress.wa.gov/dshs/adsaapps/lookup/AFHAdvLookup.aspx","search"),
 ("Long-Term Care Ombuds","Free, confidential advocacy for residents: 1-800-562-6028.","https://www.waombudsman.org/","shield"),
 ("WA Cares Fund","Washington's long-term care benefit: 844-CARE4WA (844-227-3492).","https://wacaresfund.wa.gov/","heart"),
 ("Washington Connection","Apply online for Washington Medicaid and other benefits.","https://www.washingtonconnection.org/","file"),
 ("Alzheimer's Association","24/7 helpline for dementia questions: 1-800-272-3900.","https://www.alz.org/","brain"),
 ("Lewis County Area Agency on Aging","Local help for older adults and family caregivers through Lewis-Mason-Thurston AAA.","https://www.lmtaaa.org/","compass"),
]
lcards = ''.join(f'<a class="c-card" href="{u}" target="_blank" rel="noopener" data-reveal="up" data-draw style="--d:{(i%2)*0.1:.2f}s"><div class="ico-badge">{icon(ic)}</div><div><small>External resource</small><b>{t}</b><p>{d}</p></div></a>' for i, (t, d, u, ic) in enumerate(links))

resources = page_hero("Guides &amp; Articles","Resources for families","Guides to help you <em>decide with confidence</em>","Plain-language articles about adult family homes, paying for care, dementia and medication safety in Washington State.",RES_HERO,"Family members reading together") + f'''
<section class="section"><div class="wrap">
  {sec_head("Our guides","Read, learn, <em>ask us anything</em>")}
  <div class="grid g3">{gcards}</div>
</div></section>
<section class="section tint"><div class="wrap">
  {sec_head("Helpful links","Trusted <em>Washington resources</em>","Official agencies and organizations that support older adults and their families.")}
  <div class="grid g2">{lcards}</div>
</div></section>
''' + cta("Still have questions?","Our guides cover the basics, but every family is different. Call us and we'll talk it through.",NURSE,"Nurse smiling with an elderly resident")

# ───────────────────────── FAQS ─────────────────────────
FAQ_GROUPS = [
 ("About our home", [
  ("What is an adult family home?","An adult family home (AFH) is a residential home licensed by Washington State DSHS to provide room, board, personal care and supervision to a small number of adults. It offers the safety of professional care with the feel of a real home."),
  ("Where are you located?",f"We are at {S['addr1']}, {S['addr2']}, in a quiet residential neighborhood in Lewis County. We welcome residents and families from Centralia, Chehalis, Napavine, Winlock, Rochester, Tenino and across Lewis and Thurston counties."),
  ("Did your website address change?",f"Yes. Our official website is now {S['domain']}. We no longer use {OLD_DOMAIN}, so please update any saved links or bookmarks. Our phone number, (253) 217-8789, and our address have not changed."),
  ("How many residents live in the home?","Adult family homes in Washington care for a small number of residents, which means more personal attention for each person. Call us for current room availability."),
  ("What is the home like?","A bright, single-story home with a ramp entrance, open living and dining areas, a spotless kitchen, peaceful bedrooms, a covered patio and a fenced back deck. See Our Home for photos."),
  ("Are you licensed?","Yes. Precious Gift is licensed by the Washington State Department of Social and Health Services (DSHS) as an adult family home. You can look up any licensed home, including ours, on the DSHS Adult Family Home Locator.")]),
 ("Care &amp; daily life", [
  ("What kind of care do you provide?","Personal care (bathing, dressing, toileting, mobility), medication management, home-cooked meals, memory support, health coordination, housekeeping, laundry and companionship. See Our Services for details."),
  ("Is a caregiver there overnight?","Yes. Caregivers are in the home 24 hours a day, seven days a week."),
  ("Do you care for people with dementia?","Yes. We support residents living with memory loss through calm routines, gentle reminders and patient redirection. Talk with us about your loved one's specific needs."),
  ("What specialized care do you offer?","Our specialized care programs support adults living with dementia, mental health conditions, developmental disabilities and HIV/AIDS, as well as residents recovering after illness or a hospital stay."),
  ("Can you handle special diets?","Yes. Meals are cooked in the home and planned around preferences and doctor-ordered diets such as diabetic, low-sodium or soft foods."),
  ("How do you work with doctors and hospice?","We coordinate with physicians, pharmacies, home health and hospice teams, and we keep families informed about changes.")]),
 ("Costs &amp; admission", [
  ("How much does it cost?","Rates depend on the level of care your loved one needs. Call us for a clear explanation, and ask for our Disclosure of Charges (DSHS form 15-449), which lists our rates and services."),
  ("What insurance do you accept?","We accept major long-term care insurance, including Regence and Premera, as well as Medicaid waiver programs, VA and Vet-Assist programs and private pay. Call us and we will confirm your coverage."),
  ("How quickly can someone move in?","It depends on availability and paperwork, but we move as quickly as safely possible. Call us to discuss your timeline."),
  ("What do we need for admission?","Usually a DSHS assessment, physician orders, a medication list, insurance information and any power of attorney or guardianship documents. See How It Works.")]),
 ("Visiting &amp; family", [
  ("Can we visit?","Yes. Family and friends are always welcome. We simply ask that visits respect the routines and privacy of other residents."),
  ("Can my loved one bring their own things?","Absolutely. Photos, a favorite chair, bedding and keepsakes help a new room feel like home."),
  ("How will we know how our loved one is doing?","We keep families updated, call promptly about any change in health, and are always happy to talk when you call.")]),
]
faq_html = ''.join(f'<div class="faq-group"><h3 data-split>{g}</h3>{faq(items)}</div>' for g, items in FAQ_GROUPS)
faqs = page_hero("FAQs","Frequently asked questions","Answers to the questions <em>families ask most</em>","Can't find what you need? Call us at " + S['phone'] + " and we'll answer personally.",FAQ_HERO,"A caregiver talking with an elderly woman") + f'''
<section class="section"><div class="wrap">{faq_html}</div></section>
''' + cta("Ask us directly","There's no such thing as a silly question when it comes to the care of someone you love.",COUPLE,"An elderly couple smiling together")

# ───────────────────────── CAREERS ─────────────────────────
careers = page_hero("Careers","Join our team","Do work that <em>truly matters</em>","We are always glad to hear from kind, reliable caregivers who want to make a real difference in Centralia.",CAR_HERO,"Nurse smiling with an elderly patient") + f'''
<section class="section"><div class="wrap">
  {sec_head("Why work with us","A small team with a <em>big heart</em>")}
  <div class="grid g3">
    {tile("Meaningful work","Build real relationships with residents and see the difference you make every shift.",C_WHY1,"Caregiver walking beside a woman in a wheelchair","heart",0)}
    {tile("Supportive team","Work alongside an owner who is in the home and a team that has your back.",C_WHY3,"Three women talking warmly indoors","users",.1)}
    {tile("Room to grow","Training and support to grow your skills and your career in caregiving.",C_WHY2,"An elderly woman dancing with a caregiver","award",.2)}
  </div>
</div></section>
<section class="section tint"><div class="wrap feature">
  <div>
    <span class="eyebrow" data-reveal="up">What we look for</span>
    <h2 data-split>Caregivers who lead with <em>kindness</em></h2>
    <div class="divider" data-reveal="left"></div>
    {checks(["Compassion, patience and respect for older adults","Reliability and good communication","Washington State caregiver credentials, such as HCA certification, NAC or the required DSHS training","CPR and First Aid, or willingness to obtain them","Ability to pass a DSHS background check"])}
    <div class="btn-row" data-reveal="up">{btn("Email Your Resume","mailto:"+S["email"]+"?subject=Caregiver%20application","main","mail")}{btn("Call Us","tel:"+S["tel"],"line","phone")}</div>
  </div>
  <div class="f-media" data-reveal="right"><div class="frame archy">{img(KNIT, "Caregiver helping two women with knitting")}</div></div>
</div></section>
''' + cta("Ready to apply?","Send your resume to " + S['email'] + " or call us. We'd love to meet you.",LAUGH,"Two women laughing together")

# ───────────────────────── CONTACT ─────────────────────────
contact = page_hero("Contact","Contact &amp; tours","We'd love to <em>hear from you</em>","Call, WhatsApp, email or send the form below to book a tour. We will get back to you as soon as we can.",RAMP,"The welcoming front entrance of Precious Gift") + f'''
<section class="section"><div class="wrap contact-grid">
  <div>
    <span class="eyebrow" data-reveal="up">Get in touch</span>
    <h2 data-split style="margin:14px 0 18px">Talk to a <em>real person</em></h2>
    <span class="avail" data-avail hidden style="margin-bottom:22px"><i></i><span></span></span>
    <div class="c-cards">
      <a class="c-card" href="tel:{S['tel']}" data-reveal="up" data-draw><div class="ico-badge">{icon("phone")}</div><div><small>Call</small><b>{S['phone']}</b><p>The quickest way to reach us</p></div></a>
      <a class="c-card" href="{S['wa']}" target="_blank" rel="noopener" data-reveal="up" data-draw style="--d:.08s"><div class="ico-badge wa">{WA_SVG}</div><div><small>WhatsApp</small><b>{S['phone']}</b><p>Message us anytime</p></div></a>
      <a class="c-card" href="mailto:{S['email']}" data-reveal="up" data-draw style="--d:.16s"><div class="ico-badge">{icon("mail")}</div><div><small>Email</small><b>{S['email']}</b><p>For documents and detailed questions</p></div></a>
      <a class="c-card" href="{S['maps']}" target="_blank" rel="noopener" data-reveal="up" data-draw style="--d:.24s"><div class="ico-badge">{icon("pin")}</div><div><small>Visit</small><b>{S['addr1']}</b><p>{S['addr2']} &middot; Tours by appointment</p></div></a>
    </div>
  </div>
  <form class="form" id="tour-form" novalidate data-reveal="up">
    <h3>Request a tour</h3>
    <p>Tell us a little about your situation and when you'd like to visit.</p>
    <div class="fgrid">
      <div class="field"><label for="f-name">Your name *</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
      <div class="field"><label for="f-who">I'm inquiring for</label><select id="f-who" name="who"><option value="">Choose one</option><option>A parent</option><option>A spouse or partner</option><option>Myself</option><option>A client (professional)</option><option>Someone else</option></select></div>
      <div class="field"><label for="f-int">Care interest</label><select id="f-int" name="interest"><option value="">Choose one</option><option>Long-term care</option><option>Memory support</option><option>Respite stay</option><option>Comfort / hospice care</option><option>Not sure yet</option></select></div>
      <div class="field"><label for="f-when">Preferred tour time</label><input id="f-when" name="when" placeholder="e.g. weekday afternoons"></div>
      <div class="field full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Anything we should know?"></textarea></div>
      <input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
    </div>
    <button class="btn btn-main" type="submit"><span>Send Request</span>{sicon("arrow")}</button>
    <p class="form-ok" role="status"></p>
  </form>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="areas" data-reveal="up"><h3>Proudly serving families across <em>Lewis County</em></h3>
    <div class="area-list">{''.join(f'<span>{sicon("pin")}{a}</span>' for a in AREAS)}</div></div>
  <div class="map" data-reveal="zoom"><iframe title="Map of Precious Gift Adult Family Home, 710 Bengal Ct, Centralia WA" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{S['embed']}"></iframe></div>
</div></section>
'''

# ───────────────────────── GUIDES ─────────────────────────
ARTICLES = {
'guide-what-is-an-adult-family-home.html': '''
<p class="lead">If you are just starting to look at care options for a parent or spouse, the term "adult family home" may be new. Here is what it means in Washington State and how it compares with other choices.</p>
<h2>The basics</h2>
<p>An adult family home (AFH) is a regular residential house that is licensed by the Washington State Department of Social and Health Services (DSHS) to care for a small number of adults who are not related to the provider. Most homes are licensed for six residents or fewer, and some are approved for up to eight.</p>
<p>Residents receive a room, meals, laundry, supervision and help with daily activities such as bathing, dressing, toileting, eating and taking medications. Caregivers are present 24 hours a day.</p>
<h2>Who lives in an adult family home?</h2>
<ul><li>Older adults who can no longer live safely alone</li><li>People living with dementia or memory loss</li><li>Adults recovering from a hospital stay or stroke</li><li>People with chronic conditions who need daily help</li><li>Adults with developmental or mental health needs, in homes trained to support them</li></ul>
<h2>How it compares</h2>
<h3>Assisted living</h3>
<p>Assisted living facilities are usually much larger, with dozens or hundreds of residents and staff who rotate across many people. An adult family home offers a far smaller group and a more personal routine.</p>
<h3>Nursing homes</h3>
<p>Nursing homes provide round-the-clock skilled nursing in a clinical setting. Many people who do not need daily skilled nursing find an adult family home more comfortable, and it is often less costly.</p>
<h2>How homes are regulated</h2>
<p>DSHS licenses and inspects adult family homes. Providers and caregivers must complete required training and background checks, and every home must give families a Disclosure of Charges that lists its rates and services. You can look up any home's license and inspection history on the DSHS Adult Family Home Locator.</p>
''',
'guide-choosing-an-adult-family-home.html': '''
<p class="lead">Every adult family home is different. A good fit depends on your loved one's needs, personality and the feeling you get when you walk through the door. Use this checklist on every tour.</p>
<h2>Before you visit</h2>
<ul><li>Write down your loved one's care needs, medications, diet and daily routine.</li><li>Look up the home on the DSHS Adult Family Home Locator and read recent inspection reports.</li><li>Decide what matters most: location, cost, specialty care, language or culture.</li></ul>
<h2>What to look for on a tour</h2>
<ul><li><b>Atmosphere:</b> Does the home feel calm, clean and welcoming? Do residents look comfortable?</li><li><b>Caregivers:</b> Are they patient and kind? Do they speak to residents with respect?</li><li><b>Safety:</b> Look for grab bars, clear walkways, good lighting and accessible bathrooms.</li><li><b>Food:</b> Ask to see a menu. Are meals cooked in the home?</li><li><b>Rooms:</b> Is there space for personal belongings and furniture?</li></ul>
<h2>Questions to ask</h2>
<ol><li>How many residents live here, and how many caregivers work each shift?</li><li>Is a caregiver awake overnight?</li><li>What training do your caregivers have?</li><li>How do you handle medications and medical appointments?</li><li>How do you keep families informed?</li><li>Can I see your Disclosure of Charges (DSHS form 15-449)?</li><li>Do you accept Medicaid, and if so, is a Medicaid room available?</li><li>What happens if care needs increase?</li></ol>
<h2>Trust your instincts</h2>
<p>After the tour, ask yourself whether you could picture your loved one there, and whether the people you met are people you would trust. Visiting more than once, at different times of day, is always a good idea.</p>
''',
'guide-paying-for-care-in-washington.html': '''
<p class="lead">Paying for long-term care can feel overwhelming. Most families use one or a combination of the options below. Always ask a home which ones it accepts.</p>
<h2>Washington Medicaid</h2>
<p>Washington's Medicaid long-term care programs, often called COPES, can pay for care in an adult family home for people who meet medical and financial requirements. DSHS completes a care assessment, and the person's income and assets are reviewed. Applications can be made through Washington Connection or your local Home and Community Services office.</p>
<h2>Private pay</h2>
<p>Many residents pay privately using savings, retirement income, pensions or the proceeds from selling a home. Some families start with private pay and transition to Medicaid later, so it is important to ask whether a home will keep a resident who changes to Medicaid.</p>
<h2>Long-term care insurance</h2>
<p>If your loved one has a long-term care insurance policy, check whether it covers adult family homes, what the daily benefit is, and whether there is a waiting period before benefits begin.</p>
<h2>Veterans' benefits</h2>
<p>Wartime veterans and their surviving spouses may qualify for the VA pension with Aid and Attendance, which can help pay for care. A county veterans service officer can help with the application at no cost.</p>
<h2>WA Cares Fund</h2>
<p>WA Cares is Washington's long-term care insurance program, funded through payroll contributions. Benefits become available from July 2026 to eligible people who have contributed and need help with daily activities. Visit wacaresfund.wa.gov to check eligibility.</p>
<h2>The Disclosure of Charges</h2>
<p>Every licensed adult family home must provide a Disclosure of Charges (DSHS form 15-449) that lists its rates, what is included and its Medicaid policy. Ask for it early so there are no surprises.</p>
''',
'guide-supporting-a-loved-one-with-dementia.html': '''
<p class="lead">Dementia changes how a person understands the world, but it does not change their need for comfort, respect and connection. Small changes in how we communicate can make every day easier.</p>
<h2>Communicating with care</h2>
<ul><li>Approach from the front, make eye contact and say your name.</li><li>Use short, simple sentences and ask one question at a time.</li><li>Give choices between two things rather than open questions.</li><li>Listen to the feeling behind the words, not just the words.</li><li>Avoid arguing or correcting. Gently redirect instead.</li></ul>
<h2>Why routine matters</h2>
<p>A predictable rhythm of waking, meals, activities and rest reduces confusion and anxiety. Familiar faces, familiar objects and a calm environment help a person feel safe. This is one reason the smaller setting of an adult family home can suit people living with dementia so well.</p>
<h2>Understanding difficult moments</h2>
<p>Agitation, wandering or repeated questions are often a way of communicating a need: hunger, pain, boredom, needing the toilet, or feeling lost. Look for the cause and respond to the need with reassurance.</p>
<h2>Caring for yourself</h2>
<p>Caring for someone with dementia is demanding. Respite care, support groups and the Alzheimer's Association 24/7 helpline (1-800-272-3900) can help family caregivers rest and recharge.</p>
''',
'guide-medication-safety.html': '''
<p class="lead">Older adults often take several medications, which raises the risk of missed doses, double doses and harmful interactions. These habits help keep everyone safe.</p>
<h2>Keep one up-to-date list</h2>
<p>Write down every medication, including vitamins, supplements and over-the-counter products, with the dose, time and reason for each. Bring the list to every appointment.</p>
<h2>Use one pharmacy</h2>
<p>When all prescriptions are filled in one place, the pharmacist can check for interactions and duplicates.</p>
<h2>Organize doses</h2>
<ul><li>Use a weekly pill organizer or pharmacy blister packs.</li><li>Set reminders for each dose time.</li><li>Never crush or split pills without checking with a pharmacist first.</li></ul>
<h2>Watch for side effects</h2>
<p>New dizziness, confusion, falls, sleepiness or changes in appetite can be medication side effects. Report them to the doctor promptly.</p>
<h2>Review regularly</h2>
<p>Ask the doctor or pharmacist to review all medications at least once a year, or whenever a new one is added. Sometimes medications can be reduced or stopped safely.</p>
<h2>How we help</h2>
<p>At Precious Gift, medications are given as prescribed, recorded every day, and coordinated with pharmacies and physicians, so families have one less thing to worry about.</p>
''',
'guide-making-the-move.html': '''
<p class="lead">Moving into a new home is a big change for anyone. With preparation and patience, most people settle in well within the first few weeks.</p>
<h2>Before move-in day</h2>
<ul><li>Talk honestly and positively about the move, focusing on safety and companionship.</li><li>Choose familiar belongings: photos, a favorite blanket, a chair, a clock, music.</li><li>Label clothing and share routines, likes and dislikes with the caregivers.</li></ul>
<h2>On the day</h2>
<p>Plan to arrive at a calm time of day. Help arrange the room so it feels familiar, stay for a meal if you can, and keep the goodbye warm and simple.</p>
<h2>The first two weeks</h2>
<p>Some sadness, confusion or frustration is normal. Visit often but keep visits relaxed, and let the caregivers know about anything that seems to upset or comfort your loved one.</p>
<h2>The first month</h2>
<p>By now routines usually feel more familiar. Meet with the provider to review how things are going and adjust the care plan if needed.</p>
<h2>Take care of yourself</h2>
<p>Many family members feel guilt or grief after a move. It helps to remember that choosing safe, loving care is an act of love, not a step away from it.</p>
''',
}

def guide_page(i):
    slug, title, desc, image, alt, ic, mins = GUIDES[i]
    rel = [g for j, g in enumerate(GUIDES) if j != i][:3] if i == 0 else [GUIDES[(i + k) % len(GUIDES)] for k in (1, 2, 3)]
    relc = ''.join(card(t, d, im, a, c, s, 'Read guide', tag=m + ' read', d=k * 0.1) for k, (s, t, d, im, a, c, m) in enumerate(rel))
    hero = page_hero("Guides", "Family guide", title, desc, image, alt).replace(
        '</p>\n</div>', f'</p>\n  <div class="art-meta" data-reveal="up" style="--d:.6s"><span>{sicon("clock")}{mins} read</span><span>{sicon("pin")}Washington State</span></div>\n</div>', 1)
    body = ARTICLES[slug]
    body = re.sub(r'<(h2|p|ul|ol|h3)\b', r'<\1 data-reveal="up"', body)
    return hero + f'''
<section class="section"><div class="wrap"><article class="article">{body}
  <div style="margin-top:40px">{hint("Questions about your situation?", "Call Precious Gift at " + S["phone"] + ". We are happy to help, even if you are just starting to explore options.")}</div>
</article></div></section>
<section class="section tint related"><div class="wrap">{sec_head("Keep reading","More <em>guides</em>")}<div class="grid g3">{relc}</div></div></section>
'''

PAGES_B = [
 ('resources.html','Guides & Resources','Guides for families about adult family homes, paying for care, dementia and medication safety in Washington State.',resources),
 ('faqs.html','FAQs','Answers to common questions about Precious Gift Adult Family Home in Centralia, WA: care, cost, visiting and moving in.',faqs),
 ('careers.html','Careers','Caregiver jobs at Precious Gift Adult Family Home in Centralia, Washington.',careers),
 ('contact.html','Contact & Tours','Call or WhatsApp (253) 217-8789, or email Precious Gift to book a tour of our adult family home at 710 Bengal Ct, Centralia, WA.',contact),
] + [(g[0], g[1], g[2], guide_page(i)) for i, g in enumerate(GUIDES)]
