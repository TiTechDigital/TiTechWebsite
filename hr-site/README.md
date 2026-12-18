# hr-site

Sito prodotto di TiTech HR, da pubblicare su https://hr.titechdigital.it come progetto Vercel separato con **Root Directory = hr-site**. HTML statico, nessuna build su Vercel, nessuna libreria.

Le pagine si generano da `tools/hr_site/` (testata con menu a tendina, menu mobile e piè di pagina condivisi):

    python3 tools/hr_site/build.py

- Pagine: `/`, `/funzioni/`, `/paghe/`, `/consulenti/`, `/prezzi/`, `/sicurezza/`, `404.html`, più `sitemap.xml`.
- `assets/hr.css`, `assets/hr.js`: stile e script (menu a tendina, menu mobile, schede del tour, calcolatore dei prezzi). Non modificare a mano gli HTML: si rigenerano.
- L'app vera è su https://cloudhr.titechdigital.it (pulsante "Accedi").
- Le cifre dei cedolini d'esempio vengono dal motore paghe (vedi l'intestazione di `tools/hr_site/build.py`).
- Gli stati di F24, UniEmens e CU vanno aggiornati quando i file passano i controlli ufficiali.
- Prezzi: Persone 3,50 €/dipendente/mese (min. 30 €), Persone + Paghe 9 € (min. 80 €), avvio 450 €. Se cambiano: `build.py` (testi e JSON-LD) e `assets/hr.js`.
