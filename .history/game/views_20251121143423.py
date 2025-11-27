import json
from django.shortcuts import render
from .utils import load_questions_from_csv
from django.views.generic.edit import FormView
from django.core.mail import EmailMessage
from django.contrib import messages
from django.urls import reverse_lazy
from .forms import ContactForm
from .models import Score
from django.contrib.auth.decorators import login_required

class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact')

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
            from_email='admin@example.com',  # settings.DEFAULT_FROM_EMAILでもOK
            to=['admin@example.com'],
        )
        email_message.send()

        messages.success(self.request, 'お問い合わせが送信されました。')
        return super().form_valid(form)

# モード選択画面
def mode_select(request):
    return render(request, "mode_select.html")

# タイピングゲーム画面
def typing_game(request):
    mode = request.GET.get("mode", "word")  # デフォルトは word.csv
    filename = f"{mode}.csv"
    questions = load_questions_from_csv(filename)
    return render(request, "typing.html", {
        "questions": json.dumps(questions, ensure_ascii=False),
        "mode": mode
    })

    if request.method == 'POST':
        score = int(request.POST.get("score", 0))
        correct = int(request.POST.get("correct", 0))
        rate = float(request.POST.get("rate", 0))
        mode = request.POST.get("mode", "word")

        # スコア保存
        Score.objects.create(
            user=request.user,
            value=score,
            correct=correct,
            rate=rate,
            mode=mode
        )


    # GETで表示
    username = request.GET.get("username", request.user.username if request.user.is_authenticated else "ゲスト")
    mode = request.GET.get("mode", "word")
    score = request.GET.get("score", 0)
    correct = request.GET.get("correct", 0)
    rate = request.GET.get("rate", 0)


@login_required
def result(request):
    if request.method == 'POST':
        score = int(request.POST.get("score", 0))
        correct = int(request.POST.get("correct", 0))
        rate = float(request.POST.get("rate", 0))
        mode = request.POST.get("mode", "word")

        Score.objects.create(
            user=request.user,
            value=score,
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



