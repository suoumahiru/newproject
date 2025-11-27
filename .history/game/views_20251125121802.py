import json
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic.edit import FormView
from django.core.mail import EmailMessage
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login as auth_login, logout

from .utils import load_questions_from_csv
from .forms import ContactForm
from .models import Score

def mode_select(request):
    return render(request, "mode_select.html")

def typing_game(request):
    mode = request.GET.get("mode", "word")
    filename = f"{mode}.csv"
    questions = load_questions_from_csv(filename)
    return render(request, "typing.html", {
        "questions": json.dumps(questions, ensure_ascii=False),
        "mode": mode
    })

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
            from_email='admin@example.com',
            to=['admin@example.com'],
        )
        email_message.send()
        messages.success(self.request, 'お問い合わせが送信されました。')
        return super().form_valid(form)

def signup(request):
    return render(request, "signup.html")

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect("profile")
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("login")

@login_required
def profile(request):
    scores = Score.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "profile.html", {"scores": scores})