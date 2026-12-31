import json
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
MUSIC_DIR = ROOT / "public" / "music"
MANIFEST = MUSIC_DIR / "music-manifest.json"
AUDIO_EXTENSIONS = {".aac", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".webm"}


def main():
    MUSIC_DIR.mkdir(parents=True, exist_ok=True)
    tracks = []
    for path in sorted(MUSIC_DIR.iterdir(), key=lambda item: item.name.casefold()):
        if path.is_file() and path.suffix.casefold() in AUDIO_EXTENSIONS:
            name = " ".join(path.stem.replace("_", " ").replace("-", " ").split()).title()
            tracks.append({
                "name": name,
                "src": "./public/music/" + quote(path.name, safe="-._~"),
            })
    MANIFEST.write_text(json.dumps(tracks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {MANIFEST.relative_to(ROOT)} with {len(tracks)} track(s)")


if __name__ == "__main__":
    main()
