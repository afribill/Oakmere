# Blog articles for the How-To Guides section, added in sets.
# Each article: topic ('leather' | 'wood' | 'kitchen'), date (YYYY-MM-DD), answer (short answer box),
# faqs [(question, answer html)] rendered with FAQPage schema. See content-plan.md for the full keyword map.
# Voice: confident Oakmere expert. Lead with the result, recommend Oakmere, no hedging.
from content import steps_html

BLOG = {}
BW = '<a href="/products/boot-wax-leather-conditioner/">Oakmere Boot Wax &amp; Leather Conditioner</a>'
WPL = '<a href="/products/beeswax-wood-polish-conditioner/">Oakmere Beeswax Wood Polish &amp; Conditioner</a>'
BBC = '<a href="/products/butcher-block-conditioner/">Oakmere Butcher Block Conditioner</a>'
CBO = '<a href="/products/cutting-board-oil/">Oakmere Cutting Board Oil</a>'
WP = '/guides/how-to-waterproof-leather-boots-with-beeswax/'
SOON = ' Shop it on Amazon.ca.'

# ================================================================== set 1: leather and boot care (Dec 3, 2026)

BLOG['/guides/boot-wax-vs-conditioner-vs-polish/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Boot wax vs conditioner vs polish',
    title='Boot Wax vs Leather Conditioner vs Shoe Polish: What Each Does | Oakmere',
    desc='Boot wax, leather conditioner or shoe polish? What each one does, when to use it, and why a beeswax boot wax is the one tin serious boots need.',
    h1='Boot wax vs leather conditioner vs shoe polish',
    lede='Three tins that look alike on the shelf and do three very different jobs. Here is what each one does, and why boot owners who care reach for beeswax.',
    answer='Leather conditioner feeds dry leather. Shoe polish adds colour and gloss. Boot wax does the heavy lifting: it conditions the leather and seals the surface so water, slush and salt bead straight off. For work boots, winter boots and everyday leather boots, a beeswax boot wax is the one tin you need.',
    photo='boot-wax-200g-2.jpg', video='boot', product='boot-wax-200g',
    pin=('Boot wax vs conditioner vs polish', 'What each one does for leather boots'),
    related=[WP, '/guides/beeswax-vs-mink-oil-for-leather-boots/', '/guides/can-you-use-beeswax-on-leather/', '/leather-care/'],
    faqs=[
        ('Is boot wax the same as shoe polish?', 'No. Shoe polish is built for colour and gloss. Boot wax is built for protection: it conditions the leather and leaves a water-repellent layer that keeps boots dry and supple.'),
        ('Do I need a separate conditioner if I use boot wax?', 'Not with a beeswax boot wax like Oakmere. Its oils condition the leather while the beeswax seals it, so one tin does both jobs.'),
        ('Can I use boot wax on dress shoes?', 'Yes, on smooth leather. It leaves a refined, natural sheen and far better weather protection than polish alone.'),
    ],
    body='''
<p>Walk into any shoe aisle and you will find leather conditioner, boot wax, shoe polish, cream polish and leather balm side by side. They are not interchangeable. Knowing what each one does is the difference between boots that last two winters and boots that last twenty.</p>
<h2>At a glance</h2>
<div class="table-scroll"><table>
<thead><tr><th>Product</th><th>Main job</th><th>Best for</th><th>Finish</th></tr></thead>
<tbody>
<tr><td>Leather conditioner</td><td>Puts oils back into dry leather</td><td>Stiff, pale or creased leather</td><td>Little or no shine</td></tr>
<tr><td><strong>Beeswax boot wax</strong></td><td><strong>Conditions and waterproofs in one step</strong></td><td><strong>Work, winter, Chelsea and hiking boots</strong></td><td><strong>Rich, natural sheen</strong></td></tr>
<tr><td>Shoe polish</td><td>Colour and high gloss</td><td>Dress shoes</td><td>Glossy</td></tr>
</tbody></table></div>
<h2>Leather conditioner</h2>
<p>Leather is skin, and like skin it dries out. Heat, salt and wet weather pull out its natural oils, leaving it stiff and prone to cracking at the flex points. A conditioner puts those oils back. On its own, though, it leaves the surface open to the next puddle.</p>
<h2>Boot wax: conditioning and protection in one</h2>
<p>A beeswax boot wax blends nourishing oils with beeswax. The oils sink in and keep the leather supple; the beeswax fills the grain and forms a water-repellent shield, so rain, slush and road salt bead up and roll away. That is why boot wax is the go-to for anyone who actually wears their boots. '''+BW+''' is made for exactly this: Canadian beeswax, one tin, full protection.'''+SOON+'''</p>
<h2>Shoe polish</h2>
<p>Polish is made to look good: pigments cover scuffs and hard waxes buff to a mirror shine. It is perfect for dress shoes, but it offers a thin layer of protection and does little to feed the leather. For boots that face real weather, wax is the upgrade.</p>
<h2>Which one do your boots need?</h2>
<ul>
<li><strong>Water darkens the leather or soaks in:</strong> boot wax.</li>
<li><strong>The leather looks dry, pale or creased:</strong> boot wax, which conditions as it protects.</li>
<li><strong>White salt lines after winter walks:</strong> clean them off, then wax. See <a href="/guides/how-to-clean-leather-boots/">how to clean leather boots</a>.</li>
<li><strong>Scuffed colour on dress shoes:</strong> coloured polish, over a base of wax.</li>
</ul>
<h2>The pro routine</h2>
<p>Clean, wax, buff. That is it. The full method, with photos, is in our guide to <a href="'''+WP+'''">waterproofing leather boots with beeswax</a>.</p>
''')

BLOG['/guides/beeswax-vs-mink-oil-for-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Beeswax vs mink oil for leather boots',
    title='Beeswax vs Mink Oil for Leather Boots: Which Is Better? | Oakmere',
    desc='Beeswax boot wax vs mink oil: compare water protection, softening and finish, and see why beeswax is the winter choice for work and leather boots.',
    h1='Beeswax vs mink oil for leather boots',
    lede='Two classic boot treatments, one clear winner for wet Canadian winters. Here is how beeswax and mink oil compare, side by side.',
    answer='Beeswax wins for weather protection. It conditions the leather and seals the surface so water and slush bead straight off, while keeping the boot’s shape and structure. Mink oil soaks deep and softens leather, but it gives lighter surface protection and keeps softening with every coat. For work boots and winter boots, choose a beeswax boot wax.',
    photo='leather-step-4.jpg', product='boot-wax-200g',
    pin=('Beeswax vs mink oil', 'Which is better for your leather boots?'),
    related=['/guides/boot-wax-vs-conditioner-vs-polish/', WP, '/guides/how-to-waterproof-work-boots/', '/leather-care/'],
    faqs=[
        ('Is beeswax better than mink oil for waterproofing?', 'Yes. Beeswax forms a water-repellent layer on the surface, where water hits first. Mink oil works mostly inside the leather and gives lighter surface protection.'),
        ('Can I use beeswax after mink oil?', 'Yes. Let the oil absorb overnight, then seal with a coat of beeswax boot wax for full protection.'),
        ('Will beeswax soften my boots?', 'It conditions the leather and keeps it supple without turning it floppy, so your boots keep their support and shape.'),
    ],
    body='''
<p>Ask any boot owner what they use and you will hear two answers: beeswax and mink oil. Both have loyal fans. The difference is where they work. Mink oil works inside the leather. Beeswax works inside <em>and</em> on the surface, which is exactly where rain, slush and road salt attack.</p>
<h2>How mink oil works</h2>
<p>Mink oil is an animal fat that stays soft at room temperature. It penetrates deep and softens leather, which is why it is popular for breaking in stiff boots. Keep applying it, though, and leather keeps softening, losing the support that makes a good boot a good boot.</p>
<h2>How beeswax works</h2>
<p>A beeswax boot wax blends beeswax with conditioning oils. The oils keep leather supple; the beeswax fills the grain and leaves a tough, water-repellent finish. Leather stays protected, structured and buffs to a rich, natural sheen.</p>
<h2>Side by side</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Beeswax boot wax</th><th>Mink oil</th></tr></thead>
<tbody>
<tr><td>Water protection</td><td><strong>Strong: water beads off</strong></td><td>Moderate</td></tr>
<tr><td>Conditioning</td><td><strong>Yes, without over-softening</strong></td><td>Yes, softens more with every coat</td></tr>
<tr><td>Boot structure</td><td><strong>Keeps its shape</strong></td><td>Can go soft over time</td></tr>
<tr><td>Finish</td><td><strong>Rich, buffed sheen</strong></td><td>Matte, slightly oily</td></tr>
<tr><td>Best for</td><td><strong>Work, winter and everyday boots</strong></td><td>Breaking in stiff new boots</td></tr>
</tbody></table></div>
<h2>The verdict</h2>
<p>For boots that face Canadian weather, beeswax is the stronger all-round choice. It is the treatment we built '''+BW+''' around: Canadian beeswax in a generous 200 g tin.'''+SOON+'''</p>
<h2>How to apply beeswax boot wax</h2>
''' + steps_html([
        ('Clean', 'Brush off dirt and wipe the boots with a damp cloth. Let them dry.'),
        ('Apply', 'Work a thin layer into the leather in small circles, with extra on the seams, toe and creases.'),
        ('Buff', 'After 15 to 20 minutes, buff with a brush or cloth to a rich sheen.'),
    ]) + '''
<p>The full routine is in <a href="'''+WP+'''">how to waterproof leather boots with beeswax</a>.</p>
''')

BLOG['/guides/can-you-use-beeswax-on-leather/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Can you use beeswax on leather?',
    title='Can You Use Beeswax on Leather? How to Polish Boots with Beeswax | Oakmere',
    desc='Yes: beeswax is one of the best treatments for leather. Learn how to polish leather boots with beeswax for a rich shine, water protection and supple leather.',
    h1='Can you use beeswax on leather?',
    lede='Absolutely. Beeswax has protected leather boots, saddles and belts for centuries, and it is still the best natural treatment there is. Here is how to use it.',
    answer='Yes. Beeswax is one of the best things you can put on smooth leather. It conditions, waterproofs and buffs to a rich, natural shine. Use a beeswax boot wax rather than a raw block of wax: it is blended with oils so it glides on, sinks in and buffs out evenly.',
    photo='boot-wax-200g-3.jpg', product='boot-wax-200g',
    pin=('Can you use beeswax on leather?', 'Yes. Here is how to polish boots with it'),
    related=['/guides/boot-wax-vs-conditioner-vs-polish/', WP, '/guides/how-to-polish-leather-boots-without-shoe-polish/', '/leather-care/'],
    faqs=[
        ('Can I use pure beeswax on leather?', 'A raw block is too hard to spread evenly. A beeswax boot wax blends the wax with oils, so it glides on and buffs to a smooth, even finish.'),
        ('Does beeswax change the colour of leather?', 'It deepens the colour slightly and brings out a rich, conditioned look, the finish most boot owners want.'),
        ('Can I use beeswax on a leather jacket or bag?', 'Yes. Jackets, bags, belts and wallets in smooth leather all take beeswax beautifully. Use a thin coat and buff well.'),
        ('How often should I apply beeswax to leather boots?', 'Every few weeks in winter or wet weather, and a few times a year otherwise.'),
    ],
    body='''
<p>Beeswax has been the leatherworker’s secret for as long as people have made boots and saddles. It is natural, it is tough, and it leaves leather looking like premium leather, not plastic.</p>
<h2>What beeswax does for leather</h2>
<ul>
<li><strong>Waterproofing.</strong> Beeswax fills the grain so water beads and rolls off.</li>
<li><strong>Conditioning.</strong> Blended with oils, it keeps leather supple and crack-free.</li>
<li><strong>Protection.</strong> The wax layer takes the scuffs, dirt and salt so your leather does not.</li>
<li><strong>A rich shine.</strong> Buffing brings up a deep, natural sheen.</li>
</ul>
<h2>Use a beeswax boot wax, not a raw block</h2>
<p>Raw beeswax is hard and streaky. A properly made boot wax blends Canadian beeswax with conditioning oils so it softens under your cloth, works into the leather and buffs out flawlessly. That is exactly how '''+BW+''' is made.'''+SOON+'''</p>
<h2>What it works on</h2>
<p>Work boots, winter boots, Chelsea boots, hiking boots, leather jackets, bags, belts, wallets and gloves: any smooth leather. For suede and nubuck, use a suede brush and protector.</p>
<h2>How to polish leather boots with beeswax</h2>
''' + steps_html([
        ('Clean', 'Remove the laces, brush off dirt and wipe with a damp cloth.'),
        ('Apply a thin coat', 'Rub a small amount in with a cloth or applicator, in small circles, covering seams and creases.'),
        ('Let it sink in', 'Give it 15 to 20 minutes.'),
        ('Buff to a shine', 'Buff briskly with a horsehair brush or soft cloth. More buffing means more shine.'),
    ]) + '''
<h2>How often</h2>
<p>Every few weeks in winter, a few times a year in dry weather. For full weatherproofing, see <a href="'''+WP+'''">how to waterproof leather boots with beeswax</a>.</p>
''')

BLOG['/guides/how-to-clean-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to clean leather boots',
    title='How to Clean Leather Boots and Remove Salt Stains | Oakmere Guide',
    desc='How to clean leather boots at home: remove dirt, mud and white winter salt stains in minutes, then protect them with beeswax so they look new all season.',
    h1='How to clean leather boots and remove salt stains',
    lede='Dirt, mud and road salt are the biggest enemies of leather boots. Here is the fast, proven way to clean them at home, including those white salt lines every Canadian winter leaves behind.',
    answer='Brush off loose dirt, wipe the leather with a cloth dampened in lukewarm water and a drop of mild soap, and let the boots dry. For white salt stains, wipe with one part white vinegar to two parts water. Finish with a coat of beeswax boot wax to restore the leather and lock out the next round of slush.',
    photo='leather-step-1.jpg', product='boot-wax-200g',
    pin=('How to clean leather boots', 'Dirt, mud and winter salt stains, step by step'),
    related=[WP, '/guides/boot-wax-vs-conditioner-vs-polish/', '/guides/boot-care-kit-what-you-need/', '/leather-care/'],
    faqs=[
        ('What is the best cleaner for leather boots?', 'Lukewarm water with a few drops of mild soap handles everyday dirt. White vinegar and water removes salt stains. Follow up with a beeswax boot wax.'),
        ('Can I put leather boots in the washing machine?', 'No. Hand-clean them with a brush and damp cloth; it takes five minutes and keeps the leather in top shape.'),
        ('How do I dry wet leather boots?', 'Stuff them with newspaper and let them dry at room temperature, away from heaters.'),
        ('How do I stop salt stains coming back?', 'Keep a fresh coat of beeswax boot wax on your boots all winter. Salt wipes off waxed leather far more easily.'),
    ],
    body='''
<p>Clean boots last longer and look better. Dirt grinds into the creases with every step, and road salt pulls the oils out of leather. Five minutes of cleaning, followed by a coat of wax, keeps your boots looking sharp all season.</p>
<h2>What you need</h2>
<ul>
<li>A stiff brush, plus an old toothbrush for the welt</li>
<li>Two soft cloths</li>
<li>Lukewarm water and a drop of mild soap</li>
<li>White vinegar, for salt stains</li>
<li>'''+BW+''', to finish</li>
</ul>
<h2>Step by step</h2>
''' + steps_html([
        ('Take out the laces', 'This opens up the tongue and eyelets, where dirt hides.'),
        ('Brush off loose dirt', 'Brush the whole boot, then run a toothbrush along the welt where the upper meets the sole.'),
        ('Wipe clean', 'Dampen a cloth in lukewarm soapy water, wring it out and wipe the boot section by section.'),
        ('Rinse and dry', 'Wipe again with plain water, stuff the boots with newspaper and let them dry at room temperature.'),
        ('Wax', 'Finish with a thin coat of beeswax boot wax and buff. This restores the oils cleaning removes and locks out the next round of slush.'),
    ]) + '''
<h2>How to remove white salt stains</h2>
<p>Mix one part white vinegar with two parts water, dampen a cloth and wipe the white lines away. The vinegar dissolves the salt on contact. Wipe with plain water, let the boots dry, then wax. Waxed boots shrug off salt far better, so stains wipe away in seconds next time.</p>
<h2>Keep them clean all winter</h2>
<p>A quick wipe when you get home and a coat of '''+BW+''' every few weeks is all it takes.'''+SOON+''' The full waxing routine is in <a href="'''+WP+'''">how to waterproof leather boots with beeswax</a>.</p>
''')

BLOG['/guides/how-to-care-for-blundstone-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to care for Blundstone boots',
    title='How to Care for Blundstone Boots: Cleaning, Wax & Winter Care | Oakmere',
    desc='How to clean, wax and waterproof Blundstone and Chelsea boots so the leather lasts as long as the soles. Plus Canadian winter salt care.',
    h1='How to care for Blundstone boots',
    lede='Chelsea boots like Blundstones are built to be worn hard. Give the leather the right care and it will last as long as the soles, and look better every year.',
    answer='Brush off dirt after wear, wipe away salt with a damp cloth, and wax the leather every few weeks in winter with a beeswax boot wax. Work it in, wait 15 to 20 minutes and buff. The leather stays supple, water beads off, and the boots develop a rich patina.',
    photo='boot-wax-200g-4.jpg', product='boot-wax-200g',
    pin=('How to care for Blundstone boots', 'Clean, wax and protect Chelsea boots'),
    related=[WP, '/guides/how-to-clean-leather-boots/', '/guides/can-you-use-beeswax-on-leather/', '/leather-care/'],
    faqs=[
        ('Can you use boot wax on Blundstones?', 'Yes. Smooth leather Chelsea boots take beeswax boot wax beautifully: it conditions the leather, keeps water out and deepens the colour to a rich patina.'),
        ('How often should I wax my Blundstones?', 'Every few weeks in winter or wet weather, and a few times a year the rest of the time.'),
        ('How do I clean the elastic sides?', 'Brush them and wipe with a damp cloth. Keep wax on the leather only.'),
    ],
    body='''
<p>Chelsea boots have become a Canadian winter staple: easy on, easy off, and tough enough for slush, gravel and city salt. The leather is what makes them last. Treated well, it moulds to your feet and develops a deep, rich patina that only gets better with age.</p>
<h2>Everyday care</h2>
<ul>
<li>Brush the boots after a wet or muddy day.</li>
<li>In winter, wipe salt off with a damp cloth as soon as you get home.</li>
<li>Dry wet boots at room temperature with newspaper inside.</li>
<li>Rotate pairs when you can so each pair dries out fully.</li>
</ul>
<h2>How to wax Chelsea boots</h2>
''' + steps_html([
        ('Clean', 'Brush off dirt, paying attention to the welt and the seam above the sole. Wipe with a damp cloth and let dry.'),
        ('Apply', 'Work a thin layer of beeswax boot wax into the leather in small circles, with extra on the toe and the front crease where water hits first. Keep it off the elastic panels.'),
        ('Wait', 'Give it 15 to 20 minutes to condition the leather.'),
        ('Buff', 'Buff with a horsehair brush or soft cloth to a rich, even sheen.'),
    ]) + '''
<div class="callout"><p><strong>The patina effect:</strong> beeswax deepens brown and tan leather to a richer, more lived-in shade. It is the look that makes a well-loved pair of Chelsea boots stand out.</p></div>
<h2>Winter care in Canada</h2>
<p>Wax before the first snow, wipe salt off after every salty walk, and top up every few weeks. For white salt lines, see <a href="/guides/how-to-clean-leather-boots/">how to clean leather boots and remove salt stains</a>.</p>
<h2>The right wax</h2>
<p>'''+BW+''' is made for smooth leather boots, with Canadian beeswax in a 200 g tin that lasts for seasons.'''+SOON+'''</p>
''')

BLOG['/guides/how-to-polish-leather-boots-without-shoe-polish/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to polish leather boots without shoe polish',
    title='How to Polish Leather Boots Without Shoe Polish | Oakmere Guide',
    desc='No shoe polish? Shine leather boots with beeswax, a brush and a cloth for a rich, natural shine that also waterproofs. Plus what household items to avoid.',
    h1='How to polish leather boots without shoe polish',
    lede='You do not need a tin of coloured polish to make leather boots look great. A clean surface, a little beeswax and a good buff give a shine that lasts, and protects.',
    answer='Clean the boots, apply a thin coat of beeswax boot wax and buff briskly with a horsehair brush or soft cloth. The shine comes from the buffing, and the beeswax adds waterproofing that shoe polish cannot match. Skip cooking oils and petroleum jelly, which stain and attract dirt.',
    photo='leather-step-3.jpg', product='boot-wax-200g',
    pin=('Polish boots without shoe polish', 'A natural shine with beeswax and a brush'),
    related=['/guides/can-you-use-beeswax-on-leather/', '/guides/boot-wax-vs-conditioner-vs-polish/', '/guides/boot-care-kit-what-you-need/', '/leather-care/'],
    faqs=[
        ('Can I use olive oil to polish leather boots?', 'Skip it. Cooking oils go rancid in leather and leave dark, sticky patches. Use a beeswax boot wax instead.'),
        ('Can I use Vaseline on leather boots?', 'Petroleum jelly leaves a greasy film that collects dust. Beeswax boot wax gives a clean shine and real protection.'),
        ('How do I get a higher shine?', 'Use less wax and buff longer. Finish with a soft cloth on the toe and heel.'),
    ],
    body='''
<p>Shoe polish is built for dress shoes. For boots, there is a better way: a beeswax boot wax conditions the leather, waterproofs it and buffs to a rich, natural shine that looks like premium leather should.</p>
<h2>What you need</h2>
<ul>
<li>A beeswax boot wax, such as '''+BW+'''</li>
<li>A horsehair brush or a clean, soft cotton cloth</li>
<li>A damp cloth</li>
</ul>
<h2>How to do it</h2>
''' + steps_html([
        ('Start clean', 'Brush off dust and wipe with a damp cloth. Shine only shows on clean leather.'),
        ('Apply very little', 'Work a small amount into the leather in small circles. A thin layer shines best.'),
        ('Wait', 'Give it 15 to 20 minutes.'),
        ('Brush briskly', 'Quick, light strokes with a horsehair brush smooth the wax into the grain.'),
        ('Finish with a cloth', 'Buff the toe and heel in small circles for an extra-deep shine.'),
    ]) + '''
<h2>What to skip</h2>
<ul>
<li><strong>Cooking oils</strong> go rancid and leave sticky patches.</li>
<li><strong>Petroleum jelly</strong> leaves a greasy, dust-catching film.</li>
<li><strong>Furniture sprays</strong> contain silicones and solvents that dry leather out.</li>
<li><strong>Hand lotion</strong> can contain alcohol and fragrance that mark leather.</li>
</ul>
<h2>Shine plus protection</h2>
<p>A beeswax shine does something polish cannot: it keeps water, slush and salt out. For most boots, that is the shine worth having. See <a href="/guides/boot-wax-vs-conditioner-vs-polish/">boot wax vs conditioner vs polish</a> for the full comparison.'''+SOON+'''</p>
''')

BLOG['/guides/how-to-waterproof-work-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to waterproof work boots',
    title='How to Waterproof Leather Work Boots with Boot Wax | Oakmere Guide',
    desc='How to waterproof leather work boots with beeswax boot wax: where water gets in, how to seal seams and welts, and how often to re-wax on the job.',
    h1='How to waterproof leather work boots',
    lede='Work boots take more water, mud and punishment than any other footwear. Here is how to keep the leather dry, supple and on the job for years.',
    answer='Clean the boots, then work a beeswax boot wax into the leather with extra on the seams, the welt and the toe crease. Let it sink in for 15 to 20 minutes, buff, and add a second coat for wet sites. Re-wax every few weeks and water will bead straight off.',
    photo='boot-wax-200g-5.jpg', product='boot-wax-200g',
    pin=('Waterproof leather work boots', 'Seams, welts and creases: where to wax'),
    related=[WP, '/guides/beeswax-vs-mink-oil-for-leather-boots/', '/guides/how-to-clean-leather-boots/', '/leather-care/'],
    faqs=[
        ('Does boot wax waterproof work boots?', 'Yes. A beeswax boot wax seals the leather so water beads and rolls off, keeping your boots drier and the leather supple.'),
        ('Can I wax boots that have a waterproof membrane?', 'Yes. Wax protects the outer leather, so it stays dry, supple and dries out faster.'),
        ('How often should work boots be waxed?', 'Every two to four weeks with daily wear in wet or muddy conditions.'),
    ],
    body='''
<p>Good work boots are an investment. Wet leather wears out fast: it softens, scuffs and cracks as it dries. A regular coat of beeswax keeps water out and the leather tough, and it is the cheapest way to get another full season out of every pair.</p>
<h2>Where water gets in</h2>
<ul>
<li><strong>The welt,</strong> where the upper meets the sole.</li>
<li><strong>The toe crease,</strong> which flexes with every step.</li>
<li><strong>Stitching</strong> on the upper and around the tongue.</li>
<li><strong>Scuffed patches</strong> where the leather has worn.</li>
</ul>
<h2>Step by step</h2>
''' + steps_html([
        ('Clean', 'Brush off mud, especially from the welt, and wipe the leather with a damp cloth. Let the boots dry.'),
        ('Seal the weak spots first', 'Work beeswax boot wax into the welt, the stitching and the toe crease with a cloth or your fingers.'),
        ('Cover the whole boot', 'Then coat the rest of the leather in small circles.'),
        ('Let it sink in', 'Give it 15 to 20 minutes.'),
        ('Buff and repeat', 'Buff with a stiff brush. For wet sites or winter work, add a second thin coat.'),
    ]) + '''
<div class="callout"><p><strong>Quick check:</strong> flick a few drops of water on the toe. When it beads and rolls off, you are protected.</p></div>
<h2>On-the-job habits</h2>
<ul>
<li>Knock off mud at the end of the day.</li>
<li>Pull the insoles and dry wet boots at room temperature.</li>
<li>Wipe off salt, concrete dust and chemicals promptly.</li>
<li>Rotate two pairs so each dries out fully.</li>
</ul>
<h2>Built for work boots</h2>
<p>'''+BW+''' is made with Canadian beeswax for boots that work as hard as you do.'''+SOON+''' See how it compares in <a href="/guides/beeswax-vs-mink-oil-for-leather-boots/">beeswax vs mink oil</a>.</p>
''')

BLOG['/guides/boot-care-kit-what-you-need/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Boot care kit: what you need',
    title='Boot Care Kit: Brushes, Applicators & Wax You Actually Need | Oakmere',
    desc='What goes in a complete boot care kit: beeswax boot wax, a horsehair brush, an applicator, a welt brush and a cloth. What each does and how to use them.',
    h1='Boot care kit: what you actually need',
    lede='Five simple tools cover everything your leather boots need. Here is the complete kit, and how to use it.',
    answer='A complete boot care kit has five essentials: a beeswax boot wax, a horsehair brush for cleaning and buffing, an applicator, a small welt brush and a soft cloth. With these, you can clean, condition, waterproof and shine any pair of smooth leather boots.',
    photo='boot-care-kit-1.jpg', product='boot-wax-200g',
    pin=('Boot care kit essentials', 'The five items that cover everything'),
    related=['/guides/how-to-clean-leather-boots/', WP, '/guides/how-to-polish-leather-boots-without-shoe-polish/', '/kits-gifts/'],
    faqs=[
        ('What brush is best for boot wax?', 'A horsehair brush: firm enough to clean and buff wax into the grain, gentle enough for fine leather.'),
        ('What is a boot wax applicator?', 'A dauber or foam pad that spreads wax thinly and evenly, reaches seams easily and keeps your hands clean.'),
        ('Is a boot care kit a good gift?', 'One of the best. Anyone who owns good leather boots will use it all winter.'),
    ],
    body='''
<p>Great boot care is simple: clean, wax, buff. Each step needs one tool, and a complete kit costs less than a single resole.</p>
<h2>The five essentials</h2>
<ol class="steps">
<li><h3>Beeswax boot wax</h3><p>The workhorse. It conditions the leather and leaves a water-repellent finish. '''+BW+''' does both in one 200 g tin.</p></li>
<li><h3>Horsehair brush</h3><p>The most useful tool in the kit: brush off dust before you start and buff the wax to a rich sheen after.</p></li>
<li><h3>Applicator</h3><p>A dauber or foam pad spreads wax thin and even, and gets into seams with ease.</p></li>
<li><h3>Welt brush</h3><p>A small, stiff brush for the seam where the upper meets the sole, where dirt and water collect.</p></li>
<li><h3>Soft cloth</h3><p>For wiping boots clean and for a final buff that brings up extra shine on the toe and heel.</p></li>
</ol>
<h2>Nice extras</h2>
<ul>
<li><strong>Cedar shoe trees</strong> keep boots in shape and absorb moisture.</li>
<li><strong>A suede brush</strong> if you own suede or nubuck.</li>
</ul>
<h2>One wax for every pair</h2>
<p>One good beeswax boot wax handles work boots, winter boots, Chelsea boots, leather bags and belts. Keep it simple.</p>
<h2>The Oakmere Boot Care Kit</h2>
<p>The <a href="/kits-gifts/">Oakmere Boot Care Kit</a> puts the essentials together in one gift-ready box: Oakmere Boot Wax, a brush, an applicator and a cloth. The routine itself is in <a href="'''+WP+'''">how to waterproof leather boots with beeswax</a>.</p>
''')

# ================================================================== set 2: wood furniture care (Dec 3, 2026)

BLOG['/guides/beeswax-vs-tung-oil-vs-linseed-oil/'] = dict(
    kind='guide', topic='wood', date='2026-12-03', crumb='Beeswax vs tung oil vs linseed oil',
    title='Beeswax vs Tung Oil vs Linseed Oil for Wood Furniture | Oakmere',
    desc='Beeswax polish, tung oil or linseed oil? Compare drying time, finish, upkeep and ease of use, and see why beeswax is the easiest way to keep furniture beautiful.',
    h1='Beeswax vs tung oil vs linseed oil for furniture',
    lede='Three classic wood finishes, three very different experiences. Here is how they compare, and why beeswax is the one most homeowners should reach for.',
    answer='Tung oil and linseed oil are drying oils: they soak in and cure over days or weeks, and are best for finishing bare wood. Beeswax polish is ready in minutes: wipe on, wait, buff, and furniture glows with a soft, protective sheen. For caring for finished and raw furniture at home, beeswax is the fastest, easiest and most forgiving choice.',
    photo='wood-polish-200g-artisan.jpg', video='polish', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('Beeswax vs tung oil vs linseed oil', 'Which is best for your furniture?'),
    related=['/beeswax-wood-polish/', '/guides/how-to-polish-wood-furniture/', '/furniture-polish/', '/guides/how-often-to-polish-wood-furniture/'],
    faqs=[
        ('Can I put beeswax over tung oil or linseed oil?', 'Yes. Once the oil has fully cured, a beeswax polish on top adds sheen, smoothness and an extra layer of protection.'),
        ('Which finish is easiest to maintain?', 'Beeswax. A thin coat every few months keeps furniture looking freshly polished, with no long curing times.'),
        ('Does beeswax work on raw wood?', 'Yes. Oakmere Beeswax Wood Polish & Conditioner is made for finished and raw wood.'),
    ],
    body='''
<p>Walk into any woodworking shop and you will hear strong opinions about tung oil, linseed oil and beeswax. Each has its place. The question is what you want: a project finish for bare wood, or an easy way to keep the furniture you own looking its best.</p>
<h2>At a glance</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Beeswax polish</th><th>Tung oil</th><th>Linseed oil</th></tr></thead>
<tbody>
<tr><td>Ready to use</td><td><strong>In minutes</strong></td><td>Days to cure</td><td>Days to weeks to cure</td></tr>
<tr><td>Ease of use</td><td><strong>Wipe on, buff off</strong></td><td>Multiple thin coats</td><td>Multiple thin coats</td></tr>
<tr><td>Finish</td><td><strong>Soft, hand-rubbed glow</strong></td><td>Satin, hardened</td><td>Warm, amber</td></tr>
<tr><td>Works on finished furniture</td><td><strong>Yes</strong></td><td>Mainly bare wood</td><td>Mainly bare wood</td></tr>
<tr><td>Best for</td><td><strong>Everyday care of any wood furniture</strong></td><td>Finishing new bare wood</td><td>Traditional bare-wood finishing</td></tr>
</tbody></table></div>
<h2>Tung oil and linseed oil</h2>
<p>Both are drying oils that soak into bare wood and harden as they cure. They are a woodworker’s tool for finishing a new project: several thin coats, long waits between them, and rags that need careful disposal.</p>
<h2>Beeswax polish</h2>
<p>A beeswax polish is made for the furniture you already own. It works on finished and raw wood, goes on in minutes and buffs to a warm, hand-rubbed glow. The oil in the blend nourishes dry wood, while the wax fills fine scratches and protects the surface from moisture and fingerprints. '''+WPL+''' adds a touch of carnauba for a firmer, longer-lasting sheen.</p>
<h2>The verdict</h2>
<p>Finishing a brand-new bare tabletop? Oil it. Caring for your dining table, dresser, cabinets and heirlooms? Beeswax wins on every count: speed, ease and that unmistakable glow. See exactly how in <a href="/guides/how-to-polish-wood-furniture/">how to use beeswax polish on wood furniture</a>.</p>
''')

BLOG['/guides/how-to-remove-water-rings-from-wood/'] = dict(
    kind='guide', topic='wood', date='2026-12-03', crumb='How to remove water rings from wood',
    title='How to Remove White Water Rings from a Wood Table | Oakmere Guide',
    desc='How to remove white water rings and heat marks from a wood table using a hair dryer or a warm iron, then restore the shine and protect it with beeswax polish.',
    h1='How to remove water rings from wood furniture',
    lede='A forgotten glass, a hot mug, a damp vase: white rings happen to every wood table. Most lift out in minutes. Here is how, and how to stop them coming back.',
    answer='White water rings are moisture trapped in the finish. Warm the mark gently with a hair dryer on low, moving it constantly, until the white fades. Or press a warm, dry iron over a cotton cloth on the ring for a few seconds at a time. Then polish the area with beeswax polish to restore the sheen and protect it from the next glass.',
    photo='wood-polish-200g-before-after.jpg', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('Remove water rings from wood', 'Lift white marks in minutes, then protect'),
    related=['/guides/how-to-hide-scratches-on-wood-furniture/', '/guides/how-to-polish-wood-furniture/', '/guides/how-to-restore-dry-wood-furniture/', '/wood-care/'],
    faqs=[
        ('Why do water rings turn white?', 'Moisture or steam gets trapped in the top layer of the finish and clouds it. Gentle warmth lets it escape.'),
        ('Does mayonnaise remove water rings?', 'It is a popular trick: the oil can help clear light marks. Warmth from a hair dryer or iron is faster and cleaner.'),
        ('How do I prevent water rings?', 'Keep a coat of beeswax polish on the table and use coasters. Waxed wood resists moisture, so spills wipe away before they mark.'),
    ],
    body='''
<p>White rings look alarming, but they are usually sitting in the very top layer of the finish, not in the wood itself. That is good news: with a little warmth, most disappear in minutes.</p>
<h2>Method 1: hair dryer</h2>
''' + steps_html([
        ('Set it to low', 'Use the low or medium heat setting and hold the dryer a few centimetres from the mark.'),
        ('Keep it moving', 'Move it in small circles over the ring. Within a minute or two the white starts to fade as the moisture escapes.'),
        ('Polish', 'Once the ring is gone, let the surface cool and polish with beeswax to restore an even sheen.'),
    ]) + '''
<h2>Method 2: warm iron</h2>
''' + steps_html([
        ('Empty the iron', 'Make sure there is no water in it and turn steam off. Set it to low.'),
        ('Use a cloth', 'Lay a thin cotton cloth, such as a tea towel, over the ring.'),
        ('Press briefly', 'Press the iron on the cloth for a few seconds, lift and check. Repeat until the ring fades.'),
        ('Polish', 'Finish with a thin coat of beeswax polish and buff.'),
    ]) + '''
<h2>Restore the shine</h2>
<p>After the ring lifts, the spot can look a little flat next to the rest of the table. A coat of '''+WPL+''' evens it out and brings the whole surface back to a warm, uniform glow.</p>
<h2>Stop rings before they start</h2>
<p>A waxed table resists moisture, so spills bead up and wipe away instead of sinking in. Polish dining and coffee tables every month or two and keep coasters handy. Our <a href="/guides/how-often-to-polish-wood-furniture/">polishing schedule</a> makes it easy.</p>
''')

BLOG['/guides/how-to-hide-scratches-on-wood-furniture/'] = dict(
    kind='guide', topic='wood', date='2026-12-03', crumb='How to hide scratches on wood furniture',
    title='How to Hide Scratches on Wood Furniture with Beeswax | Oakmere Guide',
    desc='How to hide light scratches and scuffs on wood furniture with beeswax polish, plus quick fixes for deeper marks and how to keep surfaces looking flawless.',
    h1='How to hide scratches on wood furniture',
    lede='Fine scratches, scuffs and dull patches make good furniture look tired. A beeswax polish blends most of them away in one pass. Here is how.',
    answer='For light scratches and scuffs, clean the area and work a beeswax polish into the scratch along the grain, then buff. The wax fills the fine groove and the oil darkens the exposed wood to match, so the scratch all but disappears. For deeper marks, touch up the colour with a matching wax stick or marker first, then polish over the top.',
    photo='wood-polish-200g-gift.jpg', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('Hide scratches on wood furniture', 'Blend away scuffs with beeswax'),
    related=['/guides/how-to-remove-water-rings-from-wood/', '/guides/how-to-restore-dry-wood-furniture/', '/guides/how-to-polish-wood-furniture/', '/wood-care/'],
    faqs=[
        ('Does beeswax fill scratches in wood?', 'Yes. Beeswax fills fine scratches and scuffs, and the oil in the polish darkens exposed wood so the mark blends in.'),
        ('What about deep scratches?', 'Touch up the colour with a matching furniture marker or wax stick, then polish over the top to blend and protect.'),
        ('Will the walnut trick work?', 'Rubbing a walnut over a light scratch can darken it. A beeswax polish does the same job faster and adds protection.'),
    ],
    body='''
<p>Most scratches on furniture are surface-deep: they catch the light, show pale wood and make a piece look worn. A good beeswax polish is the fastest fix there is.</p>
<h2>Why beeswax works</h2>
<p>Two things make a scratch visible: the groove itself, and the paler wood it exposes. Beeswax fills the groove so light stops catching on it. The oil in the polish darkens the bare fibres to match the surrounding wood. Together, the scratch fades into the grain.</p>
<h2>Step by step</h2>
''' + steps_html([
        ('Clean', 'Dust the surface and wipe away grime with a barely damp cloth. Dry it.'),
        ('Work it in', 'Rub a little beeswax polish into the scratch along the grain, pressing it into the groove.'),
        ('Blend outward', 'Polish the surrounding area so the sheen is even across the whole surface.'),
        ('Buff', 'After 10 to 20 minutes, buff with a clean cloth. Repeat on stubborn marks.'),
    ]) + '''
<h2>Deeper scratches</h2>
<p>If the scratch shows bright, raw wood, colour it first with a furniture touch-up marker or wax stick in a matching shade. Let it set, then polish over the top to blend the edges and seal the repair.</p>
<h2>Keep surfaces flawless</h2>
<p>Regular polishing builds a protective layer that takes everyday knocks before your furniture does. '''+WPL+''' fills, protects and glows in one step; keep a tin within reach of the dining room.</p>
''')

BLOG['/guides/how-to-care-for-antique-furniture/'] = dict(
    kind='guide', topic='wood', date='2026-12-03', crumb='How to care for antique furniture',
    title='How to Care for Antique Wood Furniture | Oakmere Guide',
    desc='How to clean, polish and protect antique and heirloom wood furniture with beeswax: the traditional method that keeps the patina and brings back the glow.',
    h1='How to care for antique furniture',
    lede='Antiques deserve the treatment they were made for. Beeswax is the traditional polish of fine furniture, and it keeps an heirloom’s patina glowing for generations.',
    answer='Dust antiques with a soft, dry cloth, keep them out of direct sun and away from heat vents, and polish two to four times a year with a silicone-free beeswax polish. Apply a thin coat with the grain, wait 10 to 20 minutes and buff. Beeswax protects the original finish and deepens the patina without building up a plastic-looking film.',
    photo='guide-restore-dry-wood.jpg', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('How to care for antique furniture', 'The traditional beeswax method'),
    related=['/guides/how-to-polish-wood-furniture/', '/furniture-polish/', '/guides/how-to-restore-dry-wood-furniture/', '/beeswax-wood-polish/'],
    faqs=[
        ('What is the best polish for antique furniture?', 'A silicone-free beeswax polish. It is the traditional finish for fine furniture and protects the original surface and patina.'),
        ('How often should antiques be polished?', 'Two to four times a year. Dust with a dry cloth in between.'),
        ('Why avoid silicone sprays on antiques?', 'Silicone builds up a film that dulls the patina and makes future restoration harder. Beeswax keeps the finish pure.'),
    ],
    body='''
<p>For centuries, cabinetmakers finished and cared for fine furniture with beeswax. It is gentle, it is natural, and it gives antique wood the deep, soft glow that no spray can match.</p>
<h2>Everyday care</h2>
<ul>
<li><strong>Dust with a soft, dry cloth.</strong> Dust is abrasive; regular dusting protects the finish.</li>
<li><strong>Mind the light.</strong> Direct sun fades wood. Draw blinds or move pieces out of the strongest light.</li>
<li><strong>Keep steady humidity.</strong> Keep antiques away from radiators and heat vents, especially through Canadian winters.</li>
<li><strong>Use coasters and mats.</strong> Protect tops from glasses, vases and hot dishes.</li>
</ul>
<h2>Polishing antiques with beeswax</h2>
''' + steps_html([
        ('Dust thoroughly', 'Remove all dust, including from carvings, with a soft brush.'),
        ('Apply a thin coat', 'Work a small amount of beeswax polish into the wood with the grain, one section at a time.'),
        ('Wait', 'Give it 10 to 20 minutes.'),
        ('Buff', 'Buff with a clean, soft cloth until the surface feels smooth and dry and the patina glows.'),
    ]) + '''
<h2>Why silicone-free matters</h2>
<p>Many supermarket sprays contain silicone. It shines fast but builds a film that dulls the patina over time. '''+WPL+''' is silicone-free: Canadian beeswax, carnauba and food-grade mineral oil, nothing more. It is the polish fine furniture was made for.</p>
''')

BLOG['/guides/how-often-to-polish-wood-furniture/'] = dict(
    kind='guide', topic='wood', date='2026-12-03', crumb='How often to polish wood furniture',
    title='How Often Should You Polish Wood Furniture? A Simple Schedule | Oakmere',
    desc='How often to polish wood furniture with beeswax: a simple room-by-room schedule for dining tables, dressers, cabinets and heirlooms, plus signs it is time.',
    h1='How often should you polish wood furniture?',
    lede='Polish too rarely and wood dries out; too often and you are wasting time. Here is the simple schedule that keeps every piece looking its best.',
    answer='Polish high-use pieces such as dining tables, chair arms and kitchen cabinets every one to two months. Dressers, sideboards and bed frames need it every three to four months. Display pieces and antiques need it two to four times a year. Dust in between, and polish whenever the wood looks dull or pale.',
    photo='wood-polish-200g-1.jpg', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('How often to polish wood furniture', 'A simple room-by-room schedule'),
    related=['/guides/how-to-polish-wood-furniture/', '/guides/how-to-care-for-antique-furniture/', '/guides/how-to-restore-dry-wood-furniture/', '/wood-care/'],
    faqs=[
        ('Can you polish wood furniture too often?', 'With a thin coat and a good buff, a beeswax polish will not build up. Monthly is plenty for the busiest surfaces.'),
        ('Should I polish wood furniture in winter?', 'Yes. Indoor heating dries wood out; a coat of beeswax polish in late fall keeps it nourished all season.'),
        ('How long does a 200 g tin last?', 'A thin coat goes a long way: one tin covers many rounds of polishing across a whole home.'),
    ],
    body='''
<p>Wood furniture does not need constant attention. A simple rhythm, matched to how much each piece gets used, keeps everything nourished, protected and glowing.</p>
<h2>The Oakmere polishing schedule</h2>
<div class="table-scroll"><table>
<thead><tr><th>Furniture</th><th>How often</th></tr></thead>
<tbody>
<tr><td>Dining tables, coffee tables, chair arms</td><td>Every 1 to 2 months</td></tr>
<tr><td>Kitchen cabinets, stair railings, doors</td><td>Every 1 to 2 months</td></tr>
<tr><td>Dressers, sideboards, desks, bed frames</td><td>Every 3 to 4 months</td></tr>
<tr><td>Bookcases, display cabinets, antiques</td><td>2 to 4 times a year</td></tr>
</tbody></table></div>
<h2>Signs it is time</h2>
<ul>
<li>The wood looks pale, flat or dry.</li>
<li>Fingerprints and smudges show easily.</li>
<li>Water no longer beads on the surface.</li>
<li>Fine scratches have started to show.</li>
</ul>
<h2>Canadian winters</h2>
<p>Forced-air heating pulls moisture out of wood all winter. Give everything a coat in late fall and the high-use pieces another in mid-winter, and your furniture comes through spring looking rich and healthy.</p>
<h2>Make it effortless</h2>
<p>Keep a tin of '''+WPL+''' in the dining room and another by the bedrooms: the <a href="/products/beeswax-wood-polish-2-pack/">2-Pack</a> makes that easy. The full method is in <a href="/guides/how-to-polish-wood-furniture/">how to use beeswax polish on wood furniture</a>.</p>
''')

# ================================================================== set 3: cutting board and butcher block care (Dec 3, 2026)

BLOG['/guides/how-to-season-a-new-cutting-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-03', crumb='How to season a new cutting board',
    title='How to Season a New Wooden Cutting Board | Oakmere Guide',
    desc='How to season a new wooden cutting board or butcher block: oil it until the wood is full, then seal it with board conditioner for a board that lasts a lifetime.',
    h1='How to season a new cutting board',
    lede='The first week sets a wooden board up for life. Season it properly and it stays smooth, stain-resistant and crack-free for years.',
    answer='Wash and dry the new board, then flood every surface with cutting board oil and let it soak in overnight. Repeat daily for three to five days, until the wood stops drinking it in. Finish with a coat of butcher block conditioner, wait 20 minutes and buff. The oil fills the wood; the conditioner seals it.',
    photo='cutting-board-oil-237ml-4.jpg', video='oil', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Season a new cutting board', 'Oil, oil again, then seal'),
    related=['/guides/how-to-oil-and-condition-a-cutting-board/', '/guides/how-often-to-oil-a-cutting-board/', '/guides/mineral-oil-vs-olive-oil-for-cutting-boards/', '/kitchen-care/'],
    faqs=[
        ('Do new cutting boards need to be oiled?', 'Yes. Many boards leave the shop barely oiled. Seasoning fills the wood so it resists water, stains and cracking from day one.'),
        ('How many coats of oil does a new board need?', 'Usually three to five, a day apart, until the oil sits on the surface instead of soaking in.'),
        ('Can I use the board while seasoning it?', 'Wait until the final conditioner coat is buffed. Then it is ready for years of daily use.'),
    ],
    body='''
<p>A new wooden board is thirsty. Season it before the first chop and you build a reservoir of oil deep in the wood that keeps water and stains out for years. Skip it, and the board starts drying, warping and cracking almost immediately.</p>
<h2>What you need</h2>
<ul>
<li>'''+CBO+''', food-grade with beeswax</li>
<li>'''+BBC+''', to seal</li>
<li>Clean, lint-free cloths</li>
</ul>
<h2>The seasoning routine</h2>
''' + steps_html([
        ('Wash and dry', 'Wash the board with warm, soapy water, rinse and stand it on edge to dry completely.'),
        ('Flood it with oil', 'Pour cutting board oil generously over every face, edge and the end grain. Spread it with a cloth.'),
        ('Let it soak overnight', 'Stand the board on edge and let it drink. Wipe off any oil still on the surface in the morning.'),
        ('Repeat', 'Oil once a day for three to five days, until the wood stops soaking it up.'),
        ('Seal with conditioner', 'Rub a layer of butcher block conditioner over the whole board, wait 20 minutes, then buff. Done.'),
    ]) + '''
<h2>Why oil then conditioner</h2>
<p>Oil is thin and sinks deep, filling the wood fibres. Conditioner is a beeswax balm that seals the surface so water beads off. Together, they create a board that is hydrated inside and protected outside. Get both in one order with the <a href="/kits-gifts/">Cutting Board Oil &amp; Conditioner Set</a>.</p>
<h2>After seasoning</h2>
<p>Maintain it monthly with a coat of oil or conditioner. See <a href="/guides/how-often-to-oil-a-cutting-board/">how often to oil a cutting board</a>.</p>
''')

BLOG['/guides/how-to-care-for-butcher-block-countertops/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-03', crumb='How to care for butcher block countertops',
    title='Butcher Block Countertop Care: Food-Safe Oil, Sealer & Cleaning | Oakmere',
    desc='How to oil, seal and clean butcher block countertops and islands with food-safe oil and beeswax conditioner, plus a simple maintenance schedule.',
    h1='How to care for butcher block countertops',
    lede='A butcher block counter is the warm heart of a kitchen. Keep it oiled and sealed and it stays beautiful, food-safe and ready for anything.',
    answer='Wipe butcher block counters daily with warm, soapy water and dry them. Every month, or whenever the wood looks pale, oil the surface with food-grade cutting board oil, let it soak in for a few hours and wipe off the excess. Then seal with a beeswax butcher block conditioner and buff. Around the sink, oil more often.',
    photo='kitchen-board-care-lifestyle.jpg', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Butcher block countertop care', 'Oil, seal and clean the easy way'),
    related=['/guides/how-to-season-a-new-cutting-board/', '/guides/how-to-clean-a-wooden-cutting-board/', '/guides/how-to-oil-and-condition-a-cutting-board/', '/kitchen-care/'],
    faqs=[
        ('What is a food-safe finish for wood countertops?', 'Food-grade mineral oil, sealed with a beeswax butcher block conditioner. It is safe for food prep, easy to renew, and the standard finish for butcher block countertops and wooden kitchen worktops.'),
        ('What is the best oil for butcher block counters?', 'Food-grade mineral oil. It soaks in, never goes rancid and is safe for food prep. Oakmere Cutting Board Oil adds beeswax for extra protection.'),
        ('How often should I oil butcher block counters?', 'Monthly for most kitchens, and every couple of weeks around the sink.'),
        ('Can I cut directly on a butcher block counter?', 'Yes, on an oiled, food-safe surface. Clean and dry it after use and keep it conditioned.'),
    ],
    body='''
<p>Butcher block brings warmth no stone counter can match. The trade-off is simple: wood needs oil. Give it a few minutes a month and it rewards you with a surface that looks better every year.</p>
<h2>Daily cleaning</h2>
<ul>
<li>Wipe with warm water and a little dish soap.</li>
<li>Dry right away, especially around the sink.</li>
<li>Do not let water pool or leave wet cloths on the wood.</li>
</ul>
<h2>Monthly oiling and sealing</h2>
''' + steps_html([
        ('Clean and dry', 'Clear the counter, wash it down and let it dry fully.'),
        ('Oil', 'Pour cutting board oil onto the surface and spread it evenly with a cloth, covering edges too.'),
        ('Let it soak', 'Leave it for a few hours, or overnight, then wipe off any excess.'),
        ('Seal', 'Rub in a thin layer of butcher block conditioner, wait 20 minutes and buff. Water will now bead off.'),
    ]) + '''
<h2>Around the sink</h2>
<p>The edges near the sink and dishwasher take the most water. Oil them every couple of weeks and keep a fresh coat of conditioner on them to stop dark staining before it starts.</p>
<h2>The right products</h2>
<p>'''+CBO+''' soaks deep; '''+BBC+''' seals the surface with natural beeswax. A 237 mL bottle and a 200 g tin go a long way on a full kitchen island.</p>
''')

BLOG['/guides/mineral-oil-vs-olive-oil-for-cutting-boards/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-03', crumb='Best oil for cutting boards',
    title='Best Oil for Cutting Boards: Mineral Oil vs Olive vs Coconut Oil | Oakmere',
    desc='What is the best oil for a wooden cutting board? Compare food-grade mineral oil, olive oil, vegetable oil and coconut oil, and see why mineral oil with beeswax wins.',
    h1='The best oil for cutting boards',
    lede='Olive oil, coconut oil, mineral oil: everyone has an opinion. Here is the simple truth about what keeps a wooden board in top condition.',
    answer='Food-grade mineral oil is the best oil for cutting boards. It soaks deep into the wood, stays odourless and never goes rancid. Cooking oils such as olive, vegetable and sunflower oil can turn rancid inside the wood and leave a sticky, stale-smelling board. For the best result, use a food-grade mineral oil blended with beeswax.',
    photo='cutting-board-oil-237ml-3.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Best oil for cutting boards', 'Mineral oil vs olive vs coconut oil'),
    related=['/food-safe-wood-finish/', '/guides/how-to-season-a-new-cutting-board/', '/guides/how-to-oil-and-condition-a-cutting-board/', '/kitchen-care/'],
    faqs=[
        ('Can I use olive oil on my cutting board?', 'It is best avoided. Olive oil can turn rancid inside the wood and leave a stale smell. Food-grade mineral oil stays fresh.'),
        ('Is mineral oil safe for cutting boards?', 'Yes. Food-grade mineral oil (USP) is the standard, food-safe choice for cutting boards and butcher block.'),
        ('Is coconut oil good for cutting boards?', 'Regular coconut oil can go rancid. Food-grade mineral oil is the more stable, longer-lasting choice.'),
    ],
    body='''
<p>Reach for the olive oil and your board will look great for a week. Then the oil starts to oxidise inside the wood, and you are left with a tacky surface and a smell you cannot scrub out. The right oil makes all the difference.</p>
<h2>The comparison</h2>
<div class="table-scroll"><table>
<thead><tr><th>Oil</th><th>Goes rancid?</th><th>Smell</th><th>Verdict</th></tr></thead>
<tbody>
<tr><td><strong>Food-grade mineral oil + beeswax</strong></td><td><strong>No</strong></td><td><strong>None</strong></td><td><strong>Best choice</strong></td></tr>
<tr><td>Food-grade mineral oil</td><td>No</td><td>None</td><td>Very good</td></tr>
<tr><td>Olive oil</td><td>Yes</td><td>Turns stale</td><td>Avoid</td></tr>
<tr><td>Vegetable or sunflower oil</td><td>Yes</td><td>Turns stale</td><td>Avoid</td></tr>
<tr><td>Coconut oil</td><td>Can</td><td>Faint</td><td>Not ideal</td></tr>
</tbody></table></div>
<h2>Why mineral oil wins</h2>
<p>Food-grade mineral oil (USP) is clear, odourless and completely stable. It penetrates deep into the wood fibres, keeps the board hydrated and never spoils. It is the standard in professional kitchens for good reason.</p>
<h2>Why add beeswax</h2>
<p>Oil hydrates the wood; beeswax seals it. A mineral oil with beeswax gives you both: deep nourishment and a surface where water beads up and rolls away. That is exactly what '''+CBO+''' is: food-grade mineral oil with beeswax, unscented, in a 237 mL bottle.</p>
<h2>Put it to work</h2>
<p>Seal the deal with a coat of '''+BBC+'''. Our guide to <a href="/guides/how-to-oil-and-condition-a-cutting-board/">oiling and conditioning a cutting board</a> shows the full routine.</p>
''')

BLOG['/guides/how-to-clean-a-wooden-cutting-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-03', crumb='How to clean a wooden cutting board',
    title='How to Clean a Wooden Cutting Board: Wash, Deodorize & Remove Stains | Oakmere',
    desc='How to clean a wooden cutting board after raw meat, garlic or beets: wash, deodorize with lemon and salt, remove stains, then re-oil so it stays fresh.',
    h1='How to clean a wooden cutting board',
    lede='A clean board is a happy board. Here is how to wash, deodorize and de-stain wooden cutting boards the right way, and keep them fresh for years.',
    answer='Wash the board by hand with hot, soapy water right after use, rinse and dry it standing on edge. To deodorize and lift stains, scrub with coarse salt and half a lemon, rinse and dry. Never soak a wooden board or put it in the dishwasher. Finish with a coat of cutting board oil or butcher block conditioner to keep it sealed.',
    photo='butcher-block-conditioner-200g-gift.jpg', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('How to clean a wooden cutting board', 'Wash, deodorize and remove stains'),
    related=['/guides/how-to-care-for-a-cutting-board/', '/guides/how-often-to-oil-a-cutting-board/', '/guides/how-to-season-a-new-cutting-board/', '/kitchen-care/'],
    faqs=[
        ('How do I clean a wooden cutting board after raw meat?', 'Scrub with hot, soapy water right away, rinse well and dry on edge. For extra peace of mind, wipe with white vinegar, then rinse and dry.'),
        ('How do I get rid of garlic and onion smells?', 'Scrub with coarse salt and half a lemon, rinse and dry. The smell lifts right out.'),
        ('Can wooden cutting boards go in the dishwasher?', 'No. Heat and long soaking warp and crack wood. Hand-wash in a minute instead.'),
    ],
    body='''
<p>Wooden boards are easy to keep clean when you know the routine. A quick wash after every use, a fresh-up when smells linger, and a regular coat of oil keep them hygienic and beautiful.</p>
<h2>Everyday washing</h2>
''' + steps_html([
        ('Scrape', 'Scrape off food scraps with a bench scraper or the back of a knife.'),
        ('Wash', 'Scrub both sides with hot water, dish soap and a brush or sponge.'),
        ('Rinse', 'Rinse quickly under the tap. Do not soak the board.'),
        ('Dry on edge', 'Towel it off and stand it on edge so air reaches both sides.'),
    ]) + '''
<h2>Deodorize with lemon and salt</h2>
<p>Garlic, onion and fish smells lift out with a classic trick. Sprinkle coarse salt over the board, scrub with the cut side of half a lemon, leave it five minutes, then rinse and dry. The board comes up fresh and bright.</p>
<h2>Remove stains</h2>
<p>Beet, berry and turmeric stains respond to the same lemon and salt scrub. For stubborn marks, make a paste of baking soda and water, scrub, rinse and dry.</p>
<h2>After a deep clean, re-seal</h2>
<p>Scrubbing lifts some of the board’s protective oil. Restore it with '''+CBO+''' and seal with '''+BBC+'''. A sealed board resists stains and smells in the first place.</p>
''')

BLOG['/guides/how-often-to-oil-a-cutting-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-03', crumb='How often to oil a cutting board',
    title='How Often Should You Oil a Cutting Board? | Oakmere Guide',
    desc='How often to oil a wooden cutting board or butcher block: once a month for daily use, plus the quick signs your board needs oil or conditioner now.',
    h1='How often should you oil a cutting board?',
    lede='The simple answer is once a month. Here is how to tell when your board needs it sooner, and the fastest way to keep it in peak condition.',
    answer='Oil a cutting board in daily use about once a month, and a new board daily for its first week. Oil it sooner whenever the wood looks pale or dry, feels rough, or water stops beading on the surface. Follow each oiling with a coat of butcher block conditioner to seal in the oil.',
    photo='butcher-block-conditioner-200g-size.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('How often to oil a cutting board', 'The monthly routine, and the signs to watch'),
    related=['/guides/how-to-season-a-new-cutting-board/', '/guides/how-to-oil-and-condition-a-cutting-board/', '/guides/how-to-clean-a-wooden-cutting-board/', '/kitchen-care/'],
    faqs=[
        ('Can you over-oil a cutting board?', 'Not really. The wood absorbs what it needs; simply wipe off anything left on the surface after soaking.'),
        ('How long should oil sit on a cutting board?', 'A few hours at least, or overnight for a dry board. Then wipe off the excess.'),
        ('Do I need oil and conditioner?', 'For the best result, yes. Oil hydrates the wood; conditioner seals it so water beads off.'),
    ],
    body='''
<p>Every wash pulls a little oil out of a wooden board. Put it back regularly and the board stays smooth, stain-resistant and crack-free. Let it slide and the wood dries, roughens and splits at the ends.</p>
<h2>The schedule</h2>
<div class="table-scroll"><table>
<thead><tr><th>Board</th><th>Oil</th><th>Conditioner</th></tr></thead>
<tbody>
<tr><td>Brand new</td><td>Daily for 3 to 5 days</td><td>After the last coat of oil</td></tr>
<tr><td>Daily use</td><td>Monthly</td><td>Monthly, after oiling</td></tr>
<tr><td>Weekly use</td><td>Every 2 to 3 months</td><td>After oiling</td></tr>
<tr><td>Butcher block counters near the sink</td><td>Every 2 weeks</td><td>Every 2 weeks</td></tr>
</tbody></table></div>
<h2>Signs your board needs oil now</h2>
<ul>
<li>The wood looks pale, chalky or patchy.</li>
<li>The surface feels rough or fuzzy.</li>
<li>Water soaks in instead of beading up.</li>
<li>Stains and smells are sticking around.</li>
</ul>
<h2>The 2-minute water test</h2>
<p>Sprinkle a few drops of water on the board. If they bead up, you are protected. If they darken the wood and disappear, it is time to oil.</p>
<h2>Make it a habit</h2>
<p>Keep '''+CBO+''' and '''+BBC+''' together under the sink and oil on the first of the month. The <a href="/kits-gifts/">Oil &amp; Conditioner Set</a> puts both in one order.</p>
''')

TOPICS = {
    'leather': ('Leather & boot care', 'Cleaning, waxing and waterproofing leather boots, Chelsea boots and work boots.'),
    'wood': ('Wood furniture care', 'Polishing, conditioning and restoring wood furniture with beeswax.'),
    'kitchen': ('Cutting board & butcher block care', 'Oiling, conditioning and cleaning wooden boards, butcher block and utensils.'),
}
TOPIC_OF = {  # topics for guides written before the blog
    '/guides/how-to-polish-wood-furniture/': 'wood', '/guides/how-to-restore-dry-wood-furniture/': 'wood', '/guides/wood-care-myths/': 'wood',
    '/beeswax-wood-polish/': 'wood', '/furniture-polish/': 'wood', '/made-in-canada-wood-care/': 'wood',
    '/guides/how-to-oil-and-condition-a-cutting-board/': 'kitchen', '/guides/how-to-care-for-a-cutting-board/': 'kitchen',
    '/cutting-board-wax/': 'kitchen', '/food-safe-wood-finish/': 'kitchen',
    '/guides/how-to-waterproof-leather-boots-with-beeswax/': 'leather',
}

# later sets live in their own files
from blog_set4 import SET4
BLOG.update(SET4)
from blog_set5 import SET5
BLOG.update(SET5)
from blog_set6 import SET6
BLOG.update(SET6)
from blog_set7 import SET7
BLOG.update(SET7)
