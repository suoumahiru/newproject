import os
import csv
import json
import random
from django.shortcuts import render
from django.conf import settings

def typing_game(request):
    mode = request.GET.get("mode", "word")

    if mode == "python":
        filename = "python.csv"
    elif mode == "pip":
        filename = "pip.csv"
    elif mode == "random":
        filename = "random.csv"
    elif mode == "word":   
        filename = "word.csv"

    else:
        filename = f"{mode}.csv"

    csv_file = os.path.join(settings.BASE_DIR, "game", "csv", filename)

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