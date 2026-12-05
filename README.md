# 교우관계 시각화

설문(엑셀/구글시트) 기반 교우관계를 시각화하는 오프라인 단일 HTML 프로그램.

- `app.html` : 메인 소스 (`__SHEETJS_PLACEHOLDER__`, `__TEMPLATE_XLSX_BASE64__` 자리표시자 포함)
- `make_template.py` : 엑셀 양식 생성 (openpyxl) -> `out/학생명단_관계입력.xlsx`
- `build.py` : 양식 생성 + 라이브러리/양식 주입 -> `out/교우관계_시각화.html`
- `tests/`, `tools/` : Playwright 테스트, 테스트 데이터 생성 스크립트
- `설문지/교우관계_설문지_인쇄용_학생용.pdf` : 학생용 인쇄 설문지 ("친구 상장 투표", 6문항 × 최대 3명)

## 바로 사용
- 웹: https://jkdracon9.github.io/friendship_open/
- 설문지 PDF를 인쇄해 응답을 받은 뒤, `out/학생명단_관계입력.xlsx` 양식에 입력하고 프로그램에서 불러오세요.

## 빌드
```
npm install        # xlsx@0.18.5
pip install openpyxl playwright
python3 build.py
```
테스트는 `python3 tests/test_template_download.py` 등 (빌드 후 실행).
