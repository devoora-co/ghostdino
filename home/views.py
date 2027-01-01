import secrets

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.translation import get_language_from_request, gettext
from django.views.decorators.http import require_GET, require_http_methods

from .forms import ContactForm
from .prompts import PROMPTS


def _pick_prompt(exclude: str = "") -> dict:
    choices = [p for p in PROMPTS if str(p["id"]) != exclude] or PROMPTS
    return secrets.choice(choices)


def root(request):
    language = get_language_from_request(request)
    if language not in dict(settings.LANGUAGES):
        language = settings.LANGUAGE_CODE
    return redirect(f"/{language}/")


def home(request):
    return render(
        request,
        "home/index.html",
        {"prompt": _pick_prompt(), "prompt_count": len(PROMPTS)},
    )


@require_GET
def about(request):
    return render(request, "home/about.html")


@login_required
def panel(request):
    return render(request, "home/panel.html")


@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                gettext("Thanks! Your message is with us. We’ll reply by email."),
            )
            return redirect("home:contact")
    else:
        form = ContactForm()
    return render(request, "home/contact.html", {"form": form})


@require_GET
def prompt(request):
    return render(
        request,
        "home/partials/prompt_card.html",
        {"prompt": _pick_prompt(request.GET.get("not", "")), "prompt_count": len(PROMPTS)},
    )
