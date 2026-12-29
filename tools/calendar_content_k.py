# -*- coding: utf-8 -*-
"""Calendar articles, batch K (29 Dec 2026): year-end stock count, email on the company's own domain (SPF, DKIM, DMARC),
and phishing with the changed-IBAN fraud.

No invented figures: every number in an example is labelled as an example. Sources:
- stock count: Civil Code art. 2217 and 2426, DPR 600/1973 art. 14 and 15, DPR 695/1996 art. 1 as amended by DL 146/2021
  (stock threshold 1,100,000 euros);
- email: Google's sender guidelines, support.google.com/mail/answer/81126;
- phishing: the Garante's data breach page (72 hours, art. 33 GDPR) and the Polizia Postale advice on changed IBANs."""
from calendar_content import checks

GOOGLE = 'https://support.google.com/mail/answer/81126'
GARANTE = 'https://www.garanteprivacy.it/data-breach'

ARTICLES = [
    # ---------------------------------------------------------------- year-end stock count
    {'day': 113, 'pub': '2026-12-29', 'slot': 'A',
     'it': {'slug': 'inventario-fine-anno-magazzino', 'section': 'Magazzino', 'minutes': 5,
            'title': 'Inventario di fine anno in magazzino: come prepararlo e farlo bene',
            'description': "Come organizzare l'inventario di fine anno: preparazione, conta alla cieca, merce in viaggio o presso terzi, differenze e cosa consegnare al commercialista.",
            'card': "Cosa preparare prima, come contare senza fermare tutto e come riportare al 31 dicembre una conta fatta a gennaio.",
            'keywords': 'inventario fine anno, inventario magazzino 31 dicembre, inventario annuale magazzino, rimanenze finali, conta fisica magazzino',
            'lead': "L'inventario di fine anno serve al bilancio, ma è anche l'unico giorno in cui tutto il magazzino viene guardato pezzo per pezzo. Ecco come prepararlo, come contare e cosa fare se la conta slitta ai primi giorni di gennaio.",
            'takeaways': [("La preparazione vale metà del lavoro.", "Un magazzino in ordine si conta molto più in fretta."),
                          ("Chi conta non vede la quantità attesa.", "Altrimenti tende a confermarla."),
                          ("Si può contare a gennaio.", "Basta ricostruire i movimenti fino al 31 dicembre."),
                          ("Le differenze vanno spiegate.", "Correggere il numero senza cercare la causa le fa tornare.")],
            'sections': [
                ('perche', "Perché si fa", "Un obbligo, e un'occasione.", [
                    "<p>Il Codice civile (art. 2217) chiede all'imprenditore di redigere l'inventario ogni anno. La norma fiscale (art. 15 del DPR 600/1973) aggiunge che i beni vanno raggruppati in categorie omogenee per natura e valore, con il valore di ciascun gruppo. Un totale unico scritto a mano, senza dettaglio, non basta: le distinte usate per arrivarci vanno conservate.</p>",
                    "<p>C'è poi un obbligo diverso, la contabilità di magazzino tenuta durante l'anno. Riguarda solo chi supera insieme, per due esercizi consecutivi, 5.164.568,99 euro di ricavi e 1.100.000 euro di rimanenze. Se sei vicino a questi valori, parlane con il commercialista: qui diamo un quadro generale, non un parere fiscale."
                    "</p>"]),
                ('prima', "Cosa preparare prima", "Una settimana prima, non la mattina stessa.", [
                    "<ol><li><strong>Metti in ordine</strong>: ogni articolo al suo posto, un solo codice per scaffale dove possibile.</li>"
                    "<li><strong>Chiudi i documenti aperti</strong>: carichi non registrati, DDT non confermati, resi in attesa.</li>"
                    "<li><strong>Separa la merce che non è tua</strong>: conto lavorazione, conto deposito, riparazioni dei clienti.</li>"
                    "<li><strong>Chiedi conferma scritta della merce tua presso terzi</strong>: terzisti, depositi, agenti con campionario.</li>"
                    "<li><strong>Isola danneggiati, scaduti e fermi da tempo</strong>: si contano, ma il loro valore va discusso a parte.</li>"
                    "<li><strong>Dividi il magazzino in zone</strong> e assegna ogni zona a una coppia di persone.</li></ol>"]),
                ('conta', "Come contare", "Quattro regole semplici.", checks([
                    ("Conta alla cieca", "Chi conta riceve ubicazione e articolo, non la quantità attesa."),
                    ("Movimenti fermi", "Mentre si conta una zona, da lì non entra e non esce niente."),
                    ("Zona contata, zona segnata", "Un'etichetta colorata evita di contare due volte o di saltare uno scaffale."),
                    ("Seconda conta sulle differenze", "La fa un'altra persona, prima di correggere il sistema.")]) + [
                    "<p>Attenzione alle unità di misura: pezzi, confezioni e cartoni sono la causa più banale di una differenza grande. Scrivile sul foglio o falle vedere sul palmare. Se usi i <a href=\"/blog/codici-a-barre-magazzino-piccole-imprese/\">codici a barre</a>, questo errore quasi sparisce.</p>"]),
                ('gennaio', "Se conti a gennaio", "Come tornare al 31 dicembre.", [
                    "<p>Molte aziende contano nei primi giorni dell'anno, quando il magazzino è più tranquillo. Va bene, purché si ricostruisca la quantità al 31 dicembre:</p>",
                    "<p><strong>Quantità al 31 dicembre = quantità contata, meno le entrate dopo il 31 dicembre, più le uscite dopo il 31 dicembre.</strong></p>",
                    "<p>Un esempio: il 4 gennaio conti 120 pezzi. Dal primo gennaio ne sono entrati 30 e usciti 20. Al 31 dicembre ce n'erano 120 meno 30 più 20, cioè 110. Per farlo servono movimenti registrati con la data giusta: è il motivo per cui i documenti si chiudono prima.</p>",
                    "<p>Controlla anche la merce in viaggio a cavallo dell'anno. Di chi è il 31 dicembre dipende dagli accordi di consegna, non da dove si trova il camion.</p>"]),
                ('differenze', "Cosa fare con le differenze", "Prima la causa, poi la correzione.", [
                    "<p>Ordina le differenze per valore e parti dalle più alte. Le cause più comuni sono poche:</p>",
                    "<ul><li>un carico o uno scarico mai registrato;</li><li>merce messa nell'ubicazione sbagliata, quindi un meno da una parte e un più dall'altra;</li><li>un reso rientrato sullo scaffale ma non nel sistema;</li><li>pezzi e confezioni scambiati;</li><li>rotture non segnalate.</li></ul>",
                    "<p>Quando correggi, scrivi la causa accanto alla rettifica. A fine lavoro avrai un elenco di cose da sistemare, più utile del numero finale. Per approfondire c'è la guida agli <a href=\"/blog/errori-magazzino-pmi-come-evitarli/\">errori di magazzino</a>.</p>"]),
                ('valore', "Cosa consegnare al commercialista", "Quantità, valori e note.", [
                    "<ul><li>L'elenco degli articoli con codice, descrizione, unità di misura, quantità e valore, diviso per categorie.</li><li>La merce tua presso terzi e quella di terzi presso di te, in due elenchi separati.</li><li>L'elenco di danneggiati, scaduti e fermi, con una nota sul loro stato.</li><li>I fogli di conta firmati, o l'esportazione dal software.</li></ul>",
                    "<p>Il criterio di valore si decide con lui. Il Codice civile (art. 2426) ammette per i beni fungibili il costo medio ponderato, il FIFO e il LIFO, e chiede di usare il valore di mercato quando è più basso del costo. Il criterio non si cambia da un anno all'altro senza motivo. Anche buttare la merce obsoleta ha regole proprie: chiedi prima di farlo.</p>"]),
                ('prossimo', "Per non arrivarci così l'anno prossimo", "Contare poco, spesso.", [
                    "<p>Con l'<a href=\"/blog/inventario-ciclico-magazzino/\">inventario ciclico</a> si contano poche ubicazioni al giorno durante l'anno. Le differenze emergono quando la causa è ancora fresca e a dicembre resta molto meno da verificare. Il nostro <a href=\"/stokka/\">Stokka WMS</a> registra ogni movimento e gestisce gli inventari dal palmare; se il tuo magazzino è piccolo e gli articoli sono pochi, un foglio ben tenuto può ancora bastare.</p>"])],
            'faq': [("L'inventario va fatto proprio il 31 dicembre?", "No. Si può contare qualche giorno prima o dopo, se i movimenti nel frattempo sono registrati e permettono di ricostruire la quantità al 31 dicembre."),
                    ("Bisogna chiudere il magazzino?", "Non per forza tutto: si può contare una zona alla volta, bloccando i movimenti solo in quella zona."),
                    ("Entro quando va firmato l'inventario?", "Il Codice civile indica tre mesi dal termine per la presentazione della dichiarazione dei redditi. Verifica la data esatta con il commercialista."),
                    ("La merce presso un terzista va contata?", "Sì, se è tua. Fatti mandare una conferma scritta con codici e quantità alla data del 31 dicembre.")],
            'related': [('/blog/inventario-ciclico-magazzino/', 'Inventario ciclico', 'Contare un po\' ogni giorno.'), ('/blog/errori-magazzino-pmi-come-evitarli/', 'Errori di magazzino', 'Da dove nascono e come evitarli.'), ('/blog/da-excel-a-wms-quando-passare/', 'Da Excel a un WMS', 'Quando è il momento di passare.')],
            'cta_title': "Vuoi un inventario più leggero l'anno prossimo?", 'cta_text': "Raccontaci quanti articoli hai e come conti oggi. Ti diciamo se serve un software o se basta organizzarsi meglio.", 'cta_link': ('/stokka/', 'Scopri Stokka WMS')},
     'en': {'slug': 'year-end-stock-count-warehouse', 'section': 'Warehouse', 'minutes': 5,
            'title': 'Year-end stock count: how to prepare it and get it right',
            'description': 'How to organise the year-end stock count: preparation, blind counting, goods in transit or held by others, differences, and what to give your accountant.',
            'card': 'What to prepare, how to count without stopping everything, and how to bring a January count back to 31 December.',
            'keywords': 'year-end stock count, annual stocktake, physical inventory 31 December, closing stock Italy, blind count warehouse',
            'lead': 'The year-end count is needed for the accounts, but it is also the one day when the whole warehouse is looked at piece by piece. Here is how to prepare it, how to count, and what to do if the count slips into January.',
            'takeaways': [("Preparation is half the work.", "A tidy warehouse is much quicker to count."),
                          ("Counters do not see the expected quantity.", "Otherwise they tend to confirm it."),
                          ("You can count in January.", "Just rebuild the movements back to 31 December."),
                          ("Differences need an explanation.", "Fixing the number without finding the cause brings them back.")],
            'sections': [
                ('why', 'Why it is done', 'A duty, and an opportunity.', [
                    "<p>In Italy the Civil Code (art. 2217) requires a business to draw up an inventory every year. Tax law (art. 15 of Presidential Decree 600/1973) adds that goods must be grouped into categories of similar nature and value, with a value for each group. A single handwritten total is not enough: keep the lists behind it.</p>",
                    "<p>Keeping stock accounts throughout the year is a separate duty. It applies only to companies that exceed both 5,164,568.99 euros of revenue and 1,100,000 euros of stock for two financial years in a row. If you are close to these values, talk to your accountant: this is a general overview, not tax advice.</p>"]),
                ('before', 'What to prepare', 'A week before, not that morning.', [
                    "<ol><li><strong>Tidy up</strong>: every item in its place, one code per shelf where possible.</li><li><strong>Close open documents</strong>: unrecorded receipts, unconfirmed delivery notes, pending returns.</li><li><strong>Set aside goods that are not yours</strong>: subcontracting, consignment stock, customer repairs.</li><li><strong>Ask for written confirmation of your goods held by others</strong>: subcontractors, depots, agents with samples.</li><li><strong>Isolate damaged, expired and slow stock</strong>: it is counted, but its value is discussed separately.</li><li><strong>Split the warehouse into zones</strong> and give each one to a pair of people.</li></ol>"]),
                ('count', 'How to count', 'Four simple rules.', checks([
                    ("Count blind", "Counters get the location and the item, not the expected quantity."),
                    ("Freeze movements", "While a zone is being counted, nothing goes in or out of it."),
                    ("Mark counted zones", "A coloured label prevents double counts and missed shelves."),
                    ("Recount the differences", "A different person does it, before the system is corrected.")]) + [
                    "<p>Watch the units: pieces, packs and boxes are the most ordinary cause of a large difference. Write them on the sheet or show them on the handheld. With <a href=\"/en/blog/barcodes-warehouse-small-business/\">barcodes</a> this mistake almost disappears.</p>"]),
                ('january', 'If you count in January', 'Getting back to 31 December.', [
                    "<p>Many companies count in the first days of the year, when the warehouse is quieter. That is fine, as long as you rebuild the quantity at 31 December:</p>",
                    "<p><strong>Quantity at 31 December = quantity counted, minus receipts after 31 December, plus issues after 31 December.</strong></p>",
                    "<p>An example: on 4 January you count 120 pieces. Since 1 January, 30 came in and 20 went out. At 31 December there were 120 minus 30 plus 20, so 110. This only works if movements carry the right date, which is why documents are closed first.</p>",
                    "<p>Check goods in transit over the new year too. Who owned them on 31 December depends on the delivery terms, not on where the lorry was.</p>"]),
                ('differences', 'What to do with differences', 'The cause first, then the correction.', [
                    "<p>Sort differences by value and start from the top. The usual causes are few:</p>",
                    "<ul><li>a receipt or issue that was never recorded;</li><li>goods put in the wrong location, so a minus here and a plus there;</li><li>a return put back on the shelf but not in the system;</li><li>pieces and packs mixed up;</li><li>breakages nobody reported.</li></ul>",
                    "<p>When you correct, write the cause next to the adjustment. You end up with a list of things to fix, which is worth more than the final number. See also the guide to <a href=\"/en/blog/warehouse-errors-smes-how-to-avoid/\">warehouse errors</a>.</p>"]),
                ('value', 'What to give your accountant', 'Quantities, values and notes.', [
                    "<ul><li>The item list with code, description, unit, quantity and value, split by category.</li><li>Your goods held by others and other people's goods held by you, in two separate lists.</li><li>Damaged, expired and slow stock, with a note on its condition.</li><li>Signed count sheets, or the export from the software.</li></ul>",
                    "<p>Agree the valuation method together. For interchangeable goods the Civil Code (art. 2426) allows weighted average cost, FIFO and LIFO, and asks for market value when it is lower than cost. The method is not changed from year to year without a reason. Disposing of obsolete goods has its own rules too: ask before you do it.</p>"]),
                ('next', 'Making next year easier', 'Count a little, often.', [
                    "<p>With <a href=\"/en/blog/warehouse-cycle-counting-guide/\">cycle counting</a> you count a few locations a day through the year. Differences show up while the cause is still fresh, and December has much less left to check. Our <a href=\"/en/stokka/\">Stokka WMS</a> records every movement and handles stock counts from the handheld; if your warehouse is small and items are few, a well-kept spreadsheet may still be enough.</p>"])],
            'faq': [("Does the count have to happen on 31 December?", "No. You can count a few days before or after, if movements in between are recorded and let you rebuild the quantity at 31 December."),
                    ("Do we have to close the warehouse?", "Not all of it: you can count one zone at a time and freeze movements only there."),
                    ("When must the inventory be signed in Italy?", "The Civil Code gives three months from the deadline for filing the income tax return. Check the exact date with your accountant."),
                    ("Should goods held by a subcontractor be counted?", "Yes, if they are yours. Ask for a written confirmation with codes and quantities at 31 December.")],
            'related': [('/en/blog/warehouse-cycle-counting-guide/', 'Cycle counting', 'Counting a little every day.'), ('/en/blog/warehouse-errors-smes-how-to-avoid/', 'Warehouse errors', 'Where they start and how to avoid them.'), ('/en/blog/from-excel-to-wms-when-to-switch/', 'From Excel to a WMS', 'When it is time to switch.')],
            'cta_title': 'Want a lighter count next year?', 'cta_text': 'Tell us how many items you have and how you count today. We will tell you whether you need software or just better organisation.', 'cta_link': ('/en/stokka/', 'Discover Stokka WMS')}},
    # ---------------------------------------------------------------- email on own domain
    {'day': 114, 'pub': '2026-12-29', 'slot': 'B',
     'it': {'slug': 'email-aziendale-dominio-spf-dkim-dmarc', 'section': 'Siti web', 'minutes': 5,
            'title': 'Email aziendale con il proprio dominio: SPF, DKIM e DMARC spiegati semplici',
            'description': "Perché usare un'email con il dominio dell'azienda, cosa sono SPF, DKIM e DMARC e in che ordine attivarli per non finire nello spam. Guida pratica per PMI.",
            'card': "Perché i preventivi finiscono nello spam e i tre record DNS che dicono al mondo quali email sono davvero tue.",
            'keywords': 'email aziendale con dominio, SPF DKIM DMARC, email finisce nello spam, email professionale, record DNS email',
            'lead': "Mandi un preventivo e il cliente non risponde. Forse non gli interessa, forse è finito nello spam. Tre impostazioni del dominio aiutano chi riceve a capire che quella email è davvero tua: ecco cosa fanno, senza gergo.",
            'takeaways': [("L'email segue il dominio.", "Se cambi fornitore, l'indirizzo resta tuo."),
                          ("SPF dice chi può spedire.", "È l'elenco dei servizi autorizzati."),
                          ("DKIM firma il messaggio.", "Chi riceve può verificare la firma."),
                          ("DMARC decide cosa fare se i conti non tornano.", "E ti manda i rapporti.")],
            'sections': [
                ('dominio', "Perché un'email con il tuo dominio", "Tre motivi concreti.", checks([
                    ("Riconoscibilità", "info@tuaazienda.it dice chi sei; un indirizzo gratuito può averlo aperto chiunque."),
                    ("Controllo", "Le caselle sono dell'azienda: quando una persona va via, la casella resta."),
                    ("Continuità", "Puoi cambiare fornitore di posta senza cambiare indirizzo sui biglietti da visita.")]) + [
                    "<p>Una condizione vale più di tutte: il <a href=\"/domini/\">dominio</a> deve essere intestato alla tua azienda, non a chi ti ha fatto il sito.</p>"]),
                ('tre', "SPF, DKIM e DMARC", "Tre record nel DNS del dominio.", [
                    "<ul><li><strong>SPF</strong> è l'elenco dei server che possono spedire a nome del tuo dominio. Se usi un servizio di posta e uno di newsletter, devono esserci entrambi.</li><li><strong>DKIM</strong> aggiunge a ogni messaggio una firma digitale. Chi riceve la controlla con una chiave pubblicata nel DNS e vede se il messaggio è stato modificato.</li><li><strong>DMARC</strong> collega le due cose all'indirizzo che il destinatario legge nel mittente. Dice cosa fare con i messaggi che non superano i controlli e a chi inviare i rapporti.</li></ul>",
                    "<p>Un paragone: SPF è l'elenco dei corrieri autorizzati, DKIM è il sigillo sul pacco, DMARC è l'istruzione alla portineria su cosa fare con un pacco senza sigillo.</p>"]),
                ('regole', "Cosa chiede Gmail", "Le regole pubblicate da Google.", [
                    "<p>Le <a href=\"" + GOOGLE + "\" rel=\"noopener\" target=\"_blank\">linee guida di Google per i mittenti</a> chiedono a chiunque scriva a caselle Gmail personali di avere almeno SPF o DKIM. A chi arriva a circa 5.000 messaggi al giorno verso Gmail le chiedono tutte e tre, DMARC compreso.</p>",
                    "<p>Una piccola impresa non arriva a quei numeri, ma configurare tutto conviene lo stesso: costa poco e rende più difficile a un truffatore scrivere usando il tuo dominio.</p>"]),
                ('ordine', "In che ordine attivarli", "Senza bloccare la posta buona.", [
                    "<ol><li><strong>Elenca chi spedisce per te</strong>: posta, newsletter, gestionale che invia le fatture, modulo del sito, negozio online.</li><li><strong>Pubblica un solo record SPF</strong> che li comprenda tutti. Due record SPF sullo stesso dominio sono un errore.</li><li><strong>Attiva DKIM</strong> nel pannello di ciascun servizio e copia nel DNS i record che ti dà.</li><li><strong>Aggiungi DMARC in sola osservazione</strong> (<code>p=none</code>): non blocca niente e inizi a ricevere i rapporti.</li><li><strong>Leggi i rapporti per qualche settimana</strong> e sistema i servizi legittimi che mancano.</li><li><strong>Stringi la regola</strong>: prima <code>p=quarantine</code>, poi, se tutto è a posto, <code>p=reject</code>.</li></ol>",
                    "<p>L'errore classico è partire dall'ultimo passo: se il gestionale non è nell'elenco, le tue fatture iniziano a essere rifiutate.</p>"]),
                ('controllo', "Come controllare se è tutto a posto", "Bastano due minuti.", [
                    "<p>Manda un messaggio a una casella Gmail, aprilo dal computer e scegli «Mostra originale» dal menu del messaggio. In alto trovi l'esito di SPF, DKIM e DMARC: devono risultare tutti superati. Ripeti la prova da ogni servizio che spedisce per te, non solo dalla posta.</p>"]),
                ('limiti', "Cosa non risolvono", "Lo spam ha anche altre cause.", [
                    "<ul><li>Non rendono interessante un messaggio: se in molti ti segnalano come spam, la reputazione scende comunque.</li><li>Non sistemano una lista di indirizzi comprata o mai aggiornata.</li><li>Non fermano chi registra un dominio simile al tuo, con una lettera diversa.</li><li>Non proteggono una casella con una password debole: per quello serve la <a href=\"/blog/verifica-in-due-passaggi-app-autenticazione-guida/\">verifica in due passaggi</a>.</li></ul>"])],
            'faq': [("Posso farlo da solo?", "Sì, se hai accesso al DNS del dominio e ai pannelli dei servizi che spediscono per te. Se non sai chi gestisce il DNS, è la prima cosa da scoprire."),
                    ("Quanto tempo ci vuole perché funzioni?", "Le modifiche al DNS di solito si vedono entro poche ore, a volte entro uno o due giorni. La fase di osservazione di DMARC richiede invece qualche settimana."),
                    ("Rischio di perdere le email in arrivo?", "SPF, DKIM e DMARC riguardano la posta che spedisci. Quella in arrivo dipende da altri record, chiamati MX: non toccarli mentre fai questo lavoro."),
                    ("Con questi record non finirò più nello spam?", "Nessuno può garantirlo. Tolgono una causa frequente; contano anche contenuto, reputazione e qualità degli indirizzi.")],
            'related': [('/domini/', 'TiTech Domains', 'Registra e gestisci i tuoi domini.'), ('/blog/phishing-iban-modificato-come-difendersi/', 'Phishing e IBAN modificato', 'Le regole che fermano la truffa.'), ('/blog/come-scegliere-hosting-sito-web/', 'Come scegliere un hosting', 'Cosa controllare prima di firmare.')],
            'cta_title': 'Le tue email arrivano?', 'cta_text': "Scrivici da quale dominio spedisci e con quali servizi. Controlliamo i record e ti diciamo cosa manca.", 'cta_link': ('/domini/', 'I domini con TiTech')},
     'en': {'slug': 'business-email-domain-spf-dkim-dmarc', 'section': 'Websites', 'minutes': 5,
            'title': 'Business email on your own domain: SPF, DKIM and DMARC made simple',
            'description': 'Why to use an email address on your company domain, what SPF, DKIM and DMARC are, and the order to set them up so you stay out of spam. A guide for SMEs.',
            'card': 'Why quotes end up in spam, and the three DNS records that tell the world which emails are really yours.',
            'keywords': 'business email own domain, SPF DKIM DMARC explained, emails going to spam, professional email, email DNS records',
            'lead': 'You send a quote and the customer never replies. Maybe they are not interested, maybe it went to spam. Three domain settings help the recipient see that the email is really yours: here is what they do, without jargon.',
            'takeaways': [("Email follows the domain.", "Change provider and the address stays yours."), ("SPF says who may send.", "It is the list of authorised services."), ("DKIM signs the message.", "The recipient can check the signature."), ("DMARC decides what happens when checks fail.", "And it sends you reports.")],
            'sections': [
                ('domain', 'Why email on your own domain', 'Three practical reasons.', checks([
                    ("Recognition", "info@yourcompany.com says who you are; anyone can open a free address."), ("Control", "Mailboxes belong to the company: when someone leaves, the mailbox stays."), ("Continuity", "You can change email provider without changing the address on your business cards.")]) + [
                    "<p>One condition matters most: the <a href=\"/en/domains/\">domain</a> must be registered to your company, not to whoever built your website.</p>"]),
                ('three', 'SPF, DKIM and DMARC', 'Three records in the domain DNS.', [
                    "<ul><li><strong>SPF</strong> lists the servers allowed to send on behalf of your domain. If you use one service for mail and another for newsletters, both must be there.</li><li><strong>DKIM</strong> adds a digital signature to every message. The recipient checks it with a key published in the DNS and sees whether the message was altered.</li><li><strong>DMARC</strong> ties both to the sender address people actually read. It says what to do with messages that fail the checks and where to send reports.</li></ul>",
                    "<p>Think of parcels: SPF is the list of authorised couriers, DKIM is the seal on the box, DMARC is the instruction to reception about boxes without a seal.</p>"]),
                ('rules', 'What Gmail asks for', 'The rules published by Google.', [
                    "<p><a href=\"" + GOOGLE + "\" rel=\"noopener\" target=\"_blank\">Google's sender guidelines</a> ask everyone who writes to personal Gmail accounts to have at least SPF or DKIM. Those sending around 5,000 messages a day to Gmail need all three, DMARC included.</p>",
                    "<p>A small company will not reach those numbers, but setting everything up is still worth it: it costs little and makes it harder for a fraudster to write using your domain.</p>"]),
                ('order', 'The order to follow', 'Without blocking good mail.', [
                    "<ol><li><strong>List who sends for you</strong>: mail, newsletters, the ERP that sends invoices, the website form, the online shop.</li><li><strong>Publish a single SPF record</strong> covering all of them. Two SPF records on one domain are an error.</li><li><strong>Turn on DKIM</strong> in each service's panel and copy the records it gives you into the DNS.</li><li><strong>Add DMARC in observation mode</strong> (<code>p=none</code>): it blocks nothing and reports start to arrive.</li><li><strong>Read the reports for a few weeks</strong> and fix any legitimate service that is missing.</li><li><strong>Tighten the rule</strong>: first <code>p=quarantine</code>, then, if all is well, <code>p=reject</code>.</li></ol>",
                    "<p>The classic mistake is starting from the last step: if the ERP is not on the list, your invoices start being refused.</p>"]),
                ('check', 'How to check it works', 'It takes two minutes.', [
                    "<p>Send a message to a Gmail account, open it on a computer and choose \"Show original\" from the message menu. The results for SPF, DKIM and DMARC are at the top: all should pass. Repeat from every service that sends for you, not just your mailbox.</p>"]),
                ('limits', 'What they do not solve', 'Spam has other causes too.', [
                    "<ul><li>They do not make a message interesting: if many people report you as spam, your reputation still drops.</li><li>They do not repair a bought or outdated address list.</li><li>They do not stop someone registering a lookalike domain with one letter changed.</li><li>They do not protect a mailbox with a weak password: that takes <a href=\"/en/blog/two-step-verification-authenticator-app-guide/\">two-step verification</a>.</li></ul>"])],
            'faq': [("Can I do it myself?", "Yes, if you have access to the domain DNS and to the panels of the services that send for you. If you do not know who manages the DNS, find that out first."),
                    ("How long until it works?", "DNS changes usually show within a few hours, sometimes a day or two. The DMARC observation phase takes a few weeks."),
                    ("Could I lose incoming email?", "SPF, DKIM and DMARC concern the mail you send. Incoming mail depends on other records, called MX: leave them alone while you do this."),
                    ("Will I never land in spam again?", "Nobody can guarantee that. These records remove a frequent cause; content, reputation and list quality matter too.")],
            'related': [('/en/domains/', 'TiTech Domains', 'Register and manage your domains.'), ('/en/blog/phishing-changed-iban-fraud-small-business/', 'Phishing and changed IBANs', 'The rules that stop the fraud.'), ('/en/blog/how-to-choose-website-hosting/', 'How to choose hosting', 'What to check before you sign.')],
            'cta_title': 'Are your emails arriving?', 'cta_text': 'Tell us which domain you send from and with which services. We check the records and tell you what is missing.', 'cta_link': ('/en/domains/', 'Domains with TiTech')}},
    # ---------------------------------------------------------------- phishing
    {'day': 115, 'pub': '2026-12-29', 'slot': 'C',
     'it': {'slug': 'phishing-iban-modificato-come-difendersi', 'section': 'Sicurezza', 'minutes': 5,
            'title': 'Phishing e IBAN modificato: come difendere una piccola impresa',
            'description': "Come funziona la truffa dell'IBAN modificato, come riconoscere un'email di phishing e quali regole semplici adottare in azienda. Cosa fare nella prima ora.",
            'card': "La truffa più costosa arriva dentro una conversazione vera. Le regole che la fermano e cosa fare nella prima ora.",
            'keywords': 'phishing aziende, truffa IBAN modificato, email falsa fornitore, sicurezza informatica piccole imprese, business email compromise',
            'lead': "Un fornitore che conosci ti scrive che ha cambiato banca. La conversazione è quella giusta, la fattura anche. L'IBAN no. Ecco come funziona questa truffa e quali regole la fermano, anche senza un reparto informatico.",
            'takeaways': [("Un cambio di IBAN si conferma a voce.", "Chiamando un numero che avevi già."),
                          ("L'urgenza è un segnale.", "Chi truffa non vuole che tu abbia tempo di controllare."),
                          ("La casella di posta va protetta per prima.", "Verifica in due passaggi per tutti."),
                          ("Conta la prima ora.", "Banca subito, poi denuncia.")],
            'sections': [
                ('come', "Come funziona la truffa dell'IBAN", "Spesso parte da una casella vera.", [
                    "<ol><li>Il truffatore ottiene la password di una casella, tua o del fornitore, di solito con un'email di phishing.</li><li>Legge la posta in silenzio e aspetta una fattura da pagare.</li><li>Risponde nella conversazione vera, o da un indirizzo quasi identico, con un nuovo IBAN.</li><li>Il pagamento parte. Ci si accorge dell'errore quando il fornitore sollecita.</li></ol>",
                    "<p>Per questo «controlla se l'email è scritta male» non basta più: il testo può essere perfetto, e la conversazione autentica.</p>"]),
                ('segnali', "I segnali da riconoscere", "Nessuno è una prova, due insieme fermano tutto.", checks([
                    ("Dati di pagamento cambiati", "Nuovo IBAN, nuova banca, conto in un altro Paese."),
                    ("Fretta o riservatezza", "«Entro oggi», «non parlarne con nessuno», «sono in riunione»."),
                    ("Mittente quasi giusto", "Una lettera diversa nel dominio, o un nome noto con un indirizzo sconosciuto."),
                    ("Richiesta di accesso", "Un link che porta a una pagina dove inserire la password."),
                    ("Allegato inatteso", "Una fattura o un corriere che non aspettavi.")])),
                ('regole', "Cinque regole da scrivere e appendere", "Funzionano perché valgono per tutti, titolare compreso.", [
                    "<ol><li><strong>Ogni cambio di IBAN si conferma al telefono</strong>, chiamando un numero già in rubrica e mai quello scritto nell'email.</li><li><strong>Sopra un importo deciso da voi servono due persone</strong> per autorizzare un bonifico.</li><li><strong>Nessuna password si inserisce da un link ricevuto</strong>: si apre il sito digitando l'indirizzo.</li><li><strong>Verifica in due passaggi</strong> su posta, banca e gestionale. Qui c'è la <a href=\"/blog/verifica-in-due-passaggi-app-autenticazione-guida/\">guida passo per passo</a>.</li><li><strong>Chi segnala un errore non viene punito</strong>: un clic confessato dopo cinque minuti fa molti meno danni di uno scoperto dopo un mese.</li></ol>"]),
                ('tecnica', "Le protezioni tecniche di base", "Poche, ma fatte.", [
                    "<ul><li>SPF, DKIM e DMARC sul dominio, così è più difficile scrivere fingendosi voi: li spieghiamo nella guida all'<a href=\"/blog/email-aziendale-dominio-spf-dkim-dmarc/\">email aziendale</a>.</li><li>Una casella per persona, non una password condivisa in ufficio.</li><li>Accessi chiusi il giorno stesso in cui qualcuno lascia l'azienda.</li><li>Un controllo periodico delle regole di inoltro automatico: i truffatori ne creano per ricevere copia della posta.</li><li>Una copia dei dati scollegata dalla rete, provata davvero almeno ogni tanto.</li></ul>"]),
                ('ora', "Se è successo: la prima ora", "In quest'ordine.", [
                    "<ol><li><strong>Chiama la banca</strong> e chiedi il richiamo del bonifico. Non è garantito, ma più passa il tempo meno è probabile.</li><li><strong>Cambia la password della casella</strong> da un computer sicuro, chiudi tutte le sessioni aperte e cancella le regole di inoltro sconosciute.</li><li><strong>Avvisa il fornitore</strong> per telefono: la casella violata potrebbe essere la sua.</li><li><strong>Conserva tutto</strong>: email originali, fatture, ricevute. Non cancellare i messaggi.</li><li><strong>Sporgi denuncia</strong> alla Polizia Postale.</li></ol>",
                    "<p>Se nella casella c'erano dati di clienti o dipendenti, può trattarsi di una violazione di dati personali. In quel caso, salvo che il rischio per le persone sia improbabile, va notificata al <a href=\"" + GARANTE + "\" rel=\"noopener\" target=\"_blank\">Garante privacy</a> entro 72 ore da quando ne vieni a conoscenza. Senti subito il tuo consulente privacy.</p>"]),
                ('prova', "Una prova da fare domani", "Dieci minuti in riunione.", [
                    "<p>Chiedi a chi fa i pagamenti: «Se domani un fornitore ti scrive che ha cambiato IBAN, cosa fai?». Se la risposta non è «lo chiamo al numero che ho io», avete trovato la cosa da sistemare, e non costa niente.</p>"])],
            'faq': [("La banca restituisce i soldi?", "Non è automatico. Un bonifico autorizzato da te, anche se con l'inganno, è difficile da recuperare: per questo conta chiamare subito. Per un caso concreto senti un legale."),
                    ("L'antivirus non basta?", "Aiuta contro gli allegati dannosi, ma un'email con un IBAN sbagliato non contiene nessun virus."),
                    ("Siamo in tre, interessiamo davvero ai truffatori?", "Sì. Molti attacchi sono automatici e le aziende piccole spesso hanno meno controlli sui pagamenti."),
                    ("La PEC è sicura?", "Dà valore legale a invio e consegna, ma non garantisce che il contenuto sia onesto: anche una casella PEC può essere violata. La regola della telefonata vale anche lì.")],
            'related': [('/blog/verifica-in-due-passaggi-app-autenticazione-guida/', 'Verifica in due passaggi', 'Come attivarla, passo per passo.'), ('/blog/email-aziendale-dominio-spf-dkim-dmarc/', 'Email aziendale: SPF, DKIM, DMARC', 'I tre record da attivare.'), ('/blog/app-create-con-ai-rischi-sicurezza/', 'App create con AI: i rischi', 'I controlli da fare prima di pubblicare.')],
            'cta_title': 'Vuoi un controllo di base?', 'cta_text': "Guardiamo insieme dominio, posta e accessi e ti lasciamo un elenco scritto di cosa sistemare, in ordine di importanza.", 'cta_link': ('/servizi/', 'I nostri servizi')},
     'en': {'slug': 'phishing-changed-iban-fraud-small-business', 'section': 'Security', 'minutes': 5,
            'title': 'Phishing and changed-IBAN fraud: how a small business can defend itself',
            'description': 'How the changed-IBAN fraud works, how to spot a phishing email and which simple rules to adopt in the company. Plus what to do in the first hour.',
            'card': 'The most expensive scam arrives inside a real conversation. The rules that stop it, and what to do in the first hour.',
            'keywords': 'phishing small business, changed IBAN fraud, fake supplier email, business email compromise, invoice fraud prevention',
            'lead': 'A supplier you know writes to say they have changed bank. The conversation is the right one, and so is the invoice. The IBAN is not. Here is how this fraud works and which rules stop it, even without an IT department.',
            'takeaways': [("Confirm a new IBAN by voice.", "Calling a number you already had."), ("Urgency is a signal.", "Fraudsters do not want you to have time to check."), ("Protect the mailbox first.", "Two-step verification for everyone."), ("The first hour counts.", "Bank at once, then report it.")],
            'sections': [
                ('how', 'How the IBAN fraud works', 'It often starts from a real mailbox.', [
                    "<ol><li>The fraudster gets the password to a mailbox, yours or the supplier's, usually with a phishing email.</li><li>They read the mail quietly and wait for an invoice to be paid.</li><li>They reply in the real conversation, or from an almost identical address, with a new IBAN.</li><li>The payment goes out. The mistake surfaces when the supplier chases it.</li></ol>",
                    "<p>That is why \"check for bad spelling\" is no longer enough: the text can be perfect and the conversation genuine.</p>"]),
                ('signs', 'The signs to recognise', 'None is proof; two together stop everything.', checks([
                    ("Changed payment details", "New IBAN, new bank, an account in another country."), ("Haste or secrecy", "\"By today\", \"don't tell anyone\", \"I'm in a meeting\"."), ("An almost-right sender", "One different letter in the domain, or a familiar name with an unknown address."), ("A login request", "A link to a page asking for your password."), ("An unexpected attachment", "An invoice or a courier notice you were not waiting for.")])),
                ('rules', 'Five rules to write down', 'They work because they apply to everyone, the owner included.', [
                    "<ol><li><strong>Every IBAN change is confirmed by phone</strong>, calling a number already in your contacts and never the one in the email.</li><li><strong>Above an amount you decide, two people</strong> must approve a transfer.</li><li><strong>No password is entered from a link you received</strong>: open the site by typing its address.</li><li><strong>Two-step verification</strong> on mail, bank and ERP. Here is the <a href=\"/en/blog/two-step-verification-authenticator-app-guide/\">step-by-step guide</a>.</li><li><strong>Whoever reports a mistake is not punished</strong>: a click admitted after five minutes does far less damage than one discovered after a month.</li></ol>"]),
                ('technical', 'The basic technical protections', 'Few, but done.', [
                    "<ul><li>SPF, DKIM and DMARC on the domain, so it is harder to write pretending to be you: see the guide to <a href=\"/en/blog/business-email-domain-spf-dkim-dmarc/\">business email</a>.</li><li>One mailbox per person, not a password shared around the office.</li><li>Access closed the same day someone leaves.</li><li>A regular check of automatic forwarding rules: fraudsters create them to receive copies of your mail.</li><li>A copy of your data kept off the network, and actually tested now and then.</li></ul>"]),
                ('hour', 'If it happened: the first hour', 'In this order.', [
                    "<ol><li><strong>Call the bank</strong> and ask for the transfer to be recalled. It is not guaranteed, and gets less likely as time passes.</li><li><strong>Change the mailbox password</strong> from a safe computer, close all open sessions and delete unknown forwarding rules.</li><li><strong>Warn the supplier</strong> by phone: the breached mailbox may be theirs.</li><li><strong>Keep everything</strong>: original emails, invoices, receipts. Do not delete messages.</li><li><strong>Report it to the police</strong>. In Italy that is the Polizia Postale.</li></ol>",
                    "<p>If the mailbox held customer or employee data, it may be a personal data breach. Unless a risk to people is unlikely, it must be notified to the authority (in Italy, the <a href=\"" + GARANTE + "\" rel=\"noopener\" target=\"_blank\">Garante</a>) within 72 hours of becoming aware of it. Speak to your privacy adviser at once.</p>"]),
                ('test', 'A test for tomorrow', 'Ten minutes in a meeting.', [
                    "<p>Ask whoever makes the payments: \"If a supplier writes tomorrow to say their IBAN has changed, what do you do?\" If the answer is not \"I call them on the number I already have\", you have found the thing to fix, and it costs nothing.</p>"])],
            'faq': [("Does the bank give the money back?", "Not automatically. A transfer you authorised, even if deceived, is hard to recover, which is why calling at once matters. For a specific case, speak to a lawyer."),
                    ("Is antivirus not enough?", "It helps against harmful attachments, but an email with a wrong IBAN contains no virus."),
                    ("There are three of us. Are we really a target?", "Yes. Many attacks are automatic, and small companies often have fewer checks on payments."),
                    ("Is Italian certified email (PEC) safe?", "It gives legal value to sending and delivery, but does not guarantee honest content: a PEC mailbox can be breached too. The phone call rule applies there as well.")],
            'related': [('/en/blog/two-step-verification-authenticator-app-guide/', 'Two-step verification', 'How to turn it on, step by step.'), ('/en/blog/business-email-domain-spf-dkim-dmarc/', 'Business email: SPF, DKIM, DMARC', 'The three records to set up.'), ('/en/blog/ai-built-apps-security-risks/', 'Apps built with AI: the risks', 'Checks to run before publishing.')],
            'cta_title': 'Want a basic check?', 'cta_text': 'We look at your domain, mail and access together and leave you a written list of what to fix, in order of importance.', 'cta_link': ('/en/services/', 'Our services')}},
]
