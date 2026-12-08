# Impostazioni standard video Formbit24

Regole applicate a tutti i video e valide per i prossimi:

1. **Logo Formbit24** (`branding/formbit24_logo.png`, PNG trasparente)
   - Sempre **in basso a destra, piccolo**
   - 16:9 (1920×1080): altezza ~96 px, margine 44 px
   - 9:16 (1080×1920): altezza ~78 px, margine 30 px
   - Leggero backdrop arrotondato semitrasparente per la leggibilità
2. **Nessuna sovrapposizione testo/grafica**
   - La fascia inferiore è riservata a testo e logo
   - 16:9: testo in basso a sinistra (y ≥ 780), grafica sopra y ≤ 760
   - 9:16: grafica nella fascia y ∈ [140, 1220], testo centrato da y = 1300
3. Titoli e didascalie sono disegnati **una sola volta** dal renderer,
   mai incorporati nelle immagini di scena.

4. **Nessuna dicitura commerciale**: Formbit24 è un progetto educativo
   gratuito e indipendente, senza fini di lucro. Nei video non compaiono
   inviti a servizi (es. "ottimizzazione del sito"); l'outro usa solo
   il nome e il claim "La tecnologia, ieri e oggi, raccontata con
   esperienza, passione e semplicità."

5. **Post social**: ogni video è pubblicato con **un unico post** coerente
   e virale, in **testo semplice: senza emoji e senza asterischi** (niente
   grassetto o markup), con hook forte, CTA soft, claim Formbit24 e gli
   **hashtag integrati in coda al testo** (blocco standard + eventuali
   hashtag specifici del tema).
   - Il post deve essere **pronto da pubblicare**: copi e incolli, senza
     ritocchi.
   - Il file del post contiene **solo il titolo scelto dall'utente** (senza
     virgolette né apici) e il testo del post: **niente blocchi di codice
     (```), niente separatori ---, niente note o commenti di servizio**.
   - **Ordine degli hashtag**: prima **#formbit24**, poi gli **hashtag coerenti
     con il tema del video**, e per ultimi quelli **virali**.
   - **Hashtag RIDOTTI (richiesta utente)**: il blocco hashtag deve essere
     BREVE, non lunghissimo. Standard: **#formbit24 + 3 hashtag di tema +
     6 virali = massimo 10 in totale**. Blocco virale ridotto standard:
     `#TechHistory #RetroTech #TechTok #Geek #FYP #PerTe #viral #youtubeshort`
     (usarne 6, scelta libera in base al tema).

6. **Copertine sempre**: dopo ogni video creare SEMPRE la copertina 16:9
   (1920×1080) e la copertina 9:16 (1080×1920) — titolo grande leggibile su
   zona libera, kicker chip, underline di accento e **logo Formbit24 in basso
   a destra piccolo** (96 px su 16:9, 78 px su 9:16).

7. **Solo voce narrante, niente musica**: dai prossimi video l'audio deve
   contenere **esclusivamente la voce narrante** (nessuna musica di sottofondo,
   né arpeggi, né bassi, né effetti). I video pubblicati finora restano com'eri.

8. **Un solo video 16:9 e uno 9:16 per ogni argomento**: ogni nuovo video viene
   prodotto esattamente in **due versioni** — una **16:9 (1920×1080)** e una
   **9:16 (1080×1920)** — senza varianti aggiuntive oltre a quelle di
   consegna già standard (master/web per 16:9, social/light per 9:16).
   Direttiva memorizzata su richiesta dell'utente.

9. **Pronuncia TTS delle sigle**: nello script della voce le sigle inglesi
   si scrivono in forma pronunciabile (es. **"ramm"** al posto di "RAM":
   Piper legge le maiuscole lettera per lettera) e **le espressioni inglesi
   si evitano nell'audio** (si riformulano in italiano; il termine tecnico
   resta a schermo nei diagrammi). Verificare con trascrizione automatica.

10. **Hook dei primi 3 secondi (virale)**: ogni video DEVE catturare
   l'attenzione nei primi 3 secondi. Regole operative: la narrazione parte
   SUBITO con un gancio (data precisa, numero shock o domanda), mai con
   introduzioni lente del tipo "oggi parliamo di..."; la prima scena visiva
   e' d'impatto e coerente col gancio; la banda titolo della prima scena
   riporta il claim forte, non il titolo del canale. Direttiva memorizzata
   su richiesta dell'utente: vale per TUTTI i video da ora in poi.

11. **Consegna essenziale (formato tabella)**: per i prossimi video creare
   SOLO questi contenuti — master 16:9, video 9:16 (TikTok/Reels/Shorts),
   copertina 16:9, copertina 9:16, post social, SCARICA.md — e presentare
   la consegna con questa tabella compatta (colonne «Contenuto» e «Link»):

   | **Contenuto** | **Link** |
   | --- | --- |
   | **Video 16:9** master | <link> |
   | **Video 9:16** (TikTok/Reels/Shorts) | <link> |
   | **Copertina 16:9** | <link> |
   | **Copertina 9:16** | <link> |
   | **Post social pronto** | <link> |
   | **Scarica tutto** | <link SCARICA.md> |

   Direttiva memorizzata su richiesta dell'utente: vale per TUTTI i video
   da ora in poi (nessun report lungo, solo la tabella).

12. **Grafica dinamica e realistica**: i video NON devono sembrare
   cartoni animati né successioni di immagini statiche. Da usare SEMPRE:
   foto reali (PD/CC0) come base delle scene con movimento Ken Burns
   (zoom/pan lenti), elementi animati (LED che lampeggiano, contatori,
   oggetti che scorrono, impulsi), transizioni fluide, grain/vignetta
   fotografica. I pannelli piatti in stile illustrazione vanno evitati.
   Direttiva memorizzata su richiesta dell'utente: vale per TUTTI i video
   da ora in poi.

13. **Voce empatica**: la voce narrante deve essere calda, empatica e
   accogliente (non robotica né meccanica). Da ora in poi si usa la voce
   Piper **Serena** (`it_IT-serena-medium`, 22050 Hz) con parametri "calda":
   `length_scale=1.10` (ritmo lento e rilassato), `noise_scale=0.7`,
   `noise_w_scale=0.9` (intonazione più espressiva e naturale). Tutte le
   linee vanno comunque verificate con whisper. Direttiva memorizzata su
   richiesta dell'utente: vale per TUTTI i video da ora in poi.

14. **Stile cinematico (standard di rendering)**: ogni video passa da un
   pass filmico applicato a TUTTI i frame, oltre a foto reali, Ken Burns e
   elementi animati (regola 12):
   - **Color grade filmico**: curva a S con luci dorate e ombre fredde
     (LUT per canale: R ×1.05, G ×1.0, B ×0.96);
   - **Bloom** sulle parti luminose (schermi CRT, LCD, LED, barre di
     spettro): soglia ~152, guadagno ~0.5, blur a risoluzione ridotta;
   - **Polvere sospesa in movimento**: ~40 particelle calde (255, 224, 180)
     con drift lento continuo per tutta la durata;
   - **Light leak** radiali caldi cotti nei piatti foto, angoli alternati
     tra una scena e l'altra;
   - **Scrim morbida** in basso (gradiente navy ~125 di alpha): la banda
     dei titoli risalta senza bordi duri;
   - **Ken Burns con easing** smoothstep (t·t·(3−2t)) e micro-flicker da
     proiettore (~1% a 7.3 Hz);
   - la leggibilità resta prioritaria: testi, ricostruzioni di programmi e
     bande titolo NON devono essere coperti dagli effetti (verifica frame
     per frame). Riferimento implementativo: `cinema_pass()` e `light_leak()`
     in `render_emu_anim.py` (progetto Winamp/eMule, commit 1fb8935).

15. **Meno slideshow, più film (movimento vero)**: i video NON devono
   sembrare una sequenza di foto con zoom lento a cui si aggiungono
   pannelli. Ogni scena deve avere **movimento continuo e filmico**:
   - **La camera si muove sempre in modo netto**: dolly-in/push-in
     continuo per tutta la scena (non un loop di zoom), pan laterali con
     deriva, piccoli shake sui momenti d'impatto;
   - **Parallax su più livelli**: primo piano e sfondo separati che si
     muovono a velocità diverse (profondità reale, non un'unica foto che
     zooma);
   - **Almeno un soggetto che AGISCE in ogni scena**: mouse che si muove
     e clicca, finestre che si aprono/chiudono, cavi ondeggianti, LED,
     righe di codice/schermate che scorrono, pacchetti dati che volano
     lungo la rete, barre che si riempiono, orologi che avanzano, oggetti
     che entrano ed escono dall'inquadratura;
   - **Montaggio da film**: transizioni con movimento (whip pan, match
     cut, dip to black tra atti, oggetti che attraversano il taglio), non
     solo crossfade morbido;
   - **Continuità tra le scene**: quando possibile l'elemento animato
     prosegue il suo movimento attraverso il taglio (es. un download che
     avanza, un cavo che ondeggia).
   In pratica: se guardando la scena per 2 secondi l'unica cosa che si
   muove è lo zoom dello sfondo, la scena va rifatta.
   Direttiva memorizzata su richiesta dell'utente: vale per TUTTI i video
   da ora in poi. Reference: `cinema_pass()` in `render_emu_anim.py` per
   il look, con motion aggiuntivo per scena da progettare ad hoc.

16. **Post social con hashtag brevi**: i blocchi di hashtag nei post NON
   devono essere lunghi: massimo ~10 hashtag totali (#formbit24 + tema +
   virali ridotti, vedi regola 5). Richiesta esplicita dell'utente.

17. **Grafica da FILM, mai cartoni animati (regole 12/14/15 riformulate,
   richiesta esplicita ripetuta dall'utente)**: grafica e video dinamici,
   belli e accattivanti, «come se fosse un film, non animazione». NIENTE
   stile cartone/illustrazione piatta: foto reali (PD/CC0) + movimento
   cinematografico + ricostruzioni fotorealistiche. Se una scena sembra un
   cartone animato, va rifatta.

18. **Copertine BELLE**: le copertine devono essere curate e d'impatto:
   foto evocative di qualità (nitide, cinematografiche, mai foto brutte,
   sfocate o banali), composizione curata, titolo grande leggibile. Se la
   foto di partenza è brutta, cercarne una migliore su Wikimedia Commons
   (PD/CC0) o ricostruire la scena in modo fotorealistico.

19. **Logo e outro con CTA in OGNI video (richiesta esplicita utente)**:
   - **Logo Formbit24 in basso a destra, piccolo**, presente in OGNI scena
     del video (watermark costante);
   - **Outro finale con logo CENTRATO** e **CTA**: «Se il video ti è
     piaciuto condividilo, seguici e metti mi piace!» (tutti e tre gli
     inviti: condividere, seguire, mettere mi piace). L'outro è un
     pacchetto grafico curato, non una scheda nera.

20. **Logo natalizio SOLO fino al 6 gennaio**: il logo con cappello di
   Natale (`branding/logo_natale.png`) si usa SOLO fino al **6 gennaio
   (Epifania) incluso**; dal **7 gennaio** si torna al **logo normale**
   (`branding/formbit24_logo.png`, senza cappello) in watermark, outro e
   copertine. Richiesta esplicita dell'utente.

21. **Nuovi argomenti retrotech: SEMPRE un elenco, mai scelta autonoma**
   (richiesta esplicita utente): quando l'utente chiede un nuovo video, NON
   scegliere l'argomento in autonomia. Proporre un **elenco di idee** da cui
   l'utente sceglie, memorizzato in `tools/social_agent/IDEAS_RETROTECH.json`
   (aggiornarlo: rimuovere le idee scelte/produce, aggiungerne di nuove). Gli
   argomenti già trattati NON vanno riproposti.

22. **Presentatore standard «Andrea»: SEMPRE lo stesso, in ogni video**
   (richiesta esplicita utente: «da ora in poi sempre uguale»):
   - il presentatore dei video è **Andrea** e il suo volto/render NON deve
     MAI cambiare: l'unica fonte del personaggio è il modulo
     **`tools/presenter_andrea.py`** (importarlo nei renderer, MAI copiare
     il codice del volto nei singoli progetti);
   - IDENTITÀ FISSA: pelle (222,178,142), capelli scuri (46,36,32),
     occhiali sottili scuri, barba leggera, giacca blu navy con logo F24
     ambra sul petto, luce direzionale chiara a sinistra / ombra a destra;
   - labiale sincronizzato dall'inviluppo RMS del file `tts/<line>.wav`
     a 30 fps; battiti di ciglia con semi fissi; bob/dondolio leggeri;
   - chip nome «ANDREA · FORMBIT24» in alto a sinistra in ogni sua scena;
   - voce di Andrea: **voce maschile** (miro) con impostazioni Empatica
     (regola 13);
   - posizioni possibili nel frame: destra (cxs 0.62), sinistra (cxs 0.38)
     o centro (cxs 0.5), con la grafica sul lato opposto (regola 2);
   - ogni modifica al volto va fatta SOLO nel modulo standard e va
     comunicata all'utente prima di usarla.
