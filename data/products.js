/* =============================================================================
   OAKMERE STORE DATA: the one file to edit for prices, Amazon links and settings.

   How to edit (on GitHub: open this file, click the pencil icon, change, commit):
   - Prices: change "priceCAD" or "priceUSD". Keep the quotes, e.g. "29.99".
   - Amazon links: put the product's ASIN in "asinCA" (Amazon.ca) or "asinUS" (Amazon.com).
     The site builds the link https://www.amazon.ca/dp/ASIN for you.
     If "asinCA" is empty, the button uses "linkCA" instead.
   - Launching a "coming soon" product: change "status" from "coming-soon" to "available"
     and fill in its price and ASIN.
   - Photos: replace the file in the /images/ folder with a new photo of the same name.

   Prices and buttons on every page update from this file as soon as the change is live.
   Keep the format exactly as it is: double quotes, and a comma between items.
   ============================================================================= */
window.OAKMERE = {
  "settings": {
    "shopUrl": "https://www.amazon.ca/s?k=Oakmere",
    "contactEmail": "hello@oakmerewoodcare.com",
    "pinterestUrl": "https://www.pinterest.com/oakmerewoodcare/",
    "mailerliteFormUrl": "",
    "notifyFormUrl": "",
    "popupDelaySeconds": 6
  },
  "products": [
    {
      "id": "wood-polish-200g",
      "name": "Beeswax Wood Polish & Conditioner",
      "size": "200 g",
      "category": "wood-care",
      "status": "available",
      "priceCAD": "27.99",
      "priceUSD": "18.99",
      "asinCA": "B0HJ3V4K44",
      "asinUS": "B0HJ3V4K44",
      "linkCA": "",
      "page": "/products/beeswax-wood-polish-conditioner/",
      "images": ["wood-polish-200g-main.jpg", "wood-polish-200g-before-after.jpg", "wood-polish-200g-artisan.jpg", "wood-polish-200g-1.jpg", "wood-polish-200g-gift.jpg", "wood-polish-200g-2.jpg", "wood-polish-200g-4.jpg"],
      "bestSeller": true
    },
    {
      "id": "wood-polish-2-pack",
      "name": "Beeswax Wood Polish & Conditioner 2-Pack",
      "size": "2 × 200 g",
      "category": "wood-care",
      "status": "available",
      "priceCAD": "49.99",
      "priceUSD": "",
      "asinCA": "",
      "asinUS": "",
      "linkCA": "https://www.amazon.ca/dp/B0HJ3V4K44",
      "page": "/products/beeswax-wood-polish-2-pack/",
      "images": ["wood-polish-2-pack-1.jpg", "wood-polish-2-pack-2.jpg", "wood-polish-200g-before-after.jpg", "wood-polish-200g-1.jpg"],
      "bestSeller": true
    },
    {
      "id": "furniture-polish-237ml",
      "name": "Beeswax Furniture Polish",
      "size": "237 mL",
      "category": "wood-care",
      "status": "available",
      "priceCAD": "",
      "priceUSD": "",
      "asinCA": "",
      "asinUS": "",
      "linkCA": "https://www.amazon.ca/s?k=Oakmere+Beeswax+Furniture+Polish",
      "page": "",
      "images": ["furniture-polish-237ml-1.jpg"],
      "bestSeller": false
    },
    {
      "id": "butcher-block-200g",
      "name": "Butcher Block Conditioner",
      "size": "200 g",
      "category": "kitchen-care",
      "status": "available",
      "priceCAD": "27.99",
      "priceUSD": "18.99",
      "asinCA": "B0HJ1LGB4S",
      "asinUS": "B0HJ1LGB4S",
      "linkCA": "",
      "page": "/products/butcher-block-conditioner/",
      "images": ["butcher-block-conditioner-200g-main.jpg", "butcher-block-conditioner-200g-size.jpg", "butcher-block-conditioner-200g-gift.jpg", "kitchen-board-care-lifestyle.jpg", "butcher-block-conditioner-200g-3.jpg", "butcher-block-conditioner-200g-4.jpg"],
      "bestSeller": true
    },
    {
      "id": "cutting-board-oil",
      "name": "Cutting Board Oil",
      "size": "237 mL",
      "category": "kitchen-care",
      "status": "available",
      "priceCAD": "27.99",
      "priceUSD": "",
      "asinCA": "B0HP8Q9C1Z",
      "asinUS": "",
      "linkCA": "",
      "page": "/products/cutting-board-oil/",
      "images": ["cutting-board-oil-237ml-1.jpg", "cutting-board-oil-237ml-3.jpg", "cutting-board-oil-237ml-4.jpg", "kitchen-board-care-lifestyle.jpg", "cutting-board-oil-237ml-2.jpg"],
      "bestSeller": true
    },
    {
      "id": "cutting-board-care-set",
      "name": "Cutting Board Oil & Conditioner Set",
      "size": "Oil + conditioner",
      "category": "kits-gifts",
      "status": "available",
      "priceCAD": "",
      "priceUSD": "",
      "asinCA": "",
      "asinUS": "",
      "linkCA": "https://www.amazon.ca/dp/B0HP8Q9C1Z",
      "page": "",
      "images": ["cutting-board-care-set-1.jpg"],
      "bestSeller": false
    },
    {
      "id": "boot-wax-200g",
      "name": "Boot Wax & Leather Conditioner",
      "size": "200 g",
      "category": "leather-care",
      "status": "available",
      "priceCAD": "29.99",
      "priceUSD": "",
      "asinCA": "",
      "asinUS": "",
      "linkCA": "https://www.amazon.ca/s?k=Oakmere+Boot+Wax",
      "page": "/products/boot-wax-leather-conditioner/",
      "images": ["boot-wax-200g-main.jpg", "boot-wax-200g-1.jpg", "boot-wax-200g-2.jpg", "boot-wax-200g-3.jpg", "boot-wax-200g-4.jpg", "boot-wax-200g-5.jpg", "boot-wax-200g-6.jpg", "boot-wax-200g-7.jpg"],
      "bestSeller": false
    },
    {
      "id": "wood-care-kit",
      "name": "Wood Care Kit",
      "size": "Gift set",
      "category": "kits-gifts",
      "status": "available",
      "priceCAD": "",
      "priceUSD": "",
      "asinCA": "",
      "asinUS": "",
      "linkCA": "https://www.amazon.ca/s?k=Oakmere+Wood+Care+Kit",
      "page": "",
      "images": ["wood-care-kit-1.jpg"],
      "bestSeller": false
    },
    {
      "id": "boot-care-kit",
      "name": "Boot Care Kit",
      "size": "Gift set",
      "category": "kits-gifts",
      "status": "available",
      "priceCAD": "34.99",
      "priceUSD": "",
      "asinCA": "",
      "asinUS": "",
      "linkCA": "https://www.amazon.ca/s?k=Oakmere+Boot+Care+Kit",
      "page": "",
      "images": ["boot-care-kit-1.jpg", "boot-care-kit-2.jpg"],
      "bestSeller": false
    }
  ]
};
