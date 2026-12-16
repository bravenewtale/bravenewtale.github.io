# 멋진동화 홈페이지

https://bravenewtale.github.io

`main`에 올리면 1~2분 뒤 사이트에 반영됩니다.

## 작품 추가

1. 표지를 가로 840px, 세로 1200px WebP로 줄여 `assets/covers/`에 올립니다. 원본 PNG나 JPG를 그대로 올리면 페이지가 느려집니다.

   ```sh
   cwebp -q 84 -m 6 -sharp_yuv -resize 840 1200 원본표지.png -o assets/covers/작품.webp
   ```

2. `_books/`에 파일을 하나 만듭니다. `hondam.md`를 복사해 고치는 편이 쉽습니다.

```yaml
---
title: 작품명
volumes: 전 2권
released: 2026-12-14
cover: 표지파일.webp
links:
  리디: https://...
  포스타입: https://...
---
짧은 소개글. 문단은 빈 줄로 나눕니다.
```

작품은 `released`가 늦은 순서로 나옵니다.

## 판매처 링크

- 주소를 적은 판매처만 화면에 나옵니다. 비워 두면 보이지 않습니다.
- 줄을 추가하거나 지워도 됩니다. 적은 순서대로 나옵니다.
- 카카오페이지와 리디는 앱에서 바로 열리도록 앱의 공유 링크(`link-page.kakao.com`, `link.ridi.com`)를 씁니다.

## 글꼴

글꼴은 `assets/fonts/`에 직접 올려 씁니다. 사이트에 쓰인 글자만 담은 작은 파일과, 나머지 한글을 담은 `-rest` 파일이 있습니다. `-rest`는 작은 파일에 없는 글자가 화면에 있을 때만 받습니다.

글을 고쳐 커밋하면 글꼴을 자동으로 다시 만들어 같은 커밋에 넣습니다. 레포를 새로 받았을 때는 한 번만 준비합니다.

```sh
python3 -m venv tools/.venv
tools/.venv/bin/pip install fonttools==4.60.1 brotli
git config core.hooksPath .githooks
```

GitHub 웹에서 고치면 자동으로 만들지 않습니다. 그래도 새 글자는 `-rest`에서 나오므로 글꼴은 깨지지 않고, 다음에 로컬에서 글을 고쳐 커밋할 때 다시 맞춰집니다. 바로 맞추려면 `tools/.venv/bin/python tools/fonts.py`를 실행하고 커밋합니다.

원본은 IBM Plex Sans KR, Noto Serif KR, Noto Serif Display이고 모두 SIL Open Font License입니다. 라이선스 전문은 `assets/fonts/`에 있으며 지우면 안 됩니다. 잘라낸 글꼴에는 예약된 이름(Plex)을 쓸 수 없어 BNT로 이름을 바꿨습니다.

## 그 밖에

- 이메일, 포스타입, X 주소: `_config.yml`
- 출판사 소개 문구: `index.html`
- 로고 크기: `assets/style.css`의 `.logo`
