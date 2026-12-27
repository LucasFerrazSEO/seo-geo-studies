"""Draw the README charts from the CSV data. Standard library only.

Usage: python scripts/build_charts.py          write assets/
       python scripts/build_charts.py --check  fail when a chart is out of date
"""
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "studies/2026-12-sources-same-question/data/mesmas-perguntas.csv"
SERIES = [("chatgpt", "ChatGPT", "#257de0"), ("gemini", "Gemini", "#f47230"), ("perplexity", "Perplexity", "#00b894")]
TYPES = ["governo", "diretorio_marketplace", "imprensa", "video"]
TEXT = {
    "en": ("Same question, different sources",
           "Share of answers citing each source type. Same 426 questions, API, Brazil, Oct to Dec 2026",
           ["Government", "Directories and marketplaces", "Press", "Video"],
           "Four of 11 source types. An answer can cite several types. Lucas Ferraz, doi.org/10.5281/zenodo.25692629"),
    "pt-BR": ("Mesma pergunta, fontes diferentes",
              "Respostas que citam cada tipo de fonte. Mesmas 426 perguntas, API, Brasil, out. a dez. de 2026",
              ["Governo", "Diretório e marketplace", "Imprensa", "Vídeo"],
              "Quatro de 11 tipos de fonte. Uma resposta pode citar vários. Lucas Ferraz, doi.org/10.5281/zenodo.25692629"),
    "es": ("Misma pregunta, fuentes distintas",
           "Respuestas que citan cada tipo de fuente. Mismas 426 preguntas, API, Brasil, oct. a dic. de 2026",
           ["Gobierno", "Directorios y marketplaces", "Prensa", "Video"],
           "Cuatro de 11 tipos de fuente. Una respuesta puede citar varios. Lucas Ferraz, doi.org/10.5281/zenodo.25692629"),
}
LEFT, SCALE, BAR, TOP = 220, 10.4, 16, 112


def bar(x, y, width, color):
    if width < 4:
        return '<rect x="%d" y="%d" width="%.1f" height="%d" fill="%s"/>' % (x, y, max(width, 1), BAR, color)
    return ('<path d="M%d %dh%.1fa4 4 0 0 1 4 4v%da4 4 0 0 1 -4 4h-%.1fz" fill="%s"/>'
            % (x, y, width - 4, BAR - 8, width - 4, color))


def chart(lang):
    with DATA.open(encoding="utf-8", newline="") as handle:
        rows = {row["tipo_fonte"]: row for row in csv.DictReader(handle)}
    title, subtitle, names, note = TEXT[lang]
    group = 3 * (BAR + 2) + 22
    bottom = TOP + group * len(TYPES) - 12
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d" width="760" height="%d" role="img" '
           'aria-label="%s. %s" font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif">'
           % (bottom + 44, bottom + 44, title, subtitle),
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           '<text x="24" y="34" font-size="20" font-weight="600" fill="#191919">%s</text>' % title,
           '<text x="24" y="56" font-size="13" fill="#666666">%s</text>' % subtitle]
    x = 24
    for _, label, color in SERIES:
        out.append('<rect x="%d" y="74" width="12" height="12" rx="2" fill="%s"/>' % (x, color))
        out.append('<text x="%d" y="85" font-size="13" fill="#191919">%s</text>' % (x + 18, label))
        x += 100
    for index, (kind, name) in enumerate(zip(TYPES, names)):
        y = TOP + index * group
        out.append('<text x="%d" y="%d" font-size="14" text-anchor="end" fill="#191919">%s</text>'
                   % (LEFT - 12, y + 31, name))
        for position, (key, _, color) in enumerate(SERIES):
            value = rows[kind][key]
            top = y + position * (BAR + 2)
            out.append(bar(LEFT, top, float(value) * SCALE, color))
            shown = value if lang == "en" else value.replace(".", ",")
            out.append('<text x="%.1f" y="%d" font-size="12" fill="#191919">%s%%</text>'
                       % (LEFT + float(value) * SCALE + 7, top + 12, shown))
    out.append('<path d="M%d %dV%d" stroke="#c2c2c2"/>' % (LEFT, TOP - 6, bottom))
    out.append('<text x="24" y="%d" font-size="11" fill="#666666">%s</text>' % (bottom + 28, note))
    return "\n".join(out + ["</svg>"]) + "\n"


def main(arguments):
    stale = []
    for lang in TEXT:
        path = ROOT / "assets" / ("sources-same-question.%s.svg" % lang)
        content = chart(lang).encode("utf-8")
        if path.exists() and path.read_bytes() == content:
            continue
        stale.append(path.name)
        if "--check" not in arguments:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content)
    print("out of date: " + ", ".join(stale) if stale else "up to date")
    return 1 if stale and "--check" in arguments else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
