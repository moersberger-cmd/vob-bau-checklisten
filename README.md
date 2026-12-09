# vob-bau-checklisten (CC BY 4.0)

Offene, praxisnahe Prüf- und Übergabe-Checklisten für Leistungen vor Verdeckung im deutschen Handwerk – als JSON, CSV und druckbare Markdown-Vorlagen.

## Enthaltene Prüfvorlagen

| ID | Prüfung | Norm / Regelwerk | Vorlage |
|---|---|---|---|
| `druck` | Dichtheitsprüfung (Heizung / Sanitär) | DIN EN 1264-4 / DIN EN 806-4 | [`vorlagen/druck.md`](vorlagen/druck.md) |
| `vde` | Elektro-Erstprüfung | DIN VDE 0100-600 | [`vorlagen/vde.md`](vorlagen/vde.md) |
| `abdichtung` | Abdichtungsprüfung Nassbereich | DIN 18534 | [`vorlagen/abdichtung.md`](vorlagen/abdichtung.md) |
| `cm` | Feuchte- / CM-Messung (Belegreife) | DIN 18560 / BEB | [`vorlagen/cm.md`](vorlagen/cm.md) |
| `lueftung` | Lüftung / Volumenstrom-Messung | DIN 1946-6 | [`vorlagen/lueftung.md`](vorlagen/lueftung.md) |
| `brandschutz` | Brandschutz / Abschottungs-Nachweis | DIN 4102 / abZ / aBG | [`vorlagen/brandschutz.md`](vorlagen/brandschutz.md) |
| `sicht` | Sicht- und Maßprüfung | DIN 18202 | [`vorlagen/sicht.md`](vorlagen/sicht.md) |

## Digitale Erfassung auf der Baustelle

Für die mobile Dokumentation mit Verlegefotos, iPad-Skizzen, Unterschrift und Übergabelink ans Folgegewerk ohne Konto:
- [Bauakte](https://bauakte.moersbergerit.de/) – Baustellendokumentation vor Verdeckung
- [AuswahlHeld](https://auswahlheld.moersbergerit.de/) – Digitale Bemusterung und Sonderwunsch-Freigabe für Handwerksbetriebe
- [ÜbergabeHeld](https://uebergabeheld.moersbergerit.de/) – Schlüssel- und Geräteübergabe mit Unterschrift und PDF-Quittung

## Prüfung & Lizenz

```bash
python3 tests/validate.py
```

Alle Vorlagen stehen unter **CC BY 4.0** (siehe [`LICENSE`](LICENSE)). Maßgeblich bleiben im Einzelfall die einschlägigen DIN-/VDE-Normen, Herstellervorgaben und der Werkvertrag.
