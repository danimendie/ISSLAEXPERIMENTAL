"""
One-time script: add nav toggle + data-i18n footer + lang.js script to all pages.
"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))

pages = {
    'services.html':      'services',
    'about.html':         'about',
    'faq.html':           'faq',
    'contact.html':       'contact',
    'privacy-policy.html': None,
    'code-of-ethics.html': None,
}

TOGGLE_DESKTOP = (
    '    <div class="lang-toggle" aria-label="Language selector">\n'
    '      <button class="lang-btn active" data-lang="en">EN</button>\n'
    '      <span class="lang-sep" aria-hidden="true">|</span>\n'
    '      <button class="lang-btn" data-lang="es">ES</button>\n'
    '    </div>\n'
)
TOGGLE_MOBILE = (
    '    <div class="lang-toggle">\n'
    '      <button class="lang-btn active" data-lang="en">EN</button>\n'
    '      <span class="lang-sep" aria-hidden="true">|</span>\n'
    '      <button class="lang-btn" data-lang="es">ES</button>\n'
    '    </div>\n'
)


def nav_a(href, key, label, is_active):
    cls = ' class="active"' if is_active else ''
    return f'      <a href="{href}"{cls} data-i18n="{key}">{label}</a>\n'


def build_desktop_nav(active):
    out = '    <nav class="nav-links" aria-label="Primary navigation">\n'
    out += nav_a('services.html', 'nav.services', 'Services', active == 'services')
    out += nav_a('about.html',    'nav.about',    'About',    active == 'about')
    out += nav_a('faq.html',      'nav.faq',      'FAQ',      active == 'faq')
    out += nav_a('contact.html',  'nav.contact',  'Contact',  active == 'contact')
    out += '    </nav>\n'
    out += TOGGLE_DESKTOP
    out += '    <a href="contact.html" class="btn btn-primary nav-cta" data-i18n="nav.cta">Request Briefing</a>\n'
    return out


def build_mobile_menu(active):
    out = '  <div id="mobile-menu" aria-hidden="true">\n'
    out += nav_a('services.html', 'nav.services', 'Services', active == 'services').replace('      ', '    ')
    out += nav_a('about.html',    'nav.about',    'About',    active == 'about').replace('      ', '    ')
    out += nav_a('faq.html',      'nav.faq',      'FAQ',      active == 'faq').replace('      ', '    ')
    out += nav_a('contact.html',  'nav.contact',  'Contact',  active == 'contact').replace('      ', '    ')
    out += '    <a href="contact.html" class="btn btn-primary" data-i18n="nav.cta">Request Briefing</a>\n'
    out += TOGGLE_MOBILE
    out += '  </div>\n'
    return out


FOOTER_SUBS = [
    # tagline
    ('<p class="footer-tagline">Navigating Complex Risks with Actionable Intelligence</p>',
     '<p class="footer-tagline" data-i18n="footer.tagline">Navigating Complex Risks with Actionable Intelligence</p>'),
    # disclaimers
    ('<p class="footer-disclaimer">Intelligence services provided do not constitute legal, regulatory, or compliance counsel.</p>',
     '<p class="footer-disclaimer" data-i18n="footer.disclaimer1">Intelligence services provided do not constitute legal, regulatory, or compliance counsel.</p>'),
    ('<p class="footer-disclaimer">ISSLA Risk is a corporate intelligence consulting and advisory firm. We do not operate as a licensed private investigation agency.</p>',
     '<p class="footer-disclaimer" data-i18n="footer.disclaimer2">ISSLA Risk is a corporate intelligence consulting and advisory firm. We do not operate as a licensed private investigation agency.</p>'),
    # col titles
    ('<p class="footer-col-title">Services</p>',
     '<p class="footer-col-title" data-i18n="footer.col.services">Services</p>'),
    ('<p class="footer-col-title">Company</p>',
     '<p class="footer-col-title" data-i18n="footer.col.company">Company</p>'),
    ('<p class="footer-col-title">Follow</p>',
     '<p class="footer-col-title" data-i18n="footer.col.follow">Follow</p>'),
    ('<p class="footer-col-title" style="margin-top:20px">Legal</p>',
     '<p class="footer-col-title" style="margin-top:20px" data-i18n="footer.col.legal">Legal</p>'),
    # service links
    ('<a href="services.html">Due Diligence</a>',
     '<a href="services.html" data-i18n="footer.link.dd">Due Diligence</a>'),
    ('<a href="services.html">Background Analysis</a>',
     '<a href="services.html" data-i18n="footer.link.bg">Background Analysis</a>'),
    ('<a href="services.html">Reputation Analysis</a>',
     '<a href="services.html" data-i18n="footer.link.rep">Reputation Analysis</a>'),
    ('<a href="services.html">Country Risk</a>',
     '<a href="services.html" data-i18n="footer.link.cr">Country Risk</a>'),
    # company links
    ('<a href="about.html">About</a>',
     '<a href="about.html" data-i18n="footer.link.about">About</a>'),
    ('<a href="faq.html">FAQ</a>',
     '<a href="faq.html" data-i18n="footer.link.faq">FAQ</a>'),
    ('<a href="contact.html">Contact</a>',
     '<a href="contact.html" data-i18n="footer.link.contact">Contact</a>'),
    # legal links
    ('<a href="privacy-policy.html">Privacy Policy</a>',
     '<a href="privacy-policy.html" data-i18n="footer.link.privacy">Privacy Policy</a>'),
    ('<a href="#">Cookie Policy</a>',
     '<a href="#" data-i18n="footer.link.cookie">Cookie Policy</a>'),
    ('<a href="#">Terms and Conditions</a>',
     '<a href="#" data-i18n="footer.link.terms">Terms and Conditions</a>'),
    ('<a href="code-of-ethics.html">Code of Ethics</a>',
     '<a href="code-of-ethics.html" data-i18n="footer.link.ethics">Code of Ethics</a>'),
    # copyright / offices
    ('<span>© 2025 ISSLA Risk Global Services LLC. All rights reserved.</span>',
     '<span data-i18n="footer.copyright">© 2025 ISSLA Risk Global Services LLC. All rights reserved.</span>'),
    ('<span>Offices: United States · Panama</span>',
     '<span data-i18n="footer.offices">Offices: United States · Panama</span>'),
]


for fname, active in pages.items():
    path = os.path.join(BASE, fname)
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # ---- Replace desktop nav ----
    # Pattern: nav.nav-links block + nav-cta button (with or without active class)
    desktop_pat = re.compile(
        r'    <nav class="nav-links" aria-label="Primary navigation">.*?</nav>\n'
        r'    <a href="contact\.html" class="btn btn-primary nav-cta">Request Briefing</a>',
        re.DOTALL
    )
    new_desktop = build_desktop_nav(active).rstrip('\n')
    html = desktop_pat.sub(new_desktop, html, count=1)

    # ---- Replace mobile menu ----
    mobile_pat = re.compile(
        r'  <div id="mobile-menu" aria-hidden="true">.*?</div>',
        re.DOTALL
    )
    html = mobile_pat.sub(build_mobile_menu(active).rstrip('\n'), html, count=1)

    # ---- Footer substitutions ----
    for old, new in FOOTER_SUBS:
        html = html.replace(old, new)

    # ---- Add lang.js before </body> ----
    if 'lang.js' not in html:
        html = html.replace(
            '<script src="js/main.js" defer></script>\n</body>',
            '<script src="js/main.js" defer></script>\n<script src="js/lang.js" defer></script>\n</body>'
        )
        # fallback: before last </body>
        if 'lang.js' not in html:
            html = html.replace(
                '</body>',
                '<script src="js/lang.js" defer></script>\n</body>',
                1
            )

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'OK: {fname}')

print('All done.')
