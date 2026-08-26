"""
Lötwerk – Hero-Bild generieren
Verwendet OpenRouter: black-forest-labs/flux.2-klein-4b (Image API)
Motiv: Werkstatt-Umgebung, 21:9 Panorama

Voraussetzung: OPENROUTER_API_KEY in der Umgebung setzen, z.B.
  $env:OPENROUTER_API_KEY="sk-or-..."
"""
import base64
import json
import os
import sys
import urllib.request

API_URL = "https://openrouter.ai/api/v1/images"
MODEL = "black-forest-labs/flux.2-klein-4b"
OUTPUT = "images/hero.png"

PROMPT = (
    "Editorial interior photograph of a high-end electronics soldering workshop at "
    "warm ambient light, dark industrial atmosphere. Clean, well-organized workbench "
    "with a professional soldering station, spool of solder, tweezers and a green PCB "
    "with gold traces. Warm copper and amber accent lighting against deep anthracite "
    "metal surfaces, subtle steam and warm glow from the soldering iron tip. A soft "
    "spotlight, cinematic depth of field, a hint of a dark steel tool wall in the "
    "background with hanging tools. No text, no people, photorealistic, premium, "
    "meticulously detailed, muted warm copper palette, calm and professional mood. "
    "Ultra-wide panoramic composition."
)

def main():
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not key:
        print("FEHLER: OPENROUTER_API_KEY ist nicht gesetzt.", file=sys.stderr)
        print("Setze ihn mit:  $env:OPENROUTER_API_KEY=\"dein-key\"", file=sys.stderr)
        sys.exit(1)

    payload = {
        "model": MODEL,
        "prompt": PROMPT,
        "aspect_ratio": "21:9",
        "output_format": "png",
        "n": 1,
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + key,
            "Content-Type": "application/json",
        },
        method="POST",
    )

    print("Sende Anfrage an OpenRouter ...")
    with urllib.request.urlopen(req, timeout=120) as resp:
        body = json.loads(resp.read().decode("utf-8"))

    if "data" not in body or not body["data"]:
        print("Fehler in Antwort:", json.dumps(body, indent=2), file=sys.stderr)
        sys.exit(1)

    b64 = body["data"][0]["b64_json"]
    media_type = body["data"][0].get("media_type", "image/png")
    ext = "png" if media_type == "image/png" else "jpeg"

    os.makedirs("images", exist_ok=True)
    out_path = OUTPUT if ext == "png" else OUTPUT.replace(".png", ".jpg")
    with open(out_path, "wb") as f:
        f.write(base64.b64decode(b64))

    cost = body.get("usage", {}).get("cost", "?")
    print(f"Bild gespeichert: {out_path} ({media_type})")
    print(f"Kosten: ${cost}")


if __name__ == "__main__":
    main()