# ADF — zasady publikacji grafik i opisów Nexus Mods

## Katalog
1. Odczytaj aktualny `assets.json` z repozytorium ADF-Assets lub z jego publicznego URL.
2. Użyj wyłącznie rekordów z `assets`; `pending_imports` nie są dostępne do publikacji.
3. Jeżeli `base_url` nie jest ustawiony, ustal rzeczywisty adres GitHub Pages z użytkownikiem. Nie zgaduj nazwy konta. Ścieżki są względne, z rozróżnieniem wielkości liter.
4. Zbuduj bezpośredni URL przez połączenie publicznego HTTPS base URL zakończonego ukośnikiem i `path`. Sprawdź każdy używany URL (GET, status 200, Content-Type image/png lub image/jpeg). Jeśli weryfikacja jest niemożliwa, oznacz link jako niezweryfikowany; nie publikuj go jako działającego.
5. Jeżeli projekt ma istniejący, sprawdzony link Nexus dla bannera lub stopki, nie podmieniaj go automatycznie. Nigdy nie używaj linków do albumów ani stron podglądu jako obrazów.
6. Zachowuj rzeczywiste nazwy plików. Nie dodawaj DEV, LIVE HELPER, Debug Console ani prywatnych grafik.

## Dobór
- Użyj bannera konkretnego moda (tylko jeśli katalog ma rekord z właściwym `mod` oraz grafikę zweryfikowano). W przeciwnym razie użyj zatwierdzonego wspólnego bannera ADF.
- `section-<slug>-en` dla wersji EN, `section-<slug>-pl` dla PL.
- Graficzne nagłówki: features, requirements, installation, configuration, compatibility, known-issues, changelog, faq, credits, support.
- Nie wstawiaj pustych sekcji. Nie wymyślaj funkcji, zależności, zgodności ani wersji moda.
- Zamiast wielkiego bannera w ikonie użyj rozmiaru 256×256 lub 64×64, zależnie od wymagań miejsca.
- Markdown: `![ALT](URL)`. BBCode: `[img]URL[/img]`. Zawsze ustal właściwy tryb edytora. Nie mieszaj formatów.
- Użyj alternatywnych tekstów w Markdown; priorytetem jest czytelność. W BBCode dodaj tekstową etykietę, jeśli obrazy nie będą dostępne.
- Użyj wspólnej stopki tylko po zatwierdzeniu przez autora; zachowaj spójność między modami.

## Publikacja
- Przygotuj najpierw podgląd jednego wybranego moda w EN/PL.
- Odnotuj wykorzystane asset ID, URL i status weryfikacji w projekcie w `MEDIA.md`.
- Nie zmieniaj pozostałych opisów ani nie publikuj zmian, dopóki Avesomek98 nie zatwierdzi wzoru.
