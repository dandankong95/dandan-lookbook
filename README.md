# 단단룩 룩북 쇼룸 · dandan-lookbook

LUNEMOA 루네모아 마플샵 굿즈와 단단룩(@atelier.dalbit) 겨울 꾸안꾸 코디를 한 페이지에 모은 룩북 쇼룸입니다.

- 굿즈: 마플샵 `LUNEMOA 루네모아` 실제 상품 28종 (2026-12-08 확인 기준 상품명·가격·이미지)
- 필터: 전체 / 모찌 굿즈 / 겨울·데일리 룩북
- 룩북: 단단룩 인스타그램에 올린 겨울 코디 4편 (캡션 문장 그대로)
- 하단 연결: `dandan-showroom` · `dandan-pick` · `dandan-tarot` · 마플샵 · @atelier.dalbit

## 구조

| 파일 | 설명 |
|---|---|
| `index.html` | 배포 페이지 (build.py가 생성) |
| `build.py` | 페이지 생성 스크립트 |
| `products.py` | 마플샵 상품 목록 (상품ID·상품명·가격·분류·이미지) |
| `make_assets.py` | `og.png` · `apple-touch-icon.png` 생성 |
| `assets/p/*.webp` | 상품 이미지 (마플샵 원본) |

## 수정 방법

```bash
python3 build.py && python3 make_assets.py   # index.html, og.png 재생성
git add -A && git commit -m "..." && git push origin main
```

상품을 추가·수정하려면 `products.py`의 `PRODUCTS`를 고치고 `python3 build.py`를 다시 실행합니다.
가격·상품명은 마플샵 상품 페이지에서 확인한 값만 넣습니다.

배포: https://dandankong95.github.io/dandan-lookbook/
