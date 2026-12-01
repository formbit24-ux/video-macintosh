# Agente social FORMbit24

Agente IA che controlla quotidianamente i canali **YouTube**, **TikTok** e
**Instagram** di FORMbit24, analizza le performance dei video recenti e segnala
**quale video conviene pubblicare**.

## Avvio rapido (3 modi, dal più facile)

**1. Doppio clic dal computer** — scarica la cartella `tools/social_agent` ed esegui:
- Windows: doppio clic su **`avvia_agente.bat`**
- Mac/Linux: **`avvia_agente.sh`** (o `bash avvia_agente.sh`)

Lo script installa da solo quello che serve e alla fine apre il report.

**2. Un clic da GitHub** — vai alla pagina
[**Actions → FORMbit24 social agent**](https://github.com/formbit24-ux/video-macintosh/actions/workflows/social-agent.yml)
e premi **Run workflow** → **Run workflow**. Il report arriva come commit nel
repo entro un minuto. Funziona su qualunque branch (scegli il branch dal
menu a tendina); per il ciclo automatico giornaliero serve il branch `main`.

**3. Una riga dal terminale**
```bash
python3 tools/social_agent/formbit24_social_agent.py
```

## Canali monitorati

| Piattaforma | Canale | Stato |
|-------------|--------|-------|
| YouTube | https://www.youtube.com/@FormBit24 | attivo |
| TikTok | https://www.tiktok.com/@formbit24 | attivo |
| Instagram | https://www.instagram.com/formbit24/ | limitato (vedi sotto) |

## Come funziona

1. **Raccolta** — per ogni piattaforma lo script estrae i video più recenti
   (titolo, visualizzazioni, like, commenti, data di pubblicazione) tramite
   `yt-dlp`, senza scaricare nulla.
2. **Punteggio** — ogni video riceve un punteggio 0-100 che combina:
   - **velocità** (visualizzazioni per giorno di vita), peso 60%
   - **engagement** ((like + commenti) / visualizzazioni × 100), peso 40%
3. **Temi** — ogni video viene classificato in un tema editoriale
   (`sicurezza`, `retro_storia`, `rete_spiegazioni`, `office_produttivita`,
   `ai_digitale`); l'agente calcola quali temi stanno performando meglio
   (mediana pesata: YouTube e TikTok contano il doppio).
4. **Raccomandazione** — incrocia i temi vincenti con la coda editoriale
   (`publish_queue.json`) e suggerisce i prossimi 3 video da pubblicare, con
   l'invito a sfruttare la scia del video di maggior successo entro 48 ore.
5. **Orario migliore** — euristicamente indica il giorno della settimana in cui
   i video più performanti sono stati pubblicati.
6. **Report** — tutto finisce in un file Markdown in italiano:
   `tools/social_agent/report.md`.

## Uso locale

```bash
pip install yt-dlp
python3 tools/social_agent/formbit24_social_agent.py            # report su stdout + report.md
python3 tools/social_agent/formbit24_social_agent.py --max 15   # analizza più video per piattaforma
python3 tools/social_agent/formbit24_social_agent.py --out ../report.md
```

## Automazione giornaliera

Il workflow [`.github/workflows/social-agent.yml`](../../.github/workflows/social-agent.yml)
esegue l'agente **ogni giorno alle 06:00 UTC** (7:00 ora italiana) e committa
automaticamente il report aggiornato in `tools/social_agent/report.md`.

> Le esecuzioni pianificate partono solo dal **branch predefinito** del
> repository: l'automazione si attiva al merge in `main`. Puoi sempre lanciare
> il workflow a mano dalla scheda *Actions* → *FORMbit24 social agent* →
> *Run workflow*.

## Coda editoriale

`publish_queue.json` contiene i video ancora da pubblicare. Modificalo quando
vuoi aggiungere o togliere titoli:

```json
[
  {"titolo": "Il modem 56k: quel suono che nessuno dimentica", "tema": "retro_storia"},
  {"titolo": "Cos'è il phishing? L'email che finge di essere la tua banca", "tema": "sicurezza"}
]
```

Il campo `tema` è facoltativo: se assente l'agente lo deduce dal titolo.
Se il file non esiste, viene usata una coda predefinita interna.

## Limiti di Instagram

Instagram blocca le richieste anonime (HTTP 429) dalla maggior parte degli IP
cloud, quindi il report mostra la piattaforma come *non disponibile* invece di
fermarsi. Per abilitarla in locale:

1. Fai login a Instagram dal tuo browser.
2. Esporta i cookie (estensione *Get cookies.txt LOCALLY* o simile).
3. Passa il file all'agente aggiungendo a `collect_platform()` l'opzione
   yt-dlp `{"cookiefile": "instagram_cookies.txt"}` e lancia lo script dalla
   cartella che contiene quel file.

Non caricare MAI il file dei cookie nel repository (contiene il login).
