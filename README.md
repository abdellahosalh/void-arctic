# 🐉 Void Arctic — Dark Art Streetwear Store

> **Premium print-on-demand brand powered by Printify.**  
> 100 original dark art designs on T-shirts, Hoodies, Mugs, Posters & more.

![Void Arctic](https://img.shields.io/badge/Brand-Void%20Arctic-00c9a7?style=for-the-badge)
![Printify](https://img.shields.io/badge/Powered%20by-Printify-7f5af0?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Live-success?style=for-the-badge)
![Designs](https://img.shields.io/badge/Designs-100%2B-ff6b35?style=for-the-badge)

---

## 🎨 About

**Void Arctic** is a dark art streetwear brand built on original illustrations — dragons, cobras, crocodiles, warriors, and mythological creatures. Every product is printed on demand via **Printify** and shipped worldwide.

This repository contains:
- ✅ The full **5-page storefront website** (HTML/CSS/JS — no framework needed)
- ✅ A **Python bulk upload script** to push all 100 designs to Printify automatically
- ✅ A **Windows one-click runner** (`RUN_UPLOAD.bat`)

---

## 🌐 Website Pages

| Page | File | Description |
|------|------|-------------|
| 🏠 Home | `index.html` | Hero, featured products, newsletter |
| 🛍️ Shop | `shop.html` | Full product grid with category filters |
| 🎨 Collections | `collections.html` | Dark Creatures · Mythology · Warriors |
| ✍️ About | `about.html` | Brand story, values, how Printify works |
| 📬 Contact | `contact.html` | Contact form + 8-question FAQ accordion |

### Tech Stack
- Pure **HTML5 + CSS3 + Vanilla JavaScript** — no framework, no build step
- Google Fonts: Bebas Neue · Rajdhani · Inter
- Fully **responsive** (mobile, tablet, desktop)
- Dark premium aesthetic with glassmorphism, particle animations & micro-interactions

---

## ⚡ Printify Bulk Upload Script

Automatically upload all your design files and create products on Printify in one run.

### What it does:
- Reads all `.png` / `.jpg` files from your designs folder
- Uploads each image to Printify
- Creates a **T-Shirt** + **Hoodie** product for every design
- Writes SEO-optimised titles and descriptions automatically
- Publishes everything to your Printify store

### Requirements

```bash
pip install requests pillow
```

### Setup

1. Get your Printify API token:  
   > Printify → My Account → Connections → API → Generate Token

2. Edit `upload_to_printify.py` and fill in:

```python
API_TOKEN      = "your_token_here"
DESIGNS_FOLDER = r"C:\path\to\your\designs"
```

3. Put all your PNG design files in the folder

4. Run:

```bash
python upload_to_printify.py
```

Or on Windows — double-click **`RUN_UPLOAD.bat`**

### Output

```
🐉 VOID ARCTIC — Printify Bulk Uploader
=========================================
✓ Found 100 design(s)
  Will create T-Shirt + Hoodie = 200 total products

[1/100] Processing: dragon_eastern.png
   ✓ Image uploaded → ID: abc123
   ✓ T-Shirt created & published!
   ✓ Hoodie created & published!

[2/100] Processing: cobra_strike.png
...

✅ Upload Complete!
✓ Success: 200 products created & published
📄 Log saved to: upload_results.json
```

---

## 📁 Project Structure

```
void-arctic/
├── index.html              # Homepage
├── shop.html               # Shop page
├── collections.html        # Collections page
├── about.html              # About / Brand story
├── contact.html            # Contact + FAQ
├── style.css               # Main design system
├── pages.css               # Inner page styles
├── script.js               # Animations & interactions
├── upload_to_printify.py   # Bulk upload script
└── RUN_UPLOAD.bat          # Windows one-click runner
```

---

## 🎯 Sales Strategy

| Channel | Action |
|---------|--------|
| **TikTok** | Post 1 design/day — "Rate my dark art" hooks |
| **Instagram Reels** | Same content, reach different audience |
| **Pinterest** | 3 pins/day — free long-term traffic |
| **Email** | Newsletter with 15% discount on first order |
| **Meta Ads** | $5/day targeting: tattoo · streetwear · dark art · gaming |

---

## 🛠️ How to Deploy the Website

### Option 1 — GitHub Pages (Free)
1. Push this repo to GitHub
2. Go to **Settings → Pages → Source → main branch**
3. Your site goes live at `https://yourusername.github.io/void-arctic`

### Option 2 — Netlify (Free + Custom Domain)
1. Go to [netlify.com](https://netlify.com)
2. Click **"Add new site" → "Deploy manually"**
3. Drag and drop the `void-arctic/` folder
4. Live in 30 seconds ⚡

### Option 3 — Custom Domain
Buy `voidarctic.com` on Namecheap (~$10/year) and point it to Netlify.

---

## 🔗 Connecting Your Printify Products

After uploading, replace all placeholder links in the HTML files:

```html
<!-- Before -->
<a href="https://printify.com">Shop Now</a>

<!-- After — paste your actual product link -->
<a href="https://printify.com/app/products/YOUR-PRODUCT-ID">Shop Now</a>
```

---

## 📄 License

All design artwork is original and owned by **Void Arctic**.  
Code in this repository is open for personal use.

---

## 🤝 Contact

- 📧 hello@voidarctic.com  
- 📸 Instagram: [@voidarctic](https://instagram.com/voidarctic)  
- 🎵 TikTok: [@voidarctic](https://tiktok.com/@voidarctic)  
- 📌 Pinterest: [@voidarctic](https://pinterest.com/voidarctic)

---

<p align="center">
  <strong>Born from the dark. Built for the bold.</strong><br/>
  <em>Void Arctic — Wear Your Wild Side 🐉</em>
</p>
