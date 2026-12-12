# Set 4 (Dec 4, 2026): leather routine and colour care, board repairs, spray polish vs beeswax, wooden utensils.
from content import steps_html

BW = '<a href="/products/boot-wax-leather-conditioner/">Oakmere Boot Wax &amp; Leather Conditioner</a>'
WPL = '<a href="/products/beeswax-wood-polish-conditioner/">Oakmere Beeswax Wood Polish &amp; Conditioner</a>'
BBC = '<a href="/products/butcher-block-conditioner/">Oakmere Butcher Block Conditioner</a>'
CBO = '<a href="/products/cutting-board-oil/">Oakmere Cutting Board Oil</a>'
WP = '/guides/how-to-waterproof-leather-boots-with-beeswax/'
SOON = ' Shop it on Amazon.ca.'

SET4 = {}

SET4['/guides/how-to-condition-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to condition leather boots',
    title='How to Condition Leather Boots: The Complete Routine | Oakmere Guide',
    desc='How to condition leather boots so they stay soft, supple and crack-free: the clean, condition and protect routine, how often to do it, and what to use.',
    h1='How to condition leather boots',
    lede='Conditioned leather stays soft, flexes without cracking and looks better every year. Here is the complete routine, start to finish.',
    answer='Clean the boots with a brush and damp cloth, let them dry, then work a beeswax boot wax into the leather in small circles, with extra on the creases. Leave it 15 to 20 minutes and buff. A beeswax boot wax conditions and waterproofs in one step. Repeat every few weeks in winter and a few times a year otherwise.',
    photo='leather-step-2.jpg', video='boot', product='boot-wax-200g',
    pin=('How to condition leather boots', 'The clean, condition and protect routine'),
    related=['/guides/boot-wax-vs-conditioner-vs-polish/', WP, '/guides/how-to-fix-scuffed-leather-boots/', '/leather-care/'],
    faqs=[
        ('How do I know my boots need conditioning?', 'The leather looks pale or dull, feels stiff, shows fine cracks at the creases, or darkens and soaks up water instead of beading it.'),
        ('What is the best conditioner for leather boots?', 'A beeswax boot wax. Its oils condition the leather while the beeswax seals it against water, so one product does both jobs.'),
        ('How often should I condition leather boots?', 'Every few weeks in winter or wet weather, and three or four times a year in dry seasons.'),
    ],
    body='''
<p>Leather is a natural material, and it needs feeding. Every walk through slush, every day near a heater and every round of road salt pulls a little oil out. Condition it regularly and boots stay soft, waterproof and ready for years of wear.</p>
<h2>Signs your boots need conditioning</h2>
<ul>
<li>The leather looks pale, chalky or dull.</li>
<li>It feels stiff, especially across the toe.</li>
<li>Fine cracks are forming at the flex creases.</li>
<li>Water darkens the leather instead of beading off.</li>
</ul>
<h2>The routine</h2>
''' + steps_html([
        ('Clean', 'Remove the laces, brush off dirt and wipe the leather with a damp cloth. Let the boots dry.'),
        ('Condition', 'Work a beeswax boot wax into the leather in small circles. Give the toe creases, seams and welt extra attention.'),
        ('Let it absorb', 'Leave it 15 to 20 minutes so the oils sink into the leather.'),
        ('Buff', 'Buff with a horsehair brush or soft cloth to a rich, even sheen.'),
    ]) + '''
<h2>Conditioner or boot wax?</h2>
<p>A plain conditioner feeds the leather but leaves it open to water. A beeswax boot wax feeds <em>and</em> seals, so your boots come out supple and weatherproof in one pass. That is why ''' + BW + ''' is built as a two-in-one.''' + SOON + '''</p>
<h2>How often</h2>
<div class="table-scroll"><table>
<thead><tr><th>Conditions</th><th>How often</th></tr></thead>
<tbody>
<tr><td>Daily wear in winter slush and salt</td><td>Every 2 to 3 weeks</td></tr>
<tr><td>Work boots on wet or muddy sites</td><td>Every 2 to 4 weeks</td></tr>
<tr><td>Regular wear in dry weather</td><td>Every 2 to 3 months</td></tr>
<tr><td>Boots going into storage</td><td>Before storing and before wearing again</td></tr>
</tbody></table></div>
<p>For full weatherproofing, see <a href="''' + WP + '''">how to waterproof leather boots with beeswax</a>.</p>
''')

SET4['/guides/winter-boot-care-canada/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='Winter boot care in Canada',
    title='Winter Boot Care in Canada: Protect Leather from Salt & Slush | Oakmere',
    desc='How to protect leather boots through a Canadian winter: wax before the first snow, beat road salt and slush, dry boots properly, and store them for spring.',
    h1='Winter boot care in Canada',
    lede='Road salt, slush and indoor heat make a Canadian winter the toughest season for leather boots. Here is the routine that gets them through to spring looking great.',
    answer='Wax your leather boots before the first snow with a beeswax boot wax, wipe off salt and slush every time you come home, dry them at room temperature with newspaper inside, and top up the wax every two to three weeks. Waxed leather sheds salt and water, so boots stay supple and stain-free all winter.',
    photo='category-leather-care.jpg', product='boot-wax-200g',
    pin=('Winter boot care in Canada', 'Beat salt, slush and indoor heat'),
    related=['/guides/how-to-clean-leather-boots/', WP, '/guides/how-to-care-for-blundstone-boots/', '/leather-care/'],
    faqs=[
        ('What is the best boot wax for Canadian winters?', 'A beeswax boot wax. It conditions leather and seals it against slush and road salt, which is exactly what a Canadian winter demands. Oakmere Boot Wax is made in Canada with Canadian beeswax.'),
        ('How do I protect boots from road salt?', 'Keep them waxed and wipe salt off as soon as you get home. Salt wipes off waxed leather easily instead of soaking in.'),
        ('Should I dry winter boots by the heater?', 'No. Dry them at room temperature with newspaper inside. Direct heat dries leather out and causes cracking.'),
    ],
    body='''
<p>From November to April, leather boots face slush, ice-melt salt, sidewalk grit and dry indoor heat, often all in the same day. Boots that are prepared sail through. Boots that are not come out of March stiff, stained and cracked.</p>
<h2>Before the first snow</h2>
<p>Clean your boots and give them two thin coats of beeswax boot wax, buffing between coats. This builds a strong water-repellent layer before the salt trucks roll out.</p>
<h2>Every time you come in</h2>
<ul>
<li><strong>Wipe off salt and slush</strong> with a damp cloth right away.</li>
<li><strong>Knock off grit</strong> from the welt with a brush.</li>
<li><strong>Stuff wet boots with newspaper</strong> and let them dry at room temperature, away from heat registers.</li>
</ul>
<h2>Every two to three weeks</h2>
''' + steps_html([
        ('Clean', 'Brush and wipe the boots. Remove any white salt lines with one part white vinegar to two parts water.'),
        ('Wax', 'Work a thin coat of beeswax boot wax into the leather, focusing on the toe, creases and welt.'),
        ('Buff', 'After 15 to 20 minutes, buff to a rich sheen. Your boots are sealed for the next stretch.'),
    ]) + '''
<h2>Spring storage</h2>
<p>When winter ends, clean the boots, give them a final coat of wax, and store them with shoe trees or newspaper inside in a cool, dry closet. They will be ready the moment the snow returns.</p>
<h2>Made for Canadian winters</h2>
<p>''' + BW + ''' is made in Canada with Canadian beeswax, for exactly this season.''' + SOON + ''' For stains, see <a href="/guides/how-to-clean-leather-boots/">how to clean leather boots and remove salt stains</a>.</p>
''')

SET4['/guides/how-to-fix-scuffed-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to fix scuffed leather boots',
    title='How to Fix Scuffed, Scratched and Dry Cracked Leather Boots | Oakmere',
    desc='How to fix scuffs, scratches and dry, cracked leather on boots at home with beeswax boot wax: clean, fill, condition and buff for a smooth, restored finish.',
    h1='How to fix scuffed leather boots',
    lede='Scuffs, scratches and dry creases make good boots look tired. Most of it comes back with a brush, a cloth and a good beeswax boot wax.',
    answer='Clean the area, then work beeswax boot wax into the scuff or scratch with a cloth, pressing it into the mark. Let it sit 15 to 20 minutes and buff hard with a horsehair brush. The wax fills light scuffs and the oils darken and blend scratched leather back into the boot. For dry, cracked creases, repeat over a few days to restore suppleness.',
    photo='leather-step-4.jpg', product='boot-wax-200g',
    pin=('Fix scuffed leather boots', 'Scuffs, scratches and dry creases'),
    related=['/guides/how-to-condition-leather-boots/', '/guides/can-you-use-beeswax-on-leather/', '/guides/how-to-polish-leather-boots-without-shoe-polish/', '/leather-care/'],
    faqs=[
        ('Can beeswax fix scuffs on leather boots?', 'Yes. Beeswax fills light scuffs and the oils in a boot wax darken scratched leather so the mark blends into the boot.'),
        ('How do I fix dry, cracked leather boots?', 'Condition the leather repeatedly over a few days with a beeswax boot wax, working extra into the creases. Supple leather stops the cracks from spreading.'),
        ('How do I fix a deep scratch?', 'Work boot wax into it, then buff hard. On coloured dress boots, a matching cream polish over the wax restores the colour.'),
    ],
    body='''
<p>Boots get knocked around. Kicked curbs, ladder rungs and car pedals all leave marks. The good news is that leather is forgiving, and most damage is on the surface.</p>
<h2>Light scuffs</h2>
''' + steps_html([
        ('Clean', 'Brush off dirt and wipe the scuffed area with a damp cloth. Let it dry.'),
        ('Fill', 'Rub a little beeswax boot wax into the scuff with a cloth, pressing it into the roughened grain.'),
        ('Buff hard', 'After 15 to 20 minutes, buff briskly with a horsehair brush. The scuff smooths out and blends in.'),
    ]) + '''
<h2>Scratches</h2>
<p>A scratch lifts the grain and exposes lighter leather underneath. Boot wax works on both: the wax lays the lifted fibres flat and the oils darken the exposed leather to match. Work it in, let it sit and buff. Repeat on deeper marks. On coloured dress boots, finish with a matching cream polish.</p>
<h2>Dry, cracked creases</h2>
<p>Cracks start where leather flexes and dries out. Stop them by putting the oils back:</p>
<ul>
<li>Clean the boots and work boot wax deep into the creases.</li>
<li>Repeat once a day for three days, buffing each time.</li>
<li>Keep the boots conditioned every few weeks from then on.</li>
</ul>
<h2>Prevention</h2>
<p>A conditioned, waxed boot takes knocks better and shows fewer marks. Keep ''' + BW + ''' on hand and your boots will always look cared for.''' + SOON + '''</p>
''')

SET4['/guides/how-to-care-for-brown-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to care for brown leather boots',
    title='How to Care for Brown Leather Boots: Wax, Shine & Patina | Oakmere',
    desc='How to clean, wax and shine brown and tan leather boots, build a rich patina with beeswax, and keep the colour deep and even all year.',
    h1='How to care for brown leather boots',
    lede='Brown leather boots get better with age, if you look after them. Here is how to keep the colour rich and build that deep, lived-in patina.',
    answer='Brush and wipe brown boots clean, then apply a thin coat of beeswax boot wax over the whole boot and buff. Beeswax deepens brown and tan leather into a richer, warmer shade and builds a patina with every coat. Wax every few weeks in winter and a few times a year otherwise, and buff between coats for more shine.',
    photo='boot-wax-200g-1.jpg', product='boot-wax-200g',
    pin=('Brown leather boot care', 'Wax, shine and build a rich patina'),
    related=['/guides/how-to-care-for-blundstone-boots/', '/guides/can-you-use-beeswax-on-leather/', '/guides/how-to-shine-black-leather-boots/', '/leather-care/'],
    faqs=[
        ('Does beeswax darken brown leather?', 'Yes, slightly. It deepens brown and tan leather into a richer, warmer shade, the classic well-cared-for look.'),
        ('What is the best wax for brown leather boots?', 'A neutral beeswax boot wax. It works on every shade of brown, conditions the leather and builds patina over time.'),
        ('How do I even out patchy brown leather?', 'Clean the boots, then apply boot wax over the whole boot, not just the light spots. Buff well. The colour evens out over a couple of coats.'),
    ],
    body='''
<p>Brown leather is the most rewarding leather to own. Unlike black, it changes as you wear it: creases darken, edges burnish and the whole boot takes on a character no new pair can match. The right care makes that patina rich and even rather than dry and blotchy.</p>
<h2>What beeswax does for brown leather</h2>
<ul>
<li><strong>Deepens the colour</strong> into a warmer, richer shade.</li>
<li><strong>Builds patina</strong> with every coat and every buff.</li>
<li><strong>Evens out</strong> patchy, sun-faded or water-marked areas.</li>
<li><strong>Protects</strong> against water, slush and salt.</li>
</ul>
<h2>The routine</h2>
''' + steps_html([
        ('Clean', 'Brush the boots and wipe with a damp cloth. Let them dry.'),
        ('Wax the whole boot', 'Apply a thin, even coat of beeswax boot wax over the entire boot so the colour deepens evenly.'),
        ('Let it sink in', 'Give it 15 to 20 minutes.'),
        ('Buff', 'Buff with a horsehair brush, then a soft cloth on the toe and heel for extra glow.'),
    ]) + '''
<h2>Tan, light brown and dark brown</h2>
<p>A neutral beeswax wax works on every shade. Light tan boots warm up the most; dark chocolate browns gain depth and shine. Wax the whole boot each time and the colour develops beautifully and evenly.</p>
<h2>The right wax</h2>
<p>''' + BW + ''' is neutral, so one tin suits every brown boot you own.''' + SOON + ''' For Chelsea boots, see <a href="/guides/how-to-care-for-blundstone-boots/">how to care for Blundstone boots</a>.</p>
''')

SET4['/guides/how-to-shine-black-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to shine black leather boots',
    title='How to Shine Black Leather Boots with Beeswax | Oakmere Guide',
    desc='How to clean, wax and shine black leather boots for a deep, rich finish that also stands up to slush and salt. Wax first for protection, buff for shine.',
    h1='How to shine black leather boots',
    lede='Black boots look their sharpest with a deep, even shine. Here is how to get it, and keep the leather protected at the same time.',
    answer='Clean the boots, apply a thin coat of beeswax boot wax and let it sit 15 to 20 minutes. Buff briskly with a horsehair brush, then finish with a soft cloth on the toe and heel. For a glossier dress finish, add a thin layer of black polish over the wax. The wax protects; the buffing creates the shine.',
    photo='leather-step-3.jpg', product='boot-wax-200g',
    pin=('Shine black leather boots', 'Deep shine plus weather protection'),
    related=['/guides/how-to-polish-leather-boots-without-shoe-polish/', '/guides/how-to-care-for-brown-leather-boots/', '/guides/boot-wax-vs-conditioner-vs-polish/', '/leather-care/'],
    faqs=[
        ('Can I use neutral beeswax wax on black boots?', 'Yes. A neutral beeswax boot wax conditions and protects black leather and buffs to a deep shine without changing the colour.'),
        ('How do I cover scuffs on black boots?', 'Wax first, then dab a little black cream or paste polish over the scuffed area and buff to blend.'),
        ('How do I get a high shine on black boots?', 'Use very thin layers and buff longer. Finish with a soft cloth in small circles on the toe.'),
    ],
    body='''
<p>Black leather shows everything: dust, salt lines and dull patches. Get the base right and it rewards you with a deep, sharp shine, from work boots to dress boots.</p>
<h2>Wax first, then shine</h2>
<p>Shine sits on top of the leather; protection has to go in first. A beeswax boot wax conditions the leather and seals it against water and salt. Buffing that wax creates a deep, natural shine. Add a black polish on top only when you want a dressier gloss.</p>
<h2>Step by step</h2>
''' + steps_html([
        ('Clean', 'Brush off dust and wipe the boots with a damp cloth. Remove any salt lines with diluted white vinegar. Let dry.'),
        ('Wax', 'Apply a thin coat of beeswax boot wax over the whole boot.'),
        ('Wait', 'Give it 15 to 20 minutes.'),
        ('Brush', 'Buff briskly with a horsehair brush in quick, light strokes.'),
        ('Polish the toe', 'Wrap a soft cloth around two fingers and buff the toe and heel in small circles for a sharper shine.'),
    ]) + '''
<h2>Covering scuffs</h2>
<p>On black leather, a scuff can show a lighter layer underneath. After waxing, dab a little black cream polish onto the mark and buff to blend.</p>
<h2>One wax for every pair</h2>
<p>''' + BW + ''' is neutral, so the same tin works on black, brown and tan boots.''' + SOON + '''</p>
''')

SET4['/guides/how-to-fix-a-cracked-or-warped-cutting-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-04', crumb='How to fix a cracked or warped cutting board',
    title='How to Fix a Cracked or Warped Wooden Cutting Board | Oakmere Guide',
    desc='How to fix a cracked, split or warped wooden cutting board at home: oil small cracks closed, seal with conditioner, flatten a warped board, and stop it happening again.',
    h1='How to fix a cracked or warped cutting board',
    lede='A cracked or warped board is usually a dry board. Most can be brought back with oil, conditioner and a little patience.',
    answer='For small cracks, wash and dry the board, then soak it with cutting board oil over a few days until the wood swells and the crack tightens. Seal with butcher block conditioner, working it into the crack. For a warped board, lay it concave side down on a damp towel overnight, then dry it flat under weight and oil both sides. Regular oiling prevents both.',
    photo='guide-dry-cutting-board.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Fix a cracked or warped cutting board', 'Oil, seal and flatten'),
    related=['/guides/how-often-to-oil-a-cutting-board/', '/guides/how-to-season-a-new-cutting-board/', '/guides/how-to-oil-and-condition-a-cutting-board/', '/kitchen-care/'],
    faqs=[
        ('Why do cutting boards crack?', 'Wood shrinks as it dries. A board that is washed often and rarely oiled loses moisture unevenly and splits, usually at the end grain.'),
        ('Can oil close a crack in a cutting board?', 'Yes, for small cracks. Oil rehydrates the wood so it swells back together, and conditioner seals the gap.'),
        ('How do I stop a board from warping?', 'Dry it standing on edge, never soak it, and oil both sides equally every month.'),
    ],
    body='''
<p>Wood moves with moisture. When a board dries out faster on one side, it cups. When it dries out deeply, it splits. Both problems have the same cause, and the same cure: put the moisture back and seal it in.</p>
<h2>Fixing small cracks and splits</h2>
''' + steps_html([
        ('Clean and dry', 'Wash the board, rinse and stand it on edge to dry fully.'),
        ('Soak with oil', 'Pour cutting board oil over the whole board, working it into the crack and the end grain. Leave it overnight.'),
        ('Repeat', 'Oil once a day for three to five days. As the wood rehydrates, it swells and the crack tightens.'),
        ('Seal', 'Rub butcher block conditioner over the board, pressing it into the crack. Wait 20 minutes and buff.'),
    ]) + '''
<h2>Flattening a warped board</h2>
''' + steps_html([
        ('Find the cup', 'Lay the board on a flat counter. The side that curves up in the middle is the concave side.'),
        ('Dampen the concave side', 'Lay the board concave side down on a damp towel overnight. That side absorbs moisture and expands.'),
        ('Dry flat', 'Once flat, dry it under a few heavy books with air reaching both sides.'),
        ('Oil both sides', 'Oil both faces equally, then seal with conditioner. Even oiling keeps it flat.'),
    ]) + '''
<h2>Stop it happening again</h2>
<ul>
<li>Oil and condition every month, both sides equally.</li>
<li>Dry boards standing on edge, never flat on a wet counter.</li>
<li>Never soak a board or put it in the dishwasher.</li>
</ul>
<p>''' + CBO + ''' and ''' + BBC + ''' together keep boards hydrated, sealed and flat for years.</p>
''')

SET4['/guides/spray-furniture-polish-vs-beeswax/'] = dict(
    kind='guide', topic='wood', date='2026-12-04', crumb='Spray furniture polish vs beeswax',
    title='Spray Furniture Polish vs Beeswax: Which Is Better for Wood? | Oakmere',
    desc='Spray furniture polish or beeswax? Compare shine, protection, build-up and what each does to wood over time, and why beeswax is the choice for furniture you keep.',
    h1='Spray furniture polish vs beeswax',
    lede='A quick spray and wipe, or a real wax polish? They look similar for a day. Here is what each one does to your wood over the years.',
    answer='Spray furniture polishes give a fast shine, but many rely on silicones that build up a film, attract dust and make future refinishing harder. A beeswax polish nourishes the wood, fills fine scratches and buffs to a deep, natural glow that lasts for weeks. For furniture you want to keep, beeswax is the better choice.',
    photo='wood-polish-200g-artisan.jpg', video='polish', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('Spray polish vs beeswax', 'What each one does to your wood'),
    related=['/furniture-polish/', '/beeswax-wood-polish/', '/guides/beeswax-vs-tung-oil-vs-linseed-oil/', '/guides/how-to-care-for-antique-furniture/'],
    faqs=[
        ('Is spray furniture polish bad for wood?', 'Many sprays contain silicones that build up a cloudy film over time and can make refinishing difficult. A silicone-free beeswax polish avoids that.'),
        ('Can I use beeswax over furniture that has had spray polish?', 'Yes. Wipe the surface with a cloth barely damp with mild soapy water to lift residue, dry it, then polish with beeswax.'),
        ('How long does a beeswax shine last?', 'Weeks, not days. A buffed beeswax layer holds its sheen far longer than a spray.'),
    ],
    body='''
<p>Supermarket aisles are full of aerosol furniture polishes that promise an instant shine. They deliver it, for a day or two. Beeswax works differently, and the difference shows over months and years.</p>
<h2>Side by side</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Beeswax polish</th><th>Typical spray polish</th></tr></thead>
<tbody>
<tr><td>Nourishes the wood</td><td><strong>Yes</strong></td><td>Little or none</td></tr>
<tr><td>Fills fine scratches</td><td><strong>Yes</strong></td><td>No</td></tr>
<tr><td>Shine lasts</td><td><strong>Weeks</strong></td><td>Days</td></tr>
<tr><td>Build-up over time</td><td><strong>Buffs clean</strong></td><td>Silicone film can cloud and attract dust</td></tr>
<tr><td>Antiques and heirlooms</td><td><strong>The traditional choice</strong></td><td>Can complicate restoration</td></tr>
</tbody></table></div>
<h2>Why sprays fall short</h2>
<p>Many sprays use silicone oils for slip and shine. Silicone does not feed the wood; it sits on top. Layer after layer, it can turn cloudy, smear and grab dust, and it makes any future refinishing harder.</p>
<h2>Why beeswax wins</h2>
<p>A beeswax polish blends wax with oil. The oil nourishes dry wood and deepens its colour; the wax fills fine scratches and buffs to a soft, hand-rubbed glow. ''' + WPL + ''' is silicone-free, with Canadian beeswax, a touch of carnauba for a longer-lasting sheen, and food-grade mineral oil.</p>
<h2>Making the switch</h2>
''' + steps_html([
        ('Lift the old residue', 'Wipe the surface with a cloth barely damp with mild soapy water, then dry it.'),
        ('Polish', 'Apply a thin coat of beeswax polish with the grain.'),
        ('Buff', 'After 10 to 20 minutes, buff to a warm glow. That is a shine that lasts.'),
    ]))

SET4['/guides/how-to-care-for-wooden-spoons-and-utensils/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-04', crumb='How to care for wooden spoons and utensils',
    title='Food-Safe Finish for Wooden Spoons and Utensils: Care Guide | Oakmere',
    desc='How to clean, oil and condition wooden spoons, spatulas, salad bowls and utensils so they stay smooth, stain-free and crack-free for years.',
    h1='How to care for wooden spoons and utensils',
    lede='Wooden spoons, spatulas and salad servers are kitchen workhorses. A minute of care now and then keeps them smooth, fresh and crack-free for years.',
    answer='Hand-wash wooden spoons and utensils in warm, soapy water, rinse and dry them right away. Once a month, or whenever they look pale or feel fuzzy, rub them with cutting board oil, leave them overnight and wipe off the excess. Finish with a little butcher block conditioner and buff for a smooth, sealed surface.',
    photo='cutting-board-care-set-1.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Care for wooden spoons and utensils', 'Wash, oil and seal'),
    related=['/guides/how-to-clean-a-wooden-cutting-board/', '/guides/how-often-to-oil-a-cutting-board/', '/guides/mineral-oil-vs-olive-oil-for-cutting-boards/', '/kitchen-care/'],
    faqs=[
        ('What is a food-safe finish for wooden spoons?', 'Food-grade mineral oil, followed by a thin coat of beeswax conditioner. It is safe for food, keeps spoons smooth and never turns sticky.'),
        ('Can wooden spoons go in the dishwasher?', 'No. Heat and long soaking dry them out, raise the grain and cause cracks. Hand-wash and dry them instead.'),
        ('How do I fix fuzzy wooden spoons?', 'Lightly sand with fine sandpaper, wipe off the dust, then oil and condition. They come back silky smooth.'),
        ('What oil should I use on wooden utensils?', 'Food-grade mineral oil, ideally with beeswax. Cooking oils can turn rancid in the wood.'),
    ],
    body='''
<p>Wooden utensils are gentle on pans, comfortable in the hand and last a lifetime with the right care. They need the same treatment as your cutting boards: quick washing, prompt drying and regular oil.</p>
<h2>Everyday washing</h2>
<ul>
<li>Wash by hand in warm, soapy water.</li>
<li>Rinse and dry with a towel right away.</li>
<li>Stand them upright in a crock to finish drying.</li>
<li>Never soak them or put them in the dishwasher.</li>
</ul>
<h2>Monthly oiling</h2>
''' + steps_html([
        ('Start dry', 'Oil goes into dry wood, so start with utensils that have dried overnight.'),
        ('Oil generously', 'Rub cutting board oil over every surface, including handles.'),
        ('Leave overnight', 'Let the wood drink it in, then wipe off any excess.'),
        ('Seal and buff', 'Rub in a little butcher block conditioner and buff for a smooth, water-resistant finish.'),
    ]) + '''
<h2>Bring back fuzzy utensils</h2>
<p>When wood gets wet, the grain can rise and feel rough. Sand lightly with fine sandpaper, wipe off the dust, then oil and condition. They come back silky.</p>
<h2>Salad bowls and serving boards</h2>
<p>The same routine works for salad bowls, charcuterie boards and serving trays. Oil, seal and buff, and they stay beautiful on the table.</p>
<p>''' + CBO + ''' and ''' + BBC + ''' cover every wooden piece in the kitchen. Get both together with the <a href="/kits-gifts/">Oil &amp; Conditioner Set</a>.</p>
''')
