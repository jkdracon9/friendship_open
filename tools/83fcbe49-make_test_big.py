# -*- coding: utf-8 -*-
import openpyxl, random
random.seed(7)
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "관계입력"
ws.append(["회차","학생","선택1","선택2","선택3","선택4","선택5"])
ws.append(["1회차(예시)","김민준(예시)","이서연","박도윤","최지우","",""])

names = ["가영","나윤","다현","도현","라온","마루","바다","사랑","아름","자유",
         "차은","카일","타주","파랑","하늘","은지","수아","지훈","영희","철수"]

# create skewed popularity: a few popular kids get lots of picks, some get none
weights = [5,1,2,1,1,3,1,1,2,1,1,1,8,1,4,1,0,6,7,9]  # 수아, weight 0 -> isolated

for name, w in zip(names, weights):
    pool = [n for n in names if n != name]
    k = random.choice([2,3])
    # bias selection toward popular targets using weights
    chosen = []
    tries = 0
    while len(chosen) < k and tries < 30:
        tries += 1
        cand = random.choices(names, weights=weights, k=1)[0]
        if cand != name and cand not in chosen:
            chosen.append(cand)
    row = ["1회차", name] + chosen + [""]*(5-len(chosen))
    ws.append(row)

wb.save("./out/test_big.xlsx")
print("ok")
