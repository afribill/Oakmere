# Blog articles for the How-To Guides section, added in sets.
# Each article: topic ('leather' | 'wood' | 'kitchen'), date (YYYY-MM-DD), answer (short answer box),
# faqs [(question, answer html)] rendered with FAQPage schema. See content-plan.md for the full keyword map.
from content import steps_html

BLOG = {}
BW = '<a href="/products/boot-wax-leather-conditioner/">Oakmere Boot Wax &amp; Leather Conditioner</a>'
WP = '/guides/how-to-waterproof-leather-boots-with-beeswax/'

# ------------------------------------------------------------------ set 1: leather and boot care (December 2026)

BLOG['/guides/boot-wax-vs-conditioner-vs-polish/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Boot wax vs conditioner vs polish',
    title='Boot Wax vs Leather Conditioner vs Shoe Polish: What Each Does | Oakmere',
    desc='Boot wax, leather conditioner and shoe polish do different jobs. Learn what each one does, when to use it, and which your leather boots need right now.',
    h1='Boot wax vs leather conditioner vs shoe polish',
    lede='Three tins that look alike on the shelf and do three different jobs. Here is what each one is for, and how to tell which your boots need.',
    answer='Conditioner feeds dry leather so it stays supple. Boot wax protects the surface so water beads off, and a beeswax boot wax usually conditions as well. Shoe polish is mostly for colour and shine. Work boots and winter boots need wax; dress shoes need polish; any leather that looks dry or cracked needs conditioning first.',
    photo='boot-wax-200g-2.jpg', product='boot-wax-200g',
    pin=('Boot wax vs conditioner vs polish', 'What each one does for leather boots'),
    related=[WP, '/guides/beeswax-vs-mink-oil-for-leather-boots/', '/guides/can-you-use-beeswax-on-leather/', '/leather-care/'],
    faqs=[
        ('Is boot wax the same as shoe polish?', 'No. Shoe polish is made mainly to add colour and a high shine, and its protection is light. Boot wax is made to protect the leather from water, slush and wear, and usually leaves a lower, more natural sheen.'),
        ('Do I need a conditioner if I use boot wax?', 'Not always. A beeswax boot wax that contains oils conditions and protects in one step. A separate conditioner helps when leather is very dry, stiff or cracking, before you wax.'),
        ('Can I use boot wax on dress shoes?', 'You can on smooth leather, but it gives a softer sheen than polish and may darken lighter colours. Most people keep polish for dress shoes and wax for boots.'),
    ],
    body='''
<p>Walk into any shoe aisle and you will find leather conditioner, boot wax, shoe polish, cream polish and leather balm side by side. They overlap, which is why the names get mixed up, but each was made to solve a different problem. Using the right one, in the right order, is what keeps leather boots looking good and lasting for years.</p>
<h2>The short version</h2>
<div class="table-scroll"><table>
<thead><tr><th>Product</th><th>Main job</th><th>Best for</th><th>Finish</th></tr></thead>
<tbody>
<tr><td>Leather conditioner</td><td>Puts oils back into dry leather</td><td>Stiff, pale or creased leather</td><td>Little or no shine</td></tr>
<tr><td>Boot wax</td><td>Water and weather protection</td><td>Work boots, winter boots, hiking boots</td><td>Soft, natural sheen</td></tr>
<tr><td>Shoe polish</td><td>Colour and high shine</td><td>Dress shoes and dress boots</td><td>Glossy</td></tr>
</tbody></table></div>
<h2>Leather conditioner</h2>
<p>Leather is skin, and like skin it dries out. Heat, sun, salt and repeated soaking all pull its natural oils out, and dry leather turns stiff and cracks at the flex points. A conditioner is mostly oil, sometimes with a little wax, that soaks into the fibres and restores flexibility. It does not do much to keep water out on its own. Think of it as treatment, not protection.</p>
<h2>Boot wax</h2>
<p>Boot wax is built around a wax, most often beeswax, blended with oils so it can be worked into leather. The oils condition; the wax stays near the surface and fills the grain, so water beads and rolls off instead of soaking in. That is why boot wax is the standard for work boots, winter boots and anything that sees rain, slush or road salt. A good beeswax boot wax, such as '''+BW+''' (coming soon), does the job of a conditioner and a protector in one tin.</p>
<h2>Shoe polish</h2>
<p>Traditional paste polish contains wax too, but it is made for appearance. Pigments restore colour and cover scuffs, and harder waxes buff to a high gloss. Polish adds a little water resistance, but it is thinner protection than a boot wax and does little to feed dry leather. It shines on dress shoes and is the wrong tool for a pair of boots that will stand in slush all day.</p>
<h2>Which one do your boots need?</h2>
<ul>
<li><strong>The leather looks dry, pale or is cracking:</strong> condition first, then wax.</li>
<li><strong>Water soaks in and darkens the leather:</strong> boot wax.</li>
<li><strong>The colour is scuffed or faded on dress boots:</strong> coloured polish.</li>
<li><strong>White salt lines after winter walks:</strong> clean them off, let the boots dry, then wax. See <a href="/guides/how-to-clean-leather-boots/">how to clean leather boots</a>.</li>
</ul>
<h2>The right order</h2>
<p>Clean, then condition if needed, then wax, then polish only if you want extra shine on top. Never wax over dirt or salt, because wax seals in whatever is on the surface. The full routine is in our guide to <a href="'''+WP+'''">waterproofing leather boots with beeswax</a>.</p>
<h2>What about suede and nubuck?</h2>
<p>None of the three belongs on suede or nubuck. Wax and polish flatten the soft nap and change the look for good. Use a suede brush and a spray protector made for napped leather instead.</p>
''')

BLOG['/guides/beeswax-vs-mink-oil-for-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Beeswax vs mink oil for leather boots',
    title='Beeswax vs Mink Oil for Leather Boots: Which Is Better? | Oakmere',
    desc='Beeswax boot wax or mink oil? Compare water resistance, softening, darkening and upkeep to choose the right treatment for work boots and winter boots.',
    h1='Beeswax vs mink oil for leather boots',
    lede='Both are classic boot treatments, and both work. They just suit different boots and different weather. Here is how they compare.',
    answer='Beeswax leaves a firmer protective layer on the surface, so it is better at shedding water and slush while keeping the leather’s structure. Mink oil soaks in deeper and softens leather more, which suits stiff boots but can over-soften and darken them. For wet Canadian winters, beeswax is usually the better choice.',
    photo='leather-step-4.jpg', product='boot-wax-200g',
    pin=('Beeswax vs mink oil', 'Which is better for your leather boots?'),
    related=['/guides/boot-wax-vs-conditioner-vs-polish/', WP, '/guides/how-to-waterproof-work-boots/', '/leather-care/'],
    faqs=[
        ('Does mink oil or beeswax darken leather more?', 'Both can darken leather. Mink oil usually darkens more because it soaks in deeper. Always test either one on a hidden spot first.'),
        ('Can I use beeswax after mink oil?', 'Yes. Let the oil absorb fully, ideally overnight, then apply a thin coat of beeswax boot wax to add surface protection.'),
        ('Is mink oil bad for boot stitching?', 'Heavy, repeated oiling can soften leather and stitching areas more than needed. Use oils sparingly and only when the leather is actually dry.'),
    ],
    body='''
<p>Ask ten boot owners what they put on their leather and you will hear about beeswax and mink oil more than anything else. Both have been used for generations, and both protect leather better than nothing at all. The difference is where they work: mink oil works mainly inside the leather, beeswax works mainly on the surface.</p>
<h2>How mink oil works</h2>
<p>Mink oil is an animal fat that is liquid or soft at room temperature. It penetrates deeply into the leather fibres, softening them and adding some water resistance from within. That makes it popular for breaking in stiff new boots or reviving very dry leather. The trade-off is that it keeps softening with every application, and leather that gets too soft loses some of its support. It also tends to darken leather noticeably.</p>
<h2>How beeswax works</h2>
<p>Beeswax is solid at room temperature. In a boot wax it is blended with oils so it can be worked in. The oils condition, and the wax stays near the surface, filling the grain and leaving a layer that sheds water, slush and dirt. Leather keeps more of its shape and structure, and buffing leaves a soft, natural sheen.</p>
<h2>Side by side</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Beeswax boot wax</th><th>Mink oil</th></tr></thead>
<tbody>
<tr><td>Water resistance</td><td>Strong surface protection; water beads off</td><td>Moderate, from within the leather</td></tr>
<tr><td>Softening</td><td>Conditions without over-softening</td><td>Softens noticeably, more with each coat</td></tr>
<tr><td>Darkening</td><td>Some, especially on light leather</td><td>Usually more</td></tr>
<tr><td>Finish</td><td>Soft sheen after buffing</td><td>Matte, slightly oily</td></tr>
<tr><td>Best for</td><td>Work and winter boots, wet weather</td><td>Stiff or very dry boots that need softening</td></tr>
</tbody></table></div>
<h2>Which should you choose?</h2>
<p>For boots that face rain, slush and road salt, beeswax is usually the better fit because it keeps water out at the surface, where it gets in first. For a stiff new pair that pinches, a light coat of oil can help them break in, followed by wax for protection. Many people use both: oil once in a while when the leather is dry, wax as the regular routine.</p>
<h2>How to apply beeswax boot wax</h2>
''' + steps_html([
        ('Clean and dry', 'Brush off dirt, wipe with a damp cloth and let the boots dry at room temperature.'),
        ('Apply thin', 'Work a small amount into the leather in small circles, with extra on seams, toe and creases.'),
        ('Wait and buff', 'Leave it 15 to 20 minutes, then buff with a brush or cloth until even.'),
    ]) + '''
<p>Full details, including winter salt care, are in <a href="'''+WP+'''">how to waterproof leather boots with beeswax</a>.</p>
''')

BLOG['/guides/can-you-use-beeswax-on-leather/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Can you use beeswax on leather?',
    title='Can You Use Beeswax on Leather? How to Polish Boots with Beeswax | Oakmere',
    desc='Yes, beeswax is one of the best treatments for smooth leather. Learn how to polish leather boots with beeswax, which leathers to avoid, and how often to apply.',
    h1='Can you use beeswax on leather?',
    lede='Yes, and it is one of the oldest leather treatments there is. Here is what beeswax does for leather, where not to use it, and how to polish boots with it.',
    answer='Yes. Beeswax is safe and effective on smooth leather: it conditions, adds water resistance and buffs to a soft shine. Use a beeswax boot wax or balm rather than raw beeswax, which is too hard to work in. Avoid suede and nubuck, and test first because beeswax can darken lighter leather.',
    photo='boot-wax-200g-3.jpg', product='boot-wax-200g',
    pin=('Can you use beeswax on leather?', 'Yes. Here is how to polish boots with it'),
    related=['/guides/boot-wax-vs-conditioner-vs-polish/', WP, '/guides/how-to-polish-leather-boots-without-shoe-polish/', '/leather-care/'],
    faqs=[
        ('Can I use pure beeswax on leather?', 'Raw beeswax is too hard to spread well and leaves a thick, uneven layer. A beeswax boot wax or balm blends the wax with oils so it works into the leather and buffs evenly.'),
        ('Does beeswax darken leather?', 'It can, especially on tan and light brown leather. The darkening is usually slight and even, but test a hidden spot first.'),
        ('Can I use beeswax on a leather jacket or bag?', 'Yes, on smooth leather. Use a thin coat, buff well, and test first. Avoid suede, nubuck and coated or painted leather.'),
        ('How often should I apply beeswax to leather boots?', 'Every few weeks in winter or wet weather, and a few times a year otherwise, or whenever water stops beading on the toe.'),
    ],
    body='''
<p>Beeswax has been used on leather for as long as people have made boots, saddles and belts. It is natural, it works on its own, and it leaves leather looking like leather rather than plastic. Here is what it does, and how to use it well.</p>
<h2>What beeswax does for leather</h2>
<ul>
<li><strong>Water resistance.</strong> Beeswax fills the grain at the surface so water beads and rolls off.</li>
<li><strong>Conditioning.</strong> Blended with oils, it helps keep leather supple instead of stiff and cracked.</li>
<li><strong>Protection from wear.</strong> The wax layer takes some of the scuffs and dirt that would otherwise go straight into the leather.</li>
<li><strong>A soft shine.</strong> Buffing warms the wax and leaves a low, natural sheen.</li>
</ul>
<h2>Raw beeswax or a beeswax boot wax?</h2>
<p>A block of raw beeswax is hard at room temperature and difficult to spread thinly. Rubbed straight onto leather, it leaves streaks and a thick layer that cracks. A beeswax boot wax blends the wax with oils so it softens with the warmth of your hand, works into the leather and buffs evenly. That is the form to use. '''+BW+''' is made this way, with Canadian beeswax, and is coming soon.</p>
<h2>Which leather it suits</h2>
<p>Beeswax is for smooth leather: work boots, winter boots, Chelsea boots, hiking boots, leather jackets, bags, belts and wallets. It is not for suede or nubuck, where it flattens the nap, or for patent, painted or heavily coated leather, which it cannot soak into.</p>
<h2>How to polish leather boots with beeswax</h2>
''' + steps_html([
        ('Clean', 'Remove the laces, brush off dirt, wipe with a damp cloth and let the boots dry at room temperature.'),
        ('Warm the leather', 'A boot left in a warm room for an hour takes wax more easily. Never use a heater or hair dryer up close.'),
        ('Apply a thin coat', 'Rub a small amount in with a cloth or applicator, in small circles, covering seams and creases.'),
        ('Let it absorb', 'Leave it for 15 to 20 minutes.'),
        ('Buff to a shine', 'Buff briskly with a horsehair brush or soft cloth. More buffing gives more shine; more wax does not.'),
    ]) + '''
<div class="callout"><p><strong>Test first:</strong> beeswax can darken tan and light leathers. Try it on the inside of the heel counter or the tongue, and check it the next day.</p></div>
<h2>How often</h2>
<p>Every few weeks in winter or wet seasons, and a few times a year in dry weather. When water stops beading on the toe and starts darkening the leather, it is time for another coat. For heavy-duty protection, see <a href="'''+WP+'''">how to waterproof leather boots with beeswax</a>.</p>
''')

BLOG['/guides/how-to-clean-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to clean leather boots',
    title='How to Clean Leather Boots and Remove Salt Stains | Oakmere Guide',
    desc='How to clean leather boots at home: remove dirt, mud and white winter salt stains, dry boots safely, and condition them afterwards so the leather does not crack.',
    h1='How to clean leather boots and remove salt stains',
    lede='Dirt, mud and road salt are the biggest enemies of leather boots. Here is how to clean them properly at home, including those white salt lines every Canadian winter leaves behind.',
    answer='Remove the laces, brush off loose dirt, then wipe the leather with a cloth dampened in lukewarm water and a little mild soap. For white salt stains, wipe with a mix of one part white vinegar to two parts water. Let the boots dry at room temperature, away from heaters, then condition or wax them.',
    photo='leather-step-1.jpg', product='boot-wax-200g',
    pin=('How to clean leather boots', 'Dirt, mud and winter salt stains, step by step'),
    related=[WP, '/guides/boot-wax-vs-conditioner-vs-polish/', '/guides/boot-care-kit-what-you-need/', '/leather-care/'],
    faqs=[
        ('What is the best cleaner for leather boots?', 'For most dirt, lukewarm water with a few drops of mild soap is enough. Use a dedicated leather cleaner or saddle soap for heavy grime, and vinegar and water for salt stains.'),
        ('Can I put leather boots in the washing machine?', 'No. Soaking and tumbling can shrink, stiffen and crack leather and weaken the glue and stitching.'),
        ('How do I dry wet leather boots?', 'Stuff them with newspaper, replace it when it is damp, and let them dry at room temperature. Heat from a radiator, heater or hair dryer can crack leather.'),
        ('Does vinegar damage leather?', 'Diluted white vinegar is a common, gentle way to dissolve salt. Use it sparingly, wipe with plain water afterwards, and condition once dry.'),
    ],
    body='''
<p>Cleaning is the step most people skip, and it is the one that matters most. Dirt is abrasive and works into the creases every time you walk. Road salt pulls the oils out of leather and leaves it stiff and cracked. And any wax or conditioner you apply over dirt simply seals it in. Ten minutes of cleaning makes everything that follows work better.</p>
<h2>What you need</h2>
<ul>
<li>A stiff brush (horsehair or a firm shoe brush) and an old toothbrush for the welt</li>
<li>Two soft cloths</li>
<li>Lukewarm water and a few drops of mild soap, or a leather cleaner or saddle soap</li>
<li>White vinegar, for salt stains</li>
<li>Newspaper, for drying</li>
</ul>
<h2>Step by step</h2>
''' + steps_html([
        ('Take out the laces', 'This lets you clean the tongue and eyelets, where dirt collects. Wash fabric laces separately.'),
        ('Brush off loose dirt', 'Brush the whole boot, then use a toothbrush along the welt, where the upper meets the sole. Let caked mud dry first; it brushes off far more easily than wet mud.'),
        ('Wipe the leather', 'Dampen a cloth in lukewarm water with a few drops of mild soap, wring it out well and wipe the boot in small sections. Do not soak the leather.'),
        ('Rinse', 'Wipe again with a cloth dampened in plain water to remove any soap.'),
        ('Dry slowly', 'Stuff the boots with newspaper and let them dry at room temperature overnight. Never dry leather on a heater or with a hair dryer.'),
        ('Condition or wax', 'Once dry, the leather is ready for conditioner or boot wax. This step replaces the oils cleaning removes.'),
    ]) + '''
<h2>How to remove white salt stains</h2>
<p>Those white tide lines are salt crystals left behind as slush dries. Mix one part white vinegar with two parts water, dampen a cloth and wipe the stained area gently. The vinegar dissolves the salt. Wipe again with plain water, let the boots dry fully, then add a coat of wax. Stubborn lines may need two rounds. The sooner you do it, the easier it is, so a quick wipe when you get home in winter saves a lot of work later.</p>
<h2>Leather boot cleaners: what to use</h2>
<p><strong>Mild soap and water</strong> handles everyday dirt. <strong>Saddle soap</strong> is a traditional leather cleaner for heavier grime on work boots; use it sparingly and condition afterwards because it can dry leather. <strong>Dedicated leather cleaners</strong> are gentler and good for dress boots. Avoid household cleaners, alcohol and baby wipes with fragrance or alcohol, which can strip and discolour leather.</p>
<h2>After cleaning</h2>
<p>Clean leather is thirsty leather. Finish with a beeswax boot wax such as '''+BW+''' (coming soon) to condition and protect it in one step. Our guide to <a href="'''+WP+'''">waterproofing leather boots with beeswax</a> walks through it.</p>
''')

BLOG['/guides/how-to-care-for-blundstone-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to care for Blundstone boots',
    title='How to Care for Blundstone Boots: Cleaning, Wax & Winter Care | Oakmere',
    desc='How to clean, condition and waterproof Blundstone and other Chelsea boots, whether boot wax is right for your leather, and how to handle Canadian winter salt.',
    h1='How to care for Blundstone boots',
    lede='Chelsea boots like Blundstones are built to be worn hard, and with simple care the leather lasts as long as the soles. Here is a routine that works for smooth leather Chelsea boots.',
    answer='Brush off dirt after wear, wipe salt and mud with a damp cloth, and let them dry at room temperature. Every few weeks in winter, apply a thin coat of beeswax boot wax to smooth leather, leave it 15 to 20 minutes and buff. Do not wax suede or nubuck versions, and test first because wax can darken lighter leathers.',
    photo='boot-wax-200g-4.jpg', product='boot-wax-200g',
    pin=('How to care for Blundstone boots', 'Clean, wax and protect Chelsea boots'),
    related=[WP, '/guides/how-to-clean-leather-boots/', '/guides/can-you-use-beeswax-on-leather/', '/leather-care/'],
    faqs=[
        ('Can you use boot wax on Blundstones?', 'On smooth leather, yes. Boot wax conditions the leather and helps water bead off. It can darken lighter colours, so test it on a hidden spot first. Do not use wax on suede or nubuck styles.'),
        ('How often should I wax my Blundstones?', 'Every few weeks in winter or wet weather, and a few times a year otherwise, or when water stops beading on the toe.'),
        ('How do I clean the elastic sides of Chelsea boots?', 'Brush them with a soft brush and wipe with a damp cloth. Keep wax and oil off the elastic, as they can attract dirt and stain it.'),
    ],
    body='''
<p>Chelsea boots, made famous by brands like Blundstone, have become a Canadian winter staple: easy on, easy off, and tough enough for slush, gravel and city salt. The leather is the part that needs looking after. Treated well, it softens, moulds to your feet and develops a rich patina. Neglected, it dries out, cracks at the flex point and lets water in.</p>
<p class="muted">Oakmere is not affiliated with Blundstone. This routine applies to smooth leather Chelsea boots in general. Check your boot maker’s own care advice for your specific pair.</p>
<h2>First, check your leather</h2>
<p>Chelsea boots come in several leathers. Smooth, oiled and waxed leathers take boot wax well. Suede and nubuck do not; wax flattens the soft nap for good, so use a suede brush and a spray protector made for napped leather instead. If you are not sure which you have, look closely: suede and nubuck have a fuzzy, velvety surface.</p>
<h2>Everyday care</h2>
<ul>
<li>Knock off mud and brush the boots after a wet or dirty day.</li>
<li>In winter, wipe salt off with a damp cloth as soon as you get home.</li>
<li>Dry wet boots at room temperature with newspaper inside. Keep them off heat registers and away from the fireplace.</li>
<li>Give them a day off between wears when you can so they dry out fully.</li>
</ul>
<h2>Waxing Chelsea boots</h2>
''' + steps_html([
        ('Clean', 'Brush off dirt, paying attention to the welt and the seam above the sole. Wipe with a damp cloth and let the boots dry fully.'),
        ('Apply a thin coat', 'Work a small amount of beeswax boot wax into the leather in small circles. Pay extra attention to the toe and the crease across the front, where water gets in first. Keep it off the elastic side panels.'),
        ('Let it absorb', 'Leave it 15 to 20 minutes so the oils can condition the leather.'),
        ('Buff', 'Buff with a horsehair brush or soft cloth until the surface looks even and feels dry.'),
    ]) + '''
<div class="callout"><p><strong>Expect some darkening.</strong> Wax and oils usually deepen the colour of brown and tan Chelsea boots slightly. Many people like the richer look, but test the inside of the pull tab area first if you want to keep the original shade.</p></div>
<h2>Winter care in Canada</h2>
<p>Salt is what ruins Chelsea boots in a Canadian winter. Wax before the first snow, wipe salt off after every salty walk, and add a light coat every few weeks. For stubborn white lines, see <a href="/guides/how-to-clean-leather-boots/">how to clean leather boots and remove salt stains</a>.</p>
<h2>Products</h2>
<p>'''+BW+''' is made for smooth leather boots, with Canadian beeswax. It is coming soon; use Notify me below to hear when it launches.</p>
''')

BLOG['/guides/how-to-polish-leather-boots-without-shoe-polish/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to polish leather boots without shoe polish',
    title='How to Polish Leather Boots Without Shoe Polish | Oakmere Guide',
    desc='No shoe polish? How to shine leather boots with beeswax, a buffing brush and a cloth, what household items to avoid, and how to get a lasting natural shine.',
    h1='How to polish leather boots without shoe polish',
    lede='You do not need a tin of coloured polish to make leather boots look good. A clean surface, a little beeswax and proper buffing give a natural shine that lasts.',
    answer='Clean the boots, let them dry, then apply a thin coat of beeswax boot wax or balm and buff briskly with a horsehair brush or soft cloth. The shine comes from buffing, not from the product. Avoid cooking oils, petroleum jelly and household sprays, which can stain, go rancid or dry out leather.',
    photo='leather-step-3.jpg', product='boot-wax-200g',
    pin=('Polish boots without shoe polish', 'A natural shine with beeswax and a brush'),
    related=['/guides/can-you-use-beeswax-on-leather/', '/guides/boot-wax-vs-conditioner-vs-polish/', '/guides/boot-care-kit-what-you-need/', '/leather-care/'],
    faqs=[
        ('Can I use olive oil to polish leather boots?', 'It is best avoided. Cooking oils can go rancid in leather, attract dirt and leave dark patches.'),
        ('Can I use Vaseline on leather boots?', 'Petroleum jelly leaves a greasy film that attracts dirt and does not condition leather well. A beeswax boot wax is a better choice.'),
        ('How do I get a higher shine?', 'Use less product and buff longer. A final pass with a soft cloth after brushing brings up more shine.'),
    ],
    body='''
<p>Shoe polish is designed for colour and a high gloss, and it is a good tool for dress shoes. For boots, especially work and winter boots, you can get a better result without it. A beeswax boot wax conditions the leather, protects it from water and buffs to a soft shine that looks like good leather rather than a coating.</p>
<h2>What you need</h2>
<ul>
<li>A beeswax boot wax or leather balm</li>
<li>A horsehair brush, or a clean, soft cotton cloth</li>
<li>A damp cloth for cleaning</li>
</ul>
<h2>How to do it</h2>
''' + steps_html([
        ('Start clean', 'Brush off dust and dirt and wipe the boots with a damp cloth. Shine only shows on a clean surface.'),
        ('Apply very little', 'Take a small amount of wax on a cloth and work it into the leather in small circles. A thin, even layer shines best.'),
        ('Wait', 'Let it sit for 15 to 20 minutes so the wax firms up slightly.'),
        ('Brush briskly', 'Use quick, light strokes with a horsehair brush across the whole boot. The friction warms the wax and smooths it into the grain.'),
        ('Finish with a cloth', 'Wrap a soft cloth around two fingers and buff in small circles, especially on the toe and heel, for extra shine.'),
    ]) + '''
<h2>What not to use</h2>
<ul>
<li><strong>Cooking oils</strong> such as olive or vegetable oil can go rancid in leather and leave dark, sticky patches.</li>
<li><strong>Petroleum jelly</strong> leaves a greasy film that collects dust.</li>
<li><strong>Furniture sprays and household cleaners</strong> often contain silicone or solvents that dry leather and make later conditioning harder.</li>
<li><strong>Hand lotion</strong> can contain alcohol and fragrance that discolour leather.</li>
</ul>
<h2>Shine versus protection</h2>
<p>A beeswax shine is softer than a mirror-polished dress shoe, but it does something polish does not: it keeps water, slush and salt out. For most boots, that matters more. If you want both, wax for protection and add a little coloured polish on top for dress occasions. The difference is explained in <a href="/guides/boot-wax-vs-conditioner-vs-polish/">boot wax vs conditioner vs polish</a>.</p>
<p>'''+BW+''' is coming soon.</p>
''')

BLOG['/guides/how-to-waterproof-work-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='How to waterproof work boots',
    title='How to Waterproof Leather Work Boots with Boot Wax | Oakmere Guide',
    desc='How to waterproof leather work boots with beeswax boot wax: where water gets in, how to treat seams and welts, how often to re-wax, and daily care on the job.',
    h1='How to waterproof leather work boots',
    lede='Work boots take more water, mud and abuse than any other footwear. Here is how to keep the leather dry and supple, and where to focus so water does not get in.',
    answer='Clean and dry the boots, then work a beeswax boot wax into the leather with extra attention to the seams, the welt and the crease across the toe. Let it absorb for 15 to 20 minutes, buff, and add a second coat for wet work. Re-wax every few weeks on the job, or as soon as water stops beading.',
    photo='boot-wax-200g-5.jpg', product='boot-wax-200g',
    pin=('Waterproof leather work boots', 'Seams, welts and creases: where to wax'),
    related=[WP, '/guides/beeswax-vs-mink-oil-for-leather-boots/', '/guides/how-to-clean-leather-boots/', '/leather-care/'],
    faqs=[
        ('Does boot wax make work boots fully waterproof?', 'No treatment makes leather fully submersible. Boot wax makes the leather highly water-resistant so water beads off. Boots with a waterproof membrane rely on that membrane, and wax helps the leather outside it stay dry and supple.'),
        ('Can I wax boots that have a waterproof membrane?', 'Yes. Wax treats the outer leather and does not affect the membrane inside. Keeping the leather from soaking up water also helps the boots dry faster.'),
        ('How often should work boots be waxed?', 'Every two to four weeks with daily wear in wet or muddy conditions, and whenever the leather starts darkening when wet.'),
    ],
    body='''
<p>Leather work boots are made to be tough, but wet leather wears out fast. Water softens the fibres, mud scuffs them, and as the boots dry the leather stiffens and cracks. A good waxing routine keeps water out and the leather flexible, and it is the cheapest way to make a pair of work boots last another season.</p>
<h2>Where water gets in</h2>
<ul>
<li><strong>The welt and sole seam,</strong> where the upper is stitched to the sole.</li>
<li><strong>The toe crease,</strong> which flexes with every step and cracks first.</li>
<li><strong>Stitching</strong> on the upper and around the tongue.</li>
<li><strong>Scuffed areas</strong> where the leather surface is worn through.</li>
</ul>
<h2>Step by step</h2>
''' + steps_html([
        ('Clean thoroughly', 'Brush off dried mud, especially from the welt, using a stiff brush or old toothbrush. Wipe the leather with a damp cloth and let the boots dry at room temperature.'),
        ('Warm the leather', 'Leave the boots in a warm room for an hour. Warm leather takes wax more easily.'),
        ('Work the wax in', 'Apply beeswax boot wax with a cloth or your fingers, which warm the wax and push it into seams. Do the welt, stitching and toe crease first, then cover the rest of the boot.'),
        ('Let it absorb', 'Leave it for 15 to 20 minutes.'),
        ('Buff and repeat', 'Buff with a stiff brush. For wet sites or winter work, add a second thin coat and let the boots rest overnight.'),
    ]) + '''
<div class="callout"><p><strong>Test:</strong> flick a few drops of water on the toe. If it beads and rolls off, you are protected. If it darkens the leather, add another coat.</p></div>
<h2>Daily care on the job</h2>
<ul>
<li>Knock off mud at the end of the day before it dries hard.</li>
<li>Pull out the insoles and let wet boots dry at room temperature with newspaper inside.</li>
<li>Wipe off salt, concrete dust and chemicals promptly. Concrete and lime dry leather out quickly.</li>
<li>Rotate two pairs if you can, so each pair dries out fully.</li>
</ul>
<h2>Wax, not just oil</h2>
<p>Oils soften leather, which helps with stiff boots, but they do less to keep surface water out. For work boots in wet conditions, a beeswax boot wax gives stronger protection. See <a href="/guides/beeswax-vs-mink-oil-for-leather-boots/">beeswax vs mink oil</a> for the full comparison.</p>
<p>'''+BW+''' is coming soon.</p>
''')

BLOG['/guides/boot-care-kit-what-you-need/'] = dict(
    kind='guide', topic='leather', date='2026-12-03', crumb='Boot care kit: what you need',
    title='Boot Care Kit: Brushes, Applicators & Wax You Actually Need | Oakmere',
    desc='What goes in a good boot care kit: a boot wax, a horsehair brush, a dauber or applicator, a welt brush and cloths. What each tool does and what you can skip.',
    h1='Boot care kit: what you actually need',
    lede='You do not need a drawer full of tins and gadgets to look after leather boots. Five simple items cover almost everything.',
    answer='A complete boot care kit needs five things: a beeswax boot wax, a horsehair brush for cleaning and buffing, an applicator or dauber, a small welt brush or old toothbrush, and a soft cloth. Add a suede brush only if you own suede or nubuck.',
    photo='boot-care-kit-1.jpg', product='boot-wax-200g',
    pin=('Boot care kit essentials', 'The five items that cover almost everything'),
    related=['/guides/how-to-clean-leather-boots/', WP, '/guides/how-to-polish-leather-boots-without-shoe-polish/', '/kits-gifts/'],
    faqs=[
        ('What brush is best for boot wax?', 'A horsehair brush. It is stiff enough to clean and to buff wax into the grain, and soft enough not to scratch leather.'),
        ('What is a boot wax applicator?', 'A dauber, foam pad or soft cloth used to spread wax thinly and evenly. It keeps wax off your hands and makes it easier to reach seams.'),
        ('Should I use separate brushes for different colours?', 'If you use coloured polish, yes, to avoid transferring colour. For a neutral beeswax wax, one buffing brush is fine.'),
    ],
    body='''
<p>Good boot care is simple. Clean the leather, feed and protect it, and buff. Each step needs one tool, and a basic kit costs less than a single resole. Here is what is worth having and why.</p>
<h2>The five essentials</h2>
<ol class="steps">
<li><h3>Boot wax</h3><p>The product that does the real work: it conditions the leather and leaves a water-repellent layer. A beeswax boot wax, such as '''+BW+''' (coming soon), covers conditioning and protection in one tin.</p></li>
<li><h3>Horsehair brush</h3><p>The most useful tool in the kit. Use it to brush off dust before you start and to buff wax afterwards. Horsehair is firm enough to work wax into the grain and gentle on leather.</p></li>
<li><h3>Applicator or dauber</h3><p>A small round brush, foam pad or folded cotton cloth for spreading wax thinly and evenly. Thin coats work better than thick ones, and an applicator makes thin easy.</p></li>
<li><h3>Welt brush</h3><p>A small, stiff brush, or an old toothbrush, for the seam where the upper meets the sole. Dirt collects there, and it is where water gets in.</p></li>
<li><h3>Soft cloth</h3><p>For wiping boots clean with a little water, and for a final buff that brings up extra shine on the toe and heel.</p></li>
</ol>
<h2>Nice to have</h2>
<ul>
<li><strong>Cedar shoe trees</strong> help boots keep their shape and absorb moisture as they dry.</li>
<li><strong>A suede brush and eraser,</strong> only if you own suede or nubuck boots.</li>
<li><strong>A separate leather cleaner or saddle soap</strong> for heavily soiled work boots.</li>
</ul>
<h2>What you can skip</h2>
<p>You do not need a different product for every pair. One good beeswax boot wax handles work boots, winter boots, Chelsea boots and most smooth leather bags and belts. Spray-on waterproofers are mainly for suede and fabric, and coloured polishes are only needed for dress shoes.</p>
<h2>Putting it to use</h2>
<p>The routine is the same every time: brush, wipe, wax, wait, buff. Our step-by-step guide to <a href="'''+WP+'''">waterproofing leather boots with beeswax</a> shows it with photos.</p>
<p>An Oakmere Boot Care Kit is in the works.</p>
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
