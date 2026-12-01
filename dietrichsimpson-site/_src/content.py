"""All site copy, reproduced from dietrichsimpson-site-content-and-links.docx.

Edit text here, then run `python3 _src/build.py` to regenerate the HTML pages.
Nothing in this file is invented: titles, dates, metrics, and links come from the document.
"""

SITE = "https://dietrichsimpson.com"
NAME = "Dietrich Simpson"
LINKEDIN = "https://www.linkedin.com/in/dietrich-simpson-317a29451/"
VIMEO_EMBED = "https://player.vimeo.com/video/145676366"
VIMEO_TITLE = "Manta Ford - Patisserie - AmericanDream, a Driving the American Dream campaign spot"

ABC6 = "https://abc6onyourside.com/features/toys-for-tots/rock-city-church-partners-with-abc-6-for-toys-for-tots"
FOX28 = "https://myfox28columbus.com/features/good-day-extra/rock-city-church-gears-up-for-christmas-with-toy-drive-and-outreach-events-in-columbus"

# Page titles and meta descriptions (Section 08)
META = {
    "/": ("Dietrich Simpson", "Dietrich Simpson is a Director of Marketing & Communications leading multi-campus campaigns, broadcast media, and custom web products out of Columbus, Ohio. Available for select consulting projects."),
    "/work": ("Work | Dietrich Simpson", "Campaigns, sites, and communications systems by Dietrich Simpson."),
    "/services": ("Services | Dietrich Simpson", "Available for select consulting projects. Brand and campaign strategy, website build or rebuild, and communications systems."),
    "/contact": ("Contact | Dietrich Simpson", "Tell me what you are working on. I will write back."),
    "/404": ("Page not found | Dietrich Simpson", "Dietrich Simpson leads marketing and communications for Rock City Church. Available for select consulting projects in brand and campaign strategy, website build or rebuild, and communications systems."),
}

# Filters on /work (Section 04)
FILTERS = [("all", "All"), ("marketing", "Marketing"), ("communications", "Communications"), ("web", "Web"), ("brand", "Brand campaigns")]

# The 12 case studies, in Work page order (Sections 04 and 07).
# card_body = text on the /work card; lede = text on the case study page.
# drawer_lede is set only where the document says the drawer differs from the page.
# image = expected screenshot file. When it is missing from assets/img, the build
# shows a typographic cover (cover_top / cover_bottom) instead.
WORK = [
    dict(
        slug="driving-the-american-dream",
        title="Ford × Manta — Driving the American Dream",
        meta_title="Ford × Manta — Driving the American Dream | Dietrich Simpson",
        meta_desc="October 2015 Ford Transit and Transit Connect campaign with Manta Media: a survey of 1,202 small business owners and $5,000 van-upfit awards for three owners, including two in Columbus.",
        tag="Brand campaigns · October 2015",
        filters=["marketing", "brand"],
        card_body="I ran this October 2015 campaign for Ford Transit and Transit Connect commercial work vans, in partnership with Manta Media. The campaign paired a survey of 1,202 small business owners with $5,000 van-upfit awards for three small business owners, including two in Columbus.",
        lede="I ran this October 2015 campaign for Ford Transit and Transit Connect commercial work vans, in partnership with Manta Media.",
        video=True,
        video_caption="Campaign spot featuring La Patisserie, one of the three award recipients.",
        image="work-driving-the-american-dream.jpg",
        image_alt="Still from the Driving the American Dream campaign spot featuring La Patisserie",
        cover_top="Brand campaigns", cover_bottom="October 2015",
        facts=[("Partners", "Ford and Manta Media"), ("Year", "October 2015"), ("Type", "Brand campaign")],
        links=[("Watch campaign spot →", "https://vimeopro.com/levitate/transportation/video/145676366"),
               ("Ford Media Center release →", "https://media.lincoln.com/content/fordmedia/fna/us/en/news/2015/10/01/entrepreneurs-rely-on-flexible-tech-savvy-vehicles.html"),
               ("Manta →", "https://www.manta.com")],
        did="I ran Driving the American Dream, Ford and Manta Media’s October 2015 campaign for Ford Transit and Transit Connect commercial work vans. The campaign paired a Manta survey of 1,202 small business owners with $5,000 van-upfit awards for three small business owners, including two in Columbus.",
    ),
    dict(
        slug="rock-city-church",
        title="Rock City Church",
        meta_title="Rock City Church | Dietrich Simpson",
        meta_desc="Marketing, communications, and digital/web leadership for Rock City Church, including the live site at rockcitychurch.tv, plus Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, and the Toys for Tots partnership with ABC 6 / FOX 28.",
        tag="Website · Marketing, Communications & Broadcast",
        filters=["marketing", "communications", "web"],
        card_body="Marketing, communications, and digital/web leadership for Rock City Church, including the live site at rockcitychurch.tv. I ran the church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the Toys for Tots partnership with ABC 6 / FOX 28.",
        lede="Marketing, communications, and digital/web leadership for Rock City Church, including the live site at rockcitychurch.tv, plus Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, and the Toys for Tots partnership with ABC 6 / FOX 28.",
        drawer_lede="Marketing, communications, and digital/web leadership for Rock City Church, including the live site at rockcitychurch.tv. I ran the church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the Toys for Tots partnership with ABC 6 / FOX 28.",
        image="work-rock-city-church.jpg",
        image_alt="The Rock City Church website at rockcitychurch.tv",
        cover_top="Website", cover_bottom="Marketing, Communications & Broadcast",
        facts=[("Client", "Rock City Church"), ("Role", "Director of Marketing & Communications"), ("Type", "Website, marketing, communications & broadcast")],
        links=[("Visit the site →", "https://rockcitychurch.tv"), ("Watch ABC 6 segment →", ABC6), ("Watch FOX 28 segment →", FOX28)],
        did="I lead marketing and communications for Rock City Church, across five campuses plus online, television, and prison ministry audiences. I plan campaigns, direct the message across email, SMS, social, web, and app, and I build and oversee websites, including the live site at rockcitychurch.tv. I also ran Rock City Church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the church’s Toys for Tots partnership with ABC 6 / FOX 28. That work includes an ABC 6 Toys for Tots and Christmas Eve interview in December 2023 and an ABC 6 / FOX 28 Good Day Extra interview in November 2024 on Christmas outreach and Toys for Tots.",
    ),
    dict(
        slug="christmas-tv-toys-for-tots",
        title="Christmas TV & Toys for Tots",
        meta_title="Christmas TV & Toys for Tots | Dietrich Simpson",
        meta_desc="I ran Rock City Church's Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the church's Toys for Tots partnership with ABC 6 / FOX 28.",
        tag="Broadcast & community campaigns · Rock City Church",
        filters=["marketing", "communications", "brand"],
        card_body="I ran Rock City Church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the church’s Toys for Tots partnership with ABC 6 / FOX 28.",
        lede="I ran Rock City Church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the church’s Toys for Tots partnership with ABC 6 / FOX 28.",
        image="work-christmas-tv-toys-for-tots.jpg",
        image_alt="Studio interview from the December 2023 ABC 6 Toys for Tots and Christmas Eve segment",
        cover_top="Broadcast & community campaigns", cover_bottom="Rock City Church",
        facts=[("Client", "Rock City Church"), ("Role", "Director of Marketing & Communications"), ("Type", "Broadcast & community campaigns")],
        links=[("Watch ABC 6 segment →", ABC6), ("Watch FOX 28 segment →", FOX28)],
        did="I ran Rock City Church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the church’s Toys for Tots partnership with ABC 6 / FOX 28. That work includes an ABC 6 Toys for Tots and Christmas Eve interview in December 2023 and an ABC 6 / FOX 28 Good Day Extra interview in November 2024 on Christmas outreach and Toys for Tots.",
    ),
    dict(
        slug="year-15-social-and-communications",
        title="Year 15 social and communications",
        meta_title="Year 15 social and communications | Dietrich Simpson",
        meta_desc="Led marketing and communications across five campuses, plus online, television, and prison ministry audiences. Directed messaging across email, SMS, social, web, and app.",
        tag="Marketing & Communications · 2025–2026",
        filters=["marketing", "communications"],
        card_body="Led marketing and communications across five campuses, plus online, television, and prison ministry audiences. Directed messaging across email, SMS, social, web, and app.",
        lede="Led marketing and communications across five campuses, plus online, television, and prison ministry audiences. Directed messaging across email, SMS, social, web, and app.",
        result="22,280,000 impressions, 938,150 engagements, 30,710 in follower growth, and 1,830 posts in Year 15 (Sep 2025–Aug 2026).",
        hover_stat="22,280,000 impressions",
        cover_top="Marketing & Communications", cover_bottom="2025–2026",
        facts=[("Client", "Rock City Church"), ("Role", "Director of Marketing & Communications"), ("Year", "2025–2026"), ("Type", "Marketing & Communications")],
        did="Led marketing and communications across five campuses, plus online, television, and prison ministry audiences. Directed messaging across email, SMS, social, web, and app for sermon series, ministry events, baptisms, and annual reporting.",
    ),
    dict(
        slug="what-happens-when-i-die",
        title="“What Happens When I Die” series",
        meta_title="What Happens When I Die series | Dietrich Simpson",
        meta_desc="Directed campaign communications for the series, including interview videos with Pastor John Burke.",
        tag="Brand campaigns · 2025",
        filters=["marketing", "brand"],
        card_body="Directed campaign communications for the series, including interview videos with Pastor John Burke.",
        lede="Directed campaign communications for the series, including interview videos with Pastor John Burke.",
        result="More than 11,000 people in person over two consecutive Sundays. The John Burke interview videos received more than 465,000 views, the most-viewed videos the church has posted.",
        hover_stat="More than 11,000 people in person",
        cover_top="Brand campaigns", cover_bottom="2025",
        facts=[("Client", "Rock City Church"), ("Role", "Director of Marketing & Communications"), ("Year", "2025"), ("Type", "Brand campaigns")],
        did="Directed campaign communications for the series, including interview videos with Pastor John Burke.",
    ),
    dict(
        slug="year-15-annual-report",
        title="Year 15 Annual Report",
        meta_title="Year 15 Annual Report | Dietrich Simpson",
        meta_desc="Oversaw production of Rock City Church's Year 15 Annual Report, covering a year of five-campus communications.",
        tag="Communications · 2026",
        filters=["communications"],
        card_body="Oversaw production of Rock City Church’s Year 15 Annual Report, covering a year of five-campus communications.",
        lede="Oversaw production of Rock City Church’s Year 15 Annual Report, covering a year of five-campus communications.",
        cover_top="Communications", cover_bottom="2026",
        facts=[("Client", "Rock City Church"), ("Role", "Director of Marketing & Communications"), ("Year", "2026"), ("Type", "Communications")],
        did="Oversaw production of Rock City Church’s Year 15 Annual Report, covering a year of five-campus communications.",
    ),
    dict(
        slug="stashouse-originals",
        title="Stashouse Originals",
        meta_title="Stashouse Originals | Dietrich Simpson",
        meta_desc="My throwback and retro apparel brand and ecommerce storefront. Vintage-inspired tribute tees and hoodies from Columbus, Ohio.",
        tag="Brand & ecommerce",
        filters=["brand", "web"],
        card_body="My throwback and retro apparel brand and ecommerce storefront. Vintage-inspired tribute tees and hoodies for the music, sports, and moments we grew up on, from Columbus, Ohio.",
        lede="My throwback and retro apparel brand and ecommerce storefront.",
        image="work-stashouse-originals.jpg",
        image_alt="The Stashouse Originals online store at stashouse.clothing",
        cover_top="Brand & ecommerce", cover_bottom="stashouse.clothing",
        facts=[("Type", "Brand & ecommerce"), ("Location", "Columbus, Ohio"), ("Site", "stashouse.clothing")],
        links=[("Visit the site →", "https://www.stashouse.clothing")],
        did="Stashouse Originals is my throwback and retro apparel brand and ecommerce storefront. We make vintage-inspired tribute tees and hoodies for the music, sports, and moments we grew up on, from Columbus, Ohio.",
    ),
    dict(
        slug="sixonefor-designs",
        title="sixonefor designs",
        meta_title="sixonefor designs | Dietrich Simpson",
        meta_desc="My web development studio, building custom websites for local businesses around Pataskala and Columbus.",
        tag="Web · Pataskala & Columbus",
        filters=["web"],
        card_body="My web development studio, building custom websites for local businesses around Pataskala and Columbus.",
        lede="My web development studio, building custom websites for local businesses around Pataskala and Columbus.",
        image="work-sixonefor-designs.jpg",
        image_alt="The sixonefor designs website at sixonefor.design",
        cover_top="Web", cover_bottom="Pataskala & Columbus",
        facts=[("Type", "Web development studio"), ("Location", "Pataskala, Ohio"), ("Site", "sixonefor.design")],
        links=[("Visit the site →", "https://sixonefor.design")],
        did="sixonefor designs is my web development studio, building custom websites for local businesses around Pataskala and Columbus — restaurants, salons, contractors, shops, and similar businesses. The studio offers a free branded mock of a new site in 24 hours, then a live site in 48 hours if you decide to move forward.",
    ),
    dict(
        slug="provision-conference",
        title="Provision Conference",
        meta_title="Provision Conference | Dietrich Simpson",
        meta_desc="I oversaw marketing for Provision Conference, Faith Life Church / Faith Life Now's annual conference in New Albany, Ohio, for the last three years. Attendance grew from 300 to over 1,000, and the 2023 conference sold out in a week.",
        tag="Conference marketing · Faith Life Church / Faith Life Now",
        filters=["marketing", "communications", "brand"],
        card_body="I oversaw marketing for Provision Conference, Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio, for the last three years.",
        lede="I oversaw marketing for Provision Conference, Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio, for the last three years. Attendance grew from 300 to over 1,000, and the 2023 conference sold out in a week.",
        drawer_lede="I oversaw marketing for Provision Conference, Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio, for the last three years.",
        result="Grew attendance from 300 to over 1,000, selling out in a week in 2023.",
        hover_stat="300 → 1,000+",
        image="work-provision-conference.jpg",
        image_alt="The Provision Conference website at provisionconference.com",
        cover_top="Conference marketing", cover_bottom="Faith Life Church / Faith Life Now",
        facts=[("Client", "Faith Life Church / Faith Life Now"), ("Role", "Oversaw marketing"), ("Type", "Annual conference")],
        links=[("Visit the site →", "https://provisionconference.com/"),
               ("2026 conference videos →", "https://go.watchfln.com/products/provision-conference-2026"),
               ("2025 conference videos →", "https://go.watchfln.com/products/provision-conference-2025")],
        did="I oversaw marketing for Provision Conference, Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio, for the last three years.",
    ),
    dict(
        slug="faith-life-now-tv",
        title="Faith Life Now TV",
        meta_title="Faith Life Now TV | Dietrich Simpson",
        meta_desc="I built Faith Life Now TV and lead direction. Stream FLN TV wherever you are—24/7. Watch free, with no monthly fee, on multiple devices.",
        tag="Streaming platform",
        filters=["web"],
        card_body="I built Faith Life Now TV and lead direction. Stream FLN TV wherever you are—24/7. Watch free, with no monthly fee, on multiple devices.",
        lede="I built Faith Life Now TV and lead direction.",
        image="work-faith-life-now-tv.jpg",
        image_alt="The Faith Life Now TV website at go.watchfln.com",
        cover_top="Streaming platform", cover_bottom="go.watchfln.com",
        facts=[("Type", "Streaming platform"), ("Site", "go.watchfln.com")],
        links=[("Visit the site →", "https://go.watchfln.com")],
        did="I built Faith Life Now TV and lead direction. The platform is a place to stream FLN TV wherever you are—24/7. Watching is free, with no monthly fee, and it is available on multiple devices, including iPhone, Apple TV, Android, Android TV, and Roku. No television provider is required.",
    ),
    dict(
        slug="faith-life-connect",
        title="Faith Life Connect",
        meta_title="Faith Life Connect | Dietrich Simpson",
        meta_desc="I built Faith Life Connect, a free iOS app for spiritual growth, connection, and faith-based resources.",
        tag="iOS app",
        filters=["web"],
        card_body="I built Faith Life Connect, a free iOS app for spiritual growth, connection, and faith-based resources. Connect. Learn. Transform.",
        lede="I built Faith Life Connect, a free iOS app for spiritual growth, connection, and faith-based resources.",
        image="work-faith-life-connect.jpg",
        image_alt="Faith Life Connect iOS app icon and official App Store screenshots",
        cover_top="iOS app", cover_bottom="Free on the App Store",
        facts=[("Type", "iOS app"), ("Category", "Social Networking"), ("Availability", "Free on the App Store")],
        links=[("View on the App Store →", "https://apps.apple.com/us/app/faith-life-connect/id1582224801")],
        did="I built Faith Life Connect, a free iOS app. It is an all-in-one platform for spiritual growth, connection, and faith-based resources: watch teachings and conference replays, join the Online Campus livestream on Saturdays and Sundays, find small groups and online events, and use curriculum, books, and courses from Faith Life Now. The App Store listing describes it as Connect. Learn. Transform.",
    ),
    dict(
        slug="genesis-hospital-web-development",
        title="Genesis HealthCare System",
        meta_title="Genesis HealthCare System | Dietrich Simpson",
        meta_desc="Oversaw the website and marketing for Genesis HealthCare System for four years, and helped develop the plan and roll out Yext for all their locations.",
        tag="Website & Marketing · 2015–2019",
        filters=["web", "marketing"],
        card_body="Oversaw the website and marketing for Genesis HealthCare System for four years, and helped develop the plan and roll out Yext for all their locations.",
        lede="Oversaw the website and marketing, and helped develop the plan and roll out Yext for all their locations.",
        image="work-genesis-healthcare.jpg",
        image_alt="The Genesis HealthCare System website at genesishcs.org",
        cover_top="Website & Marketing", cover_bottom="2015–2019",
        facts=[("Client", "Genesis HealthCare System"), ("Year", "2015–2019"), ("Type", "Website & marketing")],
        links=[("Visit the site →", "https://www.genesishcs.org")],
        did="Oversaw the website and marketing for Genesis HealthCare System, an integrated healthcare delivery system based in Zanesville, Ohio, for four years (2015–2019). Helped develop the plan and roll out Yext for all their locations.",
    ),
]

# Home: Selected Works rows (Section 03)
HOME_WORKS = [
    dict(slug="driving-the-american-dream", category="Brand Campaigns",
         body="I ran this October 2015 campaign for Ford Transit and Transit Connect commercial work vans, in partnership with Manta Media.",
         tags=["Ford", "Manta Media", "October 2015"]),
    dict(slug="provision-conference", category="Conference Marketing",
         body="I oversaw marketing for Provision Conference, Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio, for the last three years. Attendance grew from 300 to over 1,000, selling out in a week in 2023.",
         tags=["Faith Life Church", "Faith Life Now", "300 → 1,000+"]),
    dict(slug="rock-city-church", category="Marketing, Communications & Broadcast",
         body="Marketing, communications, and digital/web leadership for Rock City Church, including the live site at rockcitychurch.tv. I ran the church’s Christmas TV commercials and broadcast interviews on NBC4 and ABC 6, including the Toys for Tots partnership with ABC 6 / FOX 28.",
         tags=["Website", "Broadcast", "Toys for Tots"]),
]

STATS = [
    dict(label="Provision Conference", value="300→1K+", note="Sold out in 1 week, 2023", slug="provision-conference"),
    dict(label="Year 15 Impressions", value="22.2M+", note="Social & communications", slug="year-15-social-and-communications"),
    dict(label="Series In-Person Reach", value="11K+", note="“What Happens When I Die”", slug="what-happens-when-i-die"),
]

BRANDS = ["NBC", "ABC", "iHeart", "Yext", "Ford", "Manta", "Bank of America"]

# Home: How I — Help. (Section 03)
HOME_SERVICES = [
    ("Marketing Leadership", "For organizations that need a clear message and a plan to get it in front of the right people. I plan the campaign, write the through-line, and line up the channels and media around it — including broadcast and radio partners."),
    ("Communications Systems", "For organizations that need email, SMS, web, and app messaging to run as one system. I help put the tools in order and keep the voice consistent."),
    ("Web Development", "For teams that need a site that is clear, maintained, and works on desktop and mobile. I can build a new one or rebuild what you have, including WordPress and Elementor."),
    ("Consulting", "Available for select consulting projects in brand and campaign strategy, website build or rebuild, and communications systems."),
]

# /services offerings (Section 05)
OFFERINGS = [
    dict(anchor="brand", title="Brand & campaign strategy",
         body="For organizations that need a clear message and a plan to get it in front of the right people. I plan the campaign, write the through-line, and line up the channels and media around it.",
         includes=["Campaign planning and messaging across email, SMS, social, web, and app",
                   "Brand campaigns with broadcast and radio partners, including NBC and ABC affiliates, iHeartMedia, Radio One, and Salem Media Group",
                   "Media targeting, rates, and measurement",
                   "Aligning leadership, creative partners, and vendors around campaign priorities"]),
    dict(anchor="web", title="Website build/rebuild",
         body="For teams that need a site that is clear, maintained, and works on desktop and mobile. I can build a new one or rebuild what you have.",
         includes=["Website development, maintenance, and content updates",
                   "Navigation and usability on desktop and mobile",
                   "WordPress and Elementor"]),
    dict(anchor="systems", title="Communications systems",
         body="For organizations that need email, SMS, web, and app messaging to run as one system. I help put the tools in order and keep the voice consistent.",
         includes=["Email and SMS programs",
                   "Coordinating web, app, and messaging so the voice stays consistent",
                   "Experience with Mailchimp, Clearstream, Rock RMS, Subsplash, Statusbrew, Google Analytics, Wrike, and Microsoft 365"]),
]

TOPICS = ["Marketing Leadership", "Communications", "Web Development", "Consulting", "Brand Campaigns"]


# ---------------------------------------------------------------- retro broadcast look
# Label color per tape (no purple) and the small stat sticker on each tape.
# Sticker text is taken from each project's copy in the document.
TAPE = {
    "driving-the-american-dream": ("#38e1ff", "1,202 owners surveyed"),
    "rock-city-church": ("#ffd400", "5 campuses"),
    "christmas-tv-toys-for-tots": ("#ff3d8b", "NBC4 · ABC 6 · FOX 28"),
    "year-15-social-and-communications": ("#3ff0a1", "22,280,000 impressions"),
    "what-happens-when-i-die": ("#ff7a1a", "11,000+ in person"),
    "year-15-annual-report": ("#ff4d3d", ""),
    "stashouse-originals": ("#ff3d8b", ""),
    "sixonefor-designs": ("#38e1ff", "Mock in 24 hrs"),
    "provision-conference": ("#ffd400", "300 → 1,000+"),
    "faith-life-now-tv": ("#3ff0a1", "24/7 streaming"),
    "faith-life-connect": ("#ff4d3d", "Free on the App Store"),
    "genesis-hospital-web-development": ("#ff7a1a", "4 years"),
}

# LIVE news crawl under the hero (figures from the document)
CRAWL = [
    "<b>22,280,000</b> impressions in Year 15",
    "Provision Conference <b>300 → 1,000+</b>",
    "<b>465,000+</b> views on the John Burke interviews",
    "Christmas TV on <b>NBC4 · ABC 6 · FOX 28</b>",
    "<b>938,150</b> engagements",
    "Built <b>Faith Life Now TV</b> and <b>Faith Life Connect</b>",
    "Ford × Manta · <b>October 2015</b>",
    "Available for <b>select consulting projects</b>",
]

# "Flip the channel" TV on the home page.
# video = a YouTube or Vimeo link. When it is set, the clip plays INSIDE the TV.
#   Any of these forms work: https://www.youtube.com/watch?v=ID, https://youtu.be/ID,
#   https://vimeo.com/ID, https://vimeo.com/ID/HASH (unlisted), https://player.vimeo.com/video/ID
# When video is empty, the button links out to `watch` in a new tab ("Watch on <source> ↗"),
# because station and storefront pages can't be shown inside another website.
# still = optional image from assets/img shown on the TV screen while no video is set. Channel numbers: 02 Ford spot, 06 ABC 6, 28 FOX 28,
# 26 / 25 for the 2026 / 2025 conference videos, 24 for FLN TV's 24/7 stream.
CHANNELS = [
    dict(ch="02", call="FORD × MANTA", bg="#0b2a52", kicker="Campaign spot · October 2015",
         title="Driving the American Dream",
         sub="Campaign spot featuring La Patisserie, one of the three award recipients.",
         ticker="1,202 SMALL BUSINESS OWNERS SURVEYED ✦ $5,000 VAN-UPFIT AWARDS ✦ TWO IN COLUMBUS ✦ ",
         watch="https://vimeopro.com/levitate/transportation/video/145676366", source="Vimeo",
         video="https://player.vimeo.com/video/145676366",
         slug="driving-the-american-dream"),
    dict(ch="06", call="ABC 6", bg="#3a0b22", kicker="Broadcast interview · December 2023",
         title="Toys for Tots & Christmas Eve",
         sub="An ABC 6 Toys for Tots and Christmas Eve interview in December 2023.",
         ticker="ROCK CITY CHURCH PARTNERS WITH ABC 6 FOR TOYS FOR TOTS ✦ ",
         watch=ABC6, source="ABC 6", video="",
         still="work-christmas-tv-toys-for-tots.jpg", still_alt="Studio interview from the December 2023 ABC 6 Toys for Tots and Christmas Eve segment", slug="christmas-tv-toys-for-tots"),
    dict(ch="28", call="FOX 28", bg="#2b1a05", kicker="Good Day Extra · November 2024",
         title="Christmas outreach & Toys for Tots",
         sub="An ABC 6 / FOX 28 Good Day Extra interview in November 2024 on Christmas outreach and Toys for Tots.",
         ticker="ROCK CITY CHURCH GEARS UP FOR CHRISTMAS ✦ TOY DRIVE AND OUTREACH EVENTS IN COLUMBUS ✦ ",
         watch=FOX28, source="FOX 28", video="", slug="christmas-tv-toys-for-tots"),
    dict(ch="26", call="PROVISION", bg="#0f2347", kicker="Conference videos · 2026",
         title="Provision Conference 2026",
         sub="Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio.",
         ticker="ATTENDANCE GREW FROM 300 TO OVER 1,000 ✦ SOLD OUT IN A WEEK IN 2023 ✦ ",
         watch="https://go.watchfln.com/products/provision-conference-2026", source="FLN TV", video="",
         still="work-provision-conference.jpg", still_alt="The Provision Conference website at provisionconference.com", slug="provision-conference"),
    dict(ch="25", call="PROVISION", bg="#123a3a", kicker="Conference videos · 2025",
         title="Provision Conference 2025",
         sub="Faith Life Church / Faith Life Now’s annual conference in New Albany, Ohio.",
         ticker="FAITH LIFE CHURCH ✦ FAITH LIFE NOW ✦ NEW ALBANY, OHIO ✦ ",
         watch="https://go.watchfln.com/products/provision-conference-2025", source="FLN TV", video="",
         still="work-provision-conference.jpg", still_alt="The Provision Conference website at provisionconference.com", slug="provision-conference"),
    dict(ch="24", call="FLN TV", bg="#0d3b22", kicker="Streaming platform",
         title="Faith Life Now TV",
         sub="Stream FLN TV wherever you are—24/7. Watch free, with no monthly fee, on multiple devices.",
         ticker="IPHONE ✦ APPLE TV ✦ ANDROID ✦ ANDROID TV ✦ ROKU ✦ NO TELEVISION PROVIDER REQUIRED ✦ ",
         watch="https://go.watchfln.com", source="FLN TV", video="",
         still="work-faith-life-now-tv.jpg", still_alt="The Faith Life Now TV website at go.watchfln.com", slug="faith-life-now-tv"),
]
