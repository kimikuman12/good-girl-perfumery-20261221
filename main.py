import os

TEXT = """GOOD GIRL-INSPIRED KITCHEN PERFUME (30g, unofficial)
Base: 21g perfumer's alcohol + 3g distilled water (20% fragrance load).
Fragrance oils: almond 0.9g, coffee 0.8g, tuberose 1.2g, jasmine sambac 0.9g, tonka bean 0.7g, cacao 0.6g, vanilla 0.9g.
1. Sanitise a dark glass spray bottle, label it with the date, and weigh in the base on a 0.01g kitchen scale.
2. Add tonka, cacao and vanilla first; swirl 1 minute. Add almond and coffee, then tuberose and jasmine last so the white flowers stay bright.
3. Cap and shake 30 seconds. Macerate in a cool, dark cupboard 14 days, shaking gently daily; test on paper on days 7 and 14.
4. Rest 48 hours after the last shake; filter only if cloudy.
Patch test: 1 spray on inner elbow, wait 24 hours; stop if red or itchy. External use only; keep from flame, eyes and broken skin.
Coffee-almond sparkle, tuberose-jasmine heart, warm tonka-cacao-vanilla drydown."""


def main():
    assert len(TEXT) <= 1000, len(TEXT)
    payload = TEXT + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)
    print(TEXT)


if __name__ == "__main__":
    main()
