import json
import random
import pykakasi
import csv

from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic.edit import FormView
from django.core.mail import EmailMessage
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import authenticate, login as auth_login, logout

from .utils import load_questions_from_csv
from .forms import ContactForm, ProfileForm
from .models import Score, Profile

# pykakasi 初期化
kakasi = pykakasi.kakasi()

def jp_to_romaji(text):
    result = kakasi.convert(text)
    return "".join([item['romaji'] for item in result])

# タイピングゲーム（python / pip / random / word）
def typing_game(request):
    mode = request.GET.get("mode", "word")

    # モードごとにCSVファイルを切り替え
    if mode == "python":
        csv_file = "game/csv/python.csv"
    elif mode == "pip":
        csv_file = "game/csv/pip.csv"
    elif mode == "random":
        csv_file = "game/csv/word.csv"
    else:
        csv_file = f"game/csv/{mode}.csv"

    # CSV読み込み
    questions = []
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:  # 空行や列不足をスキップ
                continue
            questions.append({"jp": row[0], "romaji": row[1]})

    # 個別ランダム出題（1問だけ選ぶ）
    if questions:
        question = random.choice(questions)
    else:
        question = {"jp": "問題がありません", "romaji": ""}

    return render(request, "typing.html", {
        "question": json.dumps(question, ensure_ascii=False),
        "mode": mode
    })

# 寿司打方式（ローマ字）
@login_required
def typing_game_romaji(request):
    mode = request.GET.get("mode", "word")
    filename = f"{mode}.csv"
    questions = load_questions_from_csv(filename)

    # 1問ランダム選択
    jp = random.choice(questions)
    romaji = jp_to_romaji(jp)

    return render(request, "typing_romaji.html", {
        "jp": jp,
        "romaji": romaji,
        "mode": mode
    })

# モード選択
def mode_select(request):
    return render(request, "mode_select.html")

# 制限時間あり（複数問ランダム）
@login_required
def typing_game_timer(request):
    mode = request.GET.get("mode", "word")
    filename = f"{mode}.csv"
    questions = load_questions_from_csv(filename)

    random.shuffle(questions)

    return render(request, "typing_timer.html", {
        "questions": json.dumps(questions, ensure_ascii=False),
        "mode": mode,
        "time_limit": 60  # 制限時間（秒）
    })

# 結果画面
@login_required
def result(request):
    if request.method == 'POST':
        score = int(request.POST.get("score", 0))
        correct = int(request.POST.get("correct", 0))
        rate = float(request.POST.get("rate", 0))
        mode = request.POST.get("mode", "word")
        Score.objects.create(
            user=request.user,
            score=score,
            correct=correct,
            rate=rate,
            mode=mode
        )
    username = request.GET.get("username", request.user.username if request.user.is_authenticated else "ゲスト")
    mode = request.GET.get("mode", "word")
    score = request.GET.get("score", 0)
    correct = request.GET.get("correct", 0)
    rate = request.GET.get("rate", 0)
    return render(request, "result.html", {
        "username": username,
        "mode": mode,
        "score": score,
        "correct": correct,
        "rate": rate
    })

# お問い合わせ
class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('game:contact')

    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']
        subject = f'お問い合わせ: {title}'
        body = (
            f'送信者名: {name}\n'
            f'メールアドレス: {email}\n'
            f'タイトル: {title}\n'
            f'メッセージ:\n{message}'
        )
        email_message = EmailMessage(
            subject=subject,
            body=body,
            from_email='pythontyping0312@gmail.com',
            to=[email],
        )
        email_message.send()
        messages.success(self.request, 'お問い合わせが送信されました。')
        return super().form_valid(form)

# サインアップ
def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("game:profile")
    else:
        form = UserCreationForm()
    return render(request, "signup.html", {"form": form})

# ログイン
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect("game:profile")
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

# ログアウト
def logout_view(request):
    logout(request)
    return redirect("game:login")

# プロフィール
@login_required
def profile(request):
    scores = Score.objects.filter(user=request.user).order_by("-created_at")
    best_score = Score.objects.filter(user=request.user).order_by("-score").first()
    best_scores_by_mode = {}
    modes = Score.objects.filter(user=request.user).values_list("mode", flat=True).distinct()
    for m in modes:
        best = Score.objects.filter(user=request.user, mode=m).order_by("-score").first()
        best_scores_by_mode[m] = best.score if best else None
    return render(request, "profile.html", {
        "scores": scores,
        "best_score": best_score.score if best_score else None,
        "best_scores_by_mode": best_scores_by_mode
    })

# アイコン編集
@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("game:profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "edit_profile.html", {"form": form})