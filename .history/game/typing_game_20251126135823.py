import os
import csv
import json
import random
from django.shortcuts import render

def typing_game(request):
    mode = request.GET.get("mode", "word")

    if mode == "python":
        csv_file = "game/csv/python.csv"
    elif mode == "pip":
        csv_file = "game/csv/pip.csv"
    elif mode == "random":
        csv_file = "game/csv/rondom.csv"
    else:
        csv_file = f"game/csv/{mode}.csv"

    questions = []
    if os.path.exists(csv_file):
        with open(csv_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) < 2:
                    continue
                questions.append(row[0])
    else:
        questions = ["問題ファイルが存在しません"]

    random.shuffle(questions)

    return render(request, "typing.html", {
        "questions": json.dumps(questions, ensure_ascii=False),
        "mode": mode
    })