# Set 7 (Dec 12, 2026): from Search Console, Dec 3-9. The food-safe cluster around /guides/best-food-safe-wood-finish/
# (616 impressions in week one). New pages for sealer, stain/varnish, oil and conditioner intents.
from content import steps_html

BBC = '<a href="/products/butcher-block-conditioner/">Oakmere Butcher Block Conditioner</a>'
CBO = '<a href="/products/cutting-board-oil/">Oakmere Cutting Board Oil</a>'
SET = '<a href="/kits-gifts/">Cutting Board Oil &amp; Conditioner Set</a>'
BEST = '<a href="/guides/best-food-safe-wood-finish/">best food-safe wood finish</a>'

SET7 = {}

SET7['/guides/food-safe-wood-sealer/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-12', crumb='Food-safe wood sealer',
    title='Food-Safe Wood Sealer: Best Natural, Food-Grade Sealer for Cutting Boards | Oakmere',
    desc='The best food-safe wood sealer for cutting boards, butcher block, countertops and bowls. Why a natural beeswax and food-grade mineral oil sealer beats varnish, and how to seal wood for food use.',
    h1='Food-safe wood sealer',
    lede='Sealing wood that touches food is about keeping water, juices and stains out without putting anything unsafe between the wood and your meal. Here is the best natural, food-grade wood sealer and how to apply it.',
    answer='The best food-safe wood sealer is a natural beeswax and food-grade mineral oil conditioner, applied over a coat of food-grade mineral oil. The oil soaks in and fills the wood from within; the beeswax seals the surface so water beads off. It is food-safe the moment it is buffed, needs no curing, and is the most practical waterproof food-safe wood finish for cutting boards, butcher block and countertops.',
    photo='butcher-block-conditioner-200g-main.jpg', video='block', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Food-safe wood sealer', 'Natural, food-grade, ready in minutes'),
    related=['/guides/best-food-safe-wood-finish/', '/guides/food-safe-wood-conditioner/', '/guides/best-finish-for-cutting-board/', '/food-safe-wood-finish/'],
    faqs=[
        ('What is a food-safe wood sealer?', 'A sealer that is safe for direct food contact. For cutting boards and butcher block, the standard is a beeswax and food-grade mineral oil conditioner: natural, non-toxic and ready to use as soon as it is buffed.'),
        ('What is the best natural food-safe wood sealer?', 'Beeswax blended with food-grade mineral oil. It is fully natural on the wax side, seals out water and stains, and never goes rancid.'),
        ('What is the best sealer for a wood cutting board?', 'Food-grade mineral oil to soak in, followed by a beeswax board conditioner to seal the surface. Film sealers such as varnish chip under knives.'),
        ('Is there a waterproof food-safe wood finish?', 'A beeswax sealer makes wood highly water-resistant, so water beads off and wipes away. Re-apply it monthly on boards and around sinks to keep that protection strong.'),
        ('Is a food-grade wood sealer the same as food-safe?', 'In practice, yes: a food-grade sealer is made from ingredients rated for food contact, such as USP mineral oil and beeswax, which makes it safe for surfaces that touch food.'),
    ],
    body='''
<p>Unsealed wood drinks everything: water from the sink, juice from a roast, beet stains, garlic. A good sealer stops all of it at the surface. On food-contact wood, that sealer also has to be safe to eat off, easy to renew and tough enough for daily washing.</p>
<h2>Two kinds of wood sealer</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Beeswax + mineral oil sealer</th><th>Film sealer (varnish, polyurethane, lacquer)</th></tr></thead>
<tbody>
<tr><td>Food-safe</td><td><strong>Yes, on contact</strong></td><td>Only once fully cured, and not for cutting surfaces</td></tr>
<tr><td>Ready to use</td><td><strong>Minutes</strong></td><td>Days to weeks</td></tr>
<tr><td>Under a knife</td><td><strong>No film to chip</strong></td><td>Chips, scratches and flakes</td></tr>
<tr><td>Renewing</td><td><strong>Wipe on, buff off</strong></td><td>Sand and recoat</td></tr>
<tr><td>Best for</td><td><strong>Cutting boards, butcher block, bowls, utensils, countertops</strong></td><td>Tabletops and decor that never meet a knife</td></tr>
</tbody></table></div>
<h2>Why beeswax is the best food-grade wood sealer</h2>
<p>Beeswax is natural, food-safe and water-repellent. Blended with food-grade mineral oil, it softens enough to work into the grain, then firms up into a smooth, sealed surface. Water beads off, stains wipe away and the wood underneath stays hydrated. When it wears, a two-minute coat brings it straight back.</p>
<h2>How to seal wood for food use</h2>
''' + steps_html([
        ('Clean and dry', 'Wash the wood, rinse and let it dry completely, standing on edge.'),
        ('Oil first', 'Apply food-grade mineral oil to every surface, including end grain. Let it soak in for a few hours or overnight, then wipe off the excess.'),
        ('Seal', 'Rub a beeswax and mineral oil sealer over the whole piece in small circles.'),
        ('Buff', 'Wait 20 minutes, then buff with a clean cloth. Sprinkle a few drops of water: they should bead up.'),
    ]) + '''
<h2>Where to use it</h2>
<ul>
<li><strong>Cutting boards and chopping boards:</strong> the best sealer for a wood cutting board, renewed monthly.</li>
<li><strong>Butcher block countertops and kitchen worktops:</strong> seal monthly, more often around the sink.</li>
<li><strong>Salad bowls, spoons and serving boards:</strong> a thin coat keeps them smooth and stain-free.</li>
</ul>
<h2>The Oakmere food-safe sealer</h2>
<p>''' + BBC + ''' is Canadian beeswax and food-grade mineral oil, unscented, in a 200 g tin. Pair it with ''' + CBO + ''' for the full oil-then-seal routine, or get both in the ''' + SET + '''. For every finish compared side by side, see the ''' + BEST + '''.</p>
''')

SET7['/guides/food-safe-wood-stain/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-12', crumb='Food-safe wood stain',
    title='Food-Safe Wood Stain: Is Stain, Varnish or Lacquer Food Safe? | Oakmere',
    desc='Is wood stain food safe? What about varnish, lacquer and paste wax? What is safe on cutting boards and serving wood, and the food-safe way to deepen the colour of kitchen wood.',
    h1='Food-safe wood stain, varnish and lacquer',
    lede='Want darker wood on a cutting board, serving tray or countertop? Before you reach for a stain or varnish, here is what is actually safe for food, and the simplest food-safe way to bring out rich colour.',
    answer='Most wood stains are made for furniture and floors, not for surfaces that touch food, so they are not a safe choice for cutting boards. Varnish and lacquer are only considered safe for incidental contact once fully cured, and they chip under knives. The food-safe way to deepen the colour of kitchen wood is food-grade mineral oil, which darkens and enriches the grain, sealed with a beeswax conditioner.',
    photo='kitchen-board-care-lifestyle.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Is wood stain food safe?', 'Stain, varnish, lacquer and safe alternatives'),
    related=['/guides/best-food-safe-wood-finish/', '/guides/food-safe-wood-sealer/', '/guides/best-finish-for-cutting-board/', '/food-safe-wood-finish/'],
    faqs=[
        ('Is wood stain food safe?', 'Most wood stains are not formulated for food contact. For cutting boards, bowls and utensils, skip stain and use food-grade mineral oil, which naturally deepens the wood’s colour.'),
        ('Is there a food-grade wood stain?', 'Few stains are rated for food contact. The reliable food-safe option for richer colour is food-grade mineral oil, sealed with beeswax.'),
        ('Is varnish food safe?', 'Fully cured varnish is generally considered safe for incidental food contact, such as a tabletop. It is not suitable for cutting surfaces, where knives chip it.'),
        ('Is lacquer food safe?', 'Fully cured lacquer is used on some serving ware, but it is a film finish that scratches and chips. For anything you cut on, use an oil and beeswax finish.'),
        ('Is furniture paste wax food safe?', 'Furniture paste waxes are made for furniture and may contain solvents. For food surfaces, use a wax blend made for food contact, such as a beeswax butcher block conditioner.'),
        ('What is a food-safe wood stain and sealer for a cutting board?', 'Use food-grade mineral oil to enrich the colour and protect from within, then a beeswax conditioner to seal the surface. Together they do the job of a stain and sealer, safely.'),
    ],
    body='''
<p>Wood stains, varnishes and lacquers fill the hardware aisle, and many promise rich colour and tough protection. On a dresser, that is exactly what you want. On a board that holds tonight’s dinner, the rules change.</p>
<h2>What is safe on food-contact wood</h2>
<div class="table-scroll"><table>
<thead><tr><th>Product</th><th>Cutting boards and utensils</th><th>Serving trays and tabletops</th></tr></thead>
<tbody>
<tr><td><strong>Food-grade mineral oil</strong></td><td><strong>Yes</strong></td><td><strong>Yes</strong></td></tr>
<tr><td><strong>Beeswax board conditioner</strong></td><td><strong>Yes</strong></td><td><strong>Yes</strong></td></tr>
<tr><td>Wood stain</td><td>No</td><td>Not recommended where food sits directly</td></tr>
<tr><td>Varnish or polyurethane</td><td>No, chips under knives</td><td>Once fully cured, for incidental contact</td></tr>
<tr><td>Lacquer</td><td>No, chips under knives</td><td>Once fully cured, for incidental contact</td></tr>
<tr><td>Furniture paste wax</td><td>No</td><td>Not designed for food</td></tr>
</tbody></table></div>
<h2>Why most stains are a no for cutting boards</h2>
<p>Stains are built to colour furniture, floors and trim. Their pigments, dyes and carriers are not designed to be cut into, scraped and washed into food every day. Knife marks expose fresh layers, and that is exactly where you do not want a furniture product.</p>
<h2>Varnish and lacquer</h2>
<p>Once fully cured, film finishes are widely used on tabletops and decorative serving pieces where food only touches briefly. They form a hard shell on top of the wood, which is their weakness on a cutting board: the first knife cuts through it and the chips go wherever the food goes.</p>
<h2>The food-safe way to get richer colour</h2>
<p>Food-grade mineral oil is the secret. It soaks into the wood and immediately deepens and warms the colour, making the grain pop, the way a wet board looks richer than a dry one. That colour stays as long as the wood stays oiled. Choose a naturally darker wood, such as walnut or cherry, for even deeper tones.</p>
''' + steps_html([
        ('Oil generously', 'Flood the wood with food-grade mineral oil and watch the colour deepen. Leave it overnight.'),
        ('Repeat for depth', 'A second and third coat over the following days makes the tone richer and more even.'),
        ('Seal', 'Buff in a beeswax conditioner to lock in the colour and seal out water.'),
    ]) + '''
<h2>The Oakmere way</h2>
<p>''' + CBO + ''' is food-grade mineral oil with beeswax: it enriches the colour and protects in one step. Seal with ''' + BBC + '''. For every food-safe option compared, see the ''' + BEST + '''.</p>
''')

SET7['/guides/food-safe-wood-oil/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-12', crumb='Food-safe wood oil',
    title='Food-Safe Wood Oil: Best Food-Safe Finishing Oil for Wood | Oakmere',
    desc='Which wood oils are food safe? Mineral oil, linseed oil, tung oil, walnut oil and cooking oils compared, plus the best food-safe finishing oil for cutting boards, bowls and countertops.',
    h1='The best food-safe wood oil',
    lede='Not every oil that is safe to eat makes a good wood finish, and not every wood finishing oil is safe for food. Here is how the common oils compare, and the best food-safe finishing oil for kitchen wood.',
    answer='The best food-safe wood oil is food-grade (USP) mineral oil. It is odourless, tasteless, never goes rancid and is ready to use the moment it soaks in. Pure tung oil and raw linseed oil can be used once fully cured, but they take weeks. Boiled linseed oil contains drying agents and is not meant for food surfaces, and cooking oils go rancid in the wood.',
    photo='cutting-board-oil-237ml-1.jpg', video='oil', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Best food-safe wood oil', 'Mineral, linseed, tung and cooking oils compared'),
    related=['/guides/best-food-safe-wood-finish/', '/guides/mineral-oil-vs-olive-oil-for-cutting-boards/', '/guides/food-safe-wood-sealer/', '/guides/beeswax-vs-tung-oil-vs-linseed-oil/'],
    faqs=[
        ('Is mineral oil a food-safe wood finish?', 'Yes. Food-grade (USP) mineral oil is the standard food-safe oil for cutting boards, butcher block, bowls and utensils.'),
        ('Is linseed oil food safe?', 'Raw linseed oil is used on food-contact wood once fully cured, which takes weeks. Boiled linseed oil contains metallic drying agents and is not recommended for food surfaces.'),
        ('Is tung oil food safe?', 'Pure tung oil is considered food safe once fully cured, after several weeks. Many products labelled "tung oil finish" are varnish blends, so check the label.'),
        ('Are gunstock oils food safe?', 'Gunstock and furniture finishing oils often contain drying agents and solvents. They are not designed for food-contact surfaces.'),
        ('What is the best food-safe finishing oil for wood?', 'Food-grade mineral oil, ideally blended with beeswax. It protects from within, adds water resistance and is ready to use immediately.'),
    ],
    body='''
<p>Oil is the foundation of every good kitchen wood finish. It soaks into the fibres, stops the wood drying and cracking, and deepens the colour. The question is which oil, because the wrong one can leave a sticky board, a stale smell or a finish that was never meant for food.</p>
<h2>Food-safe wood oils compared</h2>
<div class="table-scroll"><table>
<thead><tr><th>Oil</th><th>Food-safe on wood</th><th>Ready to use</th><th>Goes rancid</th></tr></thead>
<tbody>
<tr><td><strong>Food-grade mineral oil (USP)</strong></td><td><strong>Yes</strong></td><td><strong>Immediately</strong></td><td><strong>Never</strong></td></tr>
<tr><td><strong>Mineral oil + beeswax</strong></td><td><strong>Yes</strong></td><td><strong>Immediately</strong></td><td><strong>Never</strong></td></tr>
<tr><td>Pure tung oil</td><td>Once fully cured</td><td>Several weeks</td><td>No, once cured</td></tr>
<tr><td>Raw linseed oil</td><td>Once fully cured</td><td>Weeks</td><td>No, once cured</td></tr>
<tr><td>Boiled linseed oil</td><td>Not recommended</td><td>Days</td><td>No</td></tr>
<tr><td>Olive, vegetable, sunflower oil</td><td>Edible, but poor finish</td><td>Immediately</td><td>Yes</td></tr>
<tr><td>Coconut oil</td><td>Edible, but not ideal</td><td>Immediately</td><td>Can</td></tr>
</tbody></table></div>
<h2>Why food-grade mineral oil wins</h2>
<p>Mineral oil does not cure, so there is no waiting: oil the board tonight, use it tomorrow. It does not oxidise, so it never turns sticky or rancid. It has no taste and no smell, so it never transfers anything to food. And renewing it takes two minutes. That is why it is the standard for cutting boards and butcher block.</p>
<h2>What about drying oils?</h2>
<p>Tung and linseed oil harden as they cure, which some woodworkers love for a finished project. The trade-off is weeks of curing, careful handling of oily rags, and a finish that wears on a cutting surface and must be re-cured each time. Boiled linseed oil adds metallic driers to speed things up, which is why it is not recommended for food-contact wood.</p>
<h2>How to oil kitchen wood</h2>
''' + steps_html([
        ('Start dry', 'Wash and dry the wood fully.'),
        ('Apply generously', 'Pour food-grade mineral oil on and spread it over every surface, including edges and end grain.'),
        ('Soak', 'Leave it a few hours or overnight.'),
        ('Wipe and seal', 'Wipe off the excess, then seal with a beeswax conditioner for water resistance.'),
    ]) + '''
<h2>The Oakmere food-safe oil</h2>
<p>''' + CBO + ''' is food-grade mineral oil with beeswax, unscented, in a 237 mL bottle: a food-safe finishing oil for cutting boards, butcher block, countertops, bowls and utensils. Seal it with ''' + BBC + '''.</p>
''')

SET7['/guides/food-safe-wood-conditioner/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-12', crumb='Food-safe wood conditioner',
    title='Food-Safe Wood Conditioner for Cutting Boards & Butcher Block | Oakmere',
    desc='What a food-safe wood conditioner is, how it differs from oil and polish, and how to use a food-grade beeswax conditioner on cutting boards, butcher block, bowls and utensils.',
    h1='Food-safe wood conditioner',
    lede='A food-safe wood conditioner is the finishing touch for kitchen wood: it nourishes, seals and polishes in one step. Here is what it is, what is in a good one, and how to use it.',
    answer='A food-safe wood conditioner, also called board butter or board wax, is a blend of food-grade mineral oil and natural wax such as beeswax. The oil nourishes the wood and the wax seals it, leaving a smooth, water-resistant, food-safe finish. Use it after oiling, or on its own monthly, on cutting boards, butcher block, countertops, bowls and wooden utensils.',
    photo='butcher-block-conditioner-200g-gift.jpg', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Food-safe wood conditioner', 'Nourish, seal and polish kitchen wood'),
    related=['/guides/food-safe-wood-sealer/', '/guides/best-food-safe-wood-finish/', '/cutting-board-wax/', '/guides/how-often-to-oil-a-cutting-board/'],
    faqs=[
        ('What is a food-safe wood conditioner?', 'A blend of food-grade mineral oil and natural wax, usually beeswax, made for wood that touches food. It nourishes and seals in one step.'),
        ('What is the difference between cutting board oil and conditioner?', 'Oil is thin and soaks deep. Conditioner contains wax, so it also seals the surface. The best routine uses oil first, then conditioner.'),
        ('Is a food-grade wood conditioner the same as wood polish?', 'No. Furniture polish is made for furniture. A food-grade conditioner is made with ingredients suited to food-contact surfaces, such as USP mineral oil and beeswax.'),
        ('What is the best cutting board oil and wax?', 'Food-grade mineral oil with beeswax for the oil, and a beeswax and mineral oil conditioner for the wax. Oakmere makes both.'),
    ],
    body='''
<p>Oil keeps wood hydrated. Wax keeps water out. A food-safe wood conditioner does both, which is why it is the one product every wooden board, bowl and countertop should have on hand.</p>
<h2>What is in a good food-safe conditioner</h2>
<ul>
<li><strong>Food-grade mineral oil (USP):</strong> nourishes the wood, never goes rancid.</li>
<li><strong>Beeswax:</strong> natural, food-safe and water-repellent; seals the surface.</li>
<li><strong>Nothing else:</strong> no fragrance, no solvents, no driers.</li>
</ul>
<h2>Oil, conditioner or polish?</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Cutting board oil</th><th>Food-safe conditioner</th><th>Furniture polish</th></tr></thead>
<tbody>
<tr><td>Food-contact wood</td><td>Yes</td><td>Yes</td><td>No</td></tr>
<tr><td>Soaks deep</td><td><strong>Yes</strong></td><td>Partly</td><td>Partly</td></tr>
<tr><td>Seals the surface</td><td>Lightly</td><td><strong>Yes</strong></td><td>Yes</td></tr>
<tr><td>Best for</td><td>Dry or new boards</td><td>Monthly sealing and shine</td><td>Furniture only</td></tr>
</tbody></table></div>
<h2>How to use a food-safe wood conditioner</h2>
''' + steps_html([
        ('Clean and dry', 'Wash and fully dry the board, bowl or counter.'),
        ('Oil if dry', 'If the wood looks pale or thirsty, oil it first and let it soak.'),
        ('Condition', 'Rub the conditioner over every surface with a cloth or your fingers.'),
        ('Buff', 'Leave it 20 minutes, then buff to a smooth, soft sheen.'),
    ]) + '''
<h2>How often</h2>
<p>Monthly for boards and counters in daily use, and whenever water stops beading on the surface. See <a href="/guides/how-often-to-oil-a-cutting-board/">how often to oil a cutting board</a> for the full schedule.</p>
<h2>The Oakmere food-safe conditioner</h2>
<p>''' + BBC + ''' is Canadian beeswax and food-grade mineral oil, unscented, in a generous 200 g tin. Pair it with ''' + CBO + ''' or get both in the ''' + SET + '''.</p>
''')
