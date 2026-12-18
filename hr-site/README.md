# hr-site

Sito prodotto di TiTech HR, da pubblicare su https://hr.titechdigital.it come progetto Vercel separato con **Root Directory = hr-site**. HTML statico, nessuna build, nessuna libreria.

- `index.html`: home (funzioni, paghe, avvio, prezzi con calcolatore, sicurezza, domande).
- `assets/hr.css`, `assets/hr.js`: stile e script (menu mobile, calcolatore dei prezzi).
- L'app vera è su https://cloudhr.titechdigital.it (pulsante "Accedi").
- Gli importi del cedolino d'esempio vengono dal motore paghe (RAL 28.000 €, 14 mensilità, marzo 2026, senza addizionali).
- Gli stati di F24, UniEmens e CU vanno aggiornati quando i file passano i controlli ufficiali.
- Prezzi: Persone 3,50 €/dipendente/mese (min. 30 €), Persone + Paghe 9 € (min. 80 €), avvio 450 €. Se cambiano, aggiornare anche il JSON-LD in `index.html` e `assets/hr.js`.
