"""Warm-up speaking prompts dealt by the home page's HTMX widget."""

from django.utils.translation import gettext_lazy as _

PROMPTS = [
    {
        "id": 1,
        "kind": _("Warm-up"),
        "text": ("Describe your morning as if it were a nature documentary."),
        "tip": ("Narrate it in the present simple: “The human rises. She ignores the alarm. Again.”"),
    },
    {
        "id": 2,
        "kind": _("Everyday"),
        "text": ("Order a coffee, but the café has run out of everything except one mysterious drink. Go."),
        "tip": ("Buy yourself time with “Could I get…” and “What exactly is in…?”"),
    },
    {
        "id": 3,
        "kind": _("Opinion"),
        "text": ("Tell a friend why they should watch your favorite film, without spoilers."),
        "tip": ("Use “It’s the kind of film that…” when the perfect word won’t come."),
    },
    {
        "id": 4,
        "kind": _("Interview"),
        "text": ("Pitch yourself for your dream job in three sentences. No modesty, no bragging."),
        "tip": ("Start with “I’m someone who…” and keep each sentence short enough to breathe."),
    },
    {
        "id": 5,
        "kind": _("Storytelling"),
        "text": ("Something went gloriously wrong today. Tell the story in the past tense."),
        "tip": ("Link events with “then”, “so” and “suddenly”. Flow matters more than perfect grammar."),
    },
    {
        "id": 6,
        "kind": _("Hot take"),
        "text": ("Argue for or against pineapple on pizza. Thirty seconds. No mercy."),
        "tip": ("Sound balanced before you strike: “On the one hand… That said…”"),
    },
    {
        "id": 7,
        "kind": _("Explain it"),
        "text": ("Explain what you do all day to a very curious eight-year-old."),
        "tip": ("Swap jargon for comparisons: “It’s a bit like…”"),
    },
    {
        "id": 8,
        "kind": _("Everyday"),
        "text": ("Leave a voicemail for a friend cancelling plans, kindly."),
        "tip": ("Soften the blow with “I feel awful, but…” and offer a new plan."),
    },
    {
        "id": 9,
        "kind": _("Big idea"),
        "text": ("What’s one small thing everyone should try once? Convince us in four sentences."),
        "tip": ("Give your reason first, then an example: “It sounds silly, but…”"),
    },
    {
        "id": 10,
        "kind": _("Memory"),
        "text": ("Describe a meal you still think about, in as much detail as you can manage."),
        "tip": ("Reach for senses, not fancy words: how it looked, smelled, sounded, tasted."),
    },
]
