# Automated Theme Screenshot Generation Protocol

Every professional WordPress theme requires a `screenshot.png` file placed in the theme root (`wp-content/themes/beeclue-{random-word}-theme/screenshot.png`). This image is rendered directly in **WordPress Admin > Appearance > Themes** and within the Theme Details modal.

---

## 1. WordPress Official Screenshot Specifications

- **File Name**: `screenshot.png` (mandatory in theme root).
- **Recommended Dimensions**: `1200 x 900` px (4:3 aspect ratio).
- **Color Depth**: 24-bit PNG or 8-bit PNG (optimized with pngquant/optipng).
- **Max File Size**: $\le 300\text{ KB}$ for fast admin dashboard loading.
- **Visual Composition**: High-fidelity capture of the live homepage above-the-fold hero, header navigation, and Elementor sections.

---

## 2. Automated Headless Browser Capture Methods

Once the theme is activated, Elementor sections are seeded, and the front page is assigned, execute one of the following automated capture strategies:

### Method A: Headless Chrome / Chromium CLI (Fastest & Universal)
```bash
SITE_URL=$(wp option get home --path=/path/to/site)
THEME_DIR=$(wp theme path --path=/path/to/site)

# Launch headless Chrome and capture exact 1200x900 viewport
google-chrome --headless=new \
  --disable-gpu \
  --no-sandbox \
  --window-size=1200,900 \
  --hide-scrollbars \
  --screenshot="$THEME_DIR/screenshot.png" \
  "$SITE_URL"

echo "✓ Generated theme screenshot: $THEME_DIR/screenshot.png"
```

### Method B: Node / Puppeteer One-Liner
```bash
node -e "
const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({ headless: 'new', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1200, height: 900, deviceScaleFactor: 1 });
  await page.goto(process.argv[1], { waitUntil: 'networkidle2', timeout: 30000 });
  // Allow Elementor CSS and animations to settle
  await new Promise(r => setTimeout(r, 1200));
  await page.screenshot({ path: process.argv[2], type: 'png' });
  await browser.close();
  console.log('✓ Captured 1200x900 screenshot at ' + process.argv[2]);
})();
" "$SITE_URL" "$THEME_DIR/screenshot.png"
```

### Method C: Playwright CLI
```bash
npx playwright screenshot \
  --viewport-size=1200,900 \
  --wait-for-timeout=1500 \
  "$SITE_URL" \
  "$THEME_DIR/screenshot.png"
```

---

## 3. High-Fidelity Branded Fallback Card (Offline / No-Headless Mode)

If a running headless browser is unavailable in the execution environment, generate a crisp, branded 1200x900 card via Python Pillow using the active Brand DNA and Design Contract:

```python
#!/usr/bin/env python3
import sys
from PIL import Image, ImageDraw

def generate_branded_screenshot(output_path, brand_name, archetype, primary_color, canvas_color):
    width, height = 1200, 900
    img = Image.new('RGB', (width, height), color=canvas_color)
    draw = ImageDraw.Draw(img)

    # Luxury subtle border frame
    draw.rectangle([40, 40, width - 40, height - 40], outline=primary_color, width=2)
    draw.rectangle([50, 50, width - 50, height - 50], outline=primary_color, width=1)

    # Header brand typography
    draw.text((100, 160), "BEECLUE COMMERCE FLAGSHIP (ELEMENTOR)", fill="#888888")
    draw.text((100, 220), brand_name, fill=primary_color)
    draw.text((100, 310), f"Archetype: {archetype} • Bespoke Free Elementor Theme", fill="#666666")

    # Mock hero split wireframe
    draw.rectangle([100, 400, 600, 780], outline=primary_color, width=1)
    draw.rectangle([640, 400, 1100, 780], fill="#E5DFD5")

    img.save(output_path, "PNG", optimize=True)
    print(f"✓ Generated branded theme card at {output_path}")

if __name__ == "__main__":
    generate_branded_screenshot(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
```

---

## 4. Pipeline Integration & Quality Verification

In the theme engineering pipeline:
1. Run WP-CLI to activate theme and configure the static homepage.
2. Trigger the screenshot capture.
3. Verify that `$THEME_DIR/screenshot.png` exists and is non-empty (`[ -s "$THEME_DIR/screenshot.png" ]`).
4. Result: When the client navigates to **WP Admin > Appearance > Themes**, the theme card displays the authentic live storefront.
