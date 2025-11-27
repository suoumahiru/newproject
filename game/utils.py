import csv
import os
from django.conf import settings

def load_questions_from_csv(filename):
    csv_path = os.path.join(settings.BASE_DIR, 'game', filename)
    questions = []
    try:
        with open(csv_path, encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            for row in reader:
                if row and row[0].strip():
                    questions.append(row[0].strip())
    except Exception as e:
        print(f"CSV読み込みエラー: {e}")
    return questions