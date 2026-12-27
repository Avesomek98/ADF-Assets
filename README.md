# ADF Assets

Publiczna biblioteka identyfikacji wizualnej Avesomek Development Framework.
51 grafik: trzy bannery, logo, sześć ikon, trzydzieści cztery nagłówki sekcji EN/PL i siedem stopek oraz podpisów.

## Wdrożenie na GitHub Pages (jednorazowo)

1. Na GitHubie utwórz **publiczne** repozytorium o nazwie `ADF-Assets`.
2. Rozpakuj ZIP. Wgraj **zawartość** katalogu ADF-Assets do głównego katalogu repozytorium, włącznie z plikiem `.nojekyll`. (Nie zagnieżdżaj całego katalogu w kolejnym ADF-Assets.)
3. Otwórz **Settings → Pages**. W sekcji Build and deployment wybierz **Deploy from a branch**, gałąź `main`, katalog `/ (root)`, następnie Save.
4. Odczekaj, aż GitHub wyświetli publiczny adres strony. Otwórz go.
5. Adres będzie mieć postać `https://<twoj-login>.github.io/ADF-Assets/`. Skopiuj **rzeczywisty** adres i wpisz do pola `base_url` w `assets.json` (z końcowym ukośnikiem). Możesz również użyć pola Publiczny URL w galerii.
6. Uruchom `python tools/build_catalog.py` i zatwierdź zmienione pliki `assets.json` i `MEDIA.md`.
7. Przekaż Claude Code adres katalogu `assets.json`, skopiuj `CLAUDE.md` do instrukcji projektu ADF i poproś o weryfikację adresów obrazów.

**Nie publikuj żadnych kluczy API, prywatnego kodu ani danych użytkowników w tym repozytorium.** Publiczne są wszystkie wgrane pliki.

## Podgląd lokalny

Z katalogu repozytorium: `python -m http.server 8000`, następnie otwórz http://localhost:8000/.
Galeria umożliwia wyszukiwanie, filtrowanie kategorii i języka, podgląd na tle szachownicy oraz kopiowanie URL, Markdown i BBCode. Kopiowanie publicznych linków jest wyłączone, dopóki nie ustawisz adresu HTTPS.

## Dodawanie zdjęć

- Zachowaj istniejące nazwy i wielkość liter; GitHub Pages rozróżnia wielkość liter.
- Przenoś publiczne grafiki z `Data/Branding` do odpowiadających katalogów.
- Adresy bannera i stopki używanych teraz na Nexusie są w `MEDIA.md`. Nowa stopka `ADF-Footer-Universal.png` to opcjonalna alternatywa.
- Nie wgrywaj grafik DEV BUILD, LIVE HELPER lub Debug Console.
- Uruchom `python tools/build_catalog.py`, sprawdź wygenerowany katalog i zatwierdź zmiany w Git.
- W przypadku zmiany już używanej grafiki zachowaj starą wersję i opublikuj nową pod nową nazwą; nie usuwaj plików używanych w opisach.
- Generator `tools/generate_sections.py` odtwarza oryginalne nagłówki tekstowe (wymaga Inkscape oraz DejaVu Sans); nie jest konieczny do hostowania gotowych PNG.

## Format opisów

- Profil About Me: Markdown. Wklejaj źródło w trybie Markdown.
- Strony modów: potwierdź format aktualnego edytora przed wklejeniem (Markdown lub BBCode).
- Szablony są w `templates/`. Używaj tylko sekcji właściwych dla konkretnego moda.
- Nie wstawiaj niezweryfikowanych URL. Najpierw otwórz bezpośredni adres PNG w przeglądarce i potwierdź poprawne wyświetlanie.
