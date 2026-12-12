# Set 5 (Dec 4, 2026): leather jackets, breaking in and drying boots, cabinets, winter wood care, charcuterie, wood vs plastic, salad bowls.
from content import steps_html

BW = '<a href="/products/boot-wax-leather-conditioner/">Oakmere Boot Wax &amp; Leather Conditioner</a>'
WPL = '<a href="/products/beeswax-wood-polish-conditioner/">Oakmere Beeswax Wood Polish &amp; Conditioner</a>'
BBC = '<a href="/products/butcher-block-conditioner/">Oakmere Butcher Block Conditioner</a>'
CBO = '<a href="/products/cutting-board-oil/">Oakmere Cutting Board Oil</a>'
WP = '/guides/how-to-waterproof-leather-boots-with-beeswax/'
SOON = ' Shop it on Amazon.ca.'

SET5 = {}

SET5['/guides/how-to-care-for-a-leather-jacket/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to care for a leather jacket',
    title='How to Care for a Leather Jacket: Clean, Condition & Protect | Oakmere',
    desc='How to clean, condition and weatherproof a smooth leather jacket with beeswax, keep it soft and supple, and store it so it looks great for decades.',
    h1='How to care for a leather jacket',
    lede='A good leather jacket only gets better with age, as long as the leather stays fed. Here is the simple routine that keeps it soft, rich and weather-ready.',
    answer='Wipe the jacket with a damp cloth, let it dry on a wide hanger, then work a thin layer of beeswax leather conditioner into the leather with a soft cloth, focusing on the shoulders, elbows and cuffs. Leave it 15 to 20 minutes and buff. Repeat two to four times a year, and store the jacket on a wide hanger in a breathable garment bag.',
    photo='boot-wax-200g-6.jpg', product='boot-wax-200g',
    pin=('How to care for a leather jacket', 'Clean, condition and protect'),
    related=['/guides/can-you-use-beeswax-on-leather/', '/guides/how-to-condition-leather-boots/', '/guides/how-to-clean-leather-boots/', '/leather-care/'],
    faqs=[
        ('Can I use beeswax on a leather jacket?', 'Yes, on smooth leather. A thin coat of beeswax conditioner keeps the leather supple and helps rain bead off. Buff it well for a soft, natural sheen.'),
        ('How often should I condition a leather jacket?', 'Two to four times a year, or whenever the leather feels dry or looks dull.'),
        ('What if my leather jacket gets wet?', 'Blot it, hang it on a wide hanger and let it dry at room temperature. Condition it once it is dry.'),
    ],
    body='''
<p>Leather jackets are built to last a lifetime. They soften, mould to the wearer and develop character with every season. The one thing they need is regular feeding, because dry leather stiffens, fades and cracks at the elbows and shoulders.</p>
<h2>Everyday care</h2>
<ul>
<li>Hang it on a wide, shaped hanger so the shoulders keep their form.</li>
<li>Wipe off rain and dirt with a soft, damp cloth.</li>
<li>Let it dry at room temperature, never on a radiator.</li>
<li>Give it room in the closet so air can circulate.</li>
</ul>
<h2>Conditioning, step by step</h2>
''' + steps_html([
        ('Clean', 'Wipe the whole jacket with a soft, damp cloth. Let it dry on its hanger.'),
        ('Apply thin', 'Work a small amount of beeswax conditioner into the leather with a soft cloth, in small circles. Focus on shoulders, elbows and cuffs, where leather works hardest.'),
        ('Let it absorb', 'Leave it 15 to 20 minutes.'),
        ('Buff', 'Buff with a clean, soft cloth for a smooth, even sheen.'),
    ]) + '''
<h2>Weather protection</h2>
<p>A thin beeswax layer helps rain and snow bead off the jacket instead of soaking in. It is the same principle that keeps boots dry, applied with a lighter hand.</p>
<h2>Storing for summer</h2>
<p>Condition the jacket before you put it away, then store it on a wide hanger in a breathable cotton garment bag, away from direct sun.</p>
<h2>One tin, every leather</h2>
<p>''' + BW + ''' works on jackets, boots, bags and belts in smooth leather.''' + SOON + '''</p>
''')

SET5['/guides/how-to-break-in-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to break in leather boots',
    title='How to Break In Leather Boots Fast and Comfortably | Oakmere Guide',
    desc='How to break in new leather boots quickly: wear them at home, condition the flex points with beeswax, and soften stiff leather without damaging it.',
    h1='How to break in leather boots',
    lede='New leather boots can feel stiff for the first few weeks. A few smart habits, and a good conditioner, get them comfortable fast.',
    answer='Wear new boots around the house for an hour or two a day with thick socks, gradually building up to longer wear outside. Condition the leather with a beeswax boot wax before the first wear, working extra into the toe crease and ankle, so the leather flexes instead of fighting you. Most boots feel broken in within two to three weeks.',
    photo='boot-wax-200g-7.jpg', product='boot-wax-200g',
    pin=('How to break in leather boots', 'Faster comfort, no damage'),
    related=['/guides/how-to-condition-leather-boots/', WP, '/guides/boot-care-kit-what-you-need/', '/leather-care/'],
    faqs=[
        ('How long does it take to break in leather boots?', 'Usually two to three weeks of regular wear. Conditioning the leather first helps it soften sooner.'),
        ('Does conditioning help break in boots?', 'Yes. Conditioned leather is more supple, so it flexes and moulds to your foot faster.'),
        ('Should I wet my boots to break them in?', 'Skip it. Soaking can stiffen leather as it dries. Wear, flex and condition instead.'),
    ],
    body='''
<p>Quality leather boots start stiff because the leather is thick and structured, and that same structure is what makes them last. Break them in properly and they mould to your feet for years of comfort.</p>
<h2>Condition before the first wear</h2>
<p>New boots often leave the factory with dry leather. A coat of beeswax boot wax before the first wear softens the flex points and adds weather protection from day one. Work extra into the toe crease, the ankle and the heel counter.</p>
<h2>The break-in routine</h2>
''' + steps_html([
        ('Start indoors', 'Wear them around the house for an hour or two a day with thick socks.'),
        ('Flex them', 'Walk stairs, crouch and roll your feet to work the creases in.'),
        ('Build up', 'After a few days, wear them on short walks, then full days.'),
        ('Condition the creases', 'Once a week during break-in, work a little wax into the toe crease and ankle and buff.'),
    ]) + '''
<h2>Hot spots</h2>
<p>If one spot rubs, wear a thicker sock or a bandage on that area for the first week and keep working the leather there with your hands. It softens quickly.</p>
<h2>After break-in</h2>
<p>Keep the boots conditioned every few weeks in winter and they will stay as comfortable as the day they finally fit. ''' + BW + ''' conditions and waterproofs in one step.''' + SOON + '''</p>
''')

SET5['/guides/how-to-dry-wet-leather-boots/'] = dict(
    kind='guide', topic='leather', date='2026-12-04', crumb='How to dry wet leather boots',
    title='How to Dry Wet Leather Boots Without Damage | Oakmere Guide',
    desc='How to dry soaked leather boots properly: blot, stuff with newspaper, dry at room temperature, then condition so the leather stays soft and crack-free.',
    h1='How to dry wet leather boots',
    lede='Caught in a downpour or a slush puddle? How you dry your boots in the next 24 hours decides whether they come out soft or stiff. Here is the right way.',
    answer='Remove the laces and insoles, blot off surface water, and stuff the boots with newspaper or paper towel. Stand them upright at room temperature, away from heaters, and swap the paper when it gets damp. Once fully dry, usually within 24 to 48 hours, condition the leather with a beeswax boot wax to replace the oils the water pulled out.',
    photo='guide-leather-boots.jpg', product='boot-wax-200g',
    pin=('How to dry wet leather boots', 'Soft, not stiff, in 24 hours'),
    related=['/guides/winter-boot-care-canada/', '/guides/how-to-condition-leather-boots/', WP, '/leather-care/'],
    faqs=[
        ('Can I dry leather boots with a hair dryer?', 'Avoid it. Direct heat dries leather too fast and leaves it stiff and cracked. Room temperature and newspaper work best.'),
        ('How long do wet leather boots take to dry?', 'Usually 24 to 48 hours at room temperature, depending on how soaked they are.'),
        ('Why did my boots go stiff after drying?', 'Water carries oils out of leather as it evaporates. Condition the boots once dry to bring them back.'),
    ],
    body='''
<p>Leather can handle getting wet. What damages it is drying too fast. Heat pulls moisture out unevenly and takes the leather's natural oils with it, leaving boots stiff, shrunken and cracked. Slow and steady keeps them soft.</p>
<h2>Step by step</h2>
''' + steps_html([
        ('Open them up', 'Remove the laces and insoles so air can reach every part.'),
        ('Blot', 'Blot surface water with a towel. Wipe off any mud or salt.'),
        ('Stuff with paper', 'Pack the boots loosely with newspaper or paper towel. It draws moisture out and keeps the shape.'),
        ('Dry at room temperature', 'Stand the boots upright, away from heaters, vents and fireplaces. Swap the paper when it gets damp.'),
        ('Condition', 'Once fully dry, work a coat of beeswax boot wax into the leather and buff. This restores suppleness and seals the boots for next time.'),
    ]) + '''
<h2>Prevention</h2>
<p>Well-waxed boots barely get wet in the first place: water beads and rolls off. Keep a fresh coat on through the wet season with ''' + BW + '''.''' + SOON + ''' See <a href="/guides/winter-boot-care-canada/">winter boot care in Canada</a> for the full seasonal routine.</p>
''')

SET5['/guides/how-to-polish-wood-kitchen-cabinets/'] = dict(
    kind='guide', topic='wood', date='2026-12-04', crumb='How to polish wood kitchen cabinets',
    title='How to Clean and Polish Wood Kitchen Cabinets | Oakmere Guide',
    desc='How to clean greasy wood kitchen cabinets and polish them with beeswax for a warm, protective sheen that resists fingerprints, moisture and grime.',
    h1='How to clean and polish wood kitchen cabinets',
    lede='Kitchen cabinets take steam, grease and hundreds of hands a week. A proper clean and a coat of beeswax brings them back, and keeps them looking new.',
    answer='Wipe the cabinets with warm water and a little dish soap to lift grease, rinse with a clean damp cloth and dry. Then apply a thin coat of beeswax polish with the grain, door by door, wait 10 to 20 minutes and buff. Polish every one to two months, and focus on the doors around the stove, sink and handles.',
    photo='wood-polish-200g-4.jpg', product='wood-polish-200g', product2='wood-polish-2-pack',
    pin=('Polish wood kitchen cabinets', 'Cut the grease, bring back the glow'),
    related=['/guides/how-often-to-polish-wood-furniture/', '/guides/how-to-polish-wood-furniture/', '/guides/spray-furniture-polish-vs-beeswax/', '/wood-care/'],
    faqs=[
        ('How do I get grease off wood cabinets?', 'Warm water with a little dish soap cuts kitchen grease. Rinse with a clean damp cloth, dry, then polish.'),
        ('Can I use beeswax polish on kitchen cabinets?', 'Yes. A thin, well-buffed coat of beeswax polish protects finished wood cabinets and leaves a warm sheen that resists fingerprints.'),
        ('How often should I polish kitchen cabinets?', 'Every one to two months, more often on doors near the stove and sink.'),
    ],
    body='''
<p>Wood cabinets set the tone of a kitchen, and they take more punishment than any other furniture in the house. Grease from cooking settles on them, steam rises past them and hands grab them all day. Clean them right and polish them regularly, and they stay warm and rich for decades.</p>
<h2>Step 1: cut the grease</h2>
''' + steps_html([
        ('Mix', 'Add a few drops of dish soap to a bowl of warm water.'),
        ('Wipe', 'Wring out a soft cloth and wipe each door and drawer front, working with the grain.'),
        ('Rinse', 'Go over each surface with a clean, damp cloth.'),
        ('Dry', 'Dry thoroughly with a towel.'),
    ]) + '''
<h2>Step 2: polish</h2>
''' + steps_html([
        ('Apply thin', 'Rub a small amount of beeswax polish onto a cloth and work it into one door at a time, with the grain.'),
        ('Wait', 'Leave it 10 to 20 minutes.'),
        ('Buff', 'Buff with a clean cloth until the surface feels smooth and dry to the touch.'),
    ]) + '''
<h2>Hot spots</h2>
<p>The doors beside the stove, above the dishwasher and under the sink, plus every handle area, need attention most. Give them a coat every month. The rest of the kitchen is happy with every two months.</p>
<h2>The right polish</h2>
<p>''' + WPL + ''' is silicone-free, so it never leaves a greasy film for kitchen grime to stick to. A 200 g tin does a full kitchen many times over, and the <a href="/products/beeswax-wood-polish-2-pack/">2-Pack</a> keeps one in the kitchen and one for the rest of the house.</p>
''')

SET5['/guides/wood-care-in-dry-canadian-winters/'] = dict(
    kind='guide', topic='wood', date='2026-12-04', crumb='Wood care in dry Canadian winters',
    title='Protect Wood Furniture in Dry Canadian Winters | Oakmere Guide',
    desc='How to protect wood furniture, floors and cutting boards from dry indoor heat in a Canadian winter: humidity, placement and a beeswax routine that prevents cracks.',
    h1='Protecting wood furniture in dry Canadian winters',
    lede='When the furnace kicks on, indoor air turns desert-dry and wood starts to shrink, dull and crack. Here is how to protect every wooden piece in the house until spring.',
    answer='Keep indoor humidity around 35 to 45 percent with a humidifier, move furniture away from heat vents and radiators, and polish wood furniture with beeswax in late fall and again mid-winter. Oil cutting boards and butcher block more often in winter. Nourished, sealed wood holds its moisture and comes through the season without cracks.',
    photo='wood-polish-200g-gift.jpg', product='wood-polish-200g', product2='butcher-block-200g',
    pin=('Wood care in dry Canadian winters', 'Stop cracks before they start'),
    related=['/guides/how-often-to-polish-wood-furniture/', '/guides/how-to-restore-dry-wood-furniture/', '/guides/how-often-to-oil-a-cutting-board/', '/wood-care/'],
    faqs=[
        ('Why does wood furniture crack in winter?', 'Forced-air heating dries indoor air, and wood shrinks as it loses moisture. Uneven shrinking causes cracks and gaps.'),
        ('What humidity is best for wood furniture?', 'Around 35 to 45 percent. A humidifier makes a big difference in a Canadian winter.'),
        ('Does beeswax polish help in winter?', 'Yes. The oil nourishes dry wood and the wax helps slow moisture loss, so furniture stays rich and stable.'),
    ],
    body='''
<p>A Canadian winter is hard on wood. Outside air is cold and dry; heat it up indoors and relative humidity can drop below 20 percent. Wood responds by giving up moisture: tabletops shrink, joints loosen, finishes dull and boards split. A simple routine prevents all of it.</p>
<h2>Control the air</h2>
<ul>
<li><strong>Run a humidifier</strong> to hold indoor humidity around 35 to 45 percent.</li>
<li><strong>Move furniture away</strong> from heat vents, baseboard heaters, radiators and fireplaces.</li>
<li><strong>Keep sun off</strong> pieces near south-facing windows; winter sun is low and strong.</li>
</ul>
<h2>Feed the wood</h2>
''' + steps_html([
        ('Late fall', 'Give every piece of wood furniture a coat of beeswax polish before the heating season starts.'),
        ('Mid-winter', 'Polish high-use pieces again: dining tables, chair arms, cabinets and railings.'),
        ('Kitchen wood', 'Oil cutting boards and butcher block every two to three weeks instead of monthly, and seal with conditioner.'),
        ('Spring', 'One more coat as the heating goes off brings everything back to full glow.'),
    ]) + '''
<h2>Watch for the signs</h2>
<p>Pale, chalky patches, new gaps between table leaves, and small cracks at board ends all mean the wood is drying out. Polish or oil right away.</p>
<h2>Built for Canadian homes</h2>
<p>''' + WPL + ''' and ''' + BBC + ''' are made in Canada with Canadian beeswax, for exactly these winters.</p>
''')

SET5['/guides/how-to-care-for-a-charcuterie-board/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-04', crumb='How to care for a charcuterie board',
    title='How to Clean and Care for a Wooden Charcuterie Board | Oakmere',
    desc='How to clean, oil and condition a wooden charcuterie or serving board so it stays food-safe, stain-free and beautiful on the table for years.',
    h1='How to care for a charcuterie board',
    lede='A wooden charcuterie board is a centrepiece. Keep it clean, oiled and sealed, and it stays as beautiful as the spread you put on it.',
    answer='Wipe the board after use, then wash it by hand with warm, soapy water, rinse and dry it standing on edge. Every month, or before a big event, oil it with cutting board oil, let it soak in, wipe off the excess and seal with butcher block conditioner. Buff to a rich glow. Never soak it or put it in the dishwasher.',
    photo='butcher-block-conditioner-200g-gift.jpg', product='butcher-block-200g', product2='cutting-board-oil',
    pin=('Charcuterie board care', 'Clean, oil and keep it gorgeous'),
    related=['/guides/how-to-clean-a-wooden-cutting-board/', '/guides/how-often-to-oil-a-cutting-board/', '/guides/how-to-care-for-wooden-spoons-and-utensils/', '/kitchen-care/'],
    faqs=[
        ('How do I get grease and cheese oils off a charcuterie board?', 'Wash with warm, soapy water and a soft brush, then rinse and dry. Lemon and coarse salt lift any lingering smell.'),
        ('What should I oil a charcuterie board with?', 'Food-grade mineral oil with beeswax, then a coat of butcher block conditioner to seal it.'),
        ('How do I make my charcuterie board look new before a party?', 'Oil it the night before, wipe off the excess, then buff in a thin coat of conditioner. The grain comes up rich and glossy.'),
    ],
    body='''
<p>Charcuterie boards see cheeses, cured meats, fruit and honey, often for hours at a time. That means oils, juices and colour soaking into the wood. A clean, well-sealed board shrugs all of it off and looks stunning every time it comes out.</p>
<h2>After every use</h2>
''' + steps_html([
        ('Clear and wipe', 'Remove food and wipe the board with a damp cloth.'),
        ('Wash', 'Wash by hand with warm, soapy water and a soft brush.'),
        ('Rinse and dry', 'Rinse quickly and dry with a towel, then stand it on edge to finish drying.'),
    ]) + '''
<h2>Before the big night</h2>
<p>Want your board to steal the show? Oil it the night before with cutting board oil, let it soak in, and wipe off the excess in the morning. Buff in a thin coat of butcher block conditioner. The grain lights up and the surface resists stains from wine, berries and cured meats.</p>
<h2>Monthly upkeep</h2>
<p>Oil and condition once a month and the board stays hydrated, sealed and crack-free.</p>
<h2>The perfect host gift</h2>
<p>A charcuterie board with a tin of ''' + BBC + ''' and a bottle of ''' + CBO + ''' makes a gift that lasts. See <a href="/kits-gifts/">Kits &amp; Gifts</a>.</p>
''')

SET5['/guides/wood-vs-plastic-cutting-boards/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-04', crumb='Wood vs plastic cutting boards',
    title='Wood vs Plastic Cutting Boards: Which Is Better? | Oakmere',
    desc='Wood or plastic cutting board? Compare hygiene, knife care, durability and looks, and see why a well-oiled wooden board is the choice of serious home cooks.',
    h1='Wood vs plastic cutting boards',
    lede='It is one of the oldest kitchen debates. Here is how wood and plastic really compare, and why a well-kept wooden board comes out on top.',
    answer='A well-maintained hardwood cutting board is gentler on knives, lasts far longer, looks better and, kept clean and oiled, is a hygienic choice for everyday prep. Plastic boards are cheap and dishwasher-safe, but they scar deeply, dull knives and need replacing often. For a board that lasts, choose wood and keep it oiled and sealed.',
    photo='guide-cutting-board-care.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Wood vs plastic cutting boards', 'Which is really better?'),
    related=['/guides/how-to-clean-a-wooden-cutting-board/', '/guides/how-to-season-a-new-cutting-board/', '/guides/mineral-oil-vs-olive-oil-for-cutting-boards/', '/kitchen-care/'],
    faqs=[
        ('Are wooden cutting boards sanitary?', 'Yes, when they are cleaned promptly, dried properly and kept oiled. A sealed hardwood surface is a hygienic choice for everyday cooking.'),
        ('Do wooden boards dull knives?', 'Less than plastic or glass. Wood fibres give slightly under the blade, which keeps edges sharp longer.'),
        ('How long does a wooden cutting board last?', 'Decades, with regular oiling and conditioning. Plastic boards usually need replacing after a few years of heavy scoring.'),
    ],
    body='''
<p>Walk into any serious kitchen and you will find wooden boards on the counter. There is a reason: wood is kind to knives, built to last and beautiful to use. Here is the full comparison.</p>
<h2>Side by side</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>Wooden board</th><th>Plastic board</th></tr></thead>
<tbody>
<tr><td>Knife edges</td><td><strong>Gentle, keeps blades sharp</strong></td><td>Harder on edges</td></tr>
<tr><td>Lifespan</td><td><strong>Decades with oiling</strong></td><td>A few years before deep scoring</td></tr>
<tr><td>Look and feel</td><td><strong>Warm, beautiful, table-ready</strong></td><td>Utilitarian</td></tr>
<tr><td>Upkeep</td><td>Hand-wash, monthly oil</td><td>Dishwasher</td></tr>
<tr><td>Hygiene</td><td><strong>Excellent when cleaned and oiled</strong></td><td>Good until deeply scarred</td></tr>
</tbody></table></div>
<h2>Why wood wins</h2>
<p>Hardwood fibres close up slightly after the knife passes, so the surface stays smoother for longer and edges stay sharper. A sealed wooden board resists water and stains, and with monthly oil it lasts for decades. It also looks good enough to serve on.</p>
<h2>The one thing wood needs</h2>
<p>Oil. A dry board cracks and absorbs stains; an oiled, sealed board stays smooth and clean. Keep ''' + CBO + ''' and ''' + BBC + ''' under the sink and spend two minutes a month on it.</p>
<h2>Getting started</h2>
<p>Bought a new wooden board? Start with our guide to <a href="/guides/how-to-season-a-new-cutting-board/">seasoning a new cutting board</a>.</p>
''')

SET5['/guides/how-to-care-for-a-wooden-salad-bowl/'] = dict(
    kind='guide', topic='kitchen', date='2026-12-04', crumb='How to care for a wooden salad bowl',
    title='Food-Safe Finish for Wooden Bowls: How to Clean and Oil a Salad Bowl | Oakmere',
    desc='How to wash, oil and condition a wooden salad bowl so it never turns sticky, stays stain-free and keeps its rich colour for years.',
    h1='How to care for a wooden salad bowl',
    lede='Dressing, vinegar and water are tough on a wooden bowl. A quick wash and a regular coat of oil keep it smooth, fresh and gleaming.',
    answer='Wash a wooden salad bowl by hand with warm, soapy water right after use, rinse and towel-dry it. Every month, rub the inside and outside with cutting board oil, let it soak in overnight and wipe off the excess, then buff in a little butcher block conditioner. Avoid cooking oils, which turn sticky and rancid in the wood.',
    photo='cutting-board-oil-237ml-3.jpg', product='cutting-board-oil', product2='butcher-block-200g',
    pin=('Wooden salad bowl care', 'Wash, oil and keep it gleaming'),
    related=['/guides/how-to-care-for-wooden-spoons-and-utensils/', '/guides/mineral-oil-vs-olive-oil-for-cutting-boards/', '/guides/how-to-care-for-a-charcuterie-board/', '/kitchen-care/'],
    faqs=[
        ('What is a food-safe finish for wooden bowls?', 'Food-grade mineral oil sealed with a beeswax conditioner. It is safe for food on contact, never goes rancid and renews in minutes.'),
        ('Why is my wooden salad bowl sticky?', 'Usually from olive or vegetable oil in dressings building up and going rancid. Wash with hot soapy water, dry, then oil with food-grade mineral oil.'),
        ('Can I put a wooden salad bowl in the dishwasher?', 'No. Hand-wash and dry it straight away to prevent warping and cracks.'),
        ('What oil is best for a wooden salad bowl?', 'Food-grade mineral oil with beeswax. It never goes rancid and keeps the bowl water-resistant.'),
    ],
    body='''
<p>A wooden salad bowl brings warmth to every table. It also faces a daily mix of vinegar, oil and water that can leave the wood sticky, dull or cracked. The fix is simple: wash it promptly and keep it oiled with the right oil.</p>
<h2>After every use</h2>
''' + steps_html([
        ('Wash', 'Wash by hand in warm, soapy water as soon as the meal is over.'),
        ('Rinse', 'Rinse quickly; never leave it soaking.'),
        ('Dry', 'Towel-dry inside and out, then let it air-dry upside down.'),
    ]) + '''
<h2>Monthly oiling</h2>
''' + steps_html([
        ('Oil', 'Rub cutting board oil over the inside and outside of the dry bowl.'),
        ('Soak', 'Leave it overnight to absorb, then wipe off any excess.'),
        ('Seal', 'Buff in a thin coat of butcher block conditioner for a smooth, water-resistant finish.'),
    ]) + '''
<h2>Fixing a sticky bowl</h2>
<p>Sticky residue comes from salad oils building up in the wood. Scrub with hot, soapy water and a brush, rinse, dry completely, then re-oil with food-grade mineral oil. It comes back smooth.</p>
<p>''' + CBO + ''' and ''' + BBC + ''' keep bowls, boards and utensils in top shape. Get both together in the <a href="/kits-gifts/">Oil &amp; Conditioner Set</a>.</p>
''')
