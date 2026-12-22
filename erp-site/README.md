# erp-site

Sito di marketing di TiTechERP, pubblicato su https://erp.titechdigital.it. HTML statico, nessuna build. È su Amazon (bucket S3 `titecherp-site-018071864882`, distribuzione CloudFront `EKJMZJBLQO7IA`), non su Vercel: **il push su `main` non lo aggiorna**. Dopo una modifica vanno copiati nel bucket i file cambiati di questa cartella (senza `README.md`, `vercel.json` e `tools/`) e va svuotata la cache con un'invalidazione `/*`.

- Home, funzioni, Stokka Connection, fattura elettronica e blog.
- Gli stati delle funzioni (Pronto / In prova / Da verificare) vengono dalla documentazione di ERPTiTech: aggiornarli quando cambiano.
- Il sito principale (www.titechdigital.it) non serve questa cartella.
