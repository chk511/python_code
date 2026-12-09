score = total = person = 0
while True:
    score = int(input(f"請輸入第 {person + 1} 位學生的成績（輸入 -1 結束）："))
    if score == -1:
        break
    total += score
    person += 1

if person > 0:
    average = total / person
    print(f"總成績：{total} 分，平均成績：{average:.2f}")
else:
    print("未輸入任何成績。")
