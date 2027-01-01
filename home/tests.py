from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.urls import reverse
from django.utils import translation

from .models import ContactMessage
from .prompts import PROMPTS


class PromptDataTests(SimpleTestCase):
    def test_prompt_ids_are_unique_and_fields_are_filled(self):
        ids = [prompt["id"] for prompt in PROMPTS]
        self.assertEqual(len(ids), len(set(ids)))
        for prompt in PROMPTS:
            for field in ("id", "kind", "text", "tip"):
                self.assertTrue(str(prompt[field]).strip(), f"Prompt {prompt['id']} has an empty {field}")


class HomePageTests(SimpleTestCase):
    def test_home_renders_header_hero_and_footer_only(self):
        response = self.client.get(reverse("home:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home/index.html")
        self.assertTemplateNotUsed(response, "home/partials/prompt_card.html")
        self.assertContains(response, 'class="hero-wordmark"')
        self.assertContains(response, 'id="thought-cloud"')
        self.assertContains(response, "Say it out loud.")
        self.assertContains(response, "انگلیسی، این بار با طعم ماجراجویی!")
        self.assertContains(response, "<footer")
        for removed in ('id="idea"', 'id="how"', 'id="practice"', 'id="prompt-card"'):
            self.assertNotContains(response, removed)

    def test_home_header_cta_links_to_login(self):
        response = self.client.get(reverse("home:home"))
        self.assertContains(response, f'href="{reverse("home:login")}"')
        self.assertContains(response, "Try a warm-up")

    def test_header_navigation_links_home_about_and_contact(self):
        for route in ("home:home", "home:about", "home:contact", "home:login"):
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'aria-label="Primary navigation"')
                self.assertContains(response, f'href="{reverse("home:home")}"')
                self.assertContains(response, f'href="{reverse("home:about")}"')
                self.assertContains(response, f'href="{reverse("home:contact")}"')
                self.assertContains(response, ">Home<")
                self.assertContains(response, ">About us<")
                self.assertContains(response, ">Call us<")

    def test_persian_header_navigation_is_translated(self):
        response = self.client.get("/fa/about/")
        self.assertContains(response, 'aria-label="ناوبری اصلی"')
        self.assertContains(response, ">خانه<")
        self.assertContains(response, ">درباره ما<")
        self.assertContains(response, ">تماس با ما<")
        self.assertContains(response, 'aria-current="page"')

    def test_root_redirects_by_language(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/en/")

    def test_persian_home_renders_rtl_translated_page(self):
        response = self.client.get("/fa/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<html lang="fa" dir="rtl">')
        self.assertContains(response, "بلند بگو.")
        self.assertContains(response, "انگلیسی، این بار با طعم ماجراجویی!")
        self.assertNotContains(response, 'id="prompt-card"')

    def test_persian_prompt_fragment_excludes_current_prompt(self):
        response = self.client.get("/fa/prompt/", {"not": 1})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "تمرین")
        self.assertNotContains(response, 'data-prompt-id="1"')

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


class LoginPageTests(TestCase):
    password = "warm-seat-123"

    def setUp(self):
        # The test client keeps the language activated by the last request,
        # so reset it before each test and clean up afterwards.
        translation.activate("en")
        self.addCleanup(translation.deactivate_all)
        self.user = get_user_model().objects.create_user(
            username="dino-fan",
            email="Dino.Fan@Example.com",
            password=self.password,
        )

    def test_login_page_renders_form_with_csrf(self):
        response = self.client.get("/en/login/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home/login.html")
        self.assertContains(response, 'action="/en/login/"')
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')
        self.assertContains(response, "csrfmiddlewaretoken")
        self.assertContains(response, "Sign in")
        self.assertContains(response, "Dino kept your seat")

    def test_login_page_renders_persian_rtl(self):
        response = self.client.get("/fa/login/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<html lang="fa" dir="rtl">')
        self.assertContains(response, "خوش برگشتی")
        self.assertContains(response, 'action="/fa/login/"')
        self.assertContains(response, "نام کاربری یا ایمیل")
        self.assertNotContains(response, "Welcome back")

    def test_valid_username_logs_in_and_redirects_home(self):
        response = self.client.post(
            reverse("home:login"), {"username": "dino-fan", "password": self.password}
        )
        self.assertRedirects(response, "/en/", fetch_redirect_response=False)
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.user.pk)

    def test_email_login_is_case_insensitive(self):
        response = self.client.post(
            reverse("home:login"), {"username": "dino.fan@example.com", "password": self.password}
        )
        self.assertRedirects(response, "/en/", fetch_redirect_response=False)
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.user.pk)

    def test_wrong_password_shows_error_and_marks_field(self):
        response = self.client.post(
            reverse("home:login"), {"username": "dino-fan", "password": "not-the-password"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "That username or password did not match. Try again.")
        self.assertContains(response, 'aria-invalid="true"')
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_inactive_account_cannot_log_in(self):
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])
        response = self.client.post(
            reverse("home:login"), {"username": "dino-fan", "password": self.password}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "That username or password did not match. Try again.")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_next_parameter_is_honoured(self):
        response = self.client.post(
            reverse("home:login") + "?next=/fa/",
            {"username": "dino-fan", "password": self.password, "next": "/fa/"},
        )
        self.assertRedirects(response, "/fa/", fetch_redirect_response=False)

    def test_logged_in_user_is_redirected_away_from_login(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("home:login"))
        self.assertRedirects(response, "/en/", fetch_redirect_response=False)

    def test_logout_only_accepts_post(self):
        response = self.client.get(reverse("home:logout"))
        self.assertEqual(response.status_code, 405)

    def test_logout_signs_user_out(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("home:logout"))
        self.assertRedirects(response, "/en/", fetch_redirect_response=False)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_home_header_cta_switches_between_login_and_panel(self):
        home = reverse("home:home")
        response = self.client.get(home)
        self.assertContains(response, f'href="{reverse("home:login")}"')
        self.assertNotContains(response, f'href="{reverse("home:panel")}"')
        self.client.force_login(self.user)
        response = self.client.get(home)
        self.assertContains(response, f'href="{reverse("home:panel")}"')
        self.assertContains(response, "My panel")
        self.assertNotContains(response, f'href="{reverse("home:login")}"')


class PanelTests(TestCase):
    password = "warm-seat-123"

    def setUp(self):
        translation.activate("en")
        self.addCleanup(translation.deactivate_all)
        self.user = get_user_model().objects.create_user(
            username="panel-dino",
            email="panel@example.com",
            password=self.password,
        )

    def test_anonymous_visitor_is_sent_to_login(self):
        response = self.client.get("/en/panel/")
        self.assertRedirects(
            response, "/en/login/?next=/en/panel/", fetch_redirect_response=False
        )

    def test_panel_shows_sidebar_tabs_and_pictures(self):
        self.client.force_login(self.user)
        response = self.client.get("/en/panel/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home/panel.html")
        self.assertContains(response, "panel-dino")
        for room in ("User information", "Settings", "Speaking"):
            self.assertContains(response, room)
        for name in ("room-info", "room-settings", "room-speaking"):
            self.assertContains(response, f"home/img/{name}-640.webp")
            self.assertContains(response, f"home/img/{name}-960.webp")
        self.assertContains(response, 'x-data="panelTabs"')
        self.assertContains(response, 'role="tablist"')
        self.assertContains(response, 'role="tab"', count=1)
        self.assertContains(response, 'role="tabpanel"', count=3)
        self.assertNotContains(response, "panel-practice")
        self.assertContains(response, f'action="{reverse("home:logout")}"')
        self.assertContains(response, "Sign out")

    def test_panel_renders_persian_rtl(self):
        self.client.force_login(self.user)
        response = self.client.get("/fa/panel/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<html lang="fa" dir="rtl">')
        self.assertContains(response, "پنل تو")
        self.assertContains(response, "اطلاعات کاربر")
        self.assertContains(response, "تنظیمات")
        self.assertContains(response, "صحبت کردن")
        self.assertContains(response, "تنظیمات هنوز آماده نشده.")
        self.assertNotContains(response, "Your account")


class AboutPageTests(SimpleTestCase):
    def setUp(self):
        translation.activate("en")
        self.addCleanup(translation.deactivate_all)

    def test_about_page_renders_story_breathing_dino_and_controls(self):
        response = self.client.get("/en/about/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home/about.html")
        self.assertContains(response, "You already know more English than you")
        self.assertContains(response, "How it works")
        self.assertContains(response, "Why a ghost dinosaur?")
        self.assertContains(response, "House rules")
        self.assertContains(response, "Hi! I’m Dino.")
        self.assertContains(response, 'class="dino-breath-frames relative z-10')
        self.assertContains(response, "data-breath-toggle")
        self.assertContains(response, 'aria-pressed="false"')
        self.assertContains(response, "Pause the breathing")
        self.assertContains(response, 'href="/fa/about/"')
        self.assertContains(response, '<html lang="en" dir="ltr">')

    def test_about_page_uses_dino_idle_asset_with_alt_text(self):
        response = self.client.get("/en/about/")
        self.assertContains(response, 'role="img"')
        self.assertContains(response, "Dino, a cheerful ghost dinosaur with red glasses")
        self.assertContains(response, "data-pause-label")
        self.assertContains(response, "data-play-label")

    def test_persian_about_renders_rtl_translated_page(self):
        response = self.client.get("/fa/about/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<html lang="fa" dir="rtl">')
        self.assertContains(response, "سلام! من دینو هستم.")
        self.assertContains(response, "چطور کار می‌کند")
        self.assertContains(response, "قرارهای ما")
        self.assertContains(response, "توقف نفس‌کشیدن")
        self.assertNotContains(response, "Pause the breathing")
        self.assertContains(response, 'href="/en/about/"')

    def test_about_page_only_accepts_get(self):
        response = self.client.put(reverse("home:about"))
        self.assertEqual(response.status_code, 405)


class AdminAccessTests(TestCase):
    def test_admin_login_page_renders(self):
        response = self.client.get("/admin/login/")
        self.assertEqual(response.status_code, 200)

    def test_superuser_can_open_admin_index(self):
        admin_user = get_user_model().objects.create_superuser(
            username="admin-test", email="admin@example.com", password="admin-test-pass"
        )
        self.client.force_login(admin_user)
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "GhostDino")


class ContactPageTests(TestCase):
    def setUp(self):
        translation.activate("en")
        self.addCleanup(translation.deactivate_all)

    def test_contact_page_renders_form_with_csrf(self):
        response = self.client.get("/en/contact/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home/contact.html")
        self.assertContains(response, 'action="/en/contact/"')
        self.assertContains(response, "csrfmiddlewaretoken")
        self.assertContains(response, 'name="name"')
        self.assertContains(response, 'name="email"')
        self.assertContains(response, 'name="phone"')
        self.assertContains(response, 'name="message"')
        self.assertContains(response, "Send message")
        self.assertContains(response, "Ask me anything.")

    def test_contact_page_renders_persian_rtl(self):
        response = self.client.get("/fa/contact/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<html lang="fa" dir="rtl">')
        self.assertContains(response, "سلام کن")
        self.assertContains(response, "پیام بفرست")
        self.assertContains(response, "ارسال پیام")
        self.assertContains(response, "هر سؤالی داری بپرس!")
        self.assertNotContains(response, "Send a message")

    def test_valid_contact_message_is_saved_and_confirms(self):
        response = self.client.post(
            "/en/contact/",
            {
                "name": "Dino Fan",
                "email": "dino.fan@example.com",
                "phone": "+98 912 000 0000",
                "message": "I would love to try the speaking room.",
            },
        )
        self.assertRedirects(
            response, "/en/contact/", fetch_redirect_response=False
        )
        self.assertEqual(ContactMessage.objects.count(), 1)
        message = ContactMessage.objects.get()
        self.assertEqual(message.name, "Dino Fan")
        self.assertEqual(message.email, "dino.fan@example.com")
        self.assertEqual(message.phone, "+98 912 000 0000")
        self.assertEqual(message.message, "I would love to try the speaking room.")

    def test_phone_is_optional(self):
        response = self.client.post(
            "/en/contact/",
            {
                "name": "Shy Visitor",
                "email": "shy@example.com",
                "phone": "",
                "message": "Just saying hi.",
            },
        )
        self.assertRedirects(
            response, "/en/contact/", fetch_redirect_response=False
        )
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().phone, "")

    def test_invalid_email_and_phone_show_errors(self):
        response = self.client.post(
            "/en/contact/",
            {
                "name": "Dino Fan",
                "email": "not-an-email",
                "phone": "abc",
                "message": "Hello!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'aria-invalid="true"', count=2)
        self.assertContains(
            response,
            "Enter a valid phone number (digits, spaces, +, - and parentheses).",
        )
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_page_only_accepts_get_or_post(self):
        response = self.client.put(reverse("home:contact"))
        self.assertEqual(response.status_code, 405)
