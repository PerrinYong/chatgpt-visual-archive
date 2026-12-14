"""Find and capture rendered diagrams on a public ChatGPT share, without a login."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct

from playwright.sync_api import sync_playwright, Error

# Don't rely on minified CSS names. Collect the outside of each card, not its labels.
SCAN = r"""() => {
  const blocks = [];
  for (const el of document.querySelectorAll(
    'section > div, article > div, [data-message-author-role="assistant"] div, figure, canvas, svg, img'
  )) {
    if (el.closest('aside, nav, header, footer, pre, noscript, button, [aria-hidden="true"]')
        || blocks.some(b => b.contains(el))) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 160 || r.height < 88 || !el.getClientRects().length) continue;
    const style = getComputedStyle(el);
    if (style.visibility !== 'visible' || style.opacity === '0') continue;
    if (el.matches('div')) {
      if (r.width < 270 || el.querySelector('pre, textarea, [contenteditable=true], article, section')) continue;
      const framed = parseFloat(style.borderRadius) || parseFloat(style.borderTopWidth);
      const visual = el.querySelector('canvas, figure, svg[viewBox], [role=img]');
      if (!framed && !visual) continue;
      if (!framed && !el.querySelector('canvas, figure, svg[width="100%"]')) continue;
      if (el.querySelector('table') && !visual) continue;
      if (el.innerText.startsWith('Writing\n') && el.querySelector('button')) continue;
    }
    blocks.push(el);
  }
  return blocks;
}"""

INFO = r"""el => {
  const r = el.getBoundingClientRect();
  const text = (el.innerText || el.getAttribute('alt') || el.getAttribute('aria-label') || el.textContent || '').trim();
  return [text.split('\n')[0].slice(0,120), Math.round(r.width), Math.round(r.height), text.slice(-40)];
}"""

def scan(page):
    array = page.evaluate_handle(SCAN)
    return [h.as_element() for h in array.get_properties().values() if h.as_element()]


def capture(page, el, out):
    title, w, h, tail = el.evaluate(INFO)
    if h > 6000 or w > 1600:
        raise ValueError("Oversize block: inspect manually.")
    if h > page.viewport_size["height"] - 400:
        page.set_viewport_size({"width": 1350, "height": h + 500})
    el.evaluate("e => e.scrollIntoView({block:'center',behavior:'instant'})")
    el.evaluate("""async e => {
      await document.fonts.ready;
      await Promise.all([...(e.matches('img') ? [e] : e.querySelectorAll('img'))]
        .map(i => Promise.race([i.decode(), new Promise((_,reject) =>
           setTimeout(() => reject(Error('Image timeout')), 12000))])));
    }""")
    page.mouse.move(1, 1)
    # ChatGPT can scroll to the last message after the first hydration pass.
    for attempt in range(6):
        if attempt == 1:
            # A real scroll releases the page's follow-last-message mode.
            page.mouse.move(700, 600)
            page.mouse.wheel(0, -950)
            page.wait_for_timeout(400)
            page.mouse.move(1, 1)
        if attempt == 3:
            page.keyboard.press("Home")
            page.wait_for_timeout(500)
        el.evaluate("e => e.scrollIntoView({block:'center',behavior:'instant'})")
        page.wait_for_timeout(450)
        if el.evaluate("""el => {
            const r = el.getBoundingClientRect();
            return [.08,.5,.92].every(x => [.04,.5,.96].every(y =>
              el.contains(document.elementFromPoint(r.x+r.width*x,r.y+r.height*y))));
        }"""):
            break
    else:
        raise ValueError(f"Blocked or clipped: {title}")
    png = el.screenshot(animations="disabled", timeout=12000)
    width, height = struct.unpack(">II", png[16:24])
    if abs(width-2*w)>4 or abs(height-2*h)>4:
        raise ValueError(f"Unstable dimensions: {title}")
    name = "chatgpt-" + hashlib.sha256(png).hexdigest()[:16] + ".png"
    out.mkdir(exist_ok=True, parents=True)
    dest = out / name
    if dest.exists():
        if dest.read_bytes() != png:
            raise ValueError("Existing file differs; refusing overwrite")
    else:
        with dest.open("xb") as f:
            f.write(png)
    print(json.dumps(dict(title=title, tail=tail, png=name, width=width, height=height),
                     ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--out", type=Path, help="Without this, only list candidates")
    parser.add_argument("--title", action="append", help="Exact displayed first line; repeat as needed")
    parser.add_argument("--theme", choices=("dark", "light"), default="dark")
    parser.add_argument("--browser", choices=("chrome", "msedge", "chromium"), default="chrome")
    args = parser.parse_args()
    if not re.fullmatch(r"https://chatgpt\.com/share/[a-zA-Z0-9_-]{8,100}/?", args.url):
        parser.error("Use a canonical public https://chatgpt.com/share/... URL only.")
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=args.browser)
        page = browser.new_page(viewport={"width":1350,"height":2100},
                                color_scheme=args.theme, device_scale_factor=2)
        response = page.goto(args.url, wait_until="domcontentloaded", timeout=45000)
        if not response or not response.ok or page.url.split("?")[0].rstrip("/") != args.url.rstrip("/"):
            raise ValueError("Share unavailable or redirected.")
        page.wait_for_function("() => (" + SCAN + ")().length > 0", timeout=35000)
        # Responses can hydrate independently: don't finish on the first visible image.
        signature, stable = None, 0
        for _ in range(32):
            page.wait_for_timeout(500)
            cards = scan(page)
            info = [e.evaluate(INFO) for e in cards]
            stable = stable + 1 if signature == info else 0
            signature = info
            if stable >= 4 and info and all(sum(row[0]==t for row in info)==1 for t in args.title or []):
                break
        else:
            raise ValueError("Unstable page or missing/ambiguous title. List candidates again.")
        for el, row in zip(cards, info):
            if args.title and row[0] not in args.title:
                continue
            if args.out:
                capture(page, el, args.out)
            else:
                print(json.dumps(row, ensure_ascii=False))
        browser.close()


if __name__ == "__main__":
    try:
        main()
    except (Error, ValueError, OSError) as exc:
        raise SystemExit(f"Capture incomplete; inspect rendered page. {str(exc)[:250]}")
