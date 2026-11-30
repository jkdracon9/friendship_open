# -*- coding: utf-8 -*-
# Reproduces the user's exact scenario: 8 students meant to be "1회차" but
# Excel's fill handle auto-incremented the round label per row.
import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "관계입력"
ws.append(["회차","학생","선택1","선택2","선택3","선택4","선택5"])
ws.append(["1회차(예시)","김민준(예시)","이서연","박도윤","최지우","",""])
names = ["철수","영희","민수","지훈","수아","나윤","도현","은지"]
for i, name in enumerate(names):
    ws.append([f"{i+1}회차", name, names[(i+1)%8], "", "", "", ""])
wb.save("./out/test_autofill_bug.xlsx")
print("ok")
