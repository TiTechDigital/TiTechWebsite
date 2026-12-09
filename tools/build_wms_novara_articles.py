"""Builds the Stokka WMS articles for the Novara area from the city-article template.

Guides, not doorway pages: each answers a question a warehouse manager in the
Novara area really has, says only what TiTech Digital can defend (we develop
Stokka ourselves in Novara and do not resell third-party software) and invents
no client, figure or price. Italian only (see ITALIAN_ONLY in tools/check_site.py).

Run: python tools/build_wms_novara_articles.py
Then: python tools/check_site.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_city_articles as bc  # noqa: E402

bc.DATE = '2026-12-09'
bc.DATE_IT = '9 dicembre 2026'
ROOT = bc.ROOT

CTA = ('/stokka/wms-novara/', 'Stokka WMS a Novara')
LOCAL = ("Siamo a Novara e Stokka lo sviluppiamo noi: non rivendiamo software di altri. "
         "Se vuoi vedere come funziona sui tuoi articoli e sulle tue ubicazioni, "
         "<a href=\"/contatti/\">scrivici</a> e prepariamo una prova con i tuoi dati.")

ARTICLES = [
    {
        'slug': 'logistica-novara-magazzino-area-industriale',
        'title': "Logistica a Novara: come organizzare il magazzino di un'azienda dell'area industriale",
        'description': "Come organizzare un magazzino a Novara e dintorni: ubicazioni, ricevimento, picking e spedizioni per aziende dell'area industriale. Guida pratica con un WMS.",
        'section': 'Logistica', 'minutes': 8,
        'keywords': 'logistica Novara, magazzino Novara, gestione magazzino, WMS Novara, Stokka WMS',
        'lead': "Novara è un nodo di passaggio tra Milano, Torino e Malpensa, e attorno alla città lavorano distributori, produttori e operatori logistici. Chi gestisce un magazzino qui ha clienti che vogliono consegne rapide e tracciate. Questa guida spiega come mettere ordine nei flussi, prima ancora di scegliere un software.",
        'cta_link': CTA,
        'takeaways': [
            ("Il magazzino si organizza sui flussi, non sui metri quadri.", "Ricevimento, stoccaggio, picking e spedizione hanno ritmi diversi: ognuno ha bisogno di uno spazio e di una regola."),
            ("Le ubicazioni sono la base di tutto.", "Se ogni articolo ha un indirizzo (zona, corsia, scaffale, livello), il picking diventa un percorso invece di una ricerca."),
            ("La posizione geografica pesa sui tempi.", "Con clienti a Milano, Torino e oltre, l'orario di chiusura degli ordini e il tempo di preparazione decidono se il corriere parte oggi o domani."),
            ("Un WMS serve quando la memoria delle persone non basta più.", "Succede quando gli errori di picking, le giacenze sbagliate o le ricerche costano più di un software."),
        ],
        'sections': [
            ('flussi', 'I quattro flussi di un magazzino',
             "Prima di parlare di software conviene guardare cosa succede ogni giorno alla merce.",
             ["<p>Un magazzino ha quattro flussi: <strong>ricevimento</strong> (la merce arriva e va controllata contro l'ordine di acquisto o il documento di trasporto), <strong>stoccaggio</strong> (la merce va in un'ubicazione precisa), <strong>picking e imballaggio</strong> (si preparano gli ordini dei clienti) e <strong>spedizione</strong> (colli, etichette, documenti, ritiro del corriere).</p>",
              "<p>I problemi quasi sempre nascono ai passaggi: merce ricevuta ma non ancora stoccata, che nessuno trova; ordini preparati con articoli simili scambiati; spedizioni partite senza documento corretto. Per questo ha senso mappare i flussi con le persone che li fanno, con un foglio e una matita, prima di toccare qualsiasi sistema.</p>"]),
            ('ubicazioni', 'Ubicazioni e indirizzi: la base dell\'ordine',
             "Un indirizzo per ogni articolo trasforma la ricerca in un percorso.",
             ["<ul class=\"checks\">",
              "<li><strong>Zone</strong><span>Dividi il magazzino per funzione: ricevimento, stoccaggio, prelievo, spedizione, resi, quarantena.</span></li>",
              "<li><strong>Codici ubicazione leggibili</strong><span>Un codice come A-03-02 (corsia, campata, livello) si impara in una settimana e si legge anche con il lettore di barcode.</span></li>",
              "<li><strong>Ubicazione di prelievo e di scorta</strong><span>Il prelievo veloce sta vicino alla spedizione; il pallet di scorta sta sopra o dietro e rifornisce il prelievo.</span></li>",
              "<li><strong>Una sola regola per ogni articolo</strong><span>Dove va, quanto ne tieni nel prelievo, chi lo rifornisce e quando.</span></li>",
              "</ul>",
              "<p>Con un WMS come <a href=\"/stokka/\">Stokka</a> ogni movimento (ricevimento, trasferimento, prelievo) aggiorna la giacenza per ubicazione: sai cosa c'è e dove, non solo quanto.</p>"]),
            ('posizione', 'Essere vicino a Milano, Torino e Malpensa cambia le regole',
             "La posizione di Novara è un vantaggio logistico solo se il magazzino riesce a sfruttarla.",
             ["<p>Chi lavora da Novara raggiunge in poco tempo Milano, Torino e gli aeroporti. Il vantaggio però si perde se gli ordini si preparano tardi o se la merce parte senza controllo. Conviene fissare un orario di chiusura ordini per il ritiro del giorno, misurare quanto tempo serve davvero tra ordine e collo pronto e dare priorità agli ordini urgenti.</p>",
              "<p>Per gli operatori che lavorano con più clienti serve anche separare le giacenze per cliente e il tracking: chi ha aperto la spedizione deve poter dire dove si trova senza telefonare in magazzino. Stokka ha una <a href=\"/blog/come-nasce-stokka-wms/\">pagina di tracking per il destinatario</a> e le informazioni di spedizione sempre collegate all'ordine.</p>"]),
            ('errori', 'Gli errori più comuni e come ridurli',
             "Quasi tutti gli errori di magazzino si possono prevenire con una scansione al momento giusto.",
             ["<p>Gli errori di picking nascono da articoli simili, codici scritti a mano e ubicazioni non aggiornate. La scansione dell'ubicazione e dell'articolo, prima di prelevare, evita buona parte degli scambi. Il controllo del contenuto del collo prima della chiusura intercetta il resto. Le differenze di ricevimento si gestiscono registrando subito quantità attesa e quantità ricevuta, non il giorno dopo.</p>",
              "<p>Misura pochi numeri: righe preparate per ora, ordini con errore, tempo tra ordine e spedizione, accuratezza dell'inventario. Trovi i <a href=\"/blog/picking-magazzino-metodi-kpi/\">metodi e i KPI del picking</a> e come fare l'<a href=\"/blog/inventario-ciclico-magazzino/\">inventario ciclico</a> senza fermare il magazzino.</p>"]),
            ('software', 'Quando serve un software e come sceglierlo',
             "Non tutti i magazzini hanno bisogno di un WMS. Molti hanno bisogno di regole prima.",
             ["<p>Un foglio di calcolo basta finché poche persone toccano pochi articoli. Quando le persone sono più di una per turno, le ubicazioni superano le poche decine o il cliente chiede tracciabilità, un WMS ripaga il tempo perso in ricerche ed errori. La guida su <a href=\"/blog/wms-magazzino-cose-come-scegliere/\">cos'è un WMS e come sceglierlo</a> spiega come provarlo con i tuoi flussi.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Come si organizza un magazzino di piccole dimensioni?",
             "Parti da zone e ubicazioni con codici leggibili, separa ricevimento e spedizione, dai a ogni articolo un indirizzo e una regola di rifornimento. Il software viene dopo: serve a mantenere l'ordine, non a crearlo."),
            ("Quando conviene passare dal foglio di calcolo a un WMS?",
             "Quando gli errori e il tempo perso a cercare costano più di un software: più operatori per turno, molte ubicazioni, lotti o scadenze da seguire, clienti che chiedono tracciabilità. Vedi la guida <a href=\"/blog/da-excel-a-wms-quando-passare/\">da Excel a un WMS</a>."),
            ("Lavorate con aziende di Novara e dintorni?",
             "Sì. Siamo a Novara, sviluppiamo Stokka noi e possiamo incontrare i responsabili di magazzino di persona, oltre che a distanza. Scrivici dalla pagina <a href=\"/stokka/wms-novara/\">Stokka WMS a Novara</a>."),
        ],
        'related': [
            ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Il WMS sviluppato a Novara da TiTech Digital.'),
            ('/blog/wms-magazzino-cose-come-scegliere/', 'WMS di magazzino: cos\'è e come scegliere', 'Quando serve e come provarlo con i tuoi flussi.'),
            ('/blog/picking-magazzino-metodi-kpi/', 'Picking di magazzino: metodi e KPI', 'Dove perdi tempo e dove sbagli.'),
        ],
        'cta_title': "Partiamo dai flussi del tuo magazzino",
        'cta_text': "Raccontaci cosa entra, cosa esce e dove si perde tempo. Ti rispondiamo con una prima valutazione, senza impegno.",
    },
    {
        'slug': 'software-magazzino-novara-sviluppatore-o-rivenditore',
        'title': "Software di magazzino a Novara: sviluppatore o rivenditore? Cosa chiedere al fornitore",
        'description': "Come scegliere un fornitore di software di magazzino a Novara: differenza tra chi sviluppa il WMS e chi lo rivende, domande da fare, assistenza, dati e personalizzazioni.",
        'section': 'Logistica', 'minutes': 7,
        'keywords': 'software magazzino Novara, WMS Novara, gestionale magazzino Novara, rivenditore o sviluppatore',
        'lead': "Quando un'azienda cerca un software di magazzino, di solito trova due tipi di fornitore: chi lo ha sviluppato e chi lo rivende. Non è una questione di bravura, ma di chi risponde quando serve cambiare qualcosa. Ecco le domande da fare, in qualsiasi caso.",
        'cta_link': CTA,
        'takeaways': [
            ("Rivenditore e sviluppatore fanno mestieri diversi.", "Il rivenditore installa e assiste un prodotto altrui; lo sviluppatore può cambiare il prodotto."),
            ("Le personalizzazioni sono il banco di prova.", "Chiedi chi scrive il codice, in quanto tempo e a che condizioni."),
            ("I dati devono restare tuoi.", "Esportazione, API e uscita dal sistema vanno chiarite prima di firmare."),
            ("La prova con i tuoi dati vale più di una demo.", "Una demo mostra il software al meglio; una prova mostra se regge i tuoi articoli."),
        ],
        'sections': [
            ('differenza', 'Chi sviluppa e chi rivende',
             "Sulla carta il prodotto può essere lo stesso. Cambia tutto il resto.",
             ["<p>Un <strong>rivenditore</strong> (o partner di implementazione) vende e installa il software di un produttore, lo configura e fa assistenza. Può essere ottimo, specie per prodotti maturi, ma se serve una funzione che il prodotto non ha, la richiesta passa al produttore e i tempi non dipendono da lui.</p>",
              "<p>Uno <strong>sviluppatore</strong> è chi scrive e mantiene il prodotto: sa come è fatto e può cambiarlo. TiTech Digital sviluppa <a href=\"/stokka/\">Stokka WMS</a> a Novara e non rivende software di terzi: chi risponde al telefono è la stessa squadra che scrive il codice.</p>",
              "<p>Nessuna delle due strade è migliore in assoluto. Lo sviluppatore è più flessibile ma deve essere affidabile nel tempo; il rivenditore dà accesso a un prodotto grande ma dipende da una catena. Conta saperlo prima.</p>"]),
            ('domande', 'Le domande da fare a qualsiasi fornitore',
             "Valgono per noi e per chiunque altro.",
             ["<ul class=\"checks\">",
              "<li><strong>Chi scrive il codice?</strong><span>Se serve una modifica, chi la fa e con quali tempi.</span></li>",
              "<li><strong>Dove stanno i dati e chi può esportarli?</strong><span>Formato, frequenza, costo di uscita. I tuoi dati devono poter uscire in un formato leggibile.</span></li>",
              "<li><strong>Come si integra con il gestionale?</strong><span>API, file, eventi. Vedi l'<a href=\"/blog/integrazione-wms-erp/\">integrazione tra WMS ed ERP</a>.</span></li>",
              "<li><strong>Che sicurezza documenta?</strong><span>Controlli, ruoli, backup. Per Stokka è pubblicata la <a href=\"/blog/sicurezza-stokka-wms-csa-star/\">documentazione CSA STAR</a>.</span></li>",
              "<li><strong>Come funziona l'assistenza?</strong><span>Canali, orari, tempi di risposta, chi interviene.</span></li>",
              "<li><strong>Come si prova?</strong><span>Con i tuoi articoli e le tue ubicazioni, non con dati di esempio.</span></li>",
              "</ul>"]),
            ('vicino', 'Avere il fornitore vicino: cosa cambia davvero',
             "Essere a pochi chilometri non è un dettaglio folkloristico: aiuta in alcuni momenti precisi.",
             ["<p>Una squadra locale può venire in magazzino a guardare i flussi veri, formare gli operatori sul posto, mettere a punto i palmari e le etichette con la stampante che hai, e tornare quando serve. Non è indispensabile (lavoriamo anche a distanza con aziende di tutta Italia), ma nelle prime settimane di avvio parlare di persona e vedere il magazzino accorcia i tempi.</p>",
              "<p>Se la tua sede è a Novara o nelle vicinanze, è un punto in più da valutare, alla pari di funzioni, sicurezza e condizioni.</p>"]),
            ('prova', 'Come provare un WMS senza rischi',
             "Una buona prova è piccola, misurabile e reversibile.",
             ["<p>Scegli un flusso (per esempio ricevimento e stoccaggio di una famiglia di articoli) e una sede. Carica gli articoli e le ubicazioni reali, fai lavorare gli operatori con il palmare per una o due settimane, misura errori e tempi e confronta con prima. Stokka funziona anche con collegamento instabile: il palmare conserva le operazioni e le invia quando la rete torna.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Meglio uno sviluppatore o un rivenditore?",
             "Dipende da cosa ti serve. Se vuoi un prodotto standard con una rete di assistenza, un rivenditore può andare bene. Se ti servono adattamenti ai tuoi flussi e una risposta diretta, uno sviluppatore è più flessibile. L'importante è chiarire contratto, dati e assistenza prima."),
            ("TiTech Digital rivende software di altri?",
             "No. Stokka è sviluppato da TiTech Digital a Novara e lo manteniamo noi. Per le integrazioni usiamo le API dei gestionali che il cliente ha già."),
            ("Posso uscire dal sistema con i miei dati?",
             "Deve essere sempre possibile. Chiedi formato di esportazione, tempi e costi prima di firmare, a qualsiasi fornitore."),
        ],
        'related': [
            ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Software di magazzino sviluppato a Novara.'),
            ('/blog/integrazione-wms-erp/', 'Integrazione WMS ed ERP', 'Flussi da sincronizzare e test da fare.'),
            ('/blog/sicurezza-stokka-wms-csa-star/', 'Sicurezza di Stokka WMS e CSA STAR', 'Come leggere la documentazione pubblica.'),
        ],
        'cta_title': "Metti Stokka alla prova con i tuoi articoli",
        'cta_text': "Dicci quanti articoli e quante ubicazioni hai e che gestionale usi oggi. Prepariamo una prova con i tuoi dati.",
    },
    {
        'slug': 'wms-operatori-logistici-conto-terzi-novara',
        'title': "WMS per operatori logistici e conto terzi: cosa serve davvero",
        'description': "Cosa deve fare un WMS per un operatore logistico o un magazzino conto terzi: più clienti, più aziende, tracking, fatturazione dei servizi. Guida per la zona di Novara.",
        'section': 'Logistica', 'minutes': 8,
        'keywords': 'WMS conto terzi, WMS 3PL, magazzino conto terzi Novara, operatore logistico software',
        'lead': "Un operatore logistico non gestisce un magazzino: ne gestisce più di uno, uno per cliente, nello stesso capannone. Cambiano regole, etichette, documenti e livelli di servizio. Un WMS per il conto terzi deve tenere separati i clienti e dare a ognuno la sua visibilità.",
        'cta_link': CTA,
        'takeaways': [
            ("Ogni cliente è un magazzino a sé.", "Giacenze, regole e documenti vanno separati per cliente, anche se la merce sta nello stesso edificio."),
            ("Il cliente vuole vedere, non telefonare.", "Giacenze e stato delle spedizioni accessibili in autonomia riducono le chiamate."),
            ("Le etichette cambiano per cliente.", "Formati di etichetta e documenti di trasporto devono poter essere configurati senza modificare il software."),
            ("Serve rete: più sedi, più aziende.", "Chi cresce apre un secondo sito: il sistema deve supportarlo senza ricominciare da capo."),
        ],
        'sections': [
            ('clienti', 'Più clienti nello stesso magazzino',
             "La prima richiesta di un conto terzi è separare i clienti senza duplicare il sistema.",
             ["<p>Ogni cliente ha i suoi articoli, le sue giacenze, le sue regole di preparazione e i suoi documenti. Mescolare i dati di clienti diversi è un rischio operativo e di riservatezza. Un WMS adatto lavora con più aziende nello stesso ambiente e lascia a ogni utente la vista che gli compete.</p>",
              "<p>Stokka supporta <a href=\"/stokka/\">più aziende e più sedi</a> con un solo accesso: un operatore autorizzato può passare da un'azienda all'altra senza uscire e rientrare, e le viste di rete mostrano giacenze e movimenti tra siti.</p>"]),
            ('tracking', 'Tracking e informazioni al destinatario',
             "Quanto più il cliente può vedere da solo, tanto meno dovrai rispondere al telefono.",
             ["<p>Chi spedisce a suo nome vuole poter dire al proprio cliente dove si trova l'ordine. Con una pagina di tracking pubblica collegata alla spedizione, il destinatario apre un link e vede lo stato, senza bisogno di accedere al sistema. Per l'operatore significa meno chiamate e meno email di sollecito.</p>",
              "<p>Il cliente committente, invece, ha bisogno di un accesso proprio per consultare giacenze e movimenti. Le API e i webhook permettono di collegare il suo gestionale o il suo e-commerce senza copiare dati a mano.</p>"]),
            ('documenti', 'Etichette e documenti per cliente',
             "Ogni cliente ha il suo modello di etichetta e di bolla.",
             ["<ul class=\"checks\">",
              "<li><strong>Editor di etichette e documenti</strong><span>Si costruiscono layout diversi per cliente (etichette collo, packing list, DDT) senza intervento di un programmatore.</span></li>",
              "<li><strong>Stampanti termiche</strong><span>Le etichette si stampano in formato ZPL su stampanti industriali già in uso.</span></li>",
              "<li><strong>Barcode e formati</strong><span>Più formati di codice a barre, configurabili per articolo e per cliente.</span></li>",
              "</ul>"]),
            ('rete', 'Più sedi, un solo sistema',
             "Quando il conto terzi cresce, i siti aumentano.",
             ["<p>Un trasferimento tra due magazzini dello stesso gruppo deve essere un movimento di sistema, con uscita da un sito, merce in transito e ricevimento nell'altro, non due scritture a mano. Il palmare registra il ricevimento anche senza rete e sincronizza dopo. Così le giacenze di rete restano coerenti.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Un WMS può gestire più clienti separati?",
             "Sì, se supporta più aziende nello stesso ambiente con ruoli e viste distinti. Stokka lo prevede, insieme a più sedi e trasferimenti tra siti."),
            ("Il mio cliente può controllare le sue giacenze?",
             "Sì, con un accesso dedicato o tramite API verso il suo gestionale. Per i destinatari c'è la pagina di tracking pubblica."),
            ("Serve un collegamento con i corrieri?",
             "Dipende dai volumi. Etichette, documenti e tracking si gestiscono nel WMS; le integrazioni con singoli corrieri si valutano caso per caso."),
        ],
        'related': [
            ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Il WMS sviluppato a Novara.'),
            ('/blog/tracciabilita-lotti-magazzino/', 'Tracciabilità dei lotti in magazzino', 'Come seguire un lotto fino all\'ordine spedito.'),
            ('/blog/integrazione-wms-erp/', 'Integrazione WMS ed ERP', 'Cosa sincronizzare e come collaudarlo.'),
        ],
        'cta_title': "Hai più clienti nello stesso magazzino?",
        'cta_text': "Dicci quanti clienti gestisci, che documenti stampi e che gestionali usano. Ti proponiamo una prova.",
    },
    {
        'slug': 'gestionale-magazzino-aziende-manifatturiere-novarese',
        'title': "Gestionale di magazzino per aziende manifatturiere: materie prime, semilavorati e prodotto finito",
        'description': "Come gestire il magazzino di un'azienda manifatturiera: materie prime, semilavorati, prodotto finito, lotti e inventario. Guida per le imprese del Novarese.",
        'section': 'Logistica', 'minutes': 8,
        'keywords': 'gestionale magazzino produzione, magazzino materie prime, WMS manifatturiero, Novara industria',
        'lead': "Un'azienda manifatturiera ha tre magazzini in uno: materie prime, semilavorati e prodotto finito. Ognuno ha tempi diversi e un errore costa linee ferme o spedizioni in ritardo. Ecco come si imposta un gestionale di magazzino pensato per chi produce.",
        'cta_link': CTA,
        'takeaways': [
            ("Tre magazzini, tre logiche.", "Le materie prime si gestiscono per lotto e scadenza, i semilavorati per commessa, il finito per ordine cliente."),
            ("Una linea ferma costa più del software.", "La mancanza di una componente per un conteggio sbagliato è l'errore più caro."),
            ("Il lotto è la memoria.", "Se un cliente segnala un problema, devi risalire in minuti a quali lotti e a quali ordini."),
            ("L'inventario si fa senza fermare la produzione.", "L'inventario ciclico conta a rotazione, senza giornate di chiusura."),
        ],
        'sections': [
            ('tre', 'Materie prime, semilavorati e prodotto finito',
             "Ogni famiglia di articoli segue una regola diversa.",
             ["<p><strong>Materie prime e componenti</strong> arrivano da fornitori, vanno controllate al ricevimento e si prelevano per la produzione: contano lotto, scadenza e ubicazione. <strong>Semilavorati</strong> si muovono tra reparti e sono legati a commesse o ordini di produzione. Il <strong>prodotto finito</strong> segue il flusso di vendita: stoccaggio, picking, imballaggio e spedizione.</p>",
              "<p>Un magazzino che li tratta tutti allo stesso modo perde precisione dove serve di più. Un WMS permette di definire zone e regole per famiglia: per esempio quarantena per i lotti da controllare e ubicazioni dedicate ai componenti critici.</p>"]),
            ('tracciabilita', 'Lotti e tracciabilità fino al cliente',
             "Se qualcosa non va, la domanda è sempre la stessa: da dove viene e dove è finito?",
             ["<p>Registrare il lotto al ricevimento e mantenerlo lungo i movimenti permette di rispondere. Quali ordini hanno ricevuto quel lotto? Quanta merce è ancora in magazzino? In quarantena? Per i prodotti seriali conta il numero di serie. Trovi il metodo, con la simulazione di un richiamo, nella guida sulla <a href=\"/blog/tracciabilita-lotti-magazzino/\">tracciabilità dei lotti</a>.</p>"]),
            ('integrazione', 'Collegamento con gestionale e produzione',
             "Il magazzino non vive da solo: parla con acquisti, produzione e vendite.",
             ["<p>Gli ordini di acquisto, gli ordini cliente e i documenti di trasporto stanno nel gestionale. Il WMS riceve gli ordini, restituisce i movimenti e conferma le spedizioni. Per decidere quale sistema è responsabile di quale dato leggi l'articolo sull'<a href=\"/blog/integrazione-wms-erp/\">integrazione tra WMS ed ERP</a>. Stokka espone API e webhook, ed è sviluppato da noi nello stesso gruppo del nostro gestionale TiTechERP.</p>"]),
            ('inventario', 'Inventario senza fermare la linea',
             "La giornata di inventario con tutto fermo è un costo che si può evitare.",
             ["<p>L'<a href=\"/blog/inventario-ciclico-magazzino/\">inventario ciclico</a> conta ogni giorno un piccolo gruppo di ubicazioni o articoli, a rotazione: gli articoli critici più spesso, gli altri meno. Le differenze si analizzano subito, si correggono con una rettifica tracciata e l'accuratezza si misura nel tempo.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Serve un WMS o basta il modulo magazzino del gestionale?",
             "Il modulo del gestionale conosce le quantità; il WMS conosce le ubicazioni e guida le persone. Se ti bastano le quantità, può bastare il gestionale. Se perdi tempo a cercare e sbagliare, serve un WMS."),
            ("Si può collegare Stokka al mio gestionale attuale?",
             "Sì, tramite API e webhook, oppure con scambio di file. Si valuta in base al gestionale che usi."),
            ("Si possono gestire materie prime con scadenza?",
             "Sì: lotto, scadenza e quarantena si registrano al ricevimento e seguono la merce."),
        ],
        'related': [
            ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Software di magazzino sviluppato a Novara.'),
            ('/blog/tracciabilita-lotti-magazzino/', 'Tracciabilità dei lotti', 'Come simulare un richiamo.'),
            ('/blog/inventario-ciclico-magazzino/', 'Inventario ciclico', 'Come misurare l\'accuratezza.'),
        ],
        'cta_title': "Parliamo del magazzino della tua produzione",
        'cta_text': "Raccontaci cosa entra e cosa esce, che gestionale usi e dove perdi più tempo.",
    },
    {
        'slug': 'da-excel-a-wms-quando-passare',
        'title': "Da Excel a un WMS: quando conviene passare a un software di magazzino",
        'description': "Quando smettere di gestire il magazzino con Excel: segnali, costi nascosti, cosa cambia con un WMS e come fare il passaggio senza fermare l'attività.",
        'section': 'Logistica', 'minutes': 7,
        'keywords': 'magazzino excel, gestione magazzino excel, quando serve un WMS, software magazzino piccole imprese',
        'lead': "Excel è un ottimo strumento, e per molti magazzini piccoli resta sufficiente. Il problema arriva quando le righe diventano migliaia e le persone più d'una: chi ha aggiornato il file? Questa guida spiega quando conviene cambiare e come farlo senza fermarsi.",
        'cta_link': CTA,
        'takeaways': [
            ("Excel non è il nemico.", "Va bene finché poche persone toccano pochi articoli. Il limite è la concorrenza e la mancanza di storico."),
            ("I segnali sono pratici.", "Giacenze che non tornano, ricerche lunghe, errori di spedizione, file con più versioni."),
            ("Il passaggio si fa per gradi.", "Si parte da un flusso, si prova in parallelo e si estende."),
            ("Il costo vero è il tempo.", "Ricerche, controlli e correzioni pesano più di un abbonamento software."),
        ],
        'sections': [
            ('segnali', 'I segnali che è ora di cambiare',
             "Non servono grandi numeri. Bastano pochi sintomi ripetuti.",
             ["<ul class=\"checks\">",
              "<li><strong>Giacenze che non tornano</strong><span>Il file dice una cosa e lo scaffale un'altra, e nessuno sa quando è cambiata.</span></li>",
              "<li><strong>Più persone, più file</strong><span>Compaiono copie con nomi diversi e ognuno si fida della propria.</span></li>",
              "<li><strong>Tempo perso a cercare</strong><span>Chi sa dov'è la merce è sempre la stessa persona: se manca, il magazzino rallenta.</span></li>",
              "<li><strong>Errori di spedizione</strong><span>Articoli scambiati, quantità sbagliate, documenti da rifare.</span></li>",
              "<li><strong>Clienti che chiedono tracciabilità</strong><span>Lotti, scadenze, numeri di serie e storico dei movimenti.</span></li>",
              "</ul>"]),
            ('limiti', 'Cosa non può fare un foglio di calcolo',
             "Non è questione di qualità, ma di funzione.",
             ["<p>Un foglio non sa chi ha cambiato un valore e quando, non impedisce due persone di scrivere sulla stessa riga, non guida il prelievo né controlla che l'articolo scansionato sia quello giusto. Non sa lavorare dal palmare in magazzino e non produce da solo etichette o documenti di spedizione. Sono le cose che un <a href=\"/blog/wms-magazzino-cose-come-scegliere/\">WMS</a> fa di mestiere.</p>"]),
            ('passaggio', 'Come passare senza fermare l\'attività',
             "Il rischio più grande è fare tutto in un giorno.",
             ["<p>Parti da un flusso solo (per esempio il ricevimento) e da una zona. Carica gli articoli e le ubicazioni dal tuo foglio, fai lavorare in parallelo per una o due settimane e confronta. Poi estendi allo stoccaggio, al picking e alle spedizioni. Gli operatori imparano meglio con il palmare in mano che con un corso.</p>",
              "<p>Stokka importa gli articoli da file e funziona anche con rete debole: il palmare conserva le operazioni e le sincronizza dopo.</p>"]),
            ('costo', 'Quanto costa non cambiare',
             "Il costo di un foglio è invisibile perché è fatto di tempo.",
             ["<p>Somma le ore settimanali di ricerca, ricontrollo e correzione di errori, e il costo delle spedizioni da rifare. Spesso supera l'abbonamento a un WMS. Il conto va fatto con i tuoi numeri; non pubblichiamo cifre generiche perché ogni magazzino è diverso.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Quanti articoli servono per passare a un WMS?",
             "Non c'è una soglia fissa. Contano il numero di persone, le ubicazioni, gli errori e la tracciabilità richiesta, più che gli articoli."),
            ("Posso importare i dati da Excel?",
             "Sì, articoli e ubicazioni si importano da file, poi si verificano con un conteggio."),
            ("Quanto tempo serve per l'avvio?",
             "Dipende dal perimetro. Si parte da un flusso con una prova di una o due settimane e si estende per gradi."),
        ],
        'related': [
            ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Il WMS sviluppato a Novara.'),
            ('/blog/wms-magazzino-cose-come-scegliere/', 'WMS: cos\'è e come scegliere', 'Come provarlo con i tuoi flussi.'),
            ('/blog/inventario-ciclico-magazzino/', 'Inventario ciclico', 'Contare senza fermare il magazzino.'),
        ],
        'cta_title': "Hai un magazzino che vive su Excel?",
        'cta_text': "Mandaci un esempio del tuo foglio. Ti diciamo cosa cambierebbe con un WMS e come fare il passaggio.",
    },
]


def main():
    for a in ARTICLES:
        out = os.path.join(ROOT, 'blog', a['slug'])
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, 'index.html')
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(bc.build(a))
        body = open(path, encoding='utf-8').read().split('<main')[1].split('</main>')[0]
        print('wrote blog/%s/index.html (%d words)' % (a['slug'], len(re.sub(r'<[^>]+>', ' ', body).split())))


if __name__ == '__main__':
    main()
