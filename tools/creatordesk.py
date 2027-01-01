"""CreatorDesk templates for the static site builder."""

HOME = "/services/instagram/"
PREVIEW = HOME + "creatordesk/"
PRIVACY = HOME + "privacy/"
DELETION = HOME + "data-deletion/"
EMAIL = "platon@loveikolabs.com"
INQUIRY_EMAIL = "valery@loveikolabs.com"
SIGN_IN = "https://creatordesk.loveikolabs.com/auth/meta/review"

ICONS = {
    "lock": '<rect x="5" y="10" width="14" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 15v1.5"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.5" r="1.2" fill="currentColor" stroke="none"/>',
    "reel": '<rect x="3" y="3" width="18" height="18" rx="4.5"/><path d="M3 9h18M8 3l3 6m3-6 3 6"/><path d="M10 12v6l5-3z" fill="currentColor" stroke="none"/>',
    "out": '<path d="M5 19 19 5M6 5h13v13"/>',
    "right": '<path d="M3 12h18m-7-7 7 7-7 7"/>',
    "left": '<path d="M21 12H3m7-7-7 7 7 7"/>',
    "down": '<path d="M12 3v18m-7-7 7 7 7-7"/>',
    "profile": '<circle cx="10" cy="7.5" r="4"/><path d="M2.5 20c.4-3.7 3.1-5.7 7.5-5.7 1.1 0 2.1.1 3 .4m2.1 2.5 2.3 2.3L22 14"/>',
    "design": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M3 10h18M10 10v11"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7.5 3v4m9-4v4M3 10h18M9 15.4l2 2 4-4"/>',
    "reach": '<path d="M4 20v-7m5.3 7V8m5.4 12v-9m5.3 9V4"/>',
    "quota": '<path d="M4 18a9.6 9.6 0 1 1 16 0M12 13l4-4"/><circle cx="12" cy="13" r="1.4"/>',
    "shield": '<path d="m12 2 8 3v6c0 5-3 8.5-8 11-5-2.5-8-6-8-11V5zM9 12l2 2 4-4"/>',
}


def icon(name):
    return (f'<svg class="cd-icon" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
            f'stroke-width="1.8">{ICONS[name]}</svg>')


BRAND = f'''<a class="cd-logo" href="{HOME}" aria-label="CreatorDesk home">
      <img src="/icons/creatordesk-180.png" alt="" width="38" height="38">CreatorDesk</a>'''


def header(path):
    current = ' aria-current="page"' if path == PREVIEW else ''
    return f'''<a class="ll-skip" href="#main">Skip to content</a>
<header class="ll-nav cd-header">
  <div class="cd-wrap cd-bar">
    <div class="cd-brand">{BRAND}<a class="cd-by" href="/">by Loveiko Labs</a></div>
    <a class="cd-access" href="{PREVIEW}"{current}>{icon("lock")}Private preview</a>
    <button class="ll-nav__toggle" type="button" aria-expanded="false" aria-controls="ll-menu" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav class="ll-nav__menu" id="ll-menu" aria-label="CreatorDesk">
      <a href="{HOME}#services">Services</a>
      <a href="{HOME}#process">How it works</a>
      <a href="{HOME}#faq">FAQ</a>
      <a href="{HOME}#contact">Contact</a>
    </nav>
  </div>
</header>'''


def footer(year):
    return f'''<footer class="cd-footer">
  <div class="cd-wrap">
    {BRAND}
    <nav aria-label="CreatorDesk resources">
      <a href="{PREVIEW}">Private preview</a>
      <a href="{PRIVACY}">Privacy policy</a>
      <a href="{DELETION}">Data deletion</a>
    </nav>
    <a href="/">© {year} Loveiko Labs</a>
  </div>
</footer>'''


# Reuse the same example series in the gallery and publishing plan.
COVERS = [
    ("amalfi", "Postcards from", "Amalfi", "A scooter ride above Positano", "Mon", "10:00 am"),
    ("pasta", "Sunday", "Pasta", "Spaghetti al pomodoro at a trattoria", "Sun", "12:30 pm"),
    ("capri", "A day in", "Capri", "A wooden speedboat off the coast", "Thu", "4:00 pm"),
]


def gallery():
    covers = []
    for pos, (photo, caption, title, alt, _, _) in zip(("front", "right", "left"), COVERS):
        covers.append(f'''<div class="cd-cover" data-position="{pos}">
        <img src="{HOME}covers/{photo}.webp" alt="{alt}" width="648" height="1152" fetchpriority="high">
        {icon("reel")}
        <div class="cd-cover-title"><span>{caption}</span> <b>{title}</b>
          <svg viewBox="0 0 80 10" aria-hidden="true"><path d="M2 7Q34 1 76 3Q49 4 25 8" fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="2"/></svg>
        </div>
      </div>''')
    return f'''<figure class="cd-gallery" aria-label="Example Reel covers">
    <div class="cd-deck">
      {"".join(covers)}
      <svg class="cd-rays" viewBox="0 0 65 64" fill="none" aria-hidden="true">
        <path d="M6 31 11 4M21 40 44 13M32 55 61 46" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>
      </svg>
    </div>
    <figcaption class="cd-controls" hidden>
      <button type="button" aria-label="Previous cover">{icon("left")}</button>
      <span aria-live="polite" aria-atomic="true"><span class="cd-sr">Postcards from Amalfi, </span><b>01</b> <span>/</span> 03</span>
      <button type="button" aria-label="Next cover">{icon("right")}</button>
    </figcaption>
  </figure>'''


def schedule():
    return "".join(f'''<li>
          <img src="{HOME}covers/{photo}.webp" width="54" height="64" alt="" loading="lazy">
          <div><b>{caption} {title}</b><span>{icon("reel")}Instagram Reel</span></div>
          <div class="cd-time"><b>{day}</b>{time}</div>
        </li>''' for photo, caption, title, _, day, time in (COVERS[0], COVERS[2], COVERS[1]))


def landing():
    return f'''<div class="cd-wrap">
  <section class="cd-hero">
    <div class="cd-intro">
      <p class="cd-label">{icon("instagram")}Instagram management for creators</p>
      <h1>You create.<br><em>We publish.</em></h1>
      <p class="cd-lead">Send us your videos. We design your profile, write captions and publish your Reels on a schedule you approve.</p>
      <div class="cd-actions">
        <a class="cd-button" href="#contact">Get in touch{icon("right")}</a>
        <a class="cd-secondary" href="#services">Explore services{icon("down")}</a>
      </div>
    </div>
    {gallery()}
  </section>
  <section id="services" class="cd-services" aria-label="Services">
    <div>
      {icon("profile")}
      <h2>Account setup</h2>
      <p>We set up a new Instagram account with you or review your existing one. You keep ownership.</p>
    </div>
    <div>
      {icon("design")}
      <h2>Profile design</h2>
      <p>We write your bio, organize your links and design matching covers for your Highlights and Reels.</p>
    </div>
    <div>
      {icon("calendar")}
      <h2>Reels publishing</h2>
      <p>We write the caption, pair it with your video and cover, then publish each Reel at the agreed time.</p>
    </div>
  </section>
  <section id="process" class="cd-process cd-columns">
    <div>
      <h2>How it works</h2>
      <ol class="cd-steps">
        <li><h3>Share your profile</h3><p>Tell us what you make, which videos you have ready and how often you’d like to post.</p></li>
        <li><h3>Plan the week together</h3><p>We put your clips in order, prepare the covers and captions, and agree on a posting schedule with you.</p></li>
        <li><h3>Leave the posting to us</h3><p>We publish each Reel to your Instagram account while you work on the next video.</p></li>
      </ol>
    </div>
    <figure class="cd-plan">
      <figcaption>{icon("calendar")}Sample posting plan</figcaption>
      <ul>{schedule()}</ul>
    </figure>
  </section>
  <section class="cd-faq cd-columns" id="faq">
    <h2>Common questions</h2>
    <div>
      <details>
        <summary>Who runs CreatorDesk?</summary>
        <p>CreatorDesk is the Instagram management service from <a href="/about/">Loveiko Labs</a>. The team behind our <a href="/apps/">iPhone apps</a> also manages Instagram accounts for creators.</p>
      </details>
      <details>
        <summary>Can I keep my current account?</summary>
        <p>Yes. We can work with your existing handle, profile photo and links. If you’re starting fresh, we’ll set up the account with you and help choose a profile photo.</p>
      </details>
      <details>
        <summary>Do I need to post every day?</summary>
        <p>You choose the pace with us. We build the schedule around the clips you have ready and how often you want to publish.</p>
      </details>
      <details>
        <summary>What is the private preview?</summary>
        <p>We invite professional Instagram accounts to <a href="{PREVIEW}">check their connection</a> and view recent Reels, reach and publishing quota. Signing in doesn’t publish anything or start a client project.</p>
      </details>
    </div>
  </section>
  <section id="contact" class="cd-contact">
    <div>
      <h2>Let’s plan your Reels.</h2>
      <p>Email us your Instagram handle and tell us what you’d like to post.</p>
    </div>
    <a class="cd-button" href="mailto:{INQUIRY_EMAIL}?subject=CreatorDesk%20inquiry">Contact us{icon("out")}</a>
  </section>
</div>
<script src="{HOME}covers.js?v=1" defer></script>'''


def resources(path):
    links = [(PREVIEW, "Private preview"), (PRIVACY, "Privacy policy"), (DELETION, "Data deletion")]
    items = "".join(f'<a href="{href}"' + (' aria-current="page"' if path == href else '') +
                    f'>{label}</a>' for href, label in links)
    return f'<nav class="cd-links" aria-label="Account and privacy">{items}</nav>'


def preview():
    return f'''<div class="cd-wrap cd-preview">
  <section class="cd-check cd-columns">
    <div class="cd-intro">
      <p class="cd-label">{icon("instagram")}Instagram account check</p>
      <h1>Private <em>preview</em></h1>
      <p class="cd-lead">Check your Instagram insights with CreatorDesk. This preview is for Creator and Business accounts invited by Loveiko Labs.</p>
      <a class="cd-button" href="{SIGN_IN}">Open preview{icon("out")}</a>
      <p class="cd-note">{icon("shield")}Signing in doesn’t publish anything.</p>
    </div>
    <div class="cd-report">
      <h2>What you’ll see</h2>
      <ul>
        <li>{icon("reach")}<div><strong>Daily reach</strong> Accounts reached each day for the last seven days.</div></li>
        <li>{icon("reel")}<div><strong>Recent Reels</strong> Links to up to three of your latest Reels on Instagram.</div></li>
        <li>{icon("quota")}<div><strong>Publishing activity</strong> How many posts you published through the API in the last 24 hours.</div></li>
      </ul>
      <nav aria-label="Your data">
        <a href="{PRIVACY}">Privacy policy</a>
        <a href="{DELETION}">Data deletion</a>
      </nav>
    </div>
  </section>
  <section class="cd-section">
    <h2>Before you sign in</h2>
    <ol>
      <li>If you manage the invited account, choose <strong>Open preview</strong>. You’ll see the Instagram insights page on <strong>creatordesk.loveikolabs.com</strong>.</li>
      <li>Select <strong>Continue via Instagram</strong>. In Meta, choose Instagram, select your business portfolio and share only the invited profile.</li>
      <li>Look for <strong>CreatorDesk</strong> and check the account and permissions. If the account is wrong, cancel and start again.</li>
    </ol>
  </section>
  <section class="cd-section">
    <h2>Why we ask for publishing access</h2>
    <p>CreatorDesk checks your username, the permissions you granted and your publishing quota. The publishing permission would let the app submit Reels. This preview only reads data. It does not upload videos, publish posts or send messages.</p>
  </section>
  <section class="cd-section">
    <h2>A separate publishing test</h2>
    <p>For Meta App Review, open the full invitation link in the review instructions. If the sign-in button is disabled, paste the same link into the App Review invitation field on the <a href="{SIGN_IN}/desk">reviewer sign-in page</a>.</p>
    <p>Publishing requires a separate invitation. You can preview the video, check the caption and account, and select <strong>Prepare</strong>. The Reel only goes public if you check the confirmation box and select <strong>Publish one Reel</strong>.</p>
  </section>
  <section class="cd-section">
    <h2>After the check</h2>
    <div>
      <p>Check your username and results. A new account may have no results yet. If the check fails, confirm that you selected only the invited account. For help, email <a href="mailto:{EMAIL}">{EMAIL}</a> without passwords, login codes or access tokens.</p>
      <p>The test does not connect your profile to a client project. You can revoke access in Meta. Read our <a href="{PRIVACY}">privacy policy</a> or <a href="{DELETION}">request data deletion</a>.</p>
    </div>
  </section>
</div>'''
