from django.test import SimpleTestCase
from django.urls import reverse

from .prompts import PROMPTS


class PromptDataTests(SimpleTestCase):
    def test_prompt_ids_are_unique_and_fields_are_filled(self):
        ids = [prompt["id"] for prompt in PROMPTS]
        self.assertEqual(len(ids), len(set(ids)))
        for prompt in PROMPTS:
            for field in ("id", "kind", "text", "tip"):
                self.assertTrue(str(prompt[field]).strip(), f"Prompt {prompt['id']} has an empty {field}")


class HomePageTests(SimpleTestCase):
    def test_home_renders_page_with_initial_prompt(self):
        response = self.client.get(reverse("home:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home/index.html")
        self.assertTemplateUsed(response, "home/partials/prompt_card.html")
        self.assertContains(response, 'id="prompt-card"')
        self.assertContains(response, "Say it out loud.")
        self.assertContains(response, 'hx-get="/prompt/"')

    def test_prompt_fragment_excludes_the_current_prompt(self):
        for current in PROMPTS:
            response = self.client.get(reverse("home:prompt"), {"not": current["id"]})
            self.assertEqual(response.status_code, 200)
            self.assertTemplateUsed(response, "home/partials/prompt_card.html")
            self.assertTemplateNotUsed(response, "home/index.html")
            self.assertContains(response, "prompt-enter")
            self.assertNotContains(response, f'data-prompt-id="{current["id"]}"')

    def test_unknown_exclusion_still_returns_a_prompt(self):
        response = self.client.get(reverse("home:prompt"), {"not": "not-a-prompt"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "data-prompt-id=")

    def test_prompt_endpoint_only_accepts_get(self):
        response = self.client.post(reverse("home:prompt"))
        self.assertEqual(response.status_code, 405)
