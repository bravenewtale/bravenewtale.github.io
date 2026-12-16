"""홈페이지용 웹폰트를 만든다. 쓰는 법은 README의 '글꼴'에 있다.

글꼴마다 파일이 둘이다.
  core  지금 사이트에 쓰인 글자만 담는다. 항상 받는다.
  rest  나머지 한글(KS X 1001의 2,350자)을 담는다. core에 없는 글자가 화면에 있을 때만 받는다.
그래서 소개글을 고친 뒤 이 스크립트를 돌리지 않아도 글꼴은 깨지지 않고, 조금 느려질 뿐이다.
"""
import hashlib
import urllib.parse
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
OUT = ROOT / "assets" / "fonts"
SOURCE = "https://raw.githubusercontent.com/google/fonts/99c71a05dd6b9e1224bd42d3ecef52ad91f72f65/ofl/"

# IBM Plex는 'Plex'가 예약된 이름이라 잘라낸 글꼴에는 쓸 수 없다(OFL 3조). 그래서 BNT Sans로 바꾼다.
FONTS = [
    # (파일 이름, 화면에서 쓸 이름, 굵기, 원본, 가변축 고정값, rest를 만들지)
    ("sans-400", "BNT Sans", 400, "ibmplexsanskr/IBMPlexSansKR-Regular.ttf", None, True),
    ("sans-500", "BNT Sans", 500, "ibmplexsanskr/IBMPlexSansKR-Medium.ttf", None, False),
    ("serif-kr", "BNT Serif KR", 400, "notoserifkr/NotoSerifKR[wght].ttf", {"wght": 400}, True),
    ("serif-display", "BNT Serif Display", 400, "notoserifdisplay/NotoSerifDisplay[wdth,wght].ttf", {"wght": 400, "wdth": 100}, False),
]
PRELOAD = {"sans-400", "serif-kr", "serif-display"}

ASCII = set(range(0x20, 0x7F))
LATIN = ASCII | set(range(0xA0, 0x100)) | {0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026}


def ksx1001():
    """EUC-KR에 있는 한글 2,350자와 자주 쓰는 문장부호."""
    chars = set(LATIN) | {ord(c) for c in "·「」『』〈〉《》、。"}
    for hi in range(0xB0, 0xC9):
        for lo in range(0xA1, 0xFF):
            chars.add(ord(bytes([hi, lo]).decode("euc-kr")))
    return chars


def site_chars():
    files = [ROOT / "index.html", ROOT / "_config.yml", *sorted((ROOT / "_books").glob("*.md"))]
    text = "".join(f.read_text(encoding="utf-8") for f in files)
    return ASCII | {ord(c) for c in text if ord(c) >= 0x20}


def source(path):
    file = CACHE / Path(path).name
    if not file.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        print("받는 중:", file.name)
        urllib.request.urlretrieve(SOURCE + urllib.parse.quote(path), file)
    return file


def rename(font, family, weight):
    style = {400: "Regular", 500: "Medium"}[weight]
    ps = f"{family.replace(' ', '')}-{style}"
    names = font["name"]
    for n in (16, 17, 18, 21, 22, 25):
        names.removeNames(nameID=n)
    for rec in list(names.names):
        new = {1: family, 2: style, 3: ps, 4: f"{family} {style}", 6: ps}.get(rec.nameID)
        if new:
            names.setName(new, rec.nameID, rec.platformID, rec.platEncID, rec.langID)


def build(path, axes, chars, family, weight, out):
    font = TTFont(source(path), recalcTimestamp=False)  # 내용이 같으면 파일도 같게
    chars = chars & set(font.getBestCmap())
    if axes:
        font = instancer.instantiateVariableFont(font, axes)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.hinting = False
    opts.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]  # 저작권과 라이선스 표기를 남긴다
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=chars)
    sub.subset(font)
    rename(font, family, weight)
    subset.save_font(font, str(out), opts)
    print(f"{out.name:26} {len(chars):5}자 {out.stat().st_size / 1024:6.0f}KB")
    return chars


def ranges(chars):
    runs = []
    for c in sorted(chars):
        if runs and c == runs[-1][1] + 1:
            runs[-1][1] = c
        else:
            runs.append([c, c])
    return ",".join(f"U+{a:X}" if a == b else f"U+{a:X}-{b:X}" for a, b in runs)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    used, preload, faces = site_chars(), [], []

    def face(name, family, weight, unicode_range):
        version = hashlib.sha256((OUT / f"{name}.woff2").read_bytes()).hexdigest()[:8]
        url = f"/assets/fonts/{name}.woff2?v={version}"
        faces.append(
            f'@font-face{{font-family:"{family}";font-weight:{weight};font-display:swap;'
            f'src:url("{url}") format("woff2");unicode-range:{unicode_range}}}'
        )
        return url

    for name, family, weight, path, axes, with_rest in FONTS:
        # 범위가 겹치면 나중에 적은 쪽이 이기므로 rest를 먼저 적는다.
        if with_rest:
            build(path, axes, ksx1001(), family, weight, OUT / f"{name}-rest.woff2")
            face(f"{name}-rest", family, weight, "U+A0-FF,U+2000-206F,U+3000-303F,U+AC00-D7A3")
        chars = build(path, axes, used if "display" not in name else LATIN, family, weight, OUT / f"{name}.woff2")
        url = face(name, family, weight, ranges(chars))
        if name in PRELOAD:
            preload.append(f'<link rel="preload" href="{url}" as="font" type="font/woff2" crossorigin>')

    html = "\n".join([*preload, "<style>", *faces, "</style>"]) + "\n"
    (ROOT / "_includes" / "fonts.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
