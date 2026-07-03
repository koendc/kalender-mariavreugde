#!/usr/bin/env python3
"""Genereer per leerjaar een ICS-kalender uit de schoolkalender Mariavreugde 2026-2027.

Bron: "Kalender 2026-2027 ouders voorlopig versie 1 juli.pdf"
Groepen: K1, K2, K3 (kleuterschool) en L1-L6 (lagere school).
Events zonder specifieke groep ("ALL") komen in elke kalender;
"KS" = K1-K3, "LS" = L1-L6.
"""
import os
from datetime import date, timedelta

KS = ["K1", "K2", "K3"]
LS = ["L1", "L2", "L3", "L4", "L5", "L6"]
ALL = KS + LS

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")

# (start, end_inclusive_or_None, title, groups, start_time_or_None, duration_hours)
E = []


def ev(start, title, groups, end=None, time=None, hours=1.5):
    E.append((start, end, title, groups, time, hours))


D = date

# ---------------- Vakanties & vrije dagen (iedereen) ----------------
ev(D(2026, 9, 23), "Pedagogische studiedag 1 – vrije dag", ALL)
ev(D(2026, 10, 14), "Pedagogische studiedag 2 – vrije dag", ALL)
ev(D(2026, 10, 31), "Herfstvakantie", ALL, end=D(2026, 11, 8))
ev(D(2026, 11, 11), "Wapenstilstand – vrije dag", ALL)
ev(D(2026, 11, 25), "Pedagogische studiedag 3 – vrije dag", ALL)
ev(D(2026, 12, 19), "Kerstvakantie", ALL, end=D(2027, 1, 3))
ev(D(2027, 2, 6), "Krokusvakantie", ALL, end=D(2027, 2, 14))
ev(D(2027, 3, 27), "Paasvakantie", ALL, end=D(2027, 4, 11))
ev(D(2027, 5, 6), "O.-L.-H.-Hemelvaart – vrije dag", ALL)
ev(D(2027, 5, 7), "Brugdag – vrije dag", ALL)
ev(D(2027, 5, 17), "Pinkstermaandag – vrije dag", ALL)
ev(D(2027, 7, 1), "Zomervakantie", ALL, end=D(2027, 8, 31))

# ---------------- Feest- en themadagen (iedereen) ----------------
ev(D(2026, 11, 1), "Allerheiligen", ALL)
ev(D(2026, 11, 2), "Allerzielen", ALL)
ev(D(2026, 11, 29), "Advent 1", ALL)
ev(D(2026, 12, 6), "Advent 2", ALL)
ev(D(2026, 12, 13), "Advent 3", ALL)
ev(D(2026, 12, 20), "Advent 4", ALL)
ev(D(2026, 12, 25), "Kerstmis", ALL)
ev(D(2027, 1, 1), "Nieuwjaar", ALL)
ev(D(2027, 1, 6), "Driekoningen", ALL)
ev(D(2027, 2, 7), "Ramadan (start 's avonds, t.e.m. 08.03)", ALL, end=D(2027, 3, 8))
ev(D(2027, 2, 10), "Aswoensdag", ALL)
ev(D(2027, 3, 10), "Suikerfeest", ALL)
ev(D(2027, 3, 25), "Witte Donderdag", ALL)
ev(D(2027, 3, 26), "Goede Vrijdag", ALL)
ev(D(2027, 3, 28), "Pasen", ALL)
ev(D(2027, 3, 29), "Paasmaandag", ALL)
ev(D(2027, 5, 1), "Dag van de Arbeid", ALL)
ev(D(2027, 5, 9), "Moederdag", ALL)
ev(D(2027, 5, 16), "Pinksteren", ALL)
ev(D(2027, 5, 16), "Offerfeest (16.05 – 20.05)", ALL, end=D(2027, 5, 20))
ev(D(2027, 6, 13), "Vaderdag", ALL)
ev(D(2027, 8, 15), "O.-L.-V.-Hemelvaart", ALL)

# ---------------- Schoolbrede activiteiten ----------------
ev(D(2026, 9, 9), "OR picknick – kennismaking", ALL, time=(12, 5), hours=1)
ev(D(2026, 9, 18), "Strapdag", ALL)
ev(D(2026, 9, 24), "OOR schoolbabbel 1", ALL, time=(19, 30))
ev(D(2026, 10, 4), "Pierkesloop", ALL)
ev(D(2026, 10, 5), "Dag van de leerkracht", ALL)
ev(D(2026, 10, 5), "Week van het bos", ALL, end=D(2026, 10, 11))
ev(D(2026, 10, 16), "Dag van de jeugdbeweging", ALL)
ev(D(2026, 10, 17), "OR GRASdag", ALL)
ev(D(2026, 10, 22), "Fotograaf – individuele foto", ALL)
ev(D(2026, 10, 23), "Fotograaf – individuele foto", ALL)
ev(D(2026, 11, 19), "Oudercontact voor iedereen – dag 1", ALL)
ev(D(2026, 11, 21), "Voorleesweek (tot 29.11)", ALL, end=D(2026, 11, 29))
ev(D(2026, 11, 23), "Oudercontact voor iedereen – dag 2", ALL)
ev(D(2026, 11, 27), "OR Quiz ('s avonds)", ALL)
ev(D(2026, 12, 4), "Sinterklaas op school", ALL)
ev(D(2026, 12, 11), "Winterfeest", ALL)
ev(D(2027, 1, 28), "Gedichtendag – start Poëzieweek (tot 05.02)", ALL, end=D(2027, 2, 5))
ev(D(2027, 2, 15), "Start vastenacties", ALL)
ev(D(2027, 2, 23), "OOR schoolbabbel 2", ALL, time=(19, 30))
ev(D(2027, 2, 27), "Week van de vrijwilliger (tot 07.03)", ALL, end=D(2027, 3, 7))
ev(D(2027, 3, 1), "Complimentendag", ALL)
ev(D(2027, 3, 1), "Jeugdboekenmaand – thema water", ALL, end=D(2027, 3, 31))
ev(D(2027, 3, 12), "Pyjamadag", ALL)
ev(D(2027, 3, 20), "OR GRASdag", ALL)
ev(D(2027, 4, 15), "Secretaressedag", ALL)
ev(D(2027, 4, 17), "OR Rommelmarkt", ALL)
ev(D(2027, 4, 21), "Buitenspeeldag", ALL)
ev(D(2027, 4, 22), "Buitenlesdag", ALL)
ev(D(2027, 5, 22), "OR GRASdag", ALL)
ev(D(2027, 5, 29), "Schoolfeest", ALL)
ev(D(2027, 6, 1), "Fotograaf – klasfoto", ALL)
ev(D(2027, 6, 1), "OOR schoolbabbel 3", ALL, time=(19, 30))
ev(D(2027, 6, 30), "Laatste schooldag", ALL)

# ---------------- Kennismaking & oudercontacten per groep ----------------
ev(D(2026, 9, 3), "Kennismakingsmoment KS en L5-L6", KS + ["L5", "L6"], time=(19, 0))
ev(D(2026, 9, 7), "Kennismakingsmoment L1-L4", ["L1", "L2", "L3", "L4"], time=(19, 0))
ev(D(2027, 3, 11), "Oudercontact L6 – dag 1", ["L6"])
ev(D(2027, 3, 23), "Oudercontact L6 – dag 2", ["L6"])
ev(D(2027, 5, 3), "Oudercontact KS en L1-L5 – dag 1", KS + ["L1", "L2", "L3", "L4", "L5"])
ev(D(2027, 5, 11), "Oudercontact KS en L1-L5 – dag 2", KS + ["L1", "L2", "L3", "L4", "L5"])

# ---------------- Rapporten (lagere school) ----------------
ev(D(2026, 10, 30), "Rapport 1", LS)
ev(D(2026, 12, 18), "Rapport 2", LS)
ev(D(2027, 3, 26), "Rapport 3", LS)
ev(D(2027, 6, 30), "Rapport 4", LS)

# ---------------- Zwemmen ----------------
zwemmen = {
    "L1": [D(2027, 4, 14), D(2027, 4, 28), D(2027, 5, 12), D(2027, 5, 26), D(2027, 6, 23)],
    "L2": [D(2027, 1, 6), D(2027, 1, 20), D(2027, 2, 3), D(2027, 2, 17), D(2027, 3, 3), D(2027, 3, 17)],
    "L3": [D(2026, 9, 2), D(2026, 9, 16), D(2026, 9, 30), D(2026, 10, 28), D(2026, 12, 9)],
    "L4": [D(2026, 9, 9), D(2026, 10, 7), D(2026, 10, 21), D(2026, 11, 18), D(2026, 12, 2), D(2026, 12, 16)],
    "L5": [D(2027, 1, 13), D(2027, 1, 27), D(2027, 2, 24), D(2027, 3, 24)],
    "L6": [D(2027, 4, 21), D(2027, 5, 5), D(2027, 5, 19), D(2027, 6, 2), D(2027, 6, 16)],
}
for grp, dates in zwemmen.items():
    for i, d in enumerate(dates, 1):
        ev(d, f"Zwemmen {grp} – les {i}", [grp])

# ---------------- Sportdagen & uitstappen ----------------
ev(D(2026, 10, 2), "L5 oriëntatieloop", ["L5"])
ev(D(2026, 10, 7), "L5 naar het bos", ["L5"])
ev(D(2026, 10, 23), "Grootouderfeest KS", KS)
ev(D(2026, 10, 26), "Grootouderfeest KS", KS)
ev(D(2026, 10, 27), "Sportdag LS – L1 en L2", ["L1", "L2"])
ev(D(2026, 10, 29), "Sportdag LS – L3 en L4", ["L3", "L4"])
ev(D(2026, 11, 10), "Sportdag LS – L5 en L6", ["L5", "L6"])
ev(D(2026, 11, 20), "L5A naar Brussel", ["L5"])
ev(D(2026, 11, 27), "L5B en L5C naar Brussel", ["L5"])
ev(D(2027, 1, 14), "L3 t.e.m. L6: NTG Muscal", ["L3", "L4", "L5", "L6"])
ev(D(2027, 4, 19), "L6 schoolreis", ["L6"])
ev(D(2027, 4, 22), "K3 schoolreis", ["K3"])
ev(D(2027, 4, 29), "Infoavond herinneringsklas L6", ["L6"], time=(19, 0))
ev(D(2027, 5, 13), "L4 schoolreis", ["L4"])
ev(D(2027, 5, 14), "L1 schoolreis", ["L1"])
ev(D(2027, 5, 20), "L5 schoolreis", ["L5"])
ev(D(2027, 5, 27), "Infoavond zeeklas L4", ["L4"], time=(19, 0))
ev(D(2027, 6, 8), "Herinneringsklas L6", ["L6"], end=D(2027, 6, 11))
ev(D(2027, 6, 14), "Zeeklas L4", ["L4"], end=D(2027, 6, 18))
ev(D(2027, 6, 14), "L2 schoolreis", ["L2"])
ev(D(2027, 6, 18), "K2 en L3 schoolreis", ["K2", "L3"])
ev(D(2027, 6, 24), "L5: De wereld van Kina", ["L5"])
ev(D(2027, 6, 28), "K1 schoolreis", ["K1"])
ev(D(2027, 6, 29), "Proclamatie K3", ["K3"], time=(16, 30))
ev(D(2027, 6, 29), "Proclamatie L6", ["L6"], time=(19, 0))

# ---------------- ICS-generatie ----------------
VTIMEZONE = """BEGIN:VTIMEZONE
TZID:Europe/Brussels
BEGIN:DAYLIGHT
TZOFFSETFROM:+0100
TZOFFSETTO:+0200
TZNAME:CEST
DTSTART:19700329T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU
END:DAYLIGHT
BEGIN:STANDARD
TZOFFSETFROM:+0200
TZOFFSETTO:+0100
TZNAME:CET
DTSTART:19701025T030000
RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU
END:STANDARD
END:VTIMEZONE"""


def fold(line):
    """RFC 5545: regels max 75 octetten, vouwen met CRLF + spatie."""
    out = []
    while len(line.encode("utf-8")) > 73:
        cut = 73
        while len(line[:cut].encode("utf-8")) > 73:
            cut -= 1
        out.append(line[:cut])
        line = " " + line[cut:]
    out.append(line)
    return "\r\n".join(out)


def esc(text):
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")


def slug(s):
    keep = "abcdefghijklmnopqrstuvwxyz0123456789"
    return "".join(c if c.lower() in keep else "-" for c in s.lower()).strip("-")


def build_calendar(group):
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Mariavreugde//Schoolkalender 2026-2027//NL",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:Mariavreugde {group} 2026-2027",
        "X-WR-TIMEZONE:Europe/Brussels",
        f"X-WR-CALDESC:Schoolkalender Mariavreugde 2026-2027 voor {group} (oudersversie 1 juli 2026)",
    ]
    lines += VTIMEZONE.split("\n")
    for start, end, title, groups, time, hours in E:
        if group not in groups:
            continue
        uid = f"{start.isoformat()}-{slug(title)}-{group.lower()}@mariavreugde-kalender"
        lines.append("BEGIN:VEVENT")
        lines.append(f"UID:{uid}")
        lines.append("DTSTAMP:20260703T000000Z")
        if time:
            h, m = time
            end_minutes = h * 60 + m + int(hours * 60)
            eh, em = divmod(end_minutes, 60)
            lines.append(f"DTSTART;TZID=Europe/Brussels:{start:%Y%m%d}T{h:02d}{m:02d}00")
            lines.append(f"DTEND;TZID=Europe/Brussels:{start:%Y%m%d}T{eh:02d}{em:02d}00")
        else:
            last = end or start
            lines.append(f"DTSTART;VALUE=DATE:{start:%Y%m%d}")
            lines.append(f"DTEND;VALUE=DATE:{last + timedelta(days=1):%Y%m%d}")
            lines.append("TRANSP:TRANSPARENT")
        lines.append(f"SUMMARY:{esc(title)}")
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    for group in ALL:
        path = os.path.join(OUTDIR, f"{group.lower()}.ics")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(build_calendar(group))
        count = sum(1 for e in E if group in e[3])
        print(f"{path}: {count} events")


if __name__ == "__main__":
    main()
