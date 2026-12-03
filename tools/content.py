# Oakmere site copy: categories, product details, guides and FAQs.
# Prices, sizes, ASINs and photos live in /data/products.js, not here.

CATEGORIES = {
    'wood-care': dict(
        name='Wood Care', path='/wood-care/', tone='wood', image='category-wood-care.jpg',
        image_alt='Open tin of Oakmere Beeswax Wood Polish & Conditioner on a polished wooden dresser',
        title='Beeswax Wood Polish & Furniture Care | Oakmere Canada',
        desc='Beeswax wood polish and conditioner for furniture, cabinets, doors and trim. Silicone-free, unscented, from C$27.99 on Amazon.ca. Oakmere, Canada.',
        h1='Wood Care',
        intro='Oakmere Beeswax Wood Polish & Conditioner cleans, conditions and protects finished and raw wood in one step. It is a soft balm of Canadian beeswax, carnauba wax and food-grade mineral oil that buffs to a warm, natural sheen, with no silicone and no added fragrance.',
        guides=['/guides/how-to-polish-wood-furniture/', '/guides/how-to-restore-dry-wood-furniture/', '/beeswax-wood-polish/'],
        faqs=[
            ('What does a beeswax wood polish do?', '<p>The oil soaks into dry wood and deepens its colour, and the beeswax and carnauba leave a thin, buffed layer that brings back the sheen and helps the surface resist light moisture and fingerprints.</p>'),
            ('Can I use it on finished furniture?', '<p>Yes. It is made for finished and raw wood. On antiques, painted pieces or finishes you are unsure about, test a small hidden spot first.</p>'),
            ('How often should I polish wood furniture?', '<p>Every few months for most furniture, and more often for high-touch surfaces like dining tables, chair arms and railings. Dust in between.</p>'),
            ('Does it contain silicone?', '<p>No. Silicone gives a quick shine but can build up and make refinishing harder later. Oakmere wood polish is silicone-free.</p>'),
        ]),
    'kitchen-care': dict(
        name='Kitchen Care', path='/kitchen-care/', tone='kitchen', image='category-kitchen-care.jpg',
        image_alt='Tin of Oakmere Butcher Block Conditioner on an end-grain cutting board',
        title='Butcher Block Conditioner & Cutting Board Oil | Oakmere',
        desc='Food-safe butcher block conditioner and cutting board oil with beeswax and food-grade mineral oil. Unscented. Shop Oakmere kitchen care on Amazon.ca.',
        h1='Kitchen Care',
        intro='Keep cutting boards, butcher block counters, salad bowls and wooden utensils from drying out, cracking and staining. Oakmere Butcher Block Conditioner and Cutting Board Oil are made with food-grade mineral oil and beeswax, with nothing added for scent.',
        guides=['/guides/how-to-oil-and-condition-a-cutting-board/', '/guides/how-to-care-for-a-cutting-board/', '/food-safe-wood-finish/'],
        faqs=[
            ('What is the difference between cutting board oil and butcher block conditioner?', '<p>The oil is thin and pourable, so it soaks deep into dry wood. The conditioner is a thicker beeswax balm that seals the surface and helps water bead. Most boards do best with oil first, then conditioner.</p>'),
            ('Are they safe for surfaces that touch food?', '<p>Both are made with food-grade mineral oil (USP) and beeswax. Let the product soak in and buff off the excess, and the board is ready to use.</p>'),
            ('How often should I condition a cutting board?', '<p>About once a month for a board in daily use, or whenever it looks pale, feels dry or water stops beading on it.</p>'),
            ('Why not use olive oil or vegetable oil?', '<p>Cooking oils can go rancid inside the wood and leave a stale smell. Food-grade mineral oil stays stable and has no scent.</p>'),
        ]),
    'leather-care': dict(
        name='Leather Care', path='/leather-care/', tone='leather', image='category-leather-care.jpg',
        image_alt='Leather work boots with water beading on the toe beside a tin of Oakmere Boot Wax & Leather Conditioner',
        title='Boot Wax & Leather Conditioner | Oakmere Leather Care',
        desc='Oakmere beeswax boot wax and leather conditioner for work boots, jackets, bags and belts. Coming soon to Amazon.ca. Sign up to hear first.',
        h1='Leather Care',
        intro='Oakmere Boot Wax & Leather Conditioner is a beeswax leather conditioner for boots and leather gear. It works into smooth leather to keep it supple and helps boots shed water, salt and slush. It launches soon on Amazon.ca, so sign up to hear first.',
        guides=['/guides/how-to-waterproof-leather-boots-with-beeswax/'],
        faqs=[
            ('When will the boot wax be available?', '<p>We are preparing it now. Sign up on this page and we will email you as soon as it is on Amazon.ca.</p>'),
            ('What can I use boot wax on?', '<p>Smooth leather: work and heritage boots, leather jackets, bags, belts, wallets, leather furniture and car seats.</p>'),
            ('Can I use it on suede or nubuck?', '<p>No. Wax would flatten the nap and change the look of suede and nubuck. Use it on smooth leather only.</p>'),
            ('Will beeswax darken my leather?', '<p>It can darken lighter leathers slightly, as most wax and oil conditioners do. Test a small hidden spot first.</p>'),
        ]),
    'kits-gifts': dict(
        name='Kits & Gifts', path='/kits-gifts/', tone='gold', image='category-kits-gifts.jpg',
        image_alt='Oakmere boot care kit with boot wax tin, horsehair brush, applicator and buffing cloth',
        title='Wood & Leather Care Kits and Gifts | Oakmere',
        desc='Gift-ready wood and leather care from Oakmere: the beeswax wood polish 2-pack, plus a Wood Care Kit and Boot Care Kit coming soon.',
        h1='Kits & Gifts',
        intro='Wood and leather care that is ready to give. The Beeswax Wood Polish 2-Pack is available now on Amazon.ca, and the Wood Care Kit and Boot Care Kit are on the way.',
        guides=['/guides/how-to-polish-wood-furniture/', '/guides/how-to-waterproof-leather-boots-with-beeswax/', '/guides/how-to-oil-and-condition-a-cutting-board/'],
        faqs=[
            ('What is in the 2-pack?', '<p>Two 200 g (7 oz) tins of Oakmere Beeswax Wood Polish &amp; Conditioner, the same formula as the single tin.</p>'),
            ('When do the kits launch?', '<p>We are putting the Wood Care Kit and Boot Care Kit together now. Use the Notify me button and we will email you when they are on Amazon.ca.</p>'),
            ('Can I send a gift straight to someone?', '<p>Yes. Orders go through Amazon, so you can ship to any address and add a gift message at checkout.</p>'),
        ]),
}
CAT_ORDER = ['wood-care', 'kitchen-care', 'leather-care', 'kits-gifts']

POLISH_STEPS = [
    ('Dust and clean', 'Wipe the surface clean. Work on wood at room temperature, out of direct sun.'),
    ('Apply a thin coat', 'Rub a small amount into the wood with the grain, one section at a time.'),
    ('Wait', 'Leave it 10 to 20 minutes so the oil and wax can soak in.'),
    ('Buff', 'Buff with a clean, soft cloth until the surface feels smooth, not tacky.'),
]
BLOCK_STEPS = [
    ('Wash and dry', 'Hand wash the board, then let it dry completely, standing on its edge.'),
    ('Work it in', 'Rub a layer over every face and edge, end grain included.'),
    ('Let it soak', 'Leave it at least 20 minutes, or overnight for a new or very dry board.'),
    ('Buff off', 'Wipe away anything that has not absorbed. The board is ready to use.'),
]

# Product page copy, keyed by the "id" in /data/products.js
PRODUCTS = {
    'wood-polish-200g': dict(
        title='Beeswax Wood Polish & Conditioner 200 g | Oakmere Canada',
        desc='Oakmere beeswax wood polish and conditioner with carnauba and food-grade mineral oil. Silicone-free, unscented, for finished and raw wood. 200 g tin, C$27.99.',
        tagline='Cleans, conditions and protects finished and raw wood.',
        bullets=['Canadian beeswax with a little carnauba for a firmer, longer-lasting sheen',
                 'Food-grade mineral oil feeds dry, faded wood and deepens its colour',
                 'Soft, easy-glide balm that spreads thinly and buffs clean',
                 'Silicone-free and unscented',
                 'For tables, dressers, cabinets, doors, trim and railings'],
        about='<p>Oakmere Beeswax Wood Polish &amp; Conditioner does three jobs in one step. The oil soaks into dry wood and brings back its colour, the beeswax fills fine scratches and dull patches, and a touch of carnauba wax gives a harder, longer-lasting sheen. It suits finished and raw wood alike.</p>',
        ingredients=['Canadian beeswax', 'Carnauba wax', 'Food-grade mineral oil (USP)'],
        uses=['Dining tables', 'Dressers', 'Bed frames', 'Kitchen cabinets', 'Doors and trim', 'Railings', 'Chairs', 'Antiques'],
        steps=POLISH_STEPS, video='polish',
        guide='/guides/how-to-polish-wood-furniture/',
        faqs=['finished', 'how-often-polish', 'cream', 'heat', 'floors']),
    'wood-polish-2-pack': dict(
        title='Beeswax Wood Polish 2-Pack (2 × 200 g) | Oakmere',
        desc='Two 200 g tins of Oakmere beeswax wood polish and conditioner. Silicone-free and unscented, for furniture, cabinets and trim. C$49.99 on Amazon.ca.',
        tagline='Two tins of our beeswax wood polish, for a whole house of furniture or one to give.',
        bullets=['Two 200 g (7 oz) tins of Oakmere Beeswax Wood Polish & Conditioner',
                 'Same formula as the single tin: Canadian beeswax, carnauba and food-grade mineral oil',
                 'Enough for every room, or keep one and give one',
                 'Silicone-free and unscented',
                 'For finished and raw wood'],
        about='<p>The 2-pack holds two full tins of Oakmere Beeswax Wood Polish &amp; Conditioner. It suits a large home, a workshop, or anyone restoring several pieces at once, and makes a practical gift for someone who looks after their furniture.</p>',
        ingredients=['Canadian beeswax', 'Carnauba wax', 'Food-grade mineral oil (USP)'],
        uses=['Whole-home furniture', 'Kitchen cabinets', 'Doors and trim', 'Workshop and restoration', 'Gifts'],
        steps=POLISH_STEPS, video='polish',
        guide='/guides/how-to-polish-wood-furniture/',
        faqs=['two-pack', 'finished', 'how-often-polish', 'heat']),
    'butcher-block-200g': dict(
        title='Butcher Block Conditioner 200 g | Food-Safe Board Wax | Oakmere',
        desc='Oakmere butcher block conditioner: food-safe board wax with Canadian beeswax and food-grade mineral oil. Unscented. 200 g tin, C$27.99 on Amazon.ca.',
        tagline='Keeps cutting boards and butcher block from drying out, cracking and staining.',
        bullets=['Canadian beeswax and food-grade mineral oil (USP)',
                 'Seals the surface so water beads instead of soaking in',
                 'Unscented, with no stale or rancid smell over time',
                 'For cutting boards, butcher block counters, salad bowls and utensils'],
        about='<p>Oakmere Butcher Block Conditioner is a soft board butter that conditions and seals wooden kitchen surfaces. The oil keeps the wood from drying out and the beeswax helps water bead on the surface. Mineral oil stays stable, so the board will not pick up a stale smell.</p>',
        ingredients=['Canadian beeswax', 'Food-grade mineral oil (USP)'],
        uses=['Cutting boards', 'Butcher block counters', 'Salad bowls', 'Wooden spoons', 'Serving boards', 'Rolling pins'],
        steps=BLOCK_STEPS, video='block',
        guide='/guides/how-to-oil-and-condition-a-cutting-board/',
        faqs=['food-safe', 'oil-vs-conditioner', 'how-often-board', 'cream']),
    'cutting-board-oil': dict(
        title='Cutting Board Oil 237 mL | Food-Grade with Beeswax | Oakmere',
        desc='Oakmere cutting board oil: food-grade mineral oil with beeswax for cutting boards, butcher block and wooden utensils. Unscented. 237 mL, C$27.99 on Amazon.ca.',
        tagline='A pourable oil with beeswax that soaks into dry kitchen wood.',
        bullets=['Food-grade mineral oil (USP) with beeswax',
                 'Thin enough to soak deep into new, dry or end-grain boards',
                 'Stays stable and unscented',
                 'For cutting boards, utensils, salad bowls and butcher block'],
        about='<p>Oakmere Cutting Board Oil pours and spreads easily, so it reaches deep into thirsty wood. It is the right first step for a new or neglected board. For a thicker protective layer, follow it with <a href="/products/butcher-block-conditioner/">Butcher Block Conditioner</a>.</p>',
        ingredients=['Food-grade mineral oil (USP)', 'Beeswax'],
        uses=['Cutting boards', 'Wooden utensils', 'Salad bowls', 'Butcher block', 'End-grain boards'],
        steps=[('Clean and dry', 'Wash the board and let it dry completely, standing on its edge.'),
               ('Spread the oil', 'Pour a little on and spread it over every face, edge and end grain.'),
               ('Let it soak', 'Leave it a few hours or overnight. On new boards, repeat until the wood stops absorbing.'),
               ('Wipe and buff', 'Wipe off the excess and buff dry. Seal with Butcher Block Conditioner for extra protection.')],
        guide='/guides/how-to-oil-and-condition-a-cutting-board/',
        faqs=['oil-vs-conditioner', 'food-safe', 'how-often-board', 'why-mineral']),
    'boot-wax-200g': dict(
        title='Boot Wax & Leather Conditioner 200 g | Beeswax | Oakmere',
        desc='Oakmere beeswax boot wax and leather conditioner for work boots, jackets, bags and belts. Waterproofs and conditions smooth leather. Coming soon to Amazon.ca.',
        tagline='Beeswax boot wax that conditions smooth leather and helps it shed water.',
        bullets=['Waterproofs and conditions smooth leather',
                 'Made with Canadian beeswax',
                 'Helps boots shed rain, salt and slush',
                 'For boots, jackets, bags, belts, wallets, leather furniture and car seats',
                 'Not for suede or nubuck'],
        about='<p>Oakmere Boot Wax &amp; Leather Conditioner is our first leather care product. It is a beeswax balm that works into smooth leather to keep it supple, then buffs to a natural shine with a water-resistant finish. It is built for Canadian winters and the boots that see them.</p>',
        ingredients=['Canadian beeswax blend. The full ingredient list will be published at launch.'],
        uses=['Work and heritage boots', 'Leather jackets', 'Bags and wallets', 'Belts', 'Leather furniture', 'Car seats'],
        steps=[('Clean and apply', 'Brush off dirt, then work a thin layer into the leather with a cloth or applicator.'),
               ('Let it absorb', 'Leave it 15 to 20 minutes so the wax can condition the leather.'),
               ('Buff to a shine', 'Buff with a brush or cloth for a natural shine and a water-repellent finish.')],
        guide='/guides/how-to-waterproof-leather-boots-with-beeswax/',
        faqs=['boot-launch', 'suede', 'darken', 'boot-uses']),
}

# Shared FAQ answers
FAQ = {
    'where': ('Where can I buy Oakmere?', '<p>On Amazon. Every Oakmere product is on <strong>Amazon.ca</strong>, and the Wood Polish &amp; Conditioner and Butcher Block Conditioner are also on <strong>Amazon.com</strong> for customers in the United States. Every buy button on this site goes straight to the listing.</p>'),
    'canada': ('Is Oakmere made in Canada?', '<p>Yes. Oakmere is a Canadian brand and every product is made in Canada in small batches, with Canadian beeswax. Oakmere is a brand of Denejo Inc., based in Kingston, Ontario.</p>'),
    'ingredients': ('What are the ingredients?', '<p><strong>Wood Polish &amp; Conditioner:</strong> Canadian beeswax, carnauba wax and food-grade mineral oil (USP).<br><strong>Butcher Block Conditioner:</strong> Canadian beeswax and food-grade mineral oil (USP).<br><strong>Cutting Board Oil:</strong> food-grade mineral oil (USP) with beeswax.<br>All three are unscented and silicone-free.</p>'),
    'why-mineral': ('Why food-grade mineral oil?', '<p>It is clear, has no scent and does not go rancid, unlike olive oil or other cooking oils that can turn stale inside the wood.</p>'),
    'scent': ('Do the products have a scent?', '<p>No fragrance is added. You may notice a faint, natural beeswax smell that fades once the product is buffed in.</p>'),
    'finished': ('Can I use it on finished furniture?', '<p>Yes. The wood polish is made for finished and raw wood. On antiques, painted pieces or finishes you are unsure about, test a small hidden spot first.</p>'),
    'food-safe': ('Is it safe for surfaces that touch food?', '<p>It is made with food-grade ingredients. Let it absorb, buff off the excess, and the board is ready for food.</p>'),
    'oil-vs-conditioner': ('Cutting board oil or butcher block conditioner?', '<p>The oil is thin and soaks deep into dry wood, which suits new, very dry or end-grain boards. The conditioner is a thicker beeswax balm that seals the surface. Most boards do best with oil first, then conditioner. See <a href="/food-safe-wood-finish/">oil vs wax</a>.</p>'),
    'how-often-polish': ('How often should I polish furniture?', '<p>Every few months for most pieces, and more often for high-touch surfaces like dining tables and railings. Polish again when the wood looks pale or dry.</p>'),
    'how-often-board': ('How often should I condition a cutting board?', '<p>About once a month for a board in daily use, or whenever it looks lighter, feels dry, or water stops beading on it.</p>'),
    'cream': ('The balm looks creamy rather than golden. Is that normal?', '<p>Yes. Natural beeswax blended with oil sets to a soft, creamy colour in the tin. It goes on clear and buffs to a warm glow.</p>'),
    'heat': ('My tin softened in a hot car. Is it ruined?', '<p>No. Beeswax softens in heat and firms up again once it cools. Store the tin closed, away from direct heat and sun.</p>'),
    'floors': ('Can I use it on wood floors?', '<p>We do not recommend waxing floors, because wax can make them slippery. Use a product made for floors instead.</p>'),
    'two-pack': ('Is the 2-pack the same polish as the single tin?', '<p>Yes. It is two 200 g (7 oz) tins of the same Beeswax Wood Polish &amp; Conditioner.</p>'),
    'boot-launch': ('When will the boot wax be available?', '<p>We are preparing it now. Sign up on this page and we will email you as soon as it is on Amazon.ca.</p>'),
    'suede': ('Can I use it on suede or nubuck?', '<p>No. Use it on smooth leather only. Wax flattens the nap of suede and nubuck.</p>'),
    'darken': ('Will it darken my leather?', '<p>Beeswax can darken lighter leathers slightly. Test a small hidden spot first.</p>'),
    'boot-uses': ('What else can I use it on?', '<p>Any smooth leather: jackets, bags, belts, wallets, leather furniture and car seats.</p>'),
}
FAQ_PAGE = ['where', 'canada', 'ingredients', 'why-mineral', 'scent', 'finished', 'food-safe', 'oil-vs-conditioner',
            'how-often-polish', 'how-often-board', 'cream', 'heat', 'floors', 'two-pack', 'boot-launch', 'suede']

# ------------------------------------------------------------------ new starter guides
def steps_html(items):
    return '<ol class="steps">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in items) + '</ol>'

NEW_GUIDES = {}

NEW_GUIDES['/guides/how-to-polish-wood-furniture/'] = dict(
    kind='guide', crumb='How to use beeswax polish on wood furniture',
    title='How to Use Beeswax Polish on Wood Furniture | Oakmere Guide',
    desc='Step-by-step: how to use beeswax wood polish on furniture, how much to apply, how long to wait before buffing, and how often to repeat for a lasting sheen.',
    h1='How to use beeswax polish on wood furniture',
    lede='A thin coat, a short wait and a soft cloth. Here is the whole routine, plus the details that make the difference between a warm glow and a greasy smear.',
    photo='guide-wood-polish.jpg', video='polish', product='wood-polish-200g',
    pin=('How to use beeswax polish', '4 steps to a hand-rubbed glow on wood furniture'),
    related=['/guides/how-to-restore-dry-wood-furniture/', '/furniture-polish/', '/beeswax-wood-polish/', '/guides/wood-care-myths/'],
    body='''
<p>Beeswax polish is one of the oldest ways to care for wood, and still one of the best. It feeds dry wood, fills fine scratches and leaves a soft sheen that looks like the wood rather than a coating on top of it. It is also forgiving: if you go a little thin, add another coat; if you go a little thick, buff longer. Here is how to get it right the first time.</p>
<h2>What you need</h2>
<ul>
<li>A tin of beeswax polish, such as <a href="/products/beeswax-wood-polish-conditioner/">Oakmere Beeswax Wood Polish &amp; Conditioner</a></li>
<li>Two soft, lint-free cloths: one to apply and one to buff. Microfibre or an old cotton T-shirt works well.</li>
<li>A dry duster, and a cloth barely damp with mild soapy water for any grime</li>
</ul>
<h2>Before you start</h2>
<p>Work on wood at room temperature and out of direct sun, which can soften the wax too fast and leave streaks. If the piece is an antique, painted, or has a finish you are unsure about, try the polish on a hidden spot first, such as the back of a leg or the underside of a drawer, and check it the next day.</p>
<h2>The four steps</h2>
''' + steps_html([
        ('Dust and clean', 'Dust thoroughly. If there is sticky grime or kitchen grease, wipe it with a cloth barely damp with mild soapy water, then dry the surface right away. Wax seals in whatever is on the surface, so start clean.'),
        ('Apply a thin coat', 'Rub a small amount of polish onto your cloth and work it into the wood with the grain, one section at a time. Aim for an even layer you can barely see. On carved or detailed areas, a soft toothbrush helps work the wax into corners.'),
        ('Wait 10 to 20 minutes', 'Leave the polish to sit so the oil can soak into the wood and the wax can firm up slightly. Very dry, pale wood can be left a little longer. The surface will look slightly hazy when it is ready.'),
        ('Buff', 'With a clean cloth, buff with the grain using light, brisk strokes until the surface feels smooth and dry to the touch. The sheen comes from buffing, not from adding more polish.'),
    ]) + '''
<div class="callout"><p><strong>Tip:</strong> if the surface still feels tacky after buffing, too much polish went on. Buff a little longer with a fresh cloth, and use less next time.</p></div>
<h2>How often to polish</h2>
<p>Every few months is enough for most furniture. Dining tables, chair arms, stair railings and kitchen cabinets get handled the most and benefit from a coat every month or two. Pieces that are rarely touched need it once or twice a year. Between coats, simply dust with a dry or barely damp cloth. In Canadian winters, when the heating dries out indoor air, a coat in late fall helps wood that tends to look pale.</p>
<h2>Common mistakes to avoid</h2>
<ul>
<li><strong>Using too much.</strong> Thick coats never fully buff out, stay soft and attract dust.</li>
<li><strong>Polishing a dirty surface.</strong> Dust and grime get sealed in and look cloudy.</li>
<li><strong>Waxing floors.</strong> Wax can make wood floors slippery. Use a floor product instead.</li>
<li><strong>Silicone sprays in between.</strong> They can leave a film that makes wax harder to buff and refinishing harder later. More on this in <a href="/furniture-polish/">choosing a furniture polish</a>.</li>
</ul>
<h2>What to expect</h2>
<p>On wood that has simply dried out, one coat usually deepens the colour and brings back a soft, warm sheen. Very dry or neglected pieces may need a second thin coat the next day. If the finish is peeling, flaking or worn through to grey wood, polish will improve the look but cannot replace a finish; see <a href="/guides/how-to-restore-dry-wood-furniture/">how to restore dry wood furniture</a> for how to tell the difference.</p>
''')

NEW_GUIDES['/guides/how-to-oil-and-condition-a-cutting-board/'] = dict(
    kind='guide', crumb='How to oil and condition a cutting board',
    title='How to Oil and Condition a Cutting Board | Oakmere Guide',
    desc='How to oil and condition a wooden cutting board or butcher block: cutting board oil first, butcher block conditioner to seal, and how often to repeat.',
    h1='How to oil and condition a cutting board',
    lede='Oil goes in deep, conditioner seals the surface. Do both, in that order, and a wooden board stays smooth, stain-resistant and crack-free for years.',
    photo='guide-cutting-board.jpg', video='block', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Oil and condition a cutting board', 'Oil first, then seal with board butter'),
    related=['/guides/how-to-care-for-a-cutting-board/', '/cutting-board-wax/', '/food-safe-wood-finish/', '/kitchen-care/'],
    body='''
<p>Every wash pulls a little moisture out of a wooden cutting board. Over time the wood turns pale, the surface goes rough, and small cracks start at the ends. Oiling and conditioning put that moisture back and slow down how fast water gets in again. It takes a few minutes of work and some waiting, and it is the single best thing you can do for a board.</p>
<h2>Oil and conditioner do different jobs</h2>
<p><strong>Cutting board oil</strong> is thin. It soaks deep into the wood fibres and keeps the board from drying out from the inside. <strong>Butcher block conditioner</strong> is a thicker balm of beeswax and oil. It stays closer to the surface, fills the pores and helps water bead instead of soaking in. Oil hydrates; conditioner seals. Most boards do best with both.</p>
<h2>What you need</h2>
<ul>
<li>A food-grade cutting board oil, such as <a href="/products/cutting-board-oil/">Oakmere Cutting Board Oil</a></li>
<li>A board conditioner, such as <a href="/products/butcher-block-conditioner/">Oakmere Butcher Block Conditioner</a></li>
<li>Clean, lint-free cloths or paper towels</li>
</ul>
<h2>Step by step</h2>
''' + steps_html([
        ('Wash and dry completely', 'Wash the board by hand with warm, soapy water, rinse, and stand it on its edge to dry for several hours. Oil will not soak into damp wood.'),
        ('Oil every surface', 'Pour a little oil onto the board and spread it over both faces, every edge and the end grain. End grain is where boards drink the most and where cracks usually begin.'),
        ('Let it soak in', 'Leave it for a few hours, or overnight for a new or very dry board, standing on its edge so both faces can absorb. Wipe off any oil still sitting on the surface.'),
        ('Repeat on new or thirsty boards', 'A new board may take three to five coats over a few days before the wood stops soaking it up. A board in regular use usually needs one.'),
        ('Seal with conditioner', 'Rub a thin layer of conditioner over the whole board, leave it about 20 minutes, then buff away anything that has not absorbed. The surface should feel smooth, not greasy.'),
    ]) + '''
<h2>How often</h2>
<p>About once a month for a board in daily use, and whenever the wood looks lighter, feels dry, or water stops beading on it. Butcher block counters, especially around the sink, need more frequent attention than a board kept in a drawer. Once a board is well seasoned, a coat of conditioner alone is often enough for routine upkeep.</p>
<h2>Why food-grade mineral oil</h2>
<p>Olive oil, vegetable oil and other cooking oils can go rancid inside the wood and leave a stale smell that is hard to get out. Food-grade mineral oil (USP) is clear, unscented and stays stable. Our <a href="/food-safe-wood-finish/">food-safe wood finish</a> page explains the difference in more detail.</p>
<h2>Good habits between treatments</h2>
<ul>
<li>Wash wooden boards by hand and dry them right away. Never soak them or put them in the dishwasher.</li>
<li>Store boards on their edge or in a rack so air reaches both sides.</li>
<li>Keep boards away from the stove, the dishwasher vent and heating vents.</li>
<li>For stains or garlic and onion smells, scrub with coarse salt and half a lemon, rinse, dry and re-condition.</li>
</ul>
<p>For the full washing and storage routine, see <a href="/guides/how-to-care-for-a-cutting-board/">how to care for a cutting board</a>.</p>
''')

NEW_GUIDES['/guides/how-to-waterproof-leather-boots-with-beeswax/'] = dict(
    kind='guide', crumb='How to waterproof leather boots with beeswax',
    title='How to Waterproof Leather Boots with Beeswax | Oakmere Guide',
    desc='How to waterproof leather boots with beeswax boot wax: clean, warm, apply, let it absorb and buff. Plus winter salt care and how often to re-wax.',
    h1='How to waterproof leather boots with beeswax',
    lede='Beeswax is the traditional way to keep leather boots dry and supple through rain, slush and road salt. Here is how to apply boot wax properly, and how to keep boots in shape all winter.',
    photo='guide-leather-boots.jpg', product='boot-wax-200g',
    pin=('Waterproof leather boots with beeswax', 'Clean, apply, let it absorb, buff'),
    related=['/leather-care/', '/products/boot-wax-leather-conditioner/', '/guides/how-to-polish-wood-furniture/'],
    body='''
<p>Good leather boots can last for decades, but only if the leather stays fed and protected. Water, slush and road salt pull the natural oils out of leather, leaving it stiff, pale and prone to cracking at the flex points. A beeswax boot wax does two things at once: it conditions the leather so it stays supple, and it leaves a water-repellent layer on the surface so water beads and rolls off instead of soaking in.</p>
<p>No wax makes leather fully submersible, and stitching and seams can still let water through. But a well-waxed pair of boots will shrug off rain, puddles and slush through a Canadian winter.</p>
<h2>What you need</h2>
<ul>
<li>A beeswax boot wax, such as <a href="/products/boot-wax-leather-conditioner/">Oakmere Boot Wax &amp; Leather Conditioner</a></li>
<li>A stiff brush, such as a horsehair brush, for cleaning and buffing</li>
<li>A soft cloth or foam applicator</li>
<li>A damp cloth</li>
</ul>
<h2>Before you start</h2>
<p>Boot wax is for smooth leather. Do not use it on suede or nubuck, where wax flattens the nap and changes the look for good. Beeswax can also darken lighter leathers slightly, so test a small hidden spot first, such as the inside of the heel counter, and look at it the next day.</p>
<h2>Step by step</h2>
<ol class="steps steps-img">
<li><img src="/images/leather-step-1.jpg" alt="Dull, dry brown leather work boots before waxing" width="598" height="588" loading="lazy" decoding="async"><h3>Clean the boots</h3><p>Remove the laces. Brush off dirt and dried mud, paying attention to the welt where the upper meets the sole. Wipe the leather with a damp cloth and let the boots dry fully at room temperature, away from heaters, which can crack leather.</p></li>
<li><img src="/images/leather-step-2.jpg" alt="Applying Oakmere boot wax to a leather boot with a foam applicator" width="598" height="588" loading="lazy" decoding="async"><h3>Apply a thin layer</h3><p>Work a small amount of wax into the leather with a foam applicator or cloth, using small circles. Cover the whole boot, and work extra into the seams, the toe and the flex creases, where water gets in first.</p></li>
<li><img src="/images/leather-step-3.jpg" alt="Buffing a waxed leather boot with a microfibre cloth" width="598" height="590" loading="lazy" decoding="async"><h3>Let it absorb, then buff</h3><p>Leave the wax for 15 to 20 minutes so it can condition the leather. Then buff with a brush or cloth until the surface has an even, natural shine. Brisk buffing warms the wax and helps it settle into the grain.</p></li>
<li><img src="/images/leather-step-4.jpg" alt="Leather boots before and after waxing, dull on the left and rich and conditioned on the right" width="598" height="590" loading="lazy" decoding="async"><h3>Add a second coat for wet weather</h3><p>For boots that face daily slush or wet trails, add a second thin coat once the first has settled, and buff again. Let the boots rest overnight before wearing them out.</p></li>
</ol>
<div class="callout"><p><strong>Tip:</strong> wax goes in more easily when the leather is slightly warm. Leaving the boots in a warm room for an hour before you start helps.</p></div>
<h2>Winter salt and slush</h2>
<p>Road salt leaves white tide lines that dry out leather quickly. Wipe salt off with a damp cloth as soon as you get home, let the boots dry at room temperature, then add a light coat of wax once they are dry. Stuffing wet boots with newspaper helps them dry evenly and keep their shape.</p>
<h2>How often to re-wax</h2>
<p>Every few weeks during winter or wet seasons, and a few times a year otherwise. A simple test: sprinkle a little water on the toe. If it beads and rolls off, the boots are protected. If it darkens the leather and soaks in, it is time for another coat.</p>
<h2>Beyond boots</h2>
<p>The same wax works on other smooth leather: jackets, bags, belts, wallets, leather furniture and car seats. Use a lighter coat on soft leathers, and always test first.</p>
''')
