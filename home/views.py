import secrets

from django.shortcuts import render
from django.views.decorators.http import require_GET

from .prompts import PROMPTS


def _pick_prompt(exclude: str = "") -> dict:
    choices = [p for p in PROMPTS if str(p["id"]) != exclude] or PROMPTS
    return secrets.choice(choices)


def home(request):
    return render(
        request,
        "home/index.html",
        {"prompt": _pick_prompt(), "prompt_count": len(PROMPTS)},
    )


@require_GET
def prompt(request):
    return render(
        request,
        "home/partials/prompt_card.html",
        {"prompt": _pick_prompt(request.GET.get("not", "")), "prompt_count": len(PROMPTS)},
    )
