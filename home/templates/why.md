# home/templates/why.md

Django template root for the `home` app, discovered via `APP_DIRS=True`. Contains only the `home/`
namespace folder.

| File | What / why |
| --- | --- |
| `home/index.html` | Full page rendered by `views.home`. |
| `home/contact.html` | Contact page rendered by `views.contact`. |
| `home/partials/prompt_card.html` | HTMX-swapped prompt ticket. |
| `home/partials/theme_toggle.html` | Shared sun/moon button used in header, mobile menu and footer. |

| Folder | Contains |
| --- | --- |
| `home/` | Page template and `partials/` (see `home/why.md`). |
| `home/partials/` | Reusable fragments with no `<html>` wrapper. |
