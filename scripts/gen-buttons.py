"""Generate README image buttons with the OpenAI Images API (gpt-image-2).
Key is read from ~/.config/openai/api-key. Usage: python3 scripts/gen-buttons.py [name ...]
"""
import base64, json, os, sys, urllib.request

KEY = open(os.path.expanduser("~/.config/openai/api-key")).read().strip()
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "buttons")

STYLE = (
    "Premium, clean, corporate product design in the style of Apple or Airbnb, with a light Miami pastel feel. "
    "Soft dusk gradient from pastel sky blue to pastel pink and warm peach, with a gentle soft-focus silhouette of "
    "palm trees and the Miami skyline over calm Biscayne Bay water. Light and airy, generous whitespace. "
    "Modern geometric sans-serif typography (like Inter), dark navy text, perfectly spelled and crisp. "
    "No watermark, no extra words beyond the exact text given."
)

JOBS = {
    "ai-hero": (
        "1536x1024",
        "A wide hero banner card with rounded corners. Centered text, exactly three lines: "
        "a large bold dark navy wordmark \"Lifeguard.\"; below it a bold line in a hot pink to coral gradient \"Every patron. Every donor.\"; "
        "below that a solid dark navy pill button with white text \"See it live →\". " + STYLE,
    ),
    "ai-attendclear": (
        "1536x1024",
        "A large clickable app button card with rounded corners, like a polished App Store feature tile. "
        "Top area: a floating, slightly tilted laptop-style screenshot of a clean attendance dashboard titled \"AttendClear\" in its sidebar, with soft lavender tones. "
        "Bottom area on a frosted white glass panel: a glossy hot pink rounded-square app icon with a white person-and-checkmark symbol, "
        "next to bold text \"AttendClear\" and smaller gray text \"Patrons · who stopped showing up\", "
        "and on the right a solid dark navy pill button with white text \"Open app →\". " + STYLE,
    ),
    "ai-tidewatch": (
        "1536x1024",
        "A large clickable app button card with rounded corners, like a polished App Store feature tile. "
        "Top area: a floating, slightly tilted laptop-style screenshot of a clean donor dashboard with soft blue and white tones. "
        "Bottom area on a frosted white glass panel: a glossy teal rounded-square app icon with a white heart symbol, "
        "next to bold text \"Tidewatch\" and smaller gray text \"Donors · who stopped giving\", "
        "and on the right a solid dark navy pill button with white text \"Open app →\". " + STYLE,
    ),
    "ai-gather": (
        "1536x1024",
        "A large clickable app button card with rounded corners, like a polished App Store feature tile. "
        "Top area: a warm, softly lit modern church interior with a big screen above the stage showing two lines of live captions, "
        "one in English and one in Spanish, rendered as soft blurred bars (no readable words). Warm peach and amber tones. "
        "Bottom area on a frosted white glass panel: a glossy amber-to-coral rounded-square app icon with a white simple church symbol, "
        "next to bold text \"Gather\" and smaller gray text \"Churches · live Spanish + English captions\", "
        "and on the right a solid dark navy pill button with white text \"Open app →\". " + STYLE,
    ),
}


def gen(name):
    size, prompt = JOBS[name]
    body = json.dumps({"model": "gpt-image-2", "prompt": prompt, "size": size, "quality": "high", "n": 1}).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/generations",
        data=body,
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
    path = os.path.join(OUT, name + ".png")
    with open(path, "wb") as f:
        f.write(base64.b64decode(d["data"][0]["b64_json"]))
    print(name, "->", os.path.abspath(path), d.get("usage", {}), flush=True)


if __name__ == "__main__":
    for n in sys.argv[1:] or list(JOBS):
        try:
            gen(n)
        except urllib.error.HTTPError as e:
            print(n, "ERROR", e.code, e.read().decode()[:400], flush=True)
