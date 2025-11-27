import os

def typing_game(request):
    mode = request.GET.get("mode", "word")

    # モードごとにCSVファイルを切り替え
    if mode == "python":
        csv_file = "game/csv/python.csv"
    elif mode == "pip":
        csv_file = "game/csv/pip.csv"
    elif mode == "random":
        csv_file = "game/csv/word.csv"   # ← word.csv が無い場合はエラーになる
    else:
        csv_file = f"game/csv/{mode}.csv"

    questions = []

    # ファイル存在チェックを追加
    if os.path.exists(csv_file):
        with open(csv_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) < 2:  # 空行や列不足をスキップ
                    continue
                # テンプレート側は文字列比較しているので日本語だけ渡す
                questions.append(row[0])
    else:
        # ファイルが無い場合はダミー問題を返す
        questions = ["問題ファイルが存在しません"]

    # 複数問ランダム並べ替え
    random.shuffle(questions)

    return render(request, "typing.html", {
        "questions": json.dumps(questions, ensure_ascii=False),
        "mode": mode
    })