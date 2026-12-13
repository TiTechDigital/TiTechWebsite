"""Three guides on the blog that complement the Stokka pages: what a WMS is, what it costs (as a method, no figures), WMS and ERP. Italian only.

Run: python tools/build_stokka_guides.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_city_articles as bc  # noqa: E402

bc.DATE = '2026-12-10'
bc.DATE_IT = '10 dicembre 2026'
CTA = ('/stokka/perche-scegliere-stokka/', 'Perché scegliere Stokka')
LOCAL = ("Stokka è il WMS che sviluppiamo noi, a Novara. Se vuoi provarlo sui tuoi articoli, "
         "<a href=\"/contatti/\">scrivici</a>: prepariamo una prova con i tuoi dati.")

ARTICLES = [
    {
        'slug': 'cos-e-un-wms-definizione-funzioni',
        'title': "Cos'è un WMS: definizione, funzioni e differenza con un gestionale",
        'description': "Cos'è un WMS (Warehouse Management System): cosa fa, quali funzioni ha, come si distingue da un ERP o da un gestionale di magazzino e quando serve davvero.",
        'section': 'Logistica', 'minutes': 8,
        'keywords': "cos'è un WMS, WMS significato, warehouse management system, software magazzino, gestionale di magazzino",
        'lead': "WMS sta per Warehouse Management System: il software che guida le operazioni fisiche del magazzino. Non si limita a sapere quanti pezzi hai: sa dove sono, dove devono andare e chi deve portarli.",
        'cta_link': CTA,
        'takeaways': [
            ("Un WMS gestisce il lavoro, non solo le quantità.", "Dirige persone e movimenti: ricevimento, stoccaggio, picking, imballaggio, spedizione."),
            ("Conosce le ubicazioni.", "Ogni articolo ha un indirizzo, ogni movimento lo aggiorna."),
            ("Non sostituisce il gestionale.", "L'ERP possiede ordini, prezzi e contabilità; il WMS possiede il magazzino fisico."),
            ("Serve quando la memoria non basta più.", "Più persone, più ubicazioni, più errori: lì un WMS ripaga."),
        ],
        'sections': [
            ('definizione', 'Definizione', "In una frase e poi in concreto.",
             ["<p>Un <strong>WMS</strong> è un software che gestisce le operazioni di un magazzino in tempo reale: registra cosa arriva, lo assegna a un'ubicazione, guida il prelievo degli ordini, controlla il collo e prepara la spedizione. Ogni movimento aggiorna la giacenza per ubicazione.</p>",
              "<p>La differenza con un foglio di calcolo o con il semplice modulo magazzino di un gestionale è che il WMS lavora con le persone: indica sul palmare dove andare, verifica con la scansione che l'articolo sia quello giusto e registra subito l'esito.</p>"]),
            ('funzioni', 'Le funzioni di un WMS',
             "Le principali, in ordine di flusso.",
             ["<ul class=\"checks\">",
              "<li><strong>Ricevimento</strong><span>Confronto tra merce attesa e ricevuta, differenze registrate subito, controllo qualità.</span></li>",
              "<li><strong>Stoccaggio</strong><span>Assegnazione dell'ubicazione, suggerita secondo regole (zona, tipo, consolidamento).</span></li>",
              "<li><strong>Picking</strong><span>Prelievo guidato per ordine, per gruppi di ordini, per zona o a ondate.</span></li>",
              "<li><strong>Imballaggio e spedizione</strong><span>Controllo del collo, etichette, documenti di trasporto.</span></li>",
              "<li><strong>Inventario</strong><span>Conteggi a rotazione senza fermare il magazzino.</span></li>",
              "<li><strong>Tracciabilità</strong><span>Lotti, scadenze e numeri di serie, dal fornitore al cliente.</span></li>",
              "<li><strong>Resi</strong><span>Decisione per riga: rimettere a stock, quarantena o scarto.</span></li>",
              "</ul>",
              "<p>Trovi l'elenco di ciò che fa <a href=\"/stokka/cosa-puo-fare-stokka/\">Stokka</a> modulo per modulo.</p>"]),
            ('differenze', 'WMS, ERP e gestionale di magazzino',
             "Tre cose che si confondono spesso.",
             ["<p>Il <strong>gestionale</strong> o <strong>ERP</strong> tiene la contabilità, gli ordini, i prezzi e le quantità. Il <strong>WMS</strong> tiene il magazzino fisico: dove sta ogni cosa e come si muove. Il <strong>gestionale di magazzino</strong> semplice registra carichi e scarichi, ma di solito non guida gli operatori né conosce le ubicazioni.</p>",
              "<p>Per capire se hai bisogno di un WMS anche con un ERP leggi <a href=\"/blog/serve-un-wms-se-hai-un-erp/\">serve un WMS se hai già un ERP?</a></p>"]),
            ('quando', 'Quando serve davvero',
             "Non tutti i magazzini ne hanno bisogno.",
             ["<p>Serve quando gli errori di picking e il tempo perso a cercare costano più del software: più operatori per turno, tante ubicazioni, lotti o scadenze da seguire, clienti che chiedono tracciabilità, più sedi. Se hai un solo magazzino piccolo, poche righe e una persona, regole e un buon foglio possono bastare: vedi <a href=\"/blog/da-excel-a-wms-quando-passare/\">da Excel a un WMS</a>.</p>",
              "<p>" + LOCAL + "</p>"]),
            ('scelta', 'Come scegliere un WMS',
             "Cinque domande prima di decidere.",
             ["<p>Cosa copre davvero (e cosa no)? Funziona con il palmare anche senza rete? Si collega al tuo gestionale? Chi lo sviluppa e chi risponde quando serve cambiare qualcosa? Posso provarlo con i miei dati? La guida <a href=\"/blog/wms-magazzino-cose-come-scegliere/\">come scegliere il software giusto</a> le approfondisce, e sui costi trovi <a href=\"/blog/quanto-costa-un-wms-in-italia/\">quanto costa un WMS in Italia</a>.</p>"]),
        ],
        'faq': [
            ("Cosa significa WMS?", "Warehouse Management System, in italiano sistema di gestione del magazzino."),
            ("Un WMS è un software cloud?", "Può esserlo o essere installato sui server dell'azienda. Stokka è offerto di norma come servizio cloud; l'installazione sui server del cliente si valuta su richiesta."),
            ("Qual è la differenza tra WMS e ERP?", "L'ERP gestisce ordini, prezzi e contabilità; il WMS gestisce il magazzino fisico e il lavoro degli operatori."),
        ],
        'related': [
            ('/stokka/cosa-puo-fare-stokka/', 'Cosa può fare Stokka', 'Tutte le funzioni, modulo per modulo.'),
            ('/blog/quanto-costa-un-wms-in-italia/', 'Quanto costa un WMS in Italia', 'Cosa determina il costo.'),
            ('/blog/serve-un-wms-se-hai-un-erp/', 'Serve un WMS se hai già un ERP?', 'Dove finisce l\'ERP.'),
        ],
        'cta_title': "Vuoi vedere un WMS lavorare sui tuoi articoli?",
        'cta_text': "Dicci quanti articoli e ubicazioni hai. Prepariamo una prova con i tuoi dati.",
    },
    {
        'slug': 'quanto-costa-un-wms-in-italia',
        'title': "Quanto costa un WMS in Italia: cosa determina il prezzo e come confrontare le offerte",
        'description': "Quanto costa un WMS in Italia: licenza o abbonamento, utenti, sedi, integrazioni, hardware, formazione e assistenza. Le voci che fanno il prezzo e come confrontare due preventivi.",
        'section': 'Costi e preventivi', 'minutes': 8,
        'keywords': 'quanto costa un WMS, prezzo WMS Italia, costo software magazzino, preventivo WMS, canone WMS',
        'lead': "Non esiste un prezzo unico per un WMS: dipende da quanti utenti, quante sedi, quali integrazioni e che modello di licenza. Per questo non troverai qui una cifra: troverai le voci che compongono il costo e come confrontare due preventivi senza farti ingannare dal totale.",
        'cta_link': CTA,
        'takeaways': [
            ("Il costo ha almeno sei voci.", "Software, avvio, integrazione, hardware, formazione e assistenza: confronta tutte, non solo la prima."),
            ("Abbonamento o licenza cambia il confronto.", "Il costo nel tempo e chi si occupa di server e aggiornamenti sono diversi."),
            ("L'integrazione è spesso la voce nascosta.", "Collegare il gestionale può pesare quanto il software."),
            ("Chiedi una prova prima del preventivo.", "Un WMS si valuta sui tuoi flussi, non su una demo."),
        ],
        'sections': [
            ('voci', 'Le voci che fanno il prezzo',
             "Un preventivo serio le separa. Se non lo fa, chiedi di separarle.",
             ["<ul class=\"checks\">",
              "<li><strong>Software</strong><span>Abbonamento (per utente, per sede, per volume) oppure licenza con canone di manutenzione.</span></li>",
              "<li><strong>Avvio</strong><span>Configurazione, importazione di articoli e ubicazioni, prove, messa in produzione.</span></li>",
              "<li><strong>Integrazioni</strong><span>Collegamento con gestionale, e-commerce, corrieri, EDI: dipende dal numero e dalla qualità delle interfacce.</span></li>",
              "<li><strong>Hardware</strong><span>Palmari o lettori, stampanti di etichette, rete wireless: possono essere già in casa o da acquistare.</span></li>",
              "<li><strong>Formazione</strong><span>Per responsabili e operatori, sul posto o a distanza.</span></li>",
              "<li><strong>Assistenza e modifiche</strong><span>Canali, tempi di risposta e come si pagano le richieste di modifica.</span></li>",
              "</ul>"]),
            ('modelli', 'Abbonamento o licenza',
             "Due modelli, due modi di fare il conto.",
             ["<p>Con l'<strong>abbonamento</strong> (software come servizio) paghi un canone ricorrente e non gestisci server né aggiornamenti. Con la <strong>licenza</strong> acquisti il diritto d'uso e di solito paghi un canone annuo di manutenzione; spesso c'è un server da installare e mantenere. Per confrontarli conta il costo su più anni, comprese le voci che il modello lascia a te.</p>",
              "<p>Stokka è offerto di norma come servizio cloud: non c'è un server da gestire e gli aggiornamenti sono compresi nel servizio. Se serve l'installazione sui tuoi server la valutiamo su richiesta, e il costo si imposta di conseguenza.</p>"]),
            ('driver', 'Cosa fa salire o scendere il costo',
             "Gli stessi fattori valgono per tutti i fornitori.",
             ["<p>Il <strong>numero di utenti</strong> e di <strong>sedi</strong>; la presenza di <strong>più aziende</strong> nello stesso sistema; i <strong>lotti, le scadenze e i seriali</strong>; il numero di <strong>integrazioni</strong>; i <strong>volumi</strong> di ordini; le <strong>personalizzazioni</strong> richieste. Un magazzino semplice con un gestionale già predisposto costa meno di uno con tre integrazioni da costruire.</p>"]),
            ('confronto', 'Come confrontare due preventivi',
             "Sei domande da fare a chiunque.",
             ["<ol>",
              "<li>Quali voci sono comprese e quali no?</li>",
              "<li>Il prezzo vale per quanti utenti e sedi?</li>",
              "<li>L'integrazione con il mio gestionale è inclusa o separata?</li>",
              "<li>Come si pagano le modifiche e quanto tempo richiedono?</li>",
              "<li>Cosa succede ai miei dati se esco, e in che formato?</li>",
              "<li>Posso provarlo con i miei articoli prima di firmare?</li>",
              "</ol>"]),
            ('stokka', 'Come lavoriamo noi',
             "Senza cifre pubbliche, e per un motivo.",
             ["<p>Non pubblichiamo prezzi di Stokka perché dipendono da sedi, utenti e integrazioni: un numero senza contesto invita al confronto sbagliato. Dopo una prima conversazione e una prova sui tuoi dati ti inviamo una proposta scritta, con le voci separate. " + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Quanto costa un WMS?", "Dipende da utenti, sedi, integrazioni e modello di licenza. Per questo non diamo cifre generiche: ti spieghiamo le voci e prepariamo una proposta scritta."),
            ("Un WMS cloud costa meno di uno installato?", "Dipende dal periodo e dalle voci. Il cloud evita server e aggiornamenti a tuo carico; l'installato può costare di più di gestione. Va confrontato su più anni."),
            ("L'integrazione con il gestionale è compresa?", "Va chiesto sempre. Con TiTechERP il collegamento è già costruito (Stokka Connection); per altri gestionali si valuta."),
        ],
        'related': [
            ('/blog/cos-e-un-wms-definizione-funzioni/', "Cos'è un WMS", 'Definizione e funzioni.'),
            ('/stokka/perche-scegliere-stokka/', 'Perché scegliere Stokka', 'Le differenze, senza slogan.'),
            ('/blog/da-excel-a-wms-quando-passare/', 'Da Excel a un WMS', 'Quando conviene passare.'),
        ],
        'cta_title': "Vuoi una proposta scritta, con le voci separate?",
        'cta_text': "Dicci utenti, sedi e gestionale. Ti rispondiamo dopo una prima conversazione e una prova sui tuoi dati.",
    },
    {
        'slug': 'serve-un-wms-se-hai-un-erp',
        'title': "Serve un WMS se hai già un ERP? Dove finisce l'ERP e dove comincia il magazzino",
        'description': "Serve un WMS se hai già un ERP? Cosa fa ciascuno, quando il modulo magazzino dell'ERP basta, come si dividono i dati e come funziona il collegamento tra Stokka e TiTechERP.",
        'section': 'Logistica', 'minutes': 7,
        'keywords': 'WMS ed ERP, serve un WMS, modulo magazzino ERP, integrazione WMS ERP, Stokka TiTechERP',
        'lead': "Chi ha già un gestionale si chiede se un WMS serva davvero. La risposta dipende da una domanda semplice: l'ERP sa dove sono le cose e guida chi le muove? Se la risposta è no, è lì che inizia il lavoro di un WMS.",
        'cta_link': ('/stokka/stokka-connection/', 'Stokka Connection'),
        'takeaways': [
            ("L'ERP conosce le quantità, il WMS le ubicazioni.", "Sono due livelli di dettaglio diversi, non due prodotti in concorrenza."),
            ("Un sistema è responsabile di ogni dato.", "Articoli e ordini all'ERP, ubicazioni e movimenti fisici al WMS."),
            ("Il modulo magazzino può bastare.", "Con poche ubicazioni e pochi operatori, spesso sì."),
            ("L'integrazione è il punto delicato.", "Si progetta con gli eventi da scambiare e si collauda sulle eccezioni."),
        ],
        'sections': [
            ('differenza', "Cosa fa l'ERP e cosa fa il WMS",
             "Si sovrappongono sulle quantità, ma non sul lavoro.",
             ["<p>L'<strong>ERP</strong> gestisce anagrafiche, ordini di acquisto e di vendita, prezzi, fatture e contabilità. Sa quanti pezzi hai, in genere per magazzino. Il <strong>WMS</strong> sa dove sono quei pezzi (zona, scaffale, livello), guida il prelievo, controlla il collo e registra ogni movimento fisico.</p>"]),
            ('basta', "Quando basta il modulo magazzino dell'ERP",
             "Non sempre serve altro.",
             ["<p>Se hai un magazzino piccolo, poche persone, pochi articoli e nessuna esigenza di tracciabilità per lotto, il modulo dell'ERP può bastare. Un WMS comincia a ripagare con più operatori per turno, molte ubicazioni, lotti e scadenze, spedizioni giornaliere o più sedi.</p>"]),
            ('dati', 'Chi possiede quale dato',
             "La regola che evita il caos.",
             ["<ul class=\"checks\">",
              "<li><strong>ERP</strong><span>Articoli, clienti, fornitori, ordini, prezzi, documenti fiscali.</span></li>",
              "<li><strong>WMS</strong><span>Ubicazioni, giacenza fisica per ubicazione, movimenti, picking, colli, spedizioni.</span></li>",
              "<li><strong>Scambio</strong><span>L'ERP invia articoli e ordini; il WMS restituisce quantità e spedizioni confermate.</span></li>",
              "</ul>",
              "<p>Approfondimento sui flussi da sincronizzare: <a href=\"/blog/integrazione-wms-erp/\">integrazione WMS ed ERP</a>.</p>"]),
            ('titech', 'Il nostro ERP e Stokka Connection',
             "Abbiamo un ERP, e arriverà presto online.",
             ["<p>TiTechERP è il gestionale di TiTech Digital. Sarà presto online e ha già un collegamento diretto con Stokka, chiamato <a href=\"/stokka/stokka-connection/\">Stokka Connection</a>: gli articoli dell'ERP diventano SKU in Stokka, le quantità tornano nell'ERP come riferimento, gli ordini di vendita vanno al magazzino e le spedizioni confermate producono la bolla in bozza.</p>",
              "<p>Se usi un altro gestionale, Stokka si collega con API e webhook. " + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Posso usare Stokka con il mio ERP?", "Sì, con API e webhook o scambio di file. Il collegamento si valuta in base al sistema."),
            ("Avete un ERP?", "Sì, TiTechERP, online su erp.titechdigital.it con una demo da provare. È già collegato a Stokka."),
            ("Devo cambiare ERP per usare Stokka?", "No."),
        ],
        'related': [
            ('/stokka/stokka-connection/', 'Stokka Connection', 'Il collegamento con TiTechERP.'),
            ('/blog/integrazione-wms-erp/', 'Integrazione WMS ed ERP', 'Flussi e test.'),
            ('/blog/cos-e-un-wms-definizione-funzioni/', "Cos'è un WMS", 'Definizione e funzioni.'),
        ],
        'cta_title': "Hai già un gestionale? Vediamo come collegarlo",
        'cta_text': "Dicci che gestionale usi. Ti diciamo cosa scambiare con il magazzino e come collaudarlo.",
    },
]


def main():
    for a in ARTICLES:
        out = os.path.join(bc.ROOT, 'blog', a['slug'])
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, 'index.html')
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(bc.build(a))
        body = open(path, encoding='utf-8').read().split('<main')[1].split('</main>')[0]
        print('wrote blog/%s/index.html (%d words)' % (a['slug'], len(re.sub(r'<[^>]+>', ' ', body).split())))


if __name__ == '__main__':
    main()
