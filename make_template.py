# -*- coding: utf-8 -*-
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

FONT_NAME = "Arial"
HEADER_FILL = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
HEADER_FONT = Font(name=FONT_NAME, bold=True, color="FFFFFF", size=11)
EXAMPLE_FILL = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
INPUT_FILL = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
NOTE_FONT = Font(name=FONT_NAME, italic=True, color="808080", size=10)
TITLE_FONT = Font(name=FONT_NAME, bold=True, size=14)
SUBTITLE_FONT = Font(name=FONT_NAME, bold=True, size=12, color="4472C4")
BODY_FONT = Font(name=FONT_NAME, size=11)
THIN = Side(style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

# ---------------- 사용법 sheet ----------------
ws0 = wb.active
ws0.title = "사용법"
ws0.sheet_view.showGridLines = False
ws0.column_dimensions["A"].width = 95

lines = [
    ("교우관계 시각화 프로그램 - 입력 양식 사용법", TITLE_FONT),
    ("", BODY_FONT),
    ("1. '관계입력' 시트에 회차(조사 시기), 학생 이름, 그 학생이 선택한 친구 이름을 입력하세요.", BODY_FONT),
    ("   - 회차 열: 언제 조사했는지 (예: 1회차, 2회차 ... 또는 2026-03, 2026-06 처럼 날짜)", BODY_FONT),
    ("     같은 조사 시기에 속한 행은 회차 이름을 정확히 동일하게 입력해야 같은 회차로 인식됩니다.", BODY_FONT),
    ("     한 학기에 한 번만 조사한다면 회차를 전부 '1회차'로 동일하게 입력하면 됩니다.", BODY_FONT),
    ("   - 학생 열: 설문에 응답한 학생 본인의 이름", BODY_FONT),
    ("   - 선택1~선택5 열: 그 학생이 선택한 친구 이름 (최대 5명, 적게 선택했으면 빈칸으로 두세요)", BODY_FONT),
    ("   - 노란색으로 표시된 2~3행은 작성 예시이며, 실제 데이터를 입력할 때는 4행부터 사용하세요.", BODY_FONT),
    ("   - 학생 이름은 웹페이지에서 자동으로 인식되므로, 선택 칸에는 학생 열에 실제로 존재하는", BODY_FONT),
    ("     이름과 정확히 같은 철자로 입력해야 합니다. (예: '김민준'과 '김 민준'은 다른 사람으로 인식됩니다)", BODY_FONT),
    ("   - 설문에 참여했지만 아무도 선택하지 않은 학생도 '학생' 열에는 반드시 이름을 적어주세요.", BODY_FONT),
    ("     (그래야 그 학생도 점으로 표시되고, 소외 여부를 확인할 수 있습니다)", BODY_FONT),
    ("   - 여러 회차(월별 등)를 조사하면, 같은 학생이라도 회차마다 한 행씩 반복해서 입력하세요.", BODY_FONT),
    ("     그래야 웹페이지에서 회차별 변화를 비교해 보여줄 수 있습니다.", BODY_FONT),
    ("", BODY_FONT),
    ("2. 입력을 마친 뒤 이 파일을 저장하세요. (파일 형식은 .xlsx 그대로 유지)", BODY_FONT),
    ("", BODY_FONT),
    ("3. 같은 폴더에 있는 '교우관계_시각화.html' 파일을 더블클릭해서 브라우저로 엽니다.", BODY_FONT),
    ("", BODY_FONT),
    ("4. 웹페이지에서 '파일 선택' 버튼을 눌러 이 xlsx 파일을 불러오면 회차별 관계망이 그려집니다.", BODY_FONT),
    ("", BODY_FONT),
    ("화면에 표시되는 방식", SUBTITLE_FONT),
    ("- 점 크기: 그 학생을 선택한 친구가 많을수록 점이 커집니다.", BODY_FONT),
    ("- 점 색: 선택받은 횟수(인기도)에 따라 옅은 색에서 진한 색으로 표시됩니다.", BODY_FONT),
    ("- 은은한 배경 덩어리: 서로 연결된 친구 무리(하위 그룹)를 자동으로 묶어 보여줍니다.", BODY_FONT),
    ("- 초록색 선: 서로를 선택한 관계 (상호 선택) / 회색 화살표: 한쪽만 선택한 관계", BODY_FONT),
    ("- 빨간 점선 테두리: 연속된 회차에서 계속 선택을 받지 못한 학생 (관심이 필요할 수 있음)", BODY_FONT),
    ("- 점을 클릭하면: 그 학생의 관계, 이전 회차 대비 변화, 시간에 따른 추이가 오른쪽에 표시됩니다.", BODY_FONT),
    ("- 점을 마우스로 드래그하면 나머지 점들이 자석처럼 함께 반응하며 움직입니다.", BODY_FONT),
    ("- 하단 회차 탭 또는 재생 버튼으로 회차 간 변화를 애니메이션으로 볼 수 있습니다.", BODY_FONT),
    ("", BODY_FONT),
    ("설문 문항 관련 안내는 '설문문항_참고' 시트를 확인하세요.", SUBTITLE_FONT),
]
r = 1
for text, font in lines:
    cell = ws0.cell(row=r, column=1, value=text)
    cell.font = font
    r += 1

# ---------------- 관계입력 sheet ----------------
ws = wb.create_sheet("관계입력")
ws.sheet_view.showGridLines = False

headers = ["회차", "학생", "선택1", "선택2", "선택3", "선택4", "선택5"]
for c, h in enumerate(headers, start=1):
    cell = ws.cell(row=1, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = BORDER
    ws.column_dimensions[get_column_letter(c)].width = 14

# Example rows (row 2-3) across two rounds - clearly marked
examples = [
    ["1회차(예시)", "김민준(예시)", "이서연", "박도윤", "최지우", "", ""],
    ["2회차(예시)", "김민준(예시)", "이서연", "최지우", "", "", ""],
]
for i, ex in enumerate(examples):
    row = 2 + i
    for c, v in enumerate(ex, start=1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.font = BODY_FONT
        cell.fill = EXAMPLE_FILL
        cell.border = BORDER
        cell.alignment = Alignment(horizontal="center")

note = ws.cell(row=2, column=8, value="← 작성 예시입니다. 같은 학생이 회차마다 한 행씩 반복됩니다. 실제 입력은 4행부터 시작하세요.")
note.font = NOTE_FONT

# Blank editable rows 4-93 (~ 30 students x 3 rounds)
for row in range(4, 94):
    for c in range(1, 8):
        cell = ws.cell(row=row, column=c)
        cell.fill = INPUT_FILL
        cell.border = BORDER

ws.freeze_panes = "A2"

# ---------------- 설문문항_참고 sheet ----------------
ws2 = wb.create_sheet("설문문항_참고")
ws2.sheet_view.showGridLines = False
ws2.column_dimensions["A"].width = 6
ws2.column_dimensions["B"].width = 95

ref_lines = [
    ("교우관계 설문 문항 설계 참고", TITLE_FONT),
    ("", BODY_FONT),
    ("1. 부정적 질문(예: '싫어하는 친구는?')은 사용하지 않는 것을 권장합니다.", SUBTITLE_FONT),
    ("   부정 지명이 아동에게 실제로 해로운지에 대해서는 연구자들 사이에서도 논쟁이 있지만,", BODY_FONT),
    ("   교실 현장에서는 아동의 자기인식·또래관계에 미칠 영향을 예방적으로 고려해", BODY_FONT),
    ("   긍정 지명 방식(누구와 하고 싶다)만 사용하는 것이 일반적으로 권장됩니다.", BODY_FONT),
    ("", BODY_FONT),
    ("2. 문항은 구체적인 활동과 연결된 '교육적' 맥락으로 작성하세요.", SUBTITLE_FONT),
    ("   추상적인 '가장 친한 친구는?' 보다, 실제 학급 활동과 연결하면 아동이 답하기 쉽고", BODY_FONT),
    ("   교사도 더 실질적인 정보를 얻을 수 있습니다.", BODY_FONT),
    ("", BODY_FONT),
    ("   예시 문항", SUBTITLE_FONT),
    ("   - 모둠 활동을 함께 하고 싶은 친구는 누구인가요? (최대 3명)", BODY_FONT),
    ("   - 짝이 된다면 함께 앉고 싶은 친구는 누구인가요? (최대 3명)", BODY_FONT),
    ("   - 고민이 있을 때 이야기하고 싶은 친구는 누구인가요? (최대 3명)", BODY_FONT),
    ("   - 쉬는 시간에 함께 놀고 싶은 친구는 누구인가요? (최대 3명)", BODY_FONT),
    ("   - 체험학습(현장학습)에서 같은 조가 되고 싶은 친구는 누구인가요? (최대 3명)", BODY_FONT),
    ("", BODY_FONT),
    ("3. 지명 인원 수는 '무제한'보다 '제한된 수(고정 지명법)'를 권장합니다.", SUBTITLE_FONT),
    ("   학급 규모와 관계없이 3~5명 정도로 제한하는 방식이 선행 연구에서 흔히 사용됩니다", BODY_FONT),
    ("   (예: Marion et al., 2013, Frontiers in Psychology 연구는 3명 지명 제한을 사용).", BODY_FONT),
    ("   반대로 인원 제한 없이 모두 적게 하는 '무제한 지명법'은 통계적으로는 더 정교한 비교가", BODY_FONT),
    ("   가능하다는 방법론적 논의도 있지만(Cillessen, 2017), 초등학교 학급에서는 다음과 같은", BODY_FONT),
    ("   이유로 제한된 지명 수를 추천합니다.", BODY_FONT),
    ("   - 인원 제한이 없으면 인기 있는 소수에게 표가 쏠려 변별력이 떨어질 수 있습니다.", BODY_FONT),
    ("   - '몇 명을 적어야 하나' 고민하다 무작정 많이 적는 사회적 바람직성 편향을 줄여줍니다.", BODY_FONT),
    ("   - 회차마다 같은 기준(예: 항상 3명)으로 비교해야 '변화'를 공정하게 해석할 수 있습니다.", BODY_FONT),
    ("   따라서 이 양식은 '선택1~선택5'로 최대 5칸을 제공하되, 실제 조사 문항에서는", BODY_FONT),
    ("   3~5명으로 명확히 인원을 제한해 안내하는 것을 권장합니다.", BODY_FONT),
    ("", BODY_FONT),
    ("4. 결과 활용 시 유의사항", SUBTITLE_FONT),
    ("   - 결과는 교사의 관찰용 참고자료이며, 특정 학생에게 낙인을 주지 않도록 개별적으로만", BODY_FONT),
    ("     확인하고 학생·보호자에게 순위나 점수 형태로 공개하지 않는 것이 좋습니다.", BODY_FONT),
    ("   - 소외 표시는 '문제'가 아니라 '관찰과 지원이 필요할 수 있다'는 신호로 해석하세요.", BODY_FONT),
    ("   - 한 회차만으로 단정하지 말고, 2회 이상 연속된 흐름으로 판단하는 것이 안전합니다.", BODY_FONT),
    ("", BODY_FONT),
    ("참고한 자료", SUBTITLE_FONT),
    ("   - Sociometric status (Wikipedia) - 사회성 측정 지위 분류(인기아/거부아/무시아/논란아/평균아)", BODY_FONT),
    ("   - Marion, D. et al. (2017). Frontiers in Psychology, 8:1836 - 3명 고정 지명법 사용 사례", BODY_FONT),
    ("   - Cillessen, A.H.N. (2017). Methodological Choices in Peer Nomination Research.", BODY_FONT),
    ("     New Directions for Child and Adolescent Development - 지명 방식(고정/무제한)에 대한 논의", BODY_FONT),
]
r = 1
for text, font in ref_lines:
    cell = ws2.cell(row=r, column=2, value=text)
    cell.font = font
    cell.alignment = Alignment(wrap_text=False, vertical="top")
    r += 1

wb.save("out/학생명단_관계입력.xlsx")
print("saved")
