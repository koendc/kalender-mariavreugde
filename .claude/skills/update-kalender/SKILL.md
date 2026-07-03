---
name: update-kalender
description: Werk de schoolkalenders van Mariavreugde bij op basis van een nieuwe versie van de kalender-PDF. Gebruik wanneer de gebruiker een nieuwe/geüpdatete PDF van de schoolkalender heeft en de ICS-kalenders opnieuw gegenereerd en gepubliceerd moeten worden. Argument: pad naar de nieuwe PDF (optioneel — anders de nieuwste PDF in de projectmap).
---

# Schoolkalender bijwerken vanuit nieuwe PDF

Werk de per-leerjaar ICS-kalenders (K1–K3, L1–L6) bij vanuit een nieuwe versie van de
"Schoolkalender Mariavreugde" ouders-PDF en publiceer ze via GitHub Pages.

## Stappen

1. **Vind de PDF.** Gebruik het pad uit het argument; anders de meest recente `*.pdf`
   in de projectmap (`ls -t *.pdf`). Lees de PDF **volledig** (beide pagina's:
   september–februari en maart–augustus).

2. **Extraheer alle events** en vergelijk met de bestaande eventlijst in
   `generate_ics.py`. Pas dezelfde conventies toe:
   - Daglettercodes: M=ma, D=di/do, W=wo, V=vr, Z=za/zo.
   - Groepstagging: `ALL` = alle 9 groepen, `KS` = K1–K3, `LS` = L1–L6, anders
     expliciete lijst (bv. `["L5"]`, `KS + ["L5", "L6"]`).
   - "Week NN"-markeringen zijn géén events; weeknummer-cellen met extra tekst
     (bv. "Week 24 - Zeeklas L4") bevatten wél een event.
   - Rapporten alleen voor `LS` (kleuters krijgen geen rapport).
   - Events met een uur (19.00, 19.30, 16.30, 12.05 …) → timed event met
     `time=(u, m)`; al de rest all-day.
   - Meerdaagse periodes (vakanties, zeeklas, herinneringsklas, voorleesweek,
     themaweken, Ramadan, Offerfeest) → één event met `end=`.
   - Vrije dagen die enkel via oranje markering herkenbaar zijn (bv. brugdag na
     Hemelvaart) opnemen als "… – vrije dag".
   - Zwemlessen per leerjaar als aparte reeks in de `zwemmen`-dict.

3. **Werk `generate_ics.py` bij**: alleen de eventlijst/`zwemmen`-dict aanpassen,
   niet de ICS-generatiecode. Verhoog de datum in de `DTSTAMP`-regel naar vandaag
   en update de versievermelding ("oudersversie …") in `X-WR-CALDESC` als de
   PDF-versie wijzigt.

4. **Genereer en valideer:**
   ```bash
   python3 generate_ics.py
   ```
   Controleer dat alle 9 bestanden in `docs/` geschreven zijn, tel de events, en
   doe steekproeven op gewijzigde/nieuwe events. Controleer dat de bestanden met
   `BEGIN:VCALENDAR` beginnen en evenveel `BEGIN:VEVENT` als `END:VEVENT` bevatten.

5. **Rapporteer de wijzigingen aan de gebruiker** vóór het publiceren: welke events
   zijn toegevoegd, verplaatst of verwijderd t.o.v. de vorige versie (gebruik
   `git diff` op `generate_ics.py` als basis). Vermeld ook onduidelijkheden of
   interpretaties uit de PDF expliciet.

6. **Publiceer:** commit en push naar `main` (de PDF zelf blijft via `.gitignore`
   buiten het repo):
   ```bash
   git add generate_ics.py docs/ && git commit -m "Kalenderupdate <versiedatum>" && git push
   ```
   Let op: push moet onder het GitHub-account **koendc** gebeuren
   (`gh auth status`; zo nodig `gh auth switch --user koendc`).

7. **Verifieer** dat GitHub Pages de nieuwe versie serveert (build kan ±1 min duren):
   ```bash
   curl -sI https://koendc.github.io/kalender-mariavreugde/l1.ics | grep -i last-modified
   ```
   Meld de gebruiker dat abonnees de wijzigingen automatisch krijgen (Google ±24u).

## Context

- Publiek repo: `koendc/kalender-mariavreugde`, Pages serveert uit `/docs` op `main`.
- Overzichtspagina: `docs/index.html` — alleen aanpassen als er leerjaren bijkomen
  of URL's wijzigen.
- Bestaande UID's zijn stabiel (`datum-titel-groep@mariavreugde-kalender`); een
  verplaatst event krijgt dus een nieuwe UID — dat is oké, kalenderclients
  verwerken dat als verwijderd + toegevoegd.
