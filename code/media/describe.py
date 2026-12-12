"""Describe every creative once with a vision model and cache it: media/descriptions.json.

Videos become a timestamped contact sheet (one frame per second) so the model can cite exact seconds.
Run: python3 code/media/describe.py
"""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import llm  # noqa: E402
import tools  # noqa: E402

OUT = HERE / "descriptions.json"
SYSTEM = ("You describe ad creatives for a marketing analyst. Be literal and specific: what is visible, on-screen text "
          "(quote it exactly), people, product, setting, logo, call to action. Return JSON only.")
VIDEO_ASK = """Read the contact sheet image at {sheet}. It shows one frame per second of a {dur:.1f}s video ad; each tile is labelled with its timestamp (mm:ss).
Return JSON: {{"type":"video","duration_s":{dur:.1f},"summary":"one sentence","timeline":[{{"start":"00:00","end":"00:03","scene":"what is shown","on_screen_text":"exact text or empty","product_visible":true}}],"product_first_shown":"mm:ss or null","cta_or_offer_shown":"mm:ss and text, or null","brand_logo_first_shown":"mm:ss or null"}}
Merge consecutive seconds that show the same scene."""
IMAGE_ASK = """Read the image at {path}. It is a still ad.
Return JSON: {{"type":"image","summary":"one sentence","subjects":["people/objects"],"product":"what product is shown and how","background":"setting","on_image_text":["exact text"],"cta_or_offer":"text or null","logo":"where, or null","notable_details":["details that could affect performance"]}}"""


def contact_sheet(video, workdir):
    frames = workdir / "frames"
    frames.mkdir()
    dur = float(subprocess.run(["swift", str(HERE / "frames.swift"), str(video), str(frames)],
                               capture_output=True, text=True, check=True).stdout.split()[0])
    files = sorted(frames.glob("f_*.jpg"))
    tiles = [Image.open(f) for f in files]
    w = max(t.width for t in tiles)
    h = max(t.height for t in tiles)
    cols = 6
    sheet = Image.new("RGB", (cols * w, ((len(tiles) + cols - 1) // cols) * (h + 24)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (f, t) in enumerate(zip(files, tiles)):
        x, y = (i % cols) * w, (i // cols) * (h + 24)
        sheet.paste(t, (x, y + 24))
        s = int(f.stem[2:]) // 1000
        d.text((x + 6, y + 4), f"{s // 60:02d}:{s % 60:02d}", fill="black")
    path = workdir / "sheet.jpg"
    sheet.save(path, quality=80)
    return path, dur


def describe(rel):
    path = tools.DATA / rel
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        if path.suffix == ".mp4":
            sheet, dur = contact_sheet(path, tmp)
            ask = VIDEO_ASK.format(sheet=sheet, dur=dur)
        else:
            img = tmp / path.name
            img.write_bytes(path.read_bytes())
            ask = IMAGE_ASK.format(path=img)
        reply = llm.call(ask, SYSTEM, model="sonnet", tag=f"media:{rel}", tools="Read", add_dir=tmp)
    return rel, llm.parse_json(reply)


def main():
    cache = json.loads(OUT.read_text()) if OUT.exists() else {}
    todo = sorted({str(p.relative_to(tools.DATA)) for p in (tools.DATA / "media").rglob("*") if p.suffix in (".jpg", ".mp4")} - set(cache))
    with ThreadPoolExecutor(6) as ex:
        for rel, desc in ex.map(describe, todo):
            cache[rel] = desc
            OUT.write_text(json.dumps(cache, indent=1, ensure_ascii=False))
            print("described", rel, flush=True)


if __name__ == "__main__":
    main()
