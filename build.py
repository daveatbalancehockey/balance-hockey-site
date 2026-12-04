"""Generates the static pages in public/ from the content below.

Run `python3 build.py` after editing, then commit public/. Images and PDFs live in
public/assets/media/ (copied off the old SportsEngine CDN).
"""
from pathlib import Path

MEDIA = {
    "banner_mk": "/assets/media/MKBalance_Update_large.png",
    "banner_home2": "/assets/media/converted_image_large.jpeg",
    "about": "/assets/media/shutterstock_266916179_large_large.jpg",
    "clinic": "/assets/media/High_Impact_Clinic_large.png",
    "3v3": "/assets/media/3v3_large.png",
    "5v5": "/assets/media/5v5_large.png",
    "klann": "/assets/media/jeremiah-headshot_2_large.jpg",
    "chase": "/assets/media/chase-headshot_large.jpg",
    "kelton": "/assets/media/kelton-v2-smaller-portraits_large.jpg",
    "tshirt": "/assets/media/tshirt_large.png",
    "phone": "/assets/media/phonecase_large.png",
    "hoodie": "/assets/media/Hoodie_large.png",
    "pc1": "/assets/media/8TPXcSEfvrG.webp",
    "pc2": "/assets/media/0mCry6HFKyQ.webp",
    "pc3": "/assets/media/FpxXUbXuQx5.webp",
    "lp1": "/assets/media/3Q_BjjyWwtC.webp",
    "lp2": "/assets/media/vSx-d5OgrcB.webp",
    "lp3": "/assets/media/FDcoTW_t5ZT.webp",
    "lp4": "/assets/media/AO2cQUm6vIK.webp",
}

NAV = [
    ("Home", "/"),
    ("About", "/about"),
    ("Programs", "/programs"),
    ("Coaching", "/coaching"),
    ("Parent's Corner", "/parents-corner"),
    ("Merch", "/merch"),
]

SUBNAV = {
    "Programs": [("MK10", "/mk10")],
    "Parent's Corner": [("Professional Coaching", "/professional-coaching"), ("Learn to Play", "/learn-to-play")],
}


def img(key, alt="", cls=""):
    return f'<img src="{MEDIA[key]}" alt="{alt}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} loading="lazy">'


def banner(key, alt="", href=None):
    inner = img(key, alt)
    return f'<a class="banner" href="{href}">{inner}</a>' if href else f'<div class="banner">{inner}</div>'


def page(path, title, section, body, sub=None, show_title=True, description=None, kicker=None):
    nav = "\n        ".join(
        f'<a href="{h}"{" class=on" if n == section else ""}>{n}</a>' for n, h in NAV
    )
    subnav = ""
    if section in SUBNAV:
        parent_href = dict(NAV)[section]
        tabs = [(section if section != "Parent's Corner" else "The Balance Blog", parent_href)] + SUBNAV[section]
        subnav = '<nav class="tabs">' + "".join(
            f'<a href="{h}"{" class=on" if (n == sub or (sub is None and h == parent_href)) else ""}>{n}</a>' for n, h in tabs
        ) + "</nav>"
    heading = ""
    if show_title:
        k = f'<p class="kicker">{kicker or section}</p>' if section != "Home" or kicker else ""
        heading = f'<section class="page-hero"><div class="wrap">{k}<h1>{title}</h1>{subnav}</div></section>'
    desc = description or "Balance Hockey Club of Rhode Island: Rhode Island's most dynamic ice hockey program."
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}{"" if path == "/" else " · Balance Hockey Club"}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d0d0d">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="/"><img src="/assets/badge.png" alt=""><span>Balance<small>Hockey Club · RI</small></span></a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu-links" aria-label="Menu"><span></span></button>
    <nav class="links" id="menu-links">
        {nav}
        <a class="cta" href="/join">Join the list</a>
    </nav>
  </div>
</header>
<main>
{heading}
{f'<div class="wrap content">{body}</div>' if show_title else body}
</main>
<footer class="site-footer">
  <div class="wrap cols">
    <div><img src="/assets/badge.png" alt="" class="f-badge"><p>Rhode Island's most dynamic ice hockey program.</p></div>
    <div><h4>Explore</h4>{"".join(f'<a href="{h}">{n}</a>' for n, h in NAV[1:])}</div>
    <div><h4>Get involved</h4><a href="/join">Join the mailing list</a><a href="/apply">Coach with us</a><a href="https://cottonbureau.com/people/balance-hockey-club-of-rhode-island" target="_blank" rel="noopener">Shop merch</a></div>
    <div><h4>Contact</h4><a href="tel:+14012919803">401-291-9803</a><a href="mailto:info@balancehockeyclub.com">info@balancehockeyclub.com</a><a href="https://twitter.com/BalanceHockeyRI">@BalanceHockeyRI</a></div>
  </div>
  <div class="wrap legal">© <span class="yr">2026</span> Balance Hockey Club of Rhode Island</div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""
    out = Path("public") / ("index.html" if path == "/" else path.strip("/") + ".html")
    out.write_text(html)


# ---------------------------------------------------------------- Home
COACHES = [
    ("klann", "Jeremiah Klann", "Director of Hockey Operations", "Former UHL pro and NCAA coach with a national reputation as a skills coach."),
    ("chase", "Chase Hatcher", "Director of Player Development", "OHL (London Knights, Peterborough Petes), USHL, and pro hockey in Germany and France."),
    ("kelton", "Kelton Hatcher", "Director of Defensive Tactics", "Four seasons and 150+ games in the OHL with the Sarnia Sting, then U Sports with Ontario Tech."),
]
page("/", "Balance Hockey Club of Rhode Island", "Home", f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="kicker">Balance Hockey Club · Rhode Island</p>
      <h1>Rhode Island's most dynamic ice hockey program.</h1>
      <p class="lede">Exclusive professional coaching, incredible opportunities to excel, and a supportive environment where players develop skills, forge connections and achieve success.</p>
      <div class="actions"><a class="button" href="/programs">Explore programs</a><a class="button ghost" href="/join">Join the mailing list</a></div>
    </div>
    <img class="hero-badge" src="/assets/badge.png" alt="Balance Hockey Club of Rhode Island badge">
  </div>
</section>

<section class="wrap section">
  <div class="feature">
    <a href="/mk10" class="feature-img">{img("banner_mk", "Together for high impact summer programs")}</a>
    <div>
      <p class="kicker">2026 Spring &amp; Summer</p>
      <h2>High Impact Summer Programs</h2>
      <p>Balance Hockey Club and MK10 Skills are teaming up for clinics, 3v3 and 5v5 programs this spring and summer.</p>
      <a class="button" href="/mk10">See the programs</a>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap section">
    <p class="kicker">The Balance difference</p>
    <h2>Professional coaches. No parent volunteers.</h2>
    <div class="cards three">
      <div class="card"><span class="num">01</span><h3>Professional coaching</h3><p>OHL, NCAA, European pro and prep school experience on every bench.</p></div>
      <div class="card"><span class="num">02</span><h3>Development first</h3><p>Individual skill work, hockey IQ and confidence, built drill by drill.</p></div>
      <div class="card"><span class="num">03</span><h3>A network of opportunity</h3><p>Relationships with prep schools, D1 and D3 programs, juniors and former NHL players.</p></div>
    </div>
  </div>
</section>

<section class="wrap section">
  <div class="section-head"><div><p class="kicker">Leadership</p><h2>Meet the coaches</h2></div><a class="more" href="/coaching">All coaching bios →</a></div>
  <div class="cards three">
    {"".join(f'<a class="person" href="/coaching#{k}">{img(k, n)}<div><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></div></a>' for k, n, r, b in COACHES)}
  </div>
</section>

<section class="wrap section">
  <div class="split">
    <a href="/professional-coaching" class="feature-img">{img("banner_home2", "Safety and success")}</a>
    <div>
      <p class="kicker">Parent's Corner</p>
      <h2>Why professional coaching is non-negotiable</h2>
      <p>Safety and skill development aren't separate goals. Read how expert coaching keeps young players safer while making them better.</p>
      <a class="button ghost dark" href="/professional-coaching">Read the article</a>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap cta-grid">
    <div>
      <h2>Interested in coaching with Balance?</h2>
      <p>We're growing and looking for enthusiastic, knowledgeable ice hockey coaches. If you bring energy, leadership and a commitment to helping players reach their potential, we want to hear from you.</p>
    </div>
    <a class="button light" href="/apply">Apply to coach</a>
  </div>
</section>
""", show_title=False)

# ---------------------------------------------------------------- About
page("/about", "About Us", "About", f"""
<div class="article">
{img("about", "Youth hockey players on the ice", "lead-img")}
<h3>Balance Hockey Club</h3>
<p>Balance Hockey Club is more than just a sports program—it’s a dynamic community designed to help players unlock their full potential both on and off the ice. With a focus on individual skill development, our program emphasizes building confidence, teaching hockey IQ, and fostering a deep understanding of the game. Every drill, scrimmage, and practice session is crafted to push players beyond their limits while celebrating personal growth and achievements. But we’re not just about individual excellence; at Balance Hockey Club, team success is rooted in camaraderie and unity. Players learn the value of collaboration, respect, and trust, forging bonds that last far beyond the rink. Our experienced professional coaches are dedicated mentors who inspire, guide, and challenge athletes to become leaders on their teams and in their communities. Whether you’re dreaming of going pro or simply seeking a place to grow your skills and passion, Balance Hockey Club offers an inclusive, high-energy environment that cultivates excellence. Join us and experience the thrill of discovering your potential, the joy of mastering the game, and the pride of being part of a championship program.</p>
<h3>The Balance Hockey Club difference</h3>
<p>What sets Balance Hockey Club apart is the exceptional caliber of our coaching staff. Comprised of award-winning members of the OHL, professional European hockey leagues, former collegiate players, professional skills coaches, prep school coaches, and current college coaches, our team represents the pinnacle of expertise and experience. Unlike other programs, we have a coaching staff that does not consist of parent volunteers. Instead, each coach is a dedicated professional, deeply committed to nurturing the next generation of athletes. Their unmatched insights and passion for ice hockey ensure that every player receives world-class guidance tailored to their development. At Balance Hockey Club, we’re proud to offer a program where players are coached by proven leaders who know what it takes to excel at the highest levels of the game.</p>
<h3>A network of opportunity</h3>
<p>Maintaining professional relationships with Private School, Division I and Division III coaches, Junior Programs, and past NHL players is a cornerstone of Balance Hockey Club’s success, in placing players at the next level. These connections provide invaluable opportunities for our players, from recruitment pathways to mentorship. By fostering respect and collaboration, we ensure our athletes benefit from a network of professional expertise.</p>
</div>
""")

# ---------------------------------------------------------------- Programs
page("/programs", "Programs", "Programs", f"""
<h3>2026 Spring and Summer Programs:</h3>
<div class="feature">
  <a href="/mk10" class="feature-img">{img("banner_mk", "MK10 and Balance summer programs")}</a>
  <div><h2>MK10 Skills Programs</h2><p>Clinics, 3v3 and 5v5 programs run with MK10 Skills this spring and summer.</p><a class="button" href="/mk10">View MK10 programs</a></div>
</div>
""")

page("/mk10", "MK10 Skills Programs", "Programs", f"""
<div class="cards three tiles">
{banner("clinic", "High Impact Clinic")}
{banner("3v3", "3v3")}
{banner("5v5", "5v5")}
</div>
<p class="note">Questions about a program? <a href="mailto:info@balancehockeyclub.com">Email us</a> or <a href="/join">join the mailing list</a> for updates.</p>
""", sub="MK10")

# ---------------------------------------------------------------- Coaching
def coach(key, name, role, bio):
    return f"""<div class="coach" id="{key}">
  <div>{img(key, name)}</div>
  <div><h3>{name}</h3><p class="role">{role}</p><p>{bio}</p></div>
</div>
"""


page("/coaching", "Coaching Leadership at Balance Hockey Club", "Coaching", f"""
<div class="callout"><div><h3>Want to join the staff?</h3><p>We're looking for professional coaches who love developing players.</p></div><a class="button" href="/apply">Apply to coach</a></div>
{coach("klann", "Jeremiah Klann", "Director of Hockey Operations",
 "Jeremiah played professional hockey in the United Hockey League and coached within the NCAA. He was mentored by Red Gendron, Todd Brost, and learned from David Hakstol. These coaches helped to develop his style and teaching philosophy. Through these mentorships he developed a national reputation as a skills coach. As an expert in skill development using his background in Sports Physiology and Physics, former NHL players Teemu Selänne, Tim Sweeney and Darien Hatcher, entrusted him with the skill development of their family members. His approach to skill development is not exclusive to older players. He has worked with players at the Learn to Skate level through professional. What is exclusive to his approach is the success. He has placed dozens of players in New England Prep Schools, Juniors, and European professional teams.")}
{coach("chase", "Chase Hatcher", "Director of Player Development",
 "Chase Hatcher played 3 seasons in the Ontario Hockey League for the London Knights and the Peterborough Petes and additionally played a season in the United States Hockey League, for both the Muskegon Lumberjacks and the Tri City Storm. After juniors he went on to play Division III hockey at Salve Regina University. It is also at Salve Regina University where Chase began his coaching career. Chase was the defensive coach for two seasons, making it to the Men's Division III National Championship game in his first season. After university, Chase went on to play two seasons in the Southern Pro Hockey League and then went to play professional hockey in Germany the Weserstars Bremen and France for the Morzine-Avoriaz Penguins. While in Europe, Chase served as the skills and development coach for younger teams within the previous organizations.")}
{coach("kelton", "Kelton Hatcher", "Director of Defensive Tactics",
 "Kelton Hatcher played 4 seasons and over 150 games in the Ontario Hockey League for the Sarnia Sting, during that time he was coached by formal NHL players and played with and against many players in the league today. After graduating from the OHL Kelton continued to play Division 1 hockey in Canada for the Ontario Tech Ridgebacks. He looks forward to coaching at Balance Hockey Club.")}
""")

# ---------------------------------------------------------------- Parent's Corner
POSTS = [
    ("Why Spring is the Secret Season for New Mites", "/assets/media/from-first-steps-to-first-games-why-spring-is-the-secret-season-for-new-mites__1_.pdf"),
    ("Is your 10U on track? What every parent should be asking themselves.", "/assets/media/is-your-10u-player-on-track-age-specific-hockey-benchmarks-for-rhode-island-youth-hockey-families.pdf"),
    ("How to Choose the Right Club?", "/assets/media/how-to-choose-the-best-youth-hockey-club-in-rhode-island-5-questions-every-parent-should-ask.pdf"),
    ("Development vs. Winning: Why Hockey Teams That Focus on Character Create Better Players", "/assets/media/development-vs-winning-why-rhode-island-hockey-teams-that-focus-on-character-create-better-players-and-happier-kids.pdf"),
    ("The Foundation of Greatness: Why Skating is the Most Important Skill", "/assets/media/the-foundation-of-greatness-why-skating-is-the-most-important-skill-in-youth-hockey-development.pdf"),
]
page("/parents-corner", "The Balance Blog", "Parent's Corner", '<div class="posts">\n'
     + "\n".join(f'<a href="{u}" target="_blank" rel="noopener"><span class="tag">PDF guide</span>{t}<span class="go">Read →</span></a>' for t, u in POSTS)
     + "\n</div>")

page("/professional-coaching", "Professional Coaching is Non-Negotiable", "Parent's Corner", f"""<div class="article">
<h2>Safety and Success: Why Professional Coaching is Non-Negotiable in Youth Hockey</h2>
{img("pc1", "Professional youth hockey coaching")}
<p>Every parent watching their child step onto the ice for the first time experiences that familiar mix of pride and concern. Hockey is an incredible sport: it builds character, teaches teamwork, and creates memories that last a lifetime. But let's be honest: it's also a fast, physical game where proper instruction isn't just about improving performance. It's about keeping kids safe.</p>
<p>When you're evaluating youth hockey programs in Rhode Island, the quality of coaching should be at the top of your checklist. Not just because better coaches develop better players (though they absolutely do), but because professional coaching is the foundation of a safe hockey environment. The difference between a well-coached program and a well-intentioned but under-qualified one can literally be the difference between a child who thrives and one who gets hurt.</p>
<h3>The Hidden Cost of the Parent-Volunteer Model</h3>
<p>Many youth hockey programs across Rhode Island rely heavily on parent volunteers to fill coaching positions. These are good people with the best intentions: parents who love the game and want to give back. That dedication deserves recognition.</p>
<p>But here's what often gets overlooked: coaching youth hockey safely requires specific expertise that goes far beyond knowing the rules or having played recreationally years ago.</p>
<p>Youth hockey coaches need to understand biomechanics: how young bodies move and develop. They need to recognize the early warning signs of improper technique that could lead to injury months or years down the road. They need to know how to teach edge work that prevents dangerous collisions, proper body positioning that protects joints, and skating mechanics that build speed while maintaining control.</p>
<p>This isn't knowledge you pick up from watching NHL games or coaching your kid's team for a season or two. It comes from years of high-level playing experience, formal coaching education, and countless hours spent specifically working with youth athletes. The volunteer parent-coach model, while admirable in spirit, simply cannot provide the depth of expertise that keeps young players safe as the speed and physicality of the game increase.</p>
<h3>How Professional Coaches Create Safer Players</h3>
<p>Professional coaches with extensive playing backgrounds: particularly those who've competed at junior, college, or professional levels: bring a completely different level of safety awareness to youth hockey training in Rhode Island.</p>
<h4>PROPER SKATING MECHANICS PREVENT INJURIES</h4>
<p>The foundation of hockey safety is skating technique. Players with strong edge work and proper body positioning are far less likely to lose control and collide dangerously with boards, other players, or the ice itself.</p>
<p>Professional coaches know how to teach:</p>
<ul>
<li>Inside and outside edge control that allows players to stop, turn, and change direction without losing balance</li>
<li>Proper knee bend and hip positioning that protects joints and creates stability</li>
<li>Head-up skating posture that maintains awareness of surroundings and prevents blindside impacts</li>
<li>Stride mechanics that generate power without compromising balance</li>
</ul>
<p>These aren't just performance enhancements: they're injury prevention fundamentals. When young players develop these skills early under expert guidance, they build habits that protect them throughout their hockey careers.</p>
<h4>TEACHING SMART, PHYSICAL PLAY</h4>
<p>As players advance beyond the 8U level, hockey becomes increasingly physical. Body contact, while regulated, is part of the game. Professional coaches understand how to prepare players for this reality safely.</p>
<p>They teach age-appropriate checking mechanics, how to protect yourself along the boards, and the difference between playing physical hockey and playing dangerous hockey. They recognize when a player isn't ready for contact situations and know how to build them up progressively.</p>
<p>Parent volunteers, no matter how well-intentioned, often lack this nuanced understanding. They may inadvertently encourage techniques that work in lower-level recreational play but become dangerous as competition intensifies.</p>
<h4>IDENTIFYING AND CORRECTING RISKY HABITS EARLY</h4>
<p>Here's something most parents don't realize: many of the injuries in youth hockey don't happen suddenly: they develop over time through repeated stress from improper technique.</p>
<p>Professional coaches with extensive playing experience can spot these risky patterns immediately:</p>
<ul>
<li>Skating with excessive forward lean that stresses the lower back</li>
<li>Poor stopping technique that puts unnecessary strain on knees</li>
<li>Stick-handling posture that creates shoulder problems</li>
<li>Shooting mechanics that can lead to hip or groin injuries</li>
</ul>
<p>They don't just see these issues: they know exactly how to correct them with specific drills and progressive skill-building. This kind of proactive injury prevention is something you simply cannot get from even the most dedicated volunteer coach who lacks that high-level technical background.</p>
{img("pc2", "Coach teaching youth hockey players")}
<h3>The Safety-Development Connection</h3>
<p>One of the most important things to understand about professional coaching in youth hockey is this: safety and skill development aren't separate goals: they're the same thing.</p>
<p>When coaches teach proper technique from the beginning, they're simultaneously making players safer and more effective. A player with excellent edge work isn't just less likely to fall awkwardly: they're also faster, more agile, and more capable of making plays. A player who understands proper body positioning isn't just protecting their joints: they're also winning more battles for the puck.</p>
<p>This is why the exclusive professional coaching model creates such a profound difference. At facilities focused on this approach, every practice, every drill, and every piece of feedback reinforces both safety and skill simultaneously. There's no compromise, no "we'll focus on safety this week and skill development next week." It's all integrated into one comprehensive development philosophy.</p>
<h3>What to Look for in Rhode Island Hockey Teams</h3>
<p>If you're evaluating youth hockey programs in Rhode Island with safety as a priority (and you should be), here are the critical questions to ask:</p>
<p><strong>What is the coaching staff's playing background?</strong> Look for programs where coaches have competed at high levels: junior hockey, college, or professional leagues. This experience translates directly into safer, more effective instruction.</p>
<p><strong>Is coaching exclusively handled by professionals, or do parent volunteers fill roles?</strong> Programs with exclusive professional coaching eliminate the safety gaps that can emerge when well-meaning but under-qualified volunteers handle significant instruction.</p>
<p><strong>How do coaches teach skating fundamentals?</strong> This should be a detailed, specific answer that demonstrates deep technical knowledge, not generic responses about "teaching them to go fast."</p>
<p><strong>What safety certifications and coaching education do staff members hold?</strong> Professional coaches invest in continuing education through organizations like USA Hockey and maintain up-to-date safety certifications.</p>
<p><strong>How does the program approach physical play and body contact preparation?</strong> Quality programs have clear, progressive systems for teaching players to play physically while staying safe.</p>
<h3>The Balance Hockey Club Difference</h3>
<p>At Balance Hockey Club, exclusive professional coaching isn't just a marketing phrase: it's the cornerstone of everything we do. Our coaching staff consists entirely of coaches with extensive high-level playing experience who understand youth development from both technical and safety perspectives.</p>
<p>We've built our programs around the understanding that parents are trusting us with their most precious assets. That responsibility drives our commitment to:</p>
<ul>
<li>Teaching proper skating mechanics that prevent injuries while building speed and agility</li>
<li>Developing hockey IQ that helps players make smart decisions and avoid dangerous situations</li>
<li>Providing personalized instruction that identifies and corrects risky habits before they cause problems</li>
<li>Creating age-appropriate skill progressions that never push players beyond their physical readiness</li>
<li>Maintaining small coach-to-player ratios that ensure every athlete gets the attention they need to develop safely</li>
</ul>
<p>Our coaches don't just show up and run drills: they understand the biomechanics of youth athletes, recognize the early warning signs of improper technique, and know exactly how to build skills progressively in ways that keep players healthy and developing properly.</p>
{img("pc3", "Balance Hockey Club players")}
<h3>The Investment That Matters Most</h3>
<p>Youth hockey in Rhode Island offers incredible opportunities for young athletes to grow, challenge themselves, and build lifelong memories. But these opportunities should never come at the cost of a child's safety or long-term health.</p>
<p>Choosing a program with exclusive professional coaching might represent a different investment than recreational leagues staffed by parent volunteers, but it's an investment that pays dividends in ways that matter most: your child develops proper technique from day one, builds habits that protect them throughout their playing career, and learns from coaches who have the expertise to keep them safe while helping them reach their potential.</p>
<p>When you're evaluating hockey training programs in Rhode Island, don't settle for "good enough" when it comes to coaching quality. The right program provides both the safety and the skill development your child deserves: and in hockey, those two things are inseparable.</p>
<p>Your child's hockey journey should be challenging, rewarding, and above all, safe. That starts with professional coaching that never compromises on either excellence or player well-being.</p>
<p>Ready to learn more about our exclusive professional coaching approach? <a href="/coaching">Visit Balance Hockey Club</a> to discover how our staff's high-level experience creates a safer, more effective development environment for Rhode Island youth hockey players.</p>
</div>""", sub="Professional Coaching")

page("/learn-to-play", "Learn to Play the Balance Way", "Parent's Corner", f"""<div class="article">
<h2>First Steps on the Ice: Join Our Learn to Play Program at Balance Hockey Club</h2>
{img("lp1", "First steps on the ice: join our Learn to Play program")}
<p>There is a singular, transformative moment that every hockey player remembers: the first time their blades hit the fresh ice, the crisp chill of the rink hitting their face, and the sudden, exhilarating realization that they are part of something much bigger than a game. At <strong>Balance Hockey Club</strong>, we don't just teach kids how to skate; we invite them into a legacy of excellence and a community that fosters growth both on and off the ice.</p>
<p>If you are a parent in the Rhode Island area looking to introduce your child to the greatest sport on earth, the search ends here. Our <strong>Learn to Play Program</strong> is meticulously designed to take beginners from their first wobbling steps to confident glides, all while under the watchful eyes of the most elite professional coaching staff in the region.</p>
<h3>Why the Foundation Matters: The Balance Hockey Philosophy</h3>
<p>In the world of youth sports, the beginning is the most critical phase. This is where a child’s relationship with physical activity, competition, and teamwork is forged. Unlike many other programs that rely on well-meaning parent volunteers, Balance Hockey Club is built on a foundation of <strong>Professionalism and Elite Mentorship</strong>.</p>
<p>We believe that every child deserves access to high-level instruction from day one. By prioritizing individual skill development and building "Hockey IQ" from the ground up, we ensure that our athletes don't just play the game: they understand it. Our mission is to unlock the full potential of every participant, transforming initial curiosity into a lifelong passion for the sport.</p>
<h3>The Professional Difference: Expert Coaching from the Start</h3>
<p>What truly sets Balance Hockey Club apart from any other program in Rhode Island is the caliber of our leadership. We take immense pride in the fact that our players are taught by experts who have lived the game at its highest levels.</p>
<p>Our coaching roster is a "Who's Who" of hockey excellence, featuring:</p>
<ul>
<li><strong>Professional European League Veterans</strong> who bring international tactical expertise.</li>
<li><strong>Former OHL Standouts</strong> with a deep understanding of the competitive path.</li>
<li><strong>NCAA Collegiate Coaches</strong> who know exactly what it takes to reach the next level.</li>
<li><strong>Award-Winning Skills Specialists</strong> dedicated to the mechanics of the game.</li>
</ul>
<p>When your child joins our Learn to Play program, they aren't just learning from a "coach": they are being mentored by professionals who have dedicated their lives to the sport. This ensures that the technical habits formed in the first few weeks are the same habits used by professionals. We believe in quality over convenience, and that shows in every drill and every instruction.</p>
<p>You can learn more about the incredible individuals shaping our athletes on our <a href="/coaching">Coaching and Leadership page</a>.</p>
{img("lp2", "Professional coaching for beginners")}
<h3>Safety and Fun: A Supportive Environment for Beginners</h3>
<p>For many parents, the primary concern when starting hockey is safety. At Balance Hockey Club, safety isn't just a protocol: it’s a pillar of our program. Under the guidance of our Medical Director, Adam Czynski, we maintain a training environment that prioritizes the physical well-being of every child.</p>
<p>We understand that the ice can be intimidating. That’s why our Learn to Play curriculum is structured to build confidence through small wins. We break down complex movements into manageable pieces:</p>
<ul>
<li><strong>Falling and Getting Up:</strong> Teaching kids how to fall safely is the first step to removing the fear of failure.</li>
<li><strong>Balance and Stance:</strong> Establishing a strong center of gravity: the "Balance" in our name.</li>
<li><strong>Forward Strides:</strong> Turning a walk into a glide.</li>
<li><strong>Stopping and Turning:</strong> Mastering control and agility.</li>
</ul>
<p>By making the learning process fun and engaging, we remove the pressure of performance and replace it with the joy of discovery. We use games, interactive drills, and positive reinforcement to ensure that every session ends with a smile and a "When can we come back?"</p>
<h3>Building More Than Just Athletes</h3>
<p>Hockey is a unique teacher. It requires a level of perseverance and coordination that few other sports can match. At Balance Hockey Club, we leverage these challenges to cultivate character. When a child learns to balance on a thin blade of steel, they are learning resilience. When they pass the puck to a teammate, they are learning unity.</p>
<p>Our program emphasizes:</p>
<ul>
<li><strong>Camaraderie:</strong> Building bonds that last far beyond the rink.</li>
<li><strong>Confidence:</strong> The pride that comes from mastering a difficult new skill.</li>
<li><strong>Discipline:</strong> Understanding the value of practice and focus.</li>
<li><strong>Respect:</strong> Learning to value teammates, coaches, and the game itself.</li>
</ul>
<p>We are not just building hockey players; we are developing the next generation of leaders in the Rhode Island community. Whether your child dreams of the NHL or simply wants a fun weekend activity, the lessons learned at Balance Hockey Club will serve them for a lifetime.</p>
{img("lp3", "Building more than athletes")}
<h3>What Comes Next? A Path to Excellence</h3>
<p>The Learn to Play program is just the beginning of the journey at Balance Hockey Club. We offer a comprehensive roadmap for players to grow as their skills evolve. We don't believe in "one and done" sessions; we believe in a continuous cycle of improvement.</p>
<p>Once your child has mastered the basics of our beginner program, they are invited to explore our more advanced offerings, including:</p>
<ul>
<li><strong>Mite Skill Development:</strong> Specifically for athletes under age 9 who are ready to take the next step. Learn more at <a href="/programs">Spring and Summer Mite Skill Development</a>.</li>
<li><strong>Skills Clinics:</strong> Focused training sessions to sharpen specific aspects of the game. Explore our <a href="/mk10">Skills Clinics</a>.</li>
<li><strong>Competitive Teams:</strong> For those ready to test their skills in a team environment. View <a href="/programs">Spring and Summer Team Information</a>.</li>
</ul>
<h3>Join the Balance Hockey Club Family Today</h3>
<p>Rhode Island has a rich hockey history, and at Balance Hockey Club, we are proud to be the most dynamic chapter of that story. We invite you to bring your child to the rink and witness the Balance Difference firsthand. Our commitment to professional coaching, individual development, and a supportive community is unmatched.</p>
<p>Don't let your child miss out on the opportunity to start their hockey journey the right way. We provide the tools, the expertise, and the environment: your child provides the spark.</p>
{img("lp4", "Ready to get started")}
<h4>READY TO GET STARTED?</h4>
<ul>
<li><strong>Learn more about us:</strong> Visit our <a href="/about">About Us</a> page to see our mission in action.</li>
<li><strong>Explore all programs:</strong> Check out our full list of <a href="/programs">Programs</a> to find the perfect fit.</li>
<li><strong>Gear Up:</strong> Stop by our <a href="/merch">Merch Shop</a> to look like a pro from day one.</li>
</ul>
<p>Big things are coming to Rhode Island hockey: be a part of the movement.</p>
<p>For more updates, stories from the ice, and training tips, keep an eye on <a href="/parents-corner">The Balance Blog</a>. We can't wait to see you at the rink and help your child take those incredible first steps on the ice!</p>
<p><em>The Balance Hockey Club Team</em></p>
<p><strong>About Balance Hockey Club:</strong><br>Located in Rhode Island, Balance Hockey Club is a premier ice hockey training organization dedicated to individual skill development and high-level coaching. By employing only professional coaches, we ensure that every athlete, from beginner to elite, receives the best instruction possible to elevate their game and unlock their potential. Visit balancehockeyclub.com for more information.</p>
</div>""", sub="Learn to Play")

# ---------------------------------------------------------------- Merch
STORE = "https://cottonbureau.com/people/balance-hockey-club-of-rhode-island"
page("/merch", "Merch Shop", "Merch", f"""
<p class="lede-dark">Gear up in Balance colors. Everything ships from our Cotton Bureau store.</p><a class="button" href="{STORE}" target="_blank" rel="noopener">Visit the merch store</a>
<div class="merch">
  <div><a class="button" href="https://cottonbureau.com/p/9TAPGR/shirt/balance-hockey-t-shirt" target="_blank" rel="noopener">Order the t-shirt</a>{img("tshirt", "Balance Hockey t-shirt")}</div>
  <div><a class="button" href="https://cottonbureau.com/p/K3VJ6Y/phonecase/balance-your-phone" target="_blank" rel="noopener">Order the phone case</a>{img("phone", "Balance Hockey phone case")}</div>
  <div><a class="button" href="https://cottonbureau.com/p/9TAPGR/shirt/balance-hockey-t-shirt" target="_blank" rel="noopener">Order the hoodie</a>{img("hoodie", "Balance Hockey hoodie")}</div>
</div>
""")

# ---------------------------------------------------------------- Forms (same questions as the SportsEngine registration forms)
HONEYPOT = '<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'


def checks(name, options, required=False):
    req = ' data-required="1"' if required else ""
    boxes = "".join(f'<label class="opt"><input type="checkbox" name="{name}" value="{o}"> {o}</label>' for o in options)
    return f'<div class="checks"{req}>{boxes}</div>'


def radios(name, options, required=False):
    req = " required" if required else ""
    return '<div class="checks">' + "".join(
        f'<label class="opt"><input type="radio" name="{name}" value="{o}"{req}> {o}</label>' for o in options
    ) + "</div>"


def group(legend, inner, required=False):
    star = " *" if required else ""
    return f'<fieldset><legend>{legend}{star}</legend>{inner}</fieldset>'


BIRTH_YEARS = ["U18", "U16"] + [str(y) for y in range(2010, 2020)] + ["2020 and Younger"]

page("/join", "Join Our Mailing List", "Join", f"""
<p>Get updates on programs, tryouts, and club news.</p>
<form data-form="mailing_list">
  <div class="row">
    <label>Parent/Guardian First Name *<input name="first_name" required autocomplete="given-name"></label>
    <label>Parent/Guardian Last Name *<input name="last_name" required autocomplete="family-name"></label>
  </div>
  <div class="row">
    <label>Player First Name *<input name="player_first_name" required></label>
    <label>Player Last Name *<input name="player_last_name" required></label>
  </div>
  <div class="row">
    <label>Player Birth Year *
      <select name="player_birth_year" required><option value="">Make Selection</option>{"".join(f"<option>{y}</option>" for y in BIRTH_YEARS)}</select>
    </label>
    <label>Current Team *<input name="current_team" required></label>
  </div>
  {group("What programs are you interested in?", checks("programs", ["Mite Development", "Skills Programs", "Spring Summer Teams", "Coaching Opportunities", "General Information"], True), True)}
  <label>Instagram handle (needed for the Pure Hockey giveaway)<input name="instagram"></label>
  <div class="row">
    <label>Email *<input type="email" name="email" required autocomplete="email"></label>
    <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
  </div>
  {HONEYPOT}
  <button class="button" type="submit">Join the list</button>
  <p class="status" role="status"></p>
</form>
""", description="Join the Balance Hockey Club mailing list.", kicker="Stay in the loop")

STATES = "AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY AB BC MB NB NL NT NS NU ON PE QC SK YT PR".split()

page("/apply", "Balance Hockey Club Coaching Application", "Coaching", f"""
<p><strong>Welcome to the Balance Hockey Club Coaching Application.</strong> Thank you for your interest in working with Balance Hockey Club as a member of our coaching group. We are committed to building a positive, competitive, and development-focused environment for our athletes, and our coaches play a vital role in shaping that experience. This application helps us learn more about your background, coaching philosophy, and the unique strengths you can bring to our program.</p>
<p>Our team will carefully review your submission and follow up within <strong>5 business days</strong>. Questions? Email <a href="mailto:info@balancehockeyclub.com">info@balancehockeyclub.com</a>.</p>
<form data-form="coach_application">
  <h3>Information</h3>
  <div class="row">
    <label>First Name *<input name="first_name" required autocomplete="given-name"></label>
    <label>Last Name *<input name="last_name" required autocomplete="family-name"></label>
  </div>
  <div class="row">
    <label>Middle Initial<input name="middle_initial" maxlength="2"></label>
    <label>Birthdate *<input type="date" name="birthdate" required></label>
  </div>
  <label>Address 1 *<input name="address1" required autocomplete="address-line1"></label>
  <label>Address 2<input name="address2" autocomplete="address-line2"></label>
  <div class="row">
    <label>City *<input name="city" required autocomplete="address-level2"></label>
    <label>State/Province *<select name="state" required><option value="">Select</option>{"".join(f'<option{" selected" if s == "RI" else ""}>{s}</option>' for s in STATES)}</select></label>
  </div>
  <div class="row">
    <label>Zip *<input name="zip" required autocomplete="postal-code"></label>
    <label>Contact Telephone *<input type="tel" name="phone" required autocomplete="tel"></label>
  </div>
  <label>Email Address *<input type="email" name="email" required autocomplete="email"></label>

  <h3>Coaching Role</h3>
  {group("Desired Role (select all that apply)", checks("desired_role", ["Head Coach", "Assistant Coach", "Skills/Development Coach", "Goalie Coach"], True), True)}
  {group("Age groups you prefer to work with (select all that apply)", checks("age_groups", ["Mite Development", "U8", "U10", "U12", "U14", "U16", "U19"], True), True)}
  {group("Preferred Skill Level (select all that apply)", checks("skill_level", ["Recreational", "Travel", "Elite", "Junior Varsity", "Varsity", "Juniors"], True), True)}

  <h3>Coaching Experience</h3>
  <label>Years of Coaching Experience *<input name="years_experience" required></label>
  {group("USA Hockey CEP Level", radios("usa_hockey_cep", ["None", "Level 1", "Level 2", "Level 3", "Level 4", "Level 5"], True), True)}
  {group("Hockey Canada National Coaching Certification Program Level", checks("hockey_canada_nccp", ["None", "Coach 1", "Coach 2", "Development 1", "High Performance 1", "Instructional Stream"], True), True)}
  <label>Additional Coaching Experience<textarea name="additional_experience" rows="3"></textarea></label>
  <label>Relevant Playing Experience *<textarea name="playing_experience" rows="3" required></textarea></label>
  <label>Previous Teams Coached (with years) *<textarea name="previous_teams" rows="3" required></textarea></label>
  <label>Coaching Specialties (Skills, Defense, Goaltending, etc.)<input name="specialties"></label>

  <h3>Coaching Philosophy</h3>
  <label>Describe your coaching style or philosophy *<textarea name="philosophy" rows="4" required></textarea></label>
  <label>What are your priorities for player development? *<textarea name="development_priorities" rows="4" required></textarea></label>
  <label>How do you handle discipline, motivation, and team culture? *<textarea name="discipline_culture" rows="4" required></textarea></label>

  <h3>Availability</h3>
  {group("Availability (Days)", checks("days", ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], True), True)}
  {group("Times", checks("times", ["Mornings", "Afternoons", "Evenings"], True), True)}

  <h3>Additional Information</h3>
  {group("Do you hold current First Aid/CPR Certification?", radios("first_aid_cpr", ["Yes", "No"]))}
  {group("Are you willing to attend coaches’ meetings and training sessions?", radios("attend_meetings", ["Yes", "No"], True), True)}
  {group("Are you willing to undergo a background check?", radios("background_check", ["Yes", "No"], True), True)}

  <h3>Acknowledgment</h3>
  <label>I certify that all information provided in this application is accurate. Type your full name to sign. *<input name="signature" required></label>
  {HONEYPOT}
  <button class="button" type="submit">Submit application</button>
  <p class="status" role="status"></p>
</form>
""", description="Apply to coach with Balance Hockey Club.", kicker="Coach with us")

print("built", len(list(Path("public").glob("*.html"))), "pages")
