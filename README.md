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

## 그 밖에

- 이메일, 포스타입, X 주소: `_config.yml`
- 출판사 소개 문구: `index.html`
- 로고 크기: `assets/style.css`의 `.logo`
