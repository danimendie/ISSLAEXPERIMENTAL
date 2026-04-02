"""
Patch page-specific content with data-i18n attributes.
"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))

def patch(fname, subs):
    path = os.path.join(BASE, fname)
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    for old, new in subs:
        if old in html:
            html = html.replace(old, new, 1)
        else:
            print(f'  WARN not found in {fname}: {old[:60]!r}')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'OK: {fname}')


# ================================================================
# contact.html — add missing 2nd disclaimer + page content i18n
# ================================================================
contact_subs = [
    # Missing 2nd disclaimer (not added before)
    ('<p class="footer-disclaimer" data-i18n="footer.disclaimer1">Intelligence services provided do not constitute legal, regulatory, or compliance counsel.</p>\n      </div>',
     '<p class="footer-disclaimer" data-i18n="footer.disclaimer1">Intelligence services provided do not constitute legal, regulatory, or compliance counsel.</p>\n        <p class="footer-disclaimer" data-i18n="footer.disclaimer2">ISSLA Risk is a corporate intelligence consulting and advisory firm. We do not operate as a licensed private investigation agency.</p>\n      </div>'),
    # Page hero
    ('<p class="page-hero-eyebrow">Begin an Engagement</p>',
     '<p class="page-hero-eyebrow" data-i18n="contact.hero.eyebrow">Begin an Engagement</p>'),
    ('<h1 class="page-hero-title">Request a Confidential Briefing</h1>',
     '<h1 class="page-hero-title" data-i18n="contact.hero.title">Request a Confidential Briefing</h1>'),
    ('<p class="page-hero-sub">All engagements are conducted under our published Code of Ethics. First conversations are always confidential — no commitment required.</p>',
     '<p class="page-hero-sub" data-i18n="contact.hero.sub">All engagements are conducted under our published Code of Ethics. First conversations are always confidential — no commitment required.</p>'),
    # Info title
    ('<h2 class="contact-info-title">Get in Touch</h2>',
     '<h2 class="contact-info-title" data-i18n="contact.info.title">Get in Touch</h2>'),
    # Availability
    ('<p class="contact-detail-label">Availability</p>',
     '<p class="contact-detail-label" data-i18n="contact.avail.label">Availability</p>'),
    ('<p class="contact-detail-value">Monday – Friday<br>Response within 24 business hours</p>',
     '<p class="contact-detail-value" data-i18n-html="contact.avail.val">Monday – Friday<br>Response within 24 business hours</p>'),
    # Ethics block
    ('<p class="contact-ethics-title">How We Handle Your Information</p>',
     '<p class="contact-ethics-title" data-i18n="contact.ethics.title">How We Handle Your Information</p>'),
    ('<p class="contact-ethics-text">Every contact made to ISSLA Risk is protected under our Code of Ethics and handled with the same discretion we apply to our intelligence work. We do not share client information with third parties, do not disclose inquiry subjects, and do not retain personal data beyond the scope of the engagement.</p>',
     '<p class="contact-ethics-text" data-i18n="contact.ethics.text">Every contact made to ISSLA Risk is protected under our Code of Ethics and handled with the same discretion we apply to our intelligence work. We do not share client information with third parties, do not disclose inquiry subjects, and do not retain personal data beyond the scope of the engagement.</p>'),
    # Form title
    ('<h2 class="contact-form-title">Send an Inquiry</h2>',
     '<h2 class="contact-form-title" data-i18n="contact.form.title">Send an Inquiry</h2>'),
    # Form labels
    ('<label class="form-label" for="full-name">Full Name <span style="color:var(--gold)">*</span></label>',
     '<label class="form-label" for="full-name" data-i18n-html="contact.form.name.label">Full Name <span style="color:var(--gold)">*</span></label>'),
    ('<input class="form-input" type="text" id="full-name" name="full-name" placeholder="Your full name" required />',
     '<input class="form-input" type="text" id="full-name" name="full-name" placeholder="Your full name" data-i18n-ph="contact.form.name.ph" required />'),
    ('<label class="form-label" for="organization">Organization <span style="color:var(--gold)">*</span></label>',
     '<label class="form-label" for="organization" data-i18n-html="contact.form.org.label">Organization <span style="color:var(--gold)">*</span></label>'),
    ('<input class="form-input" type="text" id="organization" name="organization" placeholder="Company or firm name" required />',
     '<input class="form-input" type="text" id="organization" name="organization" placeholder="Company or firm name" data-i18n-ph="contact.form.org.ph" required />'),
    ('<label class="form-label" for="email">Email Address <span style="color:var(--gold)">*</span></label>',
     '<label class="form-label" for="email" data-i18n-html="contact.form.email.label">Email Address <span style="color:var(--gold)">*</span></label>'),
    ('<label class="form-label" for="inquiry-type">Service of Interest</label>',
     '<label class="form-label" for="inquiry-type" data-i18n="contact.form.service.label">Service of Interest</label>'),
    ('<option value="">Select a service (optional)</option>',
     '<option value="" data-i18n="contact.form.opt0">Select a service (optional)</option>'),
    ('<option value="due-diligence">Global Due Diligence</option>',
     '<option value="due-diligence" data-i18n="contact.form.opt1">Global Due Diligence</option>'),
    ('<option value="background">Background Analysis</option>',
     '<option value="background" data-i18n="contact.form.opt2">Background Analysis</option>'),
    ('<option value="reputation">Reputation Analysis</option>',
     '<option value="reputation" data-i18n="contact.form.opt3">Reputation Analysis</option>'),
    ('<option value="country-risk">Country Risk &amp; Political Forecast</option>',
     '<option value="country-risk" data-i18n="contact.form.opt4">Country Risk &amp; Political Forecast</option>'),
    ('<option value="other">Other / Not sure</option>',
     '<option value="other" data-i18n="contact.form.opt5">Other / Not sure</option>'),
    ('<label class="form-label" for="message">Nature of Inquiry</label>',
     '<label class="form-label" for="message" data-i18n="contact.form.msg.label">Nature of Inquiry</label>'),
    ('<textarea class="form-textarea" id="message" name="message" placeholder="Briefly describe the nature of your inquiry. All information submitted is treated with strict confidentiality."></textarea>',
     '<textarea class="form-textarea" id="message" name="message" placeholder="Briefly describe the nature of your inquiry. All information submitted is treated with strict confidentiality." data-i18n-ph="contact.form.msg.ph"></textarea>'),
    ('<button type="submit" class="btn btn-primary">Submit Inquiry</button>',
     '<button type="submit" class="btn btn-primary" data-i18n="contact.form.submit">Submit Inquiry</button>'),
    ('<p class="form-confidentiality">Your inquiry is protected. ISSLA Risk treats all initial contacts with strict confidentiality. No information submitted through this form — including your identity, your organization, and the nature of your inquiry — will be disclosed to any third party or to the subject of a potential investigation. All communications are reviewed exclusively by authorized ISSLA Risk personnel under the terms of our Code of Ethics.</p>',
     '<p class="form-confidentiality" data-i18n="contact.form.conf">Your inquiry is protected. ISSLA Risk treats all initial contacts with strict confidentiality. No information submitted through this form — including your identity, your organization, and the nature of your inquiry — will be disclosed to any third party or to the subject of a potential engagement. All communications are reviewed exclusively by authorized ISSLA Risk personnel under the terms of our Code of Ethics.</p>'),
    # Success message
    ('<h3 class="form-success-title">Inquiry Received</h3>',
     '<h3 class="form-success-title" data-i18n="contact.success.title">Inquiry Received</h3>'),
    ('<p class="form-success-text">A member of our team will contact you within 24 business hours. All information you submitted is protected under our Code of Ethics.</p>',
     '<p class="form-success-text" data-i18n="contact.success.text">A member of our team will contact you within 24 business hours. All information you submitted is protected under our Code of Ethics.</p>'),
]
patch('contact.html', contact_subs)


# ================================================================
# faq.html — heroes + FAQ items
# ================================================================
faq_subs = [
    # Hero
    ('<p class="page-hero-eyebrow">Frequently Asked Questions</p>',
     '<p class="page-hero-eyebrow" data-i18n="faq.hero.eyebrow">Frequently Asked Questions</p>'),
    ('<h1 class="page-hero-title">Questions &amp; Answers</h1>',
     '<h1 class="page-hero-title" data-i18n="faq.hero.title">Questions &amp; Answers</h1>'),
    ('<p class="page-hero-sub">Everything you need to know about ISSLA Risk\'s services, process, and how we work. If your question isn\'t answered here, contact us directly.</p>',
     '<p class="page-hero-sub" data-i18n="faq.hero.sub">Everything you need to know about ISSLA Risk\'s services, process, and how we work. If your question isn\'t answered here, contact us directly.</p>'),
    # Sidebar
    ('<button class="faq-cat-btn active" data-target="cat-about">About ISSLA Risk</button>',
     '<button class="faq-cat-btn active" data-target="cat-about" data-i18n="faq.cat.about">About ISSLA Risk</button>'),
    ('<button class="faq-cat-btn" data-target="cat-services">Our Services</button>',
     '<button class="faq-cat-btn" data-target="cat-services" data-i18n="faq.cat.services">Our Services</button>'),
    ('<button class="faq-cat-btn" data-target="cat-process">Process &amp; Methodology</button>',
     '<button class="faq-cat-btn" data-target="cat-process" data-i18n="faq.cat.process">Process &amp; Methodology</button>'),
    ('<button class="faq-cat-btn" data-target="cat-confidentiality">Confidentiality &amp; Security</button>',
     '<button class="faq-cat-btn" data-target="cat-confidentiality" data-i18n="faq.cat.confidentiality">Confidentiality &amp; Security</button>'),
    ('<button class="faq-cat-btn" data-target="cat-reports">Reports &amp; Deliverables</button>',
     '<button class="faq-cat-btn" data-target="cat-reports" data-i18n="faq.cat.reports">Reports &amp; Deliverables</button>'),
    ('<button class="faq-cat-btn" data-target="cat-engagement">Starting an Engagement</button>',
     '<button class="faq-cat-btn" data-target="cat-engagement" data-i18n="faq.cat.engagement">Starting an Engagement</button>'),
    ('<p>Still have questions?</p>',
     '<p data-i18n="faq.sidebar.still">Still have questions?</p>'),
    # Category headings
    ('<h2 class="faq-category-title">About ISSLA Risk</h2>',
     '<h2 class="faq-category-title" data-i18n="faq.cat.about">About ISSLA Risk</h2>'),
    ('<h2 class="faq-category-title">Our Services</h2>',
     '<h2 class="faq-category-title" data-i18n="faq.cat.services">Our Services</h2>'),
    ('<h2 class="faq-category-title">Process &amp; Methodology</h2>',
     '<h2 class="faq-category-title" data-i18n="faq.cat.process">Process &amp; Methodology</h2>'),
    ('<h2 class="faq-category-title">Confidentiality &amp; Security</h2>',
     '<h2 class="faq-category-title" data-i18n="faq.cat.confidentiality">Confidentiality &amp; Security</h2>'),
    ('<h2 class="faq-category-title">Reports &amp; Deliverables</h2>',
     '<h2 class="faq-category-title" data-i18n="faq.cat.reports">Reports &amp; Deliverables</h2>'),
    ('<h2 class="faq-category-title">Starting an Engagement</h2>',
     '<h2 class="faq-category-title" data-i18n="faq.cat.engagement">Starting an Engagement</h2>'),
    # CTA
    ('<h2 class="cta-band-title reveal">Didn\'t Find Your Answer?</h2>',
     '<h2 class="cta-band-title reveal" data-i18n="faq.cta.title">Didn\'t Find Your Answer?</h2>'),
    ('<p class="cta-band-sub reveal">Contact our team directly. All inquiries are treated with complete confidentiality and answered within one business day.</p>',
     '<p class="cta-band-sub reveal" data-i18n="faq.cta.sub">Contact our team directly. All inquiries are treated with complete confidentiality and answered within one business day.</p>'),
]

# Add data-i18n to each FAQ question and data-i18n-html to each answer
faq_items = [
    ('What is ISSLA Risk?', 'faq.a1.q', 'faq.a1.a'),
    ('Where is ISSLA Risk based?', 'faq.a2.q', 'faq.a2.a'),
    ('What geographic regions does ISSLA Risk cover?', 'faq.a3.q', 'faq.a3.a'),
    ('What services does ISSLA Risk offer?', 'faq.s1.q', 'faq.s1.a'),
    ('Who are your typical clients?', 'faq.s2.q', 'faq.s2.a'),
    ('Can ISSLA Risk conduct background research on individuals?', 'faq.s3.q', 'faq.s3.a'),
    ('What methodology does ISSLA Risk use?', 'faq.p1.q', 'faq.p1.a'),
    ('How long does an engagement take?', 'faq.p2.q', 'faq.p2.a'),
    ('How does ISSLA Risk verify its findings?', 'faq.p3.q', 'faq.p3.a'),
    ('How does ISSLA Risk protect client confidentiality?', 'faq.c1.q', 'faq.c1.a'),
    ('Is ISSLA Risk compliant with GDPR and data protection laws?', 'faq.c2.q', 'faq.c2.a'),
    ('How are reports and communications transmitted?', 'faq.c3.q', 'faq.c3.a'),
    ('What does an ISSLA Risk report contain?', 'faq.r1.q', 'faq.r1.a'),
    ('What are the differences between the Essential, Comprehensive, and Executive tiers?', 'faq.r2.q', 'faq.r2.a'),
    ('Can ISSLA Risk provide ongoing monitoring rather than a one-time report?', 'faq.r3.q', 'faq.r3.a'),
    ('How do I initiate an engagement with ISSLA Risk?', 'faq.e1.q', 'faq.e1.a'),
    ('What information do I need to provide to start?', 'faq.e2.q', 'faq.e2.a'),
    ('Does ISSLA Risk work with clients outside the United States?', 'faq.e3.q', 'faq.e3.a'),
]

for q_text, q_key, a_key in faq_items:
    old_q = f'''              <button class="faq-question" aria-expanded="false">
                {q_text}
                <span class="faq-icon" aria-hidden="true"></span>
              </button>'''
    new_q = f'''              <button class="faq-question" aria-expanded="false">
                <span data-i18n="{q_key}">{q_text}</span>
                <span class="faq-icon" aria-hidden="true"></span>
              </button>'''
    faq_subs.append((old_q, new_q))
    # Answer div — add data-i18n-html
    old_a = '<div class="faq-answer">'
    new_a = f'<div class="faq-answer" data-i18n-html="{a_key}">'
    # We need to match the specific occurrence; do it in sequence
    # We'll handle this via regex in the patch function below

patch('faq.html', faq_subs)

# For FAQ answers, use regex on the file to add data-i18n-html to each faq-answer in order
path = os.path.join(BASE, 'faq.html')
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

answer_keys = [item[2] for item in faq_items]
count = [0]
def replace_answer(m):
    idx = count[0]
    if idx < len(answer_keys):
        key = answer_keys[idx]
        count[0] += 1
        # Only add if not already tagged
        if 'data-i18n-html' not in m.group(0):
            return f'<div class="faq-answer" data-i18n-html="{key}">'
    return m.group(0)

html = re.sub(r'<div class="faq-answer">', replace_answer, html)
with open(path, 'w', encoding='utf-8') as f:
    f.write(html)
print('OK: faq.html (answers)')


# ================================================================
# services.html — page hero + all service sections
# ================================================================
svc_subs = [
    # Hero
    ('<p class="page-hero-eyebrow">Our Services</p>',
     '<p class="page-hero-eyebrow" data-i18n="svc.hero.eyebrow">Our Services</p>'),
    ('<h1 class="page-hero-title">Corporate Intelligence Services</h1>',
     '<h1 class="page-hero-title" data-i18n="svc.hero.title">Corporate Intelligence Services</h1>'),
    ('<p class="page-hero-sub">Expert solutions to navigate complex markets and protect your business investments. Four disciplines, each calibrated to the specific risk exposure of your mandate.</p>',
     '<p class="page-hero-sub" data-i18n="svc.hero.sub">Expert solutions to navigate complex markets and protect your business investments. Four disciplines, each calibrated to the specific risk exposure of your mandate.</p>'),
    # Service 01
    ('<p class="section-eyebrow">Service 01</p>',
     '<p class="section-eyebrow" data-i18n="svc.s1.eyebrow">Service 01</p>'),
    ('<h2 class="section-title">Global Due Diligence</h2>',
     '<h2 class="section-title" data-i18n="svc.s1.title">Global Due Diligence</h2>'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;">Global Due Diligence is our most comprehensive service',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;" data-i18n="svc.s1.body1">Global Due Diligence is our most comprehensive service'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;">Our due diligence engagements cover corporate structure',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;" data-i18n="svc.s1.body2">Our due diligence engagements cover corporate structure'),
    ('<div class="dossier-header">Report Tiers</div>',
     '<div class="dossier-header" data-i18n="svc.s1.tiers.header">Report Tiers</div>'),
    # S1 tier labels/values
    ('<span class="dossier-key">Basic</span>\n                <span class="dossier-val">Core records, public sources · 5–10 days</span>',
     '<span class="dossier-key" data-i18n="svc.s1.tier.basic.key">Basic</span>\n                <span class="dossier-val" data-i18n="svc.s1.tier.basic.val">Core records, public sources · 5–10 days</span>'),
    ('<span class="dossier-key">Intermediate</span>\n                <span class="dossier-val">Extended OSINT + source inquiry · 10–18 days</span>',
     '<span class="dossier-key" data-i18n="svc.s1.tier.int.key">Intermediate</span>\n                <span class="dossier-val" data-i18n="svc.s1.tier.int.val">Extended OSINT + source inquiry · 10–18 days</span>'),
    ('<span class="dossier-key">Advanced</span>\n                <span class="dossier-val">Full HUMINT + field source consultation · 15–25 days</span>',
     '<span class="dossier-key" data-i18n="svc.s1.tier.adv.key">Advanced</span>\n                <span class="dossier-val" data-i18n="svc.s1.tier.adv.val">Full HUMINT + field source consultation · 15–25 days</span>'),
    ('<div class="dossier-footer">All tiers include executive summary + risk assessment</div>',
     '<div class="dossier-footer" data-i18n="svc.s1.tiers.footer">All tiers include executive summary + risk assessment</div>'),
    # Service 02
    ('<p class="section-eyebrow">Service 02</p>',
     '<p class="section-eyebrow" data-i18n="svc.s2.eyebrow">Service 02</p>'),
    ('<h2 class="section-title">Background Analysis</h2>',
     '<h2 class="section-title" data-i18n="svc.s2.title">Background Analysis</h2>'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;">Background Analysis is a focused intelligence engagement',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;" data-i18n="svc.s2.body1">Background Analysis is a focused intelligence engagement'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;">We apply open-source intelligence methodology',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;" data-i18n="svc.s2.body2">We apply open-source intelligence methodology'),
    ('<div class="dossier-header">Engagement Details</div>',
     '<div class="dossier-header" data-i18n="svc.s2.eng.header">Engagement Details</div>'),
    ('<span class="dossier-key">Delivery</span>\n              <span class="dossier-val">5–10 business days</span>',
     '<span class="dossier-key" data-i18n="svc.s2.eng.deliv.key">Delivery</span>\n              <span class="dossier-val" data-i18n="svc.s2.eng.deliv.val">5–10 business days</span>'),
    ('<span class="dossier-key">Languages</span>\n              <span class="dossier-val">English and Spanish</span>',
     '<span class="dossier-key" data-i18n="svc.s2.eng.lang.key">Languages</span>\n              <span class="dossier-val" data-i18n="svc.s2.eng.lang.val">English and Spanish</span>'),
    ('<span class="dossier-key">Scope</span>\n              <span class="dossier-val">Individual or entity</span>',
     '<span class="dossier-key" data-i18n="svc.s2.eng.scope.key">Scope</span>\n              <span class="dossier-val" data-i18n="svc.s2.eng.scope.val">Individual or entity</span>'),
    ('<div class="dossier-footer">Available as standalone or as pre-qualification for full due diligence</div>',
     '<div class="dossier-footer" data-i18n="svc.s2.eng.footer">Available as standalone or as pre-qualification for full due diligence</div>'),
    # Service 03
    ('<p class="section-eyebrow">Service 03</p>',
     '<p class="section-eyebrow" data-i18n="svc.s3.eyebrow">Service 03</p>'),
    ('<h2 class="section-title">Reputation Analysis</h2>',
     '<h2 class="section-title" data-i18n="svc.s3.title">Reputation Analysis</h2>'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;">Reputation Analysis is an intelligence product',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;" data-i18n="svc.s3.body1">Reputation Analysis is an intelligence product'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;">We identify reputation risk vectors',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;" data-i18n="svc.s3.body2">We identify reputation risk vectors'),
    ('<div class="dossier-header">What It Surfaces</div>',
     '<div class="dossier-header" data-i18n="svc.s3.what.header">What It Surfaces</div>'),
    ('<span class="dossier-key">Adverse Media</span>\n              <span class="dossier-val">Pattern-based, not keyword-based</span>',
     '<span class="dossier-key" data-i18n="svc.s3.adv.key">Adverse Media</span>\n              <span class="dossier-val" data-i18n="svc.s3.adv.val">Pattern-based, not keyword-based</span>'),
    ('<span class="dossier-key">Controversy</span>\n              <span class="dossier-val">Historical and emerging associations</span>',
     '<span class="dossier-key" data-i18n="svc.s3.cont.key">Controversy</span>\n              <span class="dossier-val" data-i18n="svc.s3.cont.val">Historical and emerging associations</span>'),
    ('<span class="dossier-key">Discrepancies</span>\n              <span class="dossier-val">Stated vs. observed profile gaps</span>',
     '<span class="dossier-key" data-i18n="svc.s3.disc.key">Discrepancies</span>\n              <span class="dossier-val" data-i18n="svc.s3.disc.val">Stated vs. observed profile gaps</span>'),
    ('<span class="dossier-key">Network Risk</span>\n              <span class="dossier-val">Indirect exposures via associations</span>',
     '<span class="dossier-key" data-i18n="svc.s3.net.key">Network Risk</span>\n              <span class="dossier-val" data-i18n="svc.s3.net.val">Indirect exposures via associations</span>'),
    ('<span class="dossier-key">Digital Footprint</span>\n              <span class="dossier-val">Online presence and signal mapping</span>',
     '<span class="dossier-key" data-i18n="svc.s3.dig.key">Digital Footprint</span>\n              <span class="dossier-val" data-i18n="svc.s3.dig.val">Online presence and signal mapping</span>'),
    ('<div class="dossier-footer">Deliverable: calibrated risk assessment with source documentation</div>',
     '<div class="dossier-footer" data-i18n="svc.s3.footer">Deliverable: calibrated risk assessment with source documentation</div>'),
    # Service 04
    ('<p class="section-eyebrow">Service 04</p>',
     '<p class="section-eyebrow" data-i18n="svc.s4.eyebrow">Service 04</p>'),
    ('<h2 class="section-title">Country Risk &amp; Political Forecast</h2>',
     '<h2 class="section-title" data-i18n="svc.s4.title">Country Risk &amp; Political Forecast</h2>'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;">Our Country Risk assessments',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:20px;" data-i18n="svc.s4.body1">Our Country Risk assessments'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;">Coverage is deepest in Latin America',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;" data-i18n="svc.s4.body2">Coverage is deepest in Latin America'),
    ('<div class="dossier-header">Deliverables</div>',
     '<div class="dossier-header" data-i18n="svc.s4.deliv.header">Deliverables</div>'),
    ('<span class="dossier-key">Risk Framework</span>\n              <span class="dossier-val">Multi-domain risk rating matrix</span>',
     '<span class="dossier-key" data-i18n="svc.s4.risk.key">Risk Framework</span>\n              <span class="dossier-val" data-i18n="svc.s4.risk.val">Multi-domain risk rating matrix</span>'),
    ('<span class="dossier-key">Political</span>\n              <span class="dossier-val">Scenario analysis and probability forecast</span>',
     '<span class="dossier-key" data-i18n="svc.s4.pol.key">Political</span>\n              <span class="dossier-val" data-i18n="svc.s4.pol.val">Scenario analysis and probability forecast</span>'),
    ('<span class="dossier-key">Regulatory</span>\n              <span class="dossier-val">Compliance landscape overview</span>',
     '<span class="dossier-key" data-i18n="svc.s4.reg.key">Regulatory</span>\n              <span class="dossier-val" data-i18n="svc.s4.reg.val">Compliance landscape overview</span>'),
    ('<span class="dossier-key">ESG</span>\n              <span class="dossier-val">Environmental, social, governance risk factors</span>',
     '<span class="dossier-key" data-i18n="svc.s4.esg.key">ESG</span>\n              <span class="dossier-val" data-i18n="svc.s4.esg.val">Environmental, social, governance risk factors</span>'),
    ('<span class="dossier-key">Operational</span>\n              <span class="dossier-val">Actionable recommendations by scenario</span>',
     '<span class="dossier-key" data-i18n="svc.s4.op.key">Operational</span>\n              <span class="dossier-val" data-i18n="svc.s4.op.val">Actionable recommendations by scenario</span>'),
    ('<div class="dossier-footer">Engagements include an executive briefing call upon delivery</div>',
     '<div class="dossier-footer" data-i18n="svc.s4.footer">Engagements include an executive briefing call upon delivery</div>'),
    # Reporting section
    ('<p class="section-eyebrow">Deliverables</p>',
     '<p class="section-eyebrow" data-i18n="svc.rep.eyebrow">Deliverables</p>'),
    ('<h2 class="section-title">How We Structure Our Reports</h2>',
     '<h2 class="section-title" data-i18n="svc.rep.title">How We Structure Our Reports</h2>'),
    ('<p class="section-sub">All reports open with an executive summary and risk assessment, followed by detailed findings organized by intelligence domain.</p>',
     '<p class="section-sub" data-i18n="svc.rep.sub">All reports open with an executive summary and risk assessment, followed by detailed findings organized by intelligence domain.</p>'),
    ('<p class="method-col-num">Basic</p>\n          <h3 class="method-col-name">Foundation Report</h3>\n          <p class="method-col-desc">Core records and public-source findings. Executive summary, key risk flags, confidence ratings. Delivered in 5–10 business days.</p>',
     '<p class="method-col-num" data-i18n="svc.rep.basic.num">Basic</p>\n          <h3 class="method-col-name" data-i18n="svc.rep.basic.name">Foundation Report</h3>\n          <p class="method-col-desc" data-i18n="svc.rep.basic.desc">Core records and public-source findings. Executive summary, key risk flags, confidence ratings. Delivered in 5–10 business days.</p>'),
    ('<p class="method-col-num">Intermediate</p>\n          <h3 class="method-col-name">Standard Report</h3>\n          <p class="method-col-desc">Extended OSINT plus source inquiry. Full findings by domain with source attribution. Delivered in 10–18 business days.</p>',
     '<p class="method-col-num" data-i18n="svc.rep.int.num">Intermediate</p>\n          <h3 class="method-col-name" data-i18n="svc.rep.int.name">Standard Report</h3>\n          <p class="method-col-desc" data-i18n="svc.rep.int.desc">Extended OSINT plus source inquiry. Full findings by domain with source attribution. Delivered in 10–18 business days.</p>'),
    ('<p class="method-col-num">Advanced</p>\n          <h3 class="method-col-name">Full Intelligence Report</h3>\n          <p class="method-col-desc">Complete HUMINT and field source consultation. Comprehensive domain analysis with all confidence and source documentation. 15–25 business days.</p>',
     '<p class="method-col-num" data-i18n="svc.rep.adv.num">Advanced</p>\n          <h3 class="method-col-name" data-i18n="svc.rep.adv.name">Full Intelligence Report</h3>\n          <p class="method-col-desc" data-i18n="svc.rep.adv.desc">Complete HUMINT and field source consultation. Comprehensive domain analysis with all confidence and source documentation. 15–25 business days.</p>'),
    # CTA
    ('<h2 class="cta-band-title reveal">Begin with a Confidential Briefing</h2>',
     '<h2 class="cta-band-title reveal" data-i18n="svc.cta.title">Begin with a Confidential Briefing</h2>'),
    ('<p class="cta-band-sub reveal">Describe your inquiry and we\'ll scope the right service for you within 48 hours.</p>',
     '<p class="cta-band-sub reveal" data-i18n="svc.cta.sub">Describe your inquiry and we\'ll scope the right service for you within 48 hours.</p>'),
    ('<a href="contact.html" class="btn btn-primary reveal">Contact Us</a>',
     '<a href="contact.html" class="btn btn-primary reveal" data-i18n="svc.cta.btn">Contact Us</a>'),
]
patch('services.html', svc_subs)


# ================================================================
# about.html — page hero + all sections
# ================================================================
about_subs = [
    # Hero
    ('<p class="page-hero-eyebrow">About the Firm</p>',
     '<p class="page-hero-eyebrow" data-i18n="about.hero.eyebrow">About the Firm</p>'),
    ('<h1 class="page-hero-title">Intelligence. Integrity. Precision.</h1>',
     '<h1 class="page-hero-title" data-i18n="about.hero.title">Intelligence. Integrity. Precision.</h1>'),
    ('<p class="page-hero-sub">A specialist corporate intelligence firm built on verified sources, rigorous methodology, and an unwavering commitment to ethical practice.</p>',
     '<p class="page-hero-sub" data-i18n="about.hero.sub">A specialist corporate intelligence firm built on verified sources, rigorous methodology, and an unwavering commitment to ethical practice.</p>'),
    # Who we are
    ('<p class="section-eyebrow">Who We Are</p>',
     '<p class="section-eyebrow" data-i18n="about.who.eyebrow">Who We Are</p>'),
    ('<h2 class="section-title">Corporate Intelligence for High-Stakes Decisions</h2>',
     '<h2 class="section-title" data-i18n="about.who.title">Corporate Intelligence for High-Stakes Decisions</h2>'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:16px;">ISSLA Risk is a specialist corporate intelligence and risk advisory firm. We serve multinational corporations',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:16px;" data-i18n="about.who.body1">ISSLA Risk is a specialist corporate intelligence and risk advisory firm. We serve multinational corporations'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:16px;">Our analysts combine open-source intelligence',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:16px;" data-i18n="about.who.body2">Our analysts combine open-source intelligence'),
    ('<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;">We operate across the Americas',
     '<p style="font-size:16px; color:var(--text-secondary); line-height:1.75; margin-bottom:32px;" data-i18n="about.who.body3">We operate across the Americas'),
    # Stats
    ('<div style="font-family:var(--font-mono); font-size:9px; letter-spacing:0.2em; text-transform:uppercase; color:var(--text-muted); margin-top:4px;">Engagements Delivered</div>',
     '<div style="font-family:var(--font-mono); font-size:9px; letter-spacing:0.2em; text-transform:uppercase; color:var(--text-muted); margin-top:4px;" data-i18n="about.stat.engagements">Engagements Delivered</div>'),
    ('<div style="font-family:var(--font-mono); font-size:9px; letter-spacing:0.2em; text-transform:uppercase; color:var(--text-muted); margin-top:4px;">Countries Covered</div>',
     '<div style="font-family:var(--font-mono); font-size:9px; letter-spacing:0.2em; text-transform:uppercase; color:var(--text-muted); margin-top:4px;" data-i18n="about.stat.countries">Countries Covered</div>'),
    ('<div style="font-family:var(--font-mono); font-size:9px; letter-spacing:0.2em; text-transform:uppercase; color:var(--text-muted); margin-top:4px;">Confidential Operations</div>',
     '<div style="font-family:var(--font-mono); font-size:9px; letter-spacing:0.2em; text-transform:uppercase; color:var(--text-muted); margin-top:4px;" data-i18n="about.stat.confidential">Confidential Operations</div>'),
    # Dossier
    ('<span>FIRM PROFILE</span>',
     '<span data-i18n="about.dossier.header">FIRM PROFILE</span>'),
    ('<span style="font-size:8px; color:var(--text-muted); border:1px solid var(--border); padding:2px 6px; border-radius:2px;">CONFIDENTIAL</span>',
     '<span style="font-size:8px; color:var(--text-muted); border:1px solid var(--border); padding:2px 6px; border-radius:2px;" data-i18n="about.dossier.confidential">CONFIDENTIAL</span>'),
    ('<span class="dossier-key">Founded</span>',
     '<span class="dossier-key" data-i18n="about.dossier.founded.key">Founded</span>'),
    ('<span class="dossier-key">Entity</span>',
     '<span class="dossier-key" data-i18n="about.dossier.entity.key">Entity</span>'),
    ('<span class="dossier-key">Category</span>',
     '<span class="dossier-key" data-i18n="about.dossier.category.key">Category</span>'),
    ('<span class="dossier-key">Headquarters</span>',
     '<span class="dossier-key" data-i18n="about.dossier.hq.key">Headquarters</span>'),
    ('<span class="dossier-key">Regional Office</span>',
     '<span class="dossier-key" data-i18n="about.dossier.regional.key">Regional Office</span>'),
    ('<span class="dossier-key">Coverage</span>\n              <span class="dossier-val">North America · Caribbean · South America</span>',
     '<span class="dossier-key" data-i18n="about.dossier.coverage.key">Coverage</span>\n              <span class="dossier-val" data-i18n="about.dossier.coverage.val">North America · Caribbean · South America</span>'),
    ('<span class="dossier-key">Languages</span>',
     '<span class="dossier-key" data-i18n="about.dossier.languages.key">Languages</span>'),
    ('<span class="dossier-key">Mandate</span>\n              <span class="dossier-val">Verified intelligence. Zero tolerance for unverified claims.</span>',
     '<span class="dossier-key" data-i18n="about.dossier.mandate.key">Mandate</span>\n              <span class="dossier-val" data-i18n="about.dossier.mandate.val">Verified intelligence. Zero tolerance for unverified claims.</span>'),
    ('<span class="dossier-key">Ethics</span>\n              <span class="dossier-val">Full GDPR &amp; Privacy Act compliance</span>',
     '<span class="dossier-key" data-i18n="about.dossier.ethics.key">Ethics</span>\n              <span class="dossier-val" data-i18n="about.dossier.ethics.val">Full GDPR &amp; Privacy Act compliance</span>'),
    # Methodology
    ('<p class="section-eyebrow">How We Work</p>',
     '<p class="section-eyebrow" data-i18n="about.method.eyebrow">How We Work</p>'),
    ('<h2 class="section-title">A Methodology Built on Verification</h2>',
     '<h2 class="section-title" data-i18n="about.method.title">A Methodology Built on Verification</h2>'),
    ('<p class="section-sub">Every ISSLA Risk engagement follows a structured three-phase intelligence cycle',
     '<p class="section-sub" data-i18n="about.method.sub">Every ISSLA Risk engagement follows a structured three-phase intelligence cycle'),
    ('<h3 class="method-name">OSINT — Open Source Intelligence</h3>\n            <span class="method-tag">Intelligence Layer 01</span>',
     '<h3 class="method-name" data-i18n="about.method.1.name">OSINT — Open Source Intelligence</h3>\n            <span class="method-tag" data-i18n="about.method.1.tag">Intelligence Layer 01</span>'),
    ('<h3 class="method-name">HUMINT — Human Intelligence</h3>\n            <span class="method-tag">Intelligence Layer 02</span>',
     '<h3 class="method-name" data-i18n="about.method.2.name">HUMINT — Human Intelligence</h3>\n            <span class="method-tag" data-i18n="about.method.2.tag">Intelligence Layer 02</span>'),
    ('<h3 class="method-name">SOCMIN — Social Media Intelligence</h3>\n            <span class="method-tag">Intelligence Layer 03</span>',
     '<h3 class="method-name" data-i18n="about.method.3.name">SOCMIN — Social Media Intelligence</h3>\n            <span class="method-tag" data-i18n="about.method.3.tag">Intelligence Layer 03</span>'),
    # Capabilities
    ('<p class="section-eyebrow">Core Capabilities</p>',
     '<p class="section-eyebrow" data-i18n="about.cap.eyebrow">Core Capabilities</p>'),
    ('<h2 class="section-title">What Sets ISSLA Risk Apart</h2>',
     '<h2 class="section-title" data-i18n="about.cap.title">What Sets ISSLA Risk Apart</h2>'),
    ('<h3 class="service-title">Regional Depth</h3>',
     '<h3 class="service-title" data-i18n="about.cap.1.title">Regional Depth</h3>'),
    ('<h3 class="service-title">Multi-Layer Verification</h3>',
     '<h3 class="service-title" data-i18n="about.cap.2.title">Multi-Layer Verification</h3>'),
    ('<h3 class="service-title">Legal &amp; Compliance Integration</h3>',
     '<h3 class="service-title" data-i18n="about.cap.3.title">Legal &amp; Compliance Integration</h3>'),
    ('<h3 class="service-title">Absolute Discretion</h3>',
     '<h3 class="service-title" data-i18n="about.cap.4.title">Absolute Discretion</h3>'),
    # Sectors
    ('<p class="section-eyebrow">Industries Served</p>',
     '<p class="section-eyebrow" data-i18n="about.sectors.eyebrow">Industries Served</p>'),
    ('<h2 class="section-title">Trusted Across Sectors</h2>',
     '<h2 class="section-title" data-i18n="about.sectors.title">Trusted Across Sectors</h2>'),
    ('<p class="section-sub">Any organization whose decisions carry significant financial, legal, or reputational consequences benefits from verified intelligence.</p>',
     '<p class="section-sub" data-i18n="about.sectors.sub">Any organization whose decisions carry significant financial, legal, or reputational consequences benefits from verified intelligence.</p>'),
    ('<span class="sector-tag">Private Equity &amp; Venture Capital</span>',
     '<span class="sector-tag" data-i18n="about.sector.pe">Private Equity &amp; Venture Capital</span>'),
    ('<span class="sector-tag">Multinational Corporations</span>',
     '<span class="sector-tag" data-i18n="about.sector.corp">Multinational Corporations</span>'),
    ('<span class="sector-tag">Legal &amp; Law Firms</span>',
     '<span class="sector-tag" data-i18n="about.sector.legal">Legal &amp; Law Firms</span>'),
    ('<span class="sector-tag">Family Offices</span>',
     '<span class="sector-tag" data-i18n="about.sector.fo">Family Offices</span>'),
    ('<span class="sector-tag">Financial Institutions</span>',
     '<span class="sector-tag" data-i18n="about.sector.fi">Financial Institutions</span>'),
    ('<span class="sector-tag">Insurance &amp; Reinsurance</span>',
     '<span class="sector-tag" data-i18n="about.sector.ins">Insurance &amp; Reinsurance</span>'),
    ('<span class="sector-tag">Real Estate &amp; Development</span>',
     '<span class="sector-tag" data-i18n="about.sector.re">Real Estate &amp; Development</span>'),
    ('<span class="sector-tag">Government-Adjacent Entities</span>',
     '<span class="sector-tag" data-i18n="about.sector.gov">Government-Adjacent Entities</span>'),
    ('<span class="sector-tag">Energy &amp; Natural Resources</span>',
     '<span class="sector-tag" data-i18n="about.sector.energy">Energy &amp; Natural Resources</span>'),
    ('<span class="sector-tag">Pharmaceutical &amp; Healthcare</span>',
     '<span class="sector-tag" data-i18n="about.sector.pharma">Pharmaceutical &amp; Healthcare</span>'),
    ('<span class="sector-tag">Infrastructure &amp; Construction</span>',
     '<span class="sector-tag" data-i18n="about.sector.infra">Infrastructure &amp; Construction</span>'),
    ('<span class="sector-tag">Technology &amp; Telecom</span>',
     '<span class="sector-tag" data-i18n="about.sector.tech">Technology &amp; Telecom</span>'),
    # Geographic coverage
    ('<p class="section-eyebrow">Geographic Coverage</p>',
     '<p class="section-eyebrow" data-i18n="about.cov.eyebrow">Geographic Coverage</p>'),
    ('<h2 class="section-title">Where We Operate</h2>',
     '<h2 class="section-title" data-i18n="about.cov.title">Where We Operate</h2>'),
    ('<h3 class="coverage-region">North America</h3>',
     '<h3 class="coverage-region" data-i18n="about.cov.na.title">North America</h3>'),
    ('<h3 class="coverage-region">The Caribbean</h3>',
     '<h3 class="coverage-region" data-i18n="about.cov.carib.title">The Caribbean</h3>'),
    ('<h3 class="coverage-region">South America</h3>',
     '<h3 class="coverage-region" data-i18n="about.cov.sa.title">South America</h3>'),
    # Offices
    ('<p class="section-eyebrow">Our Offices</p>',
     '<p class="section-eyebrow" data-i18n="about.off.eyebrow">Our Offices</p>'),
    ('<h2 class="section-title">Two Strategic Locations</h2>',
     '<h2 class="section-title" data-i18n="about.off.title">Two Strategic Locations</h2>'),
    ('<div class="office-flag">Americas — Headquarters</div>',
     '<div class="office-flag" data-i18n="about.off.1.flag">Americas — Headquarters</div>'),
    ('<div class="office-flag">Latin America — Regional Office</div>',
     '<div class="office-flag" data-i18n="about.off.2.flag">Latin America — Regional Office</div>'),
    # CTA
    ('<h2 class="cta-band-title reveal">Begin a Confidential Engagement</h2>',
     '<h2 class="cta-band-title reveal" data-i18n="about.cta.title">Begin a Confidential Engagement</h2>'),
    ('<p class="cta-band-sub reveal">Contact our team to discuss your specific intelligence requirements. All inquiries are treated with absolute confidentiality.</p>',
     '<p class="cta-band-sub reveal" data-i18n="about.cta.sub">Contact our team to discuss your specific intelligence requirements. All inquiries are treated with absolute confidentiality.</p>'),
]
patch('about.html', about_subs)

print('\nAll content patches complete.')
