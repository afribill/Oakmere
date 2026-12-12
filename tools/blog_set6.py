# Set 6 (Dec 5, 2026): food-safe finish cluster, built from Search Console queries the site already ranks for.
# Hub page is /food-safe-wood-finish/ (legacy). These three target distinct intents and link back to it.
from content import steps_html

BBC = '<a href="/products/butcher-block-conditioner/">Oakmere Butcher Block Conditioner</a>'
CBO = '<a href="/products/cutting-board-oil/">Oakmere Cutting Board Oil</a>'
HUB = '<a href="/food-safe-wood-finish/">food-safe wood finish</a>'
SET = '<a href="/kits-gifts/">Cutting Board Oil &amp; Conditioner Set</a>'

SET6 = {}

SET6['/guides/best-food-safe-wood-finish/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-05', crumb='Best food-safe wood finish',
    title='Best Food-Safe Wood Finish: Food-Grade Options Compared | Oakmere',
    desc='The best food-safe wood finish for cutting boards, bowls, utensils, countertops and butcher block. Food-grade oils, sealers and waxes compared, which finishes are food safe, and how to finish wood for food use.',
    h1='The best food-safe wood finish',
    lede='Not every finish belongs on wood that touches food. Here is every common option compared, the best food-safe finish for wood in your kitchen, and exactly how to finish wood for food use.',
    answer='The best food-safe wood finish for kitchen wood is food-grade mineral oil followed by a beeswax conditioner. The oil soaks deep and never goes rancid; the beeswax seals the surface so water and food juices bead off. It is safe from the moment it is applied, needs no curing, and is easy to renew at home. For cutting boards, butcher block, bowls and utensils, it is the finish professionals use.',
    photo='cutting-board-care-set-1.jpg', video='oil', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Best food-safe wood finish', 'Every option compared'),
    related=['/guides/food-safe-wood-sealer/', '/guides/food-safe-wood-oil/', '/guides/food-safe-wood-stain/', '/guides/food-safe-wood-conditioner/', '/guides/best-finish-for-cutting-board/', '/food-safe-wood-finish/'],
    faqs=[
        ('What is the most food-safe wood finish?', 'Food-grade mineral oil (USP) and beeswax. Both are safe for food contact the moment they are applied, with no curing time and no solvents.'),
        ('Is beeswax a food-safe finish on wood?', 'Yes. Beeswax is a natural, food-safe wax used on cutting boards, bowls and utensils. Blended with food-grade mineral oil, it makes an ideal board conditioner.'),
        ('Is mineral oil a food-safe finish?', 'Yes. Food-grade (USP) mineral oil is the standard food-safe oil for wood. It is odourless, tasteless and never turns rancid.'),
        ('Can I use olive oil as a food-safe wood finish?', 'It is food-safe to eat, but it is a poor wood finish: it can go rancid in the wood and leave a sticky, stale-smelling surface.'),
        ('What wood finishes are food safe?', 'Food-grade mineral oil, beeswax, carnauba wax and board butters made from them are food safe on contact. Pure tung oil and raw linseed oil are food safe once fully cured. Most stains, and furniture polishes, are not made for food contact.'),
        ('What is the best food-safe wood finish for cutting boards?', 'Food-grade mineral oil followed by a beeswax conditioner. It soaks in, so knives cannot chip it, and it renews in minutes.'),
        ('Is food-grade the same as food-safe?', 'A food-grade finish is made from ingredients rated for food contact, such as USP mineral oil and beeswax, which is what makes it food safe on kitchen wood.'),
        ('Do food-safe finishes need to cure?', 'Mineral oil and beeswax do not; the wood is ready to use as soon as it is buffed. Drying oils such as tung and linseed need days to weeks to cure.'),
    ],
    body='''
<p>Wood that touches food has two jobs: look good and stay safe. A cutting board, a salad bowl or a butcher block counter is cut on, washed and wiped every day, so its finish has to be non-toxic, easy to renew and tough enough to keep water and juices out. Here is how every common food-safe finish on wood stacks up.</p>
<h2>Food-safe wood finishes compared</h2>
<div class="table-scroll"><table>
<thead><tr><th>Finish</th><th>Food-safe</th><th>Ready to use</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><strong>Food-grade mineral oil + beeswax</strong></td><td><strong>Yes</strong></td><td><strong>Immediately</strong></td><td><strong>Cutting boards, butcher block, bowls, utensils</strong></td></tr>
<tr><td>Food-grade mineral oil</td><td>Yes</td><td>Immediately</td><td>Deep conditioning, first seasoning</td></tr>
<tr><td>Beeswax board butter</td><td>Yes</td><td>Immediately</td><td>Sealing and polishing</td></tr>
<tr><td>Carnauba wax</td><td>Yes</td><td>Immediately</td><td>Harder, glossier wax layer</td></tr>
<tr><td>Pure tung oil</td><td>Once fully cured</td><td>2 to 4 weeks</td><td>Serving pieces you will not cut on</td></tr>
<tr><td>Raw linseed oil</td><td>Once fully cured</td><td>Weeks</td><td>Traditional woodworking</td></tr>
<tr><td>Olive, vegetable or sunflower oil</td><td>Edible, but goes rancid</td><td>Immediately</td><td>Not recommended</td></tr>
</tbody></table></div>
<h2>Why mineral oil and beeswax win</h2>
<p>Food-grade mineral oil is clear, odourless and completely stable. It penetrates deep into the wood fibres, keeps the wood from drying and cracking, and never spoils. Beeswax adds what oil alone cannot: a sealed surface. It fills the pores so water beads up and stains wipe away. Together, they give you a food-safe wood finish that is ready the moment you buff it, and renewed in two minutes whenever the wood looks dry.</p>
<h2>What about tung oil and linseed oil?</h2>
<p>Pure tung oil and raw linseed oil are drying oils. Once they fully cure, they are widely used on serving pieces. The catch is time: weeks of curing, several coats and careful rag disposal. On a board you cut on every day, the finish wears and needs re-applying, and the cure starts all over again. For everyday kitchen wood, mineral oil and beeswax are faster, simpler and always ready.</p>
<h2>Finishing wood for food use: step by step</h2>
''' + steps_html([
        ('Sand smooth', 'Sand new or bare wood to 180 or 220 grit, then wipe off all dust.'),
        ('Raise the grain', 'Wipe with a damp cloth, let it dry, and lightly sand the raised fibres. This keeps the surface smooth after its first wash.'),
        ('Flood with oil', 'Apply food-grade mineral oil generously to every surface, including end grain. Let it soak in overnight and wipe off the excess.'),
        ('Repeat', 'Oil daily for three to five days, until the wood stops drinking it in.'),
        ('Seal with beeswax', 'Rub in a beeswax conditioner, wait 20 minutes and buff to a soft sheen. The wood is ready for food.'),
    ]) + '''
<h2>Best food-safe wood finish for cutting boards</h2>
<p>A cutting board is the toughest test for any finish: it is cut, scraped and washed every day. Film finishes chip under the knife. The winner is a penetrating, food-grade finish: mineral oil to protect from within, beeswax to seal the surface. See <a href="/guides/best-finish-for-cutting-board/">the best finish for a cutting board</a> for the full breakdown.</p>
<h2>Go deeper by finish type</h2>
<ul>
<li><a href="/guides/food-safe-wood-sealer/">Food-safe wood sealer</a>: natural, food-grade sealers for boards, countertops and bowls.</li>
<li><a href="/guides/food-safe-wood-oil/">Food-safe wood oil</a>: mineral, linseed, tung and cooking oils compared.</li>
<li><a href="/guides/food-safe-wood-stain/">Food-safe wood stain, varnish and lacquer</a>: what is actually safe for food.</li>
<li><a href="/guides/food-safe-wood-conditioner/">Food-safe wood conditioner</a>: the oil and wax blend every kitchen needs.</li>
</ul>
<h2>What to look for on the label</h2>
<ul>
<li><strong>Food-grade or USP mineral oil</strong>, not hardware-store mineral oil.</li>
<li><strong>Natural beeswax</strong>, with or without carnauba.</li>
<li><strong>No added solvents, driers or fragrance.</strong></li>
</ul>
<h2>The Oakmere food-safe finish</h2>
<p>''' + CBO + ''' is food-grade mineral oil with beeswax, unscented, in a 237 mL bottle. ''' + BBC + ''' is natural beeswax and food-grade mineral oil in a 200 g tin. Use the oil to feed, the conditioner to seal, or get both in the ''' + SET + '''. For a deeper look at oil versus wax, see our guide to choosing a ''' + HUB + '''.</p>
''')

SET6['/guides/best-finish-for-cutting-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-05', crumb='Best finish for a cutting board',
    title='Best Finish for a Cutting Board or Chopping Board (Food-Safe) | Oakmere',
    desc='The best and safest finish for a wooden cutting board or chopping board: why oil and beeswax beat varnish, which oils to avoid, and how to apply a food-safe board finish.',
    h1='The best finish for a cutting board',
    lede='A wooden cutting board or chopping board needs a finish that is safe for food, stands up to knives and daily washing, and is easy to renew. Here is what works, what to avoid, and how to apply it.',
    answer='The best finish for a cutting board or wooden chopping board is a penetrating, food-safe finish: food-grade mineral oil, sealed with a beeswax board conditioner. It soaks into the wood rather than sitting on top, so knives cannot chip or peel it, and you can renew it in minutes. Avoid varnish, polyurethane and lacquer on cutting surfaces, and skip cooking oils that turn rancid.',
    photo='butcher-block-conditioner-200g-size.jpg', video='block', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Best finish for a cutting board', 'Safe, tough and easy to renew'),
    related=['/food-safe-wood-finish/', '/guides/best-food-safe-wood-finish/', '/guides/how-to-season-a-new-cutting-board/', '/guides/how-often-to-oil-a-cutting-board/'],
    faqs=[
        ('What is a safe finish for a cutting board?', 'Food-grade mineral oil and beeswax. Both are food-safe on contact, contain no solvents and need no curing time.'),
        ('What is the best finish for a wooden chopping board?', 'A penetrating oil finish sealed with beeswax. Food-grade mineral oil soaks in and protects from within; beeswax seals the surface against water and stains.'),
        ('Can I put varnish or polyurethane on a cutting board?', 'It is not recommended. Knives cut through film finishes, leaving chips and grooves that trap moisture and flake off. A penetrating oil and wax finish holds up far better.'),
        ('How often should I re-finish a cutting board?', 'Oil and condition it about once a month with daily use, or whenever the wood looks pale or water stops beading.'),
    ],
    body='''
<p>Choosing a finish for a cutting board is different from finishing furniture. A chopping board is cut, scraped, washed and dried every day, and food sits right on it. That rules out most of the finishes in the hardware store and points to one clear answer.</p>
<h2>Penetrating finish vs film finish</h2>
<p><strong>Film finishes</strong>, such as varnish, polyurethane and lacquer, form a hard layer on top of the wood. On a table, that is great. On a cutting board, the first knife cuts through it, and every cut after that leaves chips and grooves that trap water and flake into food.</p>
<p><strong>Penetrating finishes</strong>, such as food-grade mineral oil and beeswax, soak into the wood instead. There is no film to chip. Knife marks simply cut into protected wood, and a quick coat of oil renews the whole surface.</p>
<h2>The best finish for a chopping board</h2>
''' + steps_html([
        ('Oil to protect from within', 'Food-grade mineral oil soaks deep into the fibres, keeping the board hydrated so it does not dry, warp or crack.'),
        ('Wax to seal the surface', 'A beeswax conditioner fills the pores, so water, juices and stains bead up and wipe away.'),
        ('Renew in minutes', 'When the board looks dry, oil and wax again. No sanding, no curing, no waiting.'),
    ]) + '''
<h2>Safe finishes for cutting boards</h2>
<ul>
<li><strong>Food-grade (USP) mineral oil:</strong> the standard. Odourless, tasteless and never rancid.</li>
<li><strong>Beeswax:</strong> natural and food-safe; seals and adds a soft sheen.</li>
<li><strong>Carnauba wax:</strong> a harder natural wax, often blended with beeswax.</li>
<li><strong>Board butter:</strong> a ready-made blend of oil and wax, like a butcher block conditioner.</li>
</ul>
<h2>Finishes to avoid on a cutting board</h2>
<ul>
<li><strong>Varnish, polyurethane and lacquer:</strong> chip and flake under knives.</li>
<li><strong>Olive, vegetable and sunflower oil:</strong> can go rancid and leave a sticky, stale-smelling board.</li>
<li><strong>Furniture polish and sprays:</strong> not made for food contact.</li>
</ul>
<h2>How to apply it</h2>
''' + steps_html([
        ('Clean and dry', 'Wash the board, rinse and stand it on edge until fully dry.'),
        ('Oil', 'Pour cutting board oil over every face, edge and the end grain. Spread it, let it soak for a few hours or overnight, and wipe off the excess.'),
        ('Seal', 'Rub butcher block conditioner over the board, leave it 20 minutes and buff to a smooth, water-repellent finish.'),
    ]) + '''
<h2>The Oakmere board finish</h2>
<p>''' + CBO + ''' and ''' + BBC + ''' are made for exactly this: food-grade mineral oil and Canadian beeswax, unscented and ready to use. Get both in the ''' + SET + '''. Starting with a brand-new board? See <a href="/guides/how-to-season-a-new-cutting-board/">how to season a new cutting board</a>. For a closer look at oil versus wax, read our guide to choosing a ''' + HUB + '''.</p>
''')

SET6['/guides/food-safe-wood-finish-for-charcuterie-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-05', crumb='Food-safe finish for a charcuterie board',
    title='Food-Safe Wood Finish for a Charcuterie Board | Oakmere Guide',
    desc='The best food-safe wood finish for a charcuterie or serving board: what to use, how to apply it for a rich, glossy grain, and how to keep it looking new between gatherings.',
    h1='Food-safe wood finish for a charcuterie board',
    lede='A charcuterie board is meant to be admired, and it sits under cheese, cured meats, fruit and honey for hours. It needs a finish that is food-safe, stain-resistant and beautiful. Here is how to get all three.',
    answer='The best food-safe wood finish for a charcuterie board is food-grade mineral oil to bring out the grain, sealed with a beeswax board conditioner buffed to a soft gloss. It is safe for direct food contact, resists stains from wine, berries and cured meats, and can be renewed the night before any gathering.',
    photo='butcher-block-conditioner-200g-gift.jpg', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Food-safe finish for a charcuterie board', 'Rich grain, safe for food'),
    related=['/food-safe-wood-finish/', '/guides/how-to-care-for-a-charcuterie-board/', '/guides/best-food-safe-wood-finish/', '/guides/best-finish-for-cutting-board/'],
    faqs=[
        ('What finish is food-safe for a charcuterie board?', 'Food-grade mineral oil and beeswax. Both are safe for direct food contact and need no curing time.'),
        ('How do I make my charcuterie board shine?', 'Oil it the night before, wipe off the excess, then buff in a thin coat of beeswax conditioner. The grain comes up rich and glossy.'),
        ('Can I use a varnish or epoxy finish on a charcuterie board?', 'For a board that holds food directly and gets cut on, a penetrating oil and beeswax finish is the better choice: it never chips and is easy to renew.'),
        ('How often should I finish a charcuterie board?', 'Monthly with regular use, and the night before any big gathering for maximum glow.'),
    ],
    body='''
<p>A charcuterie board is part serving tray, part centrepiece. Cheese oils, cured meats, jams, grapes and wine all land on it, often for hours. The right finish keeps every one of those from soaking in, while making the grain look its absolute best.</p>
<h2>What a charcuterie board finish needs to do</h2>
<ul>
<li><strong>Be food-safe</strong> for direct contact with cheese, meat and fruit.</li>
<li><strong>Resist stains</strong> from wine, berries, beets and oily cheeses.</li>
<li><strong>Show off the grain</strong> with a rich, warm glow.</li>
<li><strong>Renew easily</strong> before each gathering.</li>
</ul>
<h2>The finish: oil, then beeswax</h2>
<p>Food-grade mineral oil soaks into the board and deepens the colour of the wood, making the grain pop. A beeswax conditioner then seals the surface and buffs to a soft gloss, so juices and oils bead up instead of soaking in. Both are food-safe from the moment they go on.</p>
<h2>How to finish a charcuterie board</h2>
''' + steps_html([
        ('Start clean and dry', 'Wash the board by hand, rinse and dry it standing on edge.'),
        ('Oil the night before', 'Pour cutting board oil over the top, bottom and edges. Spread it evenly and let it soak overnight.'),
        ('Wipe the excess', 'In the morning, wipe off any oil still sitting on the surface.'),
        ('Seal and buff', 'Rub in a thin layer of beeswax conditioner, wait 20 minutes, then buff with a soft cloth until the board glows.'),
    ]) + '''
<h2>New and handmade boards</h2>
<p>A new or handmade charcuterie board is often thirsty. Oil it daily for three to five days before its first use, then seal with conditioner. See <a href="/guides/how-to-season-a-new-cutting-board/">how to season a new board</a> for the full routine.</p>
<h2>Keeping it beautiful</h2>
<p>Hand-wash after every use, dry it on edge, and re-oil and condition once a month. Our guide to <a href="/guides/how-to-care-for-a-charcuterie-board/">charcuterie board care</a> covers cleaning and stain removal.</p>
<h2>A finish worth gifting</h2>
<p>''' + BBC + ''' and ''' + CBO + ''' are food-grade, unscented and made in Canada with Canadian beeswax. Paired with a board, they make a host gift that keeps on giving. See the ''' + SET + ''' and more in <a href="/kits-gifts/">Kits &amp; Gifts</a>. For oil versus wax in more detail, see our ''' + HUB + ''' guide.</p>
''')
