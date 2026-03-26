"""
=======================================================
  VOID ARCTIC — Printify Bulk Upload Script
  Uploads all designs from a folder to Printify
  Creates T-Shirt + Hoodie products automatically
=======================================================
  REQUIREMENTS:
    pip install requests pillow

  USAGE:
    1. Fill in your API_TOKEN and SHOP_ID below
    2. Put all your PNG design files in a folder
    3. Set DESIGNS_FOLDER to that folder path
    4. Run: python upload_to_printify.py
=======================================================
"""

import os
import sys
import json
import base64
import time
import requests
from pathlib import Path

# =========================================================
#  ★ FILL THESE IN BEFORE RUNNING ★
# =========================================================

API_TOKEN = "YOUR_PRINTIFY_API_TOKEN_HERE"
# How to get it:
# Printify → My Account → Connections → API → Generate Token

SHOP_ID = "YOUR_SHOP_ID_HERE"
# How to get it: Run the script once with a valid token,
# it will print your shop ID automatically.

DESIGNS_FOLDER = r"C:\Users\LENOVO THINKPAD\Documents\designs"
# Put all your PNG design files in this folder.
# Example: C:\Users\YourName\Desktop\my_designs

# =========================================================
#  PRODUCT SETTINGS (you can change these)
# =========================================================

BASE_PRICE_TSHIRT  = 2999   # $29.99 in cents
BASE_PRICE_HOODIE  = 4999   # $49.99 in cents

# Collections: map folder names or keywords to collection names
COLLECTIONS = {
    "dragon": "Mythology",
    "cobra":  "Dark Creatures",
    "snake":  "Dark Creatures",
    "croc":   "Dark Creatures",
    "warrior": "Warriors",
    "fighter": "Warriors",
}

# =========================================================
#  PRINTIFY PRODUCT BLUEPRINTS
#  (These are Printify's product type IDs)
# =========================================================

PRODUCTS = {
    "tshirt": {
        "name": "T-Shirt",
        "blueprint_id": 12,        # Bella+Canvas 3001 Unisex T-Shirt
        "print_provider_id": 29,   # Monster Digital (USA, fast)
        "price": BASE_PRICE_TSHIRT,
        "variants": [
            # (variant_id, size, color)
            {"id": 17390, "size": "S",   "color": "Black"},
            {"id": 17391, "size": "M",   "color": "Black"},
            {"id": 17392, "size": "L",   "color": "Black"},
            {"id": 17393, "size": "XL",  "color": "Black"},
            {"id": 17394, "size": "2XL", "color": "Black"},
            {"id": 17395, "size": "3XL", "color": "Black"},
        ],
        "print_area": "front"
    },
    "hoodie": {
        "name": "Hoodie",
        "blueprint_id": 92,        # Gildan 18500 Heavy Blend Hoodie
        "print_provider_id": 29,
        "price": BASE_PRICE_HOODIE,
        "variants": [
            {"id": 59470, "size": "S",   "color": "Black"},
            {"id": 59471, "size": "M",   "color": "Black"},
            {"id": 59472, "size": "L",   "color": "Black"},
            {"id": 59473, "size": "XL",  "color": "Black"},
            {"id": 59474, "size": "2XL", "color": "Black"},
        ],
        "print_area": "front"
    }
}

# =========================================================
#  API HELPERS
# =========================================================

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "VoidArctic/1.0"
}

BASE_URL = "https://api.printify.com/v1"


def get_shops():
    """Get all shops in the account"""
    r = requests.get(f"{BASE_URL}/shops.json", headers=HEADERS)
    if r.status_code == 200:
        return r.json()
    print(f"  ✗ Error getting shops: {r.status_code} {r.text}")
    return []


def upload_image(image_path):
    """Upload an image file to Printify and return the image ID"""
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    filename = Path(image_path).name
    payload = {
        "file_name": filename,
        "contents": image_data
    }

    r = requests.post(f"{BASE_URL}/uploads/images.json", headers=HEADERS, json=payload)

    if r.status_code == 200:
        img_id = r.json().get("id")
        print(f"    ✓ Image uploaded → ID: {img_id}")
        return img_id
    else:
        print(f"    ✗ Image upload failed: {r.status_code} {r.text[:200]}")
        return None


def create_product(shop_id, title, description, image_id, product_type):
    """Create a product on Printify with the uploaded image"""
    product_config = PRODUCTS[product_type]

    # Build variants list
    variants = []
    for v in product_config["variants"]:
        variants.append({
            "id": v["id"],
            "price": product_config["price"],
            "is_enabled": True
        })

    # Build print areas
    print_areas = [
        {
            "variant_ids": [v["id"] for v in product_config["variants"]],
            "placeholders": [
                {
                    "position": product_config["print_area"],
                    "images": [
                        {
                            "id": image_id,
                            "x": 0.5,
                            "y": 0.5,
                            "scale": 1.0,
                            "angle": 0
                        }
                    ]
                }
            ]
        }
    ]

    payload = {
        "title": title,
        "description": description,
        "blueprint_id": product_config["blueprint_id"],
        "print_provider_id": product_config["print_provider_id"],
        "variants": variants,
        "print_areas": print_areas
    }

    r = requests.post(
        f"{BASE_URL}/shops/{shop_id}/products.json",
        headers=HEADERS,
        json=payload
    )

    if r.status_code == 200:
        product_id = r.json().get("id")
        print(f"    ✓ Product created → ID: {product_id}")
        return product_id
    else:
        print(f"    ✗ Product creation failed: {r.status_code} {r.text[:300]}")
        return None


def publish_product(shop_id, product_id):
    """Publish a product to your store"""
    payload = {
        "title": True,
        "description": True,
        "images": True,
        "variants": True,
        "tags": True
    }

    r = requests.post(
        f"{BASE_URL}/shops/{shop_id}/products/{product_id}/publish.json",
        headers=HEADERS,
        json=payload
    )

    if r.status_code == 200:
        print(f"    ✓ Product published!")
        return True
    else:
        print(f"    ✗ Publish failed: {r.status_code} {r.text[:200]}")
        return False


def guess_collection(filename):
    """Guess the collection from the filename"""
    name_lower = filename.lower()
    for keyword, collection in COLLECTIONS.items():
        if keyword in name_lower:
            return collection
    return "Void Arctic Collection"


def build_title(filename, product_type_name):
    """Build a clean SEO-friendly product title from filename"""
    # Remove extension and underscores/dashes
    stem = Path(filename).stem
    clean = stem.replace("_", " ").replace("-", " ").title()
    return f"{clean} {product_type_name} — Void Arctic Dark Art Streetwear"


def build_description(design_name, collection):
    """Build an SEO product description"""
    return (
        f"✦ {design_name} — Original Dark Art Design by Void Arctic ✦\n\n"
        f"Collection: {collection}\n\n"
        f"Bold. Original. Fearless. This design is part of the Void Arctic exclusive dark art series. "
        f"Every design is handcrafted and printed on premium quality blanks via Printify. "
        f"Wear something that actually means something.\n\n"
        f"✔ Premium quality fabric\n"
        f"✔ Vivid print that lasts\n"
        f"✔ Unisex fit — true to size\n"
        f"✔ Printed on demand — made just for you\n"
        f"✔ Ships worldwide\n\n"
        f"Use code VOIDARCTIC15 for 15% off your first order.\n\n"
        f"#voidarctic #darkart #streetwear #tattoostyle #graphictee"
    )


# =========================================================
#  MAIN SCRIPT
# =========================================================

def main():
    print("\n" + "="*55)
    print("  🐉 VOID ARCTIC — Printify Bulk Uploader")
    print("="*55)

    # Validate token
    if API_TOKEN == "YOUR_PRINTIFY_API_TOKEN_HERE":
        print("\n❌ ERROR: Please set your API_TOKEN first!")
        print("   Printify → My Account → Connections → API → Generate Token")
        sys.exit(1)

    # Get shop ID if not set
    shop_id = SHOP_ID
    if SHOP_ID == "YOUR_SHOP_ID_HERE":
        print("\n🔍 Finding your shop ID automatically...")
        shops = get_shops()
        if not shops:
            print("❌ Could not find shops. Check your API token.")
            sys.exit(1)
        shop_id = str(shops[0]["id"])
        print(f"✓ Found shop: '{shops[0]['title']}' → ID: {shop_id}")
        print(f"  → Copy this Shop ID into the script: {shop_id}\n")

    # Find all PNG/JPG design files
    designs_path = Path(DESIGNS_FOLDER)
    if not designs_path.exists():
        print(f"\n❌ ERROR: Designs folder not found:\n   {DESIGNS_FOLDER}")
        print("\nCreate the folder and put your design PNG files there.")
        sys.exit(1)

    design_files = list(designs_path.glob("*.png")) + list(designs_path.glob("*.jpg")) + list(designs_path.glob("*.jpeg"))

    if not design_files:
        print(f"\n❌ No PNG/JPG files found in:\n   {DESIGNS_FOLDER}")
        sys.exit(1)

    print(f"\n✓ Found {len(design_files)} design(s) in: {DESIGNS_FOLDER}")
    print(f"  Will create T-Shirt + Hoodie for each = {len(design_files) * 2} total products\n")
    print("Starting in 3 seconds... (Ctrl+C to cancel)")
    time.sleep(3)

    # Track results
    success_count = 0
    fail_count = 0
    results = []

    # Process each design
    for i, design_file in enumerate(design_files, 1):
        filename = design_file.name
        collection = guess_collection(filename)

        print(f"\n[{i}/{len(design_files)}] Processing: {filename}")
        print(f"   Collection: {collection}")

        # Upload the image once (reuse for both products)
        print("   Uploading image...")
        image_id = upload_image(str(design_file))
        if not image_id:
            fail_count += 1
            results.append({"file": filename, "status": "FAILED - image upload"})
            continue

        # Create T-Shirt AND Hoodie for each design
        for product_type in ["tshirt", "hoodie"]:
            product_name = PRODUCTS[product_type]["name"]
            design_name = Path(filename).stem.replace("_", " ").replace("-", " ").title()
            title = build_title(filename, product_name)
            description = build_description(design_name, collection)

            print(f"   Creating {product_name}: {title[:50]}...")

            product_id = create_product(shop_id, title, description, image_id, product_type)
            if not product_id:
                fail_count += 1
                results.append({"file": filename, "type": product_name, "status": "FAILED - create"})
                continue

            # Publish it
            published = publish_product(shop_id, product_id)

            if published:
                success_count += 1
                results.append({
                    "file": filename,
                    "type": product_name,
                    "id": product_id,
                    "status": "SUCCESS"
                })
            else:
                fail_count += 1
                results.append({
                    "file": filename,
                    "type": product_name,
                    "id": product_id,
                    "status": "CREATED but not published"
                })

            # Small delay to respect API rate limits
            time.sleep(1.5)

        time.sleep(1)

    # Save results log
    log_path = designs_path / "upload_results.json"
    with open(log_path, "w") as f:
        json.dump(results, f, indent=2)

    # Print summary
    print("\n" + "="*55)
    print("  ✅ Upload Complete!")
    print("="*55)
    print(f"  ✓ Success: {success_count} products created & published")
    print(f"  ✗ Failed:  {fail_count} products")
    print(f"  📄 Full log saved to: {log_path}")
    print("\n  → Go to Printify → My Products to see everything!")
    print("="*55 + "\n")


if __name__ == "__main__":
    main()
