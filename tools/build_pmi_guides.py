"""Guides for small and medium businesses (PMI) on warehouse management. Italian only.

Each one answers a different search question, so they do not compete with each other
or with /stokka/wms-per-pmi/, which acts as their hub. No prices, no invented clients
or percentages; Stokka is mentioned where it really helps, never as the only answer.

Run: python tools/build_pmi_guides.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_city_articles as bc  # noqa: E402

bc.DATE = '2026-12-10'
bc.DATE_IT = '10 dicembre 2026'
HUB = ('/stokka/wms-per-pmi/', 'Stokka per le PMI')
LOCAL = ("Stokka è il WMS che sviluppiamo noi, a Novara, e si può usare anche in un magazzino piccolo: si parte da un flusso. "
         "<a href=\"/contatti/\">Scrivici</a> e prepariamo una prova con i tuoi articoli.")
R_HUB = ('/stokka/wms-per-pmi/', 'WMS per piccole e medie imprese', 'Stokka non è solo per i magazzini grandi.')
R_EXCEL = ('/blog/da-excel-a-wms-quando-passare/', 'Da Excel a un WMS', 'I segnali per cambiare.')
R_WMS = ('/blog/cos-e-un-wms-definizione-funzioni/', "Cos'è un WMS", 'Definizione e funzioni.')
R_COST = ('/blog/quanto-costa-un-wms-in-italia/', 'Quanto costa un WMS in Italia', 'Le voci che fanno il prezzo.')


def art(slug, title, description, minutes, keywords, lead, takeaways, sections, faq, related, cta_title, cta_text, section='Logistica'):
    return {'slug': slug, 'title': title, 'description': description, 'section': section, 'minutes': minutes, 'keywords': keywords,
            'lead': lead, 'cta_link': HUB, 'takeaways': takeaways, 'sections': sections, 'faq': faq, 'related': related,
            'cta_title': cta_title, 'cta_text': cta_text}


def checks(items):
    return ["<ul class=\"checks\">"] + ["<li><strong>%s</strong><span>%s</span></li>" % i for i in items] + ["</ul>"]


ARTICLES = [
    art('gestione-magazzino-piccole-imprese-guida',
        "Gestione del magazzino per piccole imprese: guida pratica in sette passi",
        "Come gestire il magazzino di una piccola impresa: ubicazioni, codici, ricevimento, picking, inventario e strumenti. Sette passi pratici, senza software complicati.",
        8, 'gestione magazzino piccole imprese, organizzare magazzino PMI, magazzino piccola azienda',
        "In una piccola impresa il magazzino spesso cresce da solo: uno scaffale in più, un foglio in più, una persona che sa dove sta tutto. Poi il lavoro aumenta e le cose si perdono. Ecco sette passi per metterlo in ordine, prima di scegliere qualsiasi software.",
        [("Prima l'ordine, poi il software.", "Un magazzino disordinato con un software resta disordinato, ma più costoso."),
         ("Ogni cosa ha un indirizzo.", "Zona, scaffale, livello: è la base di tutto."),
         ("Poche regole, scritte e uguali per tutti.", "Dove si mette la merce, come si preleva, come si registra."),
         ("Si misura poco ma sempre.", "Errori di spedizione, tempo di preparazione, differenze di inventario.")],
        [('passi', 'I sette passi',
          "In ordine, da fare uno alla volta.",
          ["<ol>", "<li><strong>Disegna le zone</strong>: ricevimento, stoccaggio, prelievo, spedizione, resi, merce da controllare.</li>",
           "<li><strong>Dai un indirizzo a ogni posto</strong>: codici brevi e leggibili, per esempio A-02-3 (corsia, campata, livello), con un cartello su ogni scaffale.</li>",
           "<li><strong>Dai un codice a ogni articolo</strong> e mettilo ovunque: sull'articolo, sull'etichetta, sul documento.</li>",
           "<li><strong>Registra subito il ricevimento</strong>, con quantità attesa e quantità ricevuta, non il giorno dopo.</li>",
           "<li><strong>Prepara gli ordini con un percorso</strong>: elenco ordinato per ubicazione, non per memoria.</li>",
           "<li><strong>Conta a rotazione</strong>: un piccolo gruppo di articoli al giorno, non un inventario all'anno.</li>",
           "<li><strong>Scegli lo strumento</strong> solo quando le regole sono chiare.</li>", "</ol>"]),
         ('strumento', 'Quale strumento usare',
          "Dal foglio al software, in base al bisogno.",
          ["<p>Un foglio di calcolo basta finché poche persone toccano pochi articoli. Quando le persone sono più d'una per turno, le ubicazioni sono molte o serve tracciabilità, conviene un software di magazzino. Vedi <a href=\"/blog/da-excel-a-wms-quando-passare/\">da Excel a un WMS</a> e <a href=\"/blog/cos-e-un-wms-definizione-funzioni/\">cos'è un WMS</a>.</p>"]),
         ('errori', 'Gli errori da evitare',
          "Quelli che si vedono più spesso nelle piccole imprese.",
          checks([("Una persona sola sa tutto", "Se è assente, il magazzino si ferma. Le regole vanno scritte."),
                  ("Codici diversi per lo stesso articolo", "Ordini, fornitore e magazzino usano nomi diversi."),
                  ("Merce senza indirizzo", "Se sta 'vicino alla porta' non si trova."),
                  ("Inventario solo a fine anno", "Gli errori si accumulano per mesi.")])),
         ('stokka', 'Dove può aiutare Stokka', "Senza obbligo di partire in grande.", ["<p>" + LOCAL + "</p>"])],
        [("Da dove comincio a mettere ordine nel magazzino?", "Dalle zone e dagli indirizzi delle ubicazioni: sono gratis e danno subito risultati."),
         ("Serve un software per un magazzino piccolo?", "Non sempre. Serve quando errori e ricerche costano più del software."),
         ("Quanto tempo ci vuole per mettere ordine?", "Dipende dalle dimensioni. Si può procedere per zone, senza fermare l'attività.")],
        [R_HUB, R_EXCEL, R_WMS], "Vuoi mettere ordine nel tuo magazzino?", "Raccontaci com'è fatto e dove si perde tempo. Ti rispondiamo con una prima valutazione."),

    art('software-magazzino-piccole-imprese-come-scegliere',
        "Software di magazzino per piccole imprese: come scegliere e cosa evitare",
        "Come scegliere un software di gestione del magazzino per una piccola impresa: funzioni davvero utili, costi nascosti, assistenza, dati e prova. Cosa evitare.",
        8, 'software gestione magazzino piccole imprese, gestionale magazzino PMI, WMS piccole imprese',
        "Il mercato dei software di magazzino è pieno di prodotti pensati per grandi aziende, con funzioni che una piccola impresa non userà mai. Come si sceglie senza pagare (e imparare) più del necessario? Ecco i criteri che contano e le trappole da evitare.",
        [("Servono poche funzioni, fatte bene.", "Ubicazioni, ricevimento, picking, inventario, tracciabilità se serve."),
         ("Conta più la facilità d'uso del numero di funzioni.", "Se gli operatori non lo usano, non serve."),
         ("Attenzione ai costi nascosti.", "Integrazione, formazione, hardware, assistenza."),
         ("Prova con i tuoi dati.", "Una demo con dati di esempio non dice nulla del tuo magazzino.")],
        [('funzioni', 'Le funzioni che servono davvero',
          "Meno di quante ne elencano i cataloghi.",
          checks([("Ubicazioni", "Sapere dove sta ogni articolo."), ("Ricevimento", "Confronto tra atteso e ricevuto."),
                  ("Picking guidato", "Lista ordinata, scansione, controllo."), ("Inventario a rotazione", "Senza fermare il lavoro."),
                  ("Lotti e scadenze", "Solo se il tuo settore li richiede."), ("Collegamento con il gestionale", "Per non riscrivere i dati due volte.")])),
         ('evitare', 'Cosa evitare',
          "Le trappole più comuni.",
          ["<p>Evita i prodotti che richiedono mesi di avvio per un magazzino piccolo, quelli che ti obbligano a comprare terminali costosi prima di provare, quelli senza possibilità di esportare i dati e quelli senza qualcuno che risponda quando serve cambiare qualcosa. Leggi anche <a href=\"/blog/software-magazzino-novara-sviluppatore-o-rivenditore/\">sviluppatore o rivenditore: cosa chiedere al fornitore</a>.</p>"]),
         ('costi', 'I costi nascosti',
          "Il canone è solo una parte.",
          ["<p>Oltre al software contano l'avvio, l'integrazione con il gestionale, l'hardware (palmari, stampanti), la formazione e l'assistenza. Trovi le voci in <a href=\"/blog/quanto-costa-un-wms-in-italia/\">quanto costa un WMS in Italia</a>.</p>"]),
         ('prova', 'Come provarlo', "Una settimana, un flusso.", ["<p>Carica un gruppo di articoli reali, fai lavorare un operatore sul palmare o sullo smartphone e misura errori e tempi. " + LOCAL + "</p>"])],
        [("Un WMS è troppo per una piccola impresa?", "Dipende dal prodotto. Alcuni sono pesanti; altri, come Stokka, permettono di partire da un flusso solo."),
         ("Posso usare lo smartphone?", "Con Stokka sì: la scansione dei codici avviene con la fotocamera. Con molto movimento conviene un palmare dedicato."),
         ("Cosa chiedere prima di firmare?", "Voci di costo separate, esportazione dei dati, assistenza, tempi di avvio e una prova con i tuoi articoli.")],
        [R_HUB, R_COST, R_WMS], "Cerchi un software di magazzino su misura per la tua PMI?", "Dicci quanti articoli e persone hai. Ti rispondiamo con una prova sui tuoi dati.", section='Software'),

    art('errori-magazzino-pmi-come-evitarli',
        "Errori di magazzino nelle PMI: i dieci più comuni e come evitarli",
        "I dieci errori più comuni nella gestione del magazzino di una piccola impresa: giacenze sbagliate, ricerche, spedizioni errate, inventario, codici. Come evitarli, uno per uno.",
        7, 'errori di magazzino, errori gestione magazzino, giacenze sbagliate, errori spedizione',
        "Quasi tutti gli errori di magazzino si ripetono nelle piccole imprese e si evitano con regole semplici. Ecco i dieci più comuni, con una contromisura per ognuno.",
        [("Gli errori si ripetono.", "Sono quasi sempre gli stessi."), ("Si prevengono alla fonte.", "Una scansione al momento giusto vale più di dieci controlli dopo."),
         ("Si misurano.", "Se non conti gli errori, non sai se migliorano."), ("Non serve un software per iniziare.", "Servono regole; il software le mantiene.")],
        [('elenco', 'I dieci errori',
          "In ordine di frequenza approssimativa, secondo la nostra esperienza di lavoro con i flussi di magazzino.",
          ["<ol>",
           "<li><strong>Giacenza che non torna</strong>: registrare i movimenti in ritardo. Contromisura: registrare al momento, anche da smartphone.</li>",
           "<li><strong>Articoli simili scambiati</strong>: contromisura: scansione del codice prima di prelevare.</li>",
           "<li><strong>Merce senza indirizzo</strong>: contromisura: ogni posto ha un codice e nessuna merce sta fuori posto.</li>",
           "<li><strong>Ricevimento approssimativo</strong>: contromisura: quantità attesa contro ricevuta, differenze registrate subito.</li>",
           "<li><strong>Quantità sbagliate nei colli</strong>: contromisura: controllo del collo prima della chiusura.</li>",
           "<li><strong>Documenti da rifare</strong>: contromisura: etichette e DDT generati dal sistema, non scritti a mano.</li>",
           "<li><strong>Inventario una volta l'anno</strong>: contromisura: <a href=\"/blog/inventario-ciclico-magazzino/\">inventario ciclico</a>.</li>",
           "<li><strong>Una sola persona sa dove sta tutto</strong>: contromisura: regole scritte e indirizzi.</li>",
           "<li><strong>Lotti e scadenze trascurati</strong>: contromisura: registrarli al ricevimento, se il prodotto li richiede.</li>",
           "<li><strong>Resi buttati nello stesso posto</strong>: contromisura: una zona per i resi con decisione per riga (rimessa a stock, quarantena, scarto).</li>", "</ol>"]),
         ('misura', 'Come misurare gli errori', "Quattro numeri bastano.", checks([("Ordini con errore", "Quanti tornano indietro."), ("Differenze di inventario", "Giacenza di sistema contro conteggio."),
                  ("Tempo di preparazione", "Dal rilascio al collo pronto."), ("Resi per errore nostro", "Merce sbagliata o mancante.")])),
         ('stokka', 'Dove aiuta un WMS', "Ma non è obbligatorio per cominciare.", ["<p>Un WMS riduce gli errori alla fonte con scansione, indirizzi e controlli. " + LOCAL + "</p>"])],
        [("Qual è l'errore più costoso?", "Dipende dall'azienda. Spesso è la spedizione sbagliata, perché coinvolge cliente, reso e tempo."),
         ("Come riduco gli errori senza spendere?", "Con indirizzi chiari, codici uniformi e regole scritte."),
         ("Quando serve un software?", "Quando le regole ci sono ma non si riescono a mantenere con fogli e memoria.")],
        [R_HUB, ('/blog/picking-magazzino-metodi-kpi/', 'Picking di magazzino: metodi e KPI', 'Dove perdi tempo.'), R_EXCEL],
        "Vuoi capire dove sbaglia il tuo magazzino?", "Raccontaci cosa va storto. Ti diciamo da dove partire."),

    art('codici-a-barre-magazzino-piccole-imprese',
        "Codici a barre in magazzino per piccole imprese: da dove cominciare",
        "Come introdurre i codici a barre in un piccolo magazzino: codici articolo, etichette di ubicazione, lettori o smartphone, stampa. Un percorso graduale, senza grandi spese.",
        7, 'codici a barre magazzino, etichette magazzino, lettore codici a barre piccole imprese, scansione magazzino',
        "I codici a barre sono il modo più economico per ridurre gli errori in magazzino. Non serve cambiare tutto: si comincia dagli articoli o dalle ubicazioni, e si estende. Ecco da dove partire.",
        [("Si comincia da una cosa sola.", "Etichette di ubicazione o codici degli articoli."), ("Non servono subito terminali costosi.", "La fotocamera di uno smartphone può bastare per provare."),
         ("Il codice deve essere unico.", "Uno per articolo, uguale ovunque."), ("La stampa conta.", "Un'etichetta che non si legge è peggio di nessuna.")],
        [('cosa', 'Cosa etichettare per primo', "Due strade, e si può fare una dopo l'altra.",
          ["<p><strong>Le ubicazioni</strong>: un'etichetta su ogni scaffale con il suo indirizzo. Chi preleva scansiona l'ubicazione prima dell'articolo e sa di essere nel posto giusto.</p>",
           "<p><strong>Gli articoli</strong>: se i prodotti hanno già un codice a barre (EAN) lo usi così com'è; se no ne generi uno interno e lo stampi.</p>"]),
         ('lettori', 'Lettore, smartphone o palmare', "Cresce con le esigenze.",
          checks([("Smartphone", "Per cominciare e per i volumi bassi: la fotocamera legge i codici."), ("Lettore a mano collegato", "Più veloce, per chi scansiona molto."),
                  ("Palmare dedicato", "Il più rapido e robusto, per volumi alti o ambienti difficili.")])),
         ('stampa', 'Etichette e stampa', "Un dettaglio che decide tutto.",
          ["<p>Servono una stampante di etichette (di solito termica), un rotolo adatto e un formato leggibile dallo scanner che userai. Prova sempre con il lettore reale prima di stampare centinaia di etichette. Stokka ha un editor visuale per etichette e documenti, con stampa su stampanti termiche.</p>"]),
         ('stokka', 'Con Stokka', "Si parte senza grandi investimenti.", ["<p>" + LOCAL + "</p>"])],
        [("Devo comprare un palmare per iniziare?", "No. Per provare puoi usare uno smartphone; il palmare si valuta dopo."),
         ("Servono codici EAN?", "Se i prodotti li hanno, usali. Altrimenti si generano codici interni."),
         ("Che stampante serve?", "Una stampante di etichette termica va bene per quasi tutti i casi. Si sceglie in base ai volumi.")],
        [R_HUB, ('/blog/gestione-magazzino-piccole-imprese-guida/', 'Gestione del magazzino per piccole imprese', 'Sette passi.'), R_WMS],
        "Vuoi partire con i codici a barre?", "Dicci quanti articoli e ubicazioni hai. Ti consigliamo da dove cominciare."),

    art('ridurre-costi-magazzino-piccola-impresa',
        "Come ridurre i costi di magazzino in una piccola impresa",
        "Dove si perdono i soldi in un piccolo magazzino: scorte ferme, ricerche, errori, spazio, resi. Come ridurre i costi di magazzino con misure semplici e misurabili.",
        7, 'ridurre costi magazzino, costi di magazzino PMI, ottimizzare magazzino, scorte ferme',
        "I costi del magazzino non sono solo l'affitto: sono tempo perso a cercare, merce ferma, errori che tornano indietro. Ecco dove guardare per primo e come misurare il risparmio con i tuoi numeri.",
        [("Il costo più grosso è il tempo.", "Ricerche, controlli e correzioni."), ("Le scorte ferme costano spazio e denaro.", "Si individuano guardando la rotazione."),
         ("Gli errori costano due volte.", "Spedizione sbagliata e reso."), ("Si misura prima di intervenire.", "Senza una base non sai se hai risparmiato.")],
        [('dove', 'Dove si perdono i soldi', "Cinque voci.",
          checks([("Tempo di ricerca", "Persone che cercano invece di preparare."), ("Scorte ferme", "Articoli che non girano e occupano spazio."),
                  ("Errori di spedizione", "Merce sbagliata, resi, spedizioni rifatte."), ("Rotture e scadenze", "Merce danneggiata o scaduta."), ("Spazio mal usato", "Zone vuote e zone sature.")])),
         ('misure', 'Misure semplici', "Poco costose, subito applicabili.",
          ["<p>Dai un indirizzo a tutto, calcola la rotazione degli articoli e sposta vicino al prelievo quelli che escono più spesso, usa l'<a href=\"/blog/inventario-ciclico-magazzino/\">inventario ciclico</a>, prepara gli ordini con un percorso e controlla il collo prima di chiuderlo.</p>"]),
         ('misurare', 'Come misurare il risparmio', "Con i tuoi numeri.", ["<p>Misura per due settimane il tempo di preparazione, gli errori e le differenze di inventario. Dopo aver cambiato qualcosa, misura di nuovo con gli stessi criteri. Non promettiamo percentuali: dipendono da dove parti.</p>"]),
         ('stokka', 'Il ruolo del software', "Dopo le regole.", ["<p>Un WMS mantiene le regole nel tempo: indirizzi aggiornati, percorsi e controlli. " + LOCAL + "</p>"])],
        [("Come riduco i costi senza licenziare nessuno?", "Riducendo il tempo perso: ricerche, errori e controlli."),
         ("Le scorte ferme si vedono in un foglio?", "Sì, ma serve lo storico dei movimenti. Un sistema lo tiene per te."),
         ("Un WMS fa risparmiare?", "Può farlo se riduce errori e ricerche più di quanto costa. Lo si verifica con una prova.")],
        [R_HUB, R_COST, ('/blog/gestione-magazzino-piccole-imprese-guida/', 'Gestione del magazzino per piccole imprese', 'Sette passi.')],
        "Vuoi sapere dove perde soldi il tuo magazzino?", "Raccontaci come lavori. Ti indichiamo dove guardare per primo.", section='Costi e preventivi'),

    art('magazzino-ecommerce-piccole-dimensioni',
        "Magazzino per un piccolo e-commerce: quando passare dal garage a un sistema",
        "Come organizzare il magazzino di un piccolo e-commerce: ordini da più canali, spedizioni giornaliere, resi. Quando conviene passare da fogli e scatole a un sistema.",
        7, 'magazzino ecommerce, gestione magazzino ecommerce piccole imprese, spedizioni ecommerce, resi ecommerce',
        "Un e-commerce piccolo spesso parte da un garage o da uno stanzone, con fogli e scatole. Funziona finché gli ordini sono pochi. Poi arrivano più canali, più resi e la giacenza sul sito smette di corrispondere a quella reale.",
        [("Il problema è la giacenza.", "Vendere ciò che non c'è è il guaio più comune."), ("Più canali, più complessità.", "Sito, marketplace e negozio vanno allineati."),
         ("I resi vanno gestiti.", "Rimessa a stock, quarantena o scarto."), ("Si passa a un sistema quando la memoria non basta.", "Non prima.")],
        [('problemi', 'I problemi tipici', "Quasi sempre gli stessi.",
          checks([("Giacenza non allineata", "Il sito dice 3, sullo scaffale ce ne sono 0."), ("Ordini da più canali", "Sito, marketplace, social: ordini sparsi."),
                  ("Spedizioni giornaliere", "Etichette, documenti e ritiro del corriere."), ("Resi", "Un reso può tornare in vendita, in quarantena o essere scartato.")])),
         ('sistema', 'Quando passare a un sistema', "Segnali pratici.",
          ["<p>Quando vendi qualcosa che non hai, quando prepari ordini in due o più persone, quando i resi si accumulano senza una regola o quando perdi tempo a cercare. Lì un WMS e un collegamento con i canali di vendita ripagano. Il collegamento con Shopify, WooCommerce, Amazon ed eBay esiste nel prodotto e si attiva e collauda con le credenziali di ogni cliente.</p>"]),
         ('flusso', 'Un flusso semplice', "Da fare in quest'ordine.",
          ["<ol>", "<li>Dai un indirizzo a ogni articolo.</li>", "<li>Registra il ricevimento con scansione.</li>", "<li>Prepara gli ordini con una lista ordinata per ubicazione.</li>",
           "<li>Controlla il collo, stampa l'etichetta, consegna al corriere.</li>", "<li>Registra il reso con una decisione per riga.</li>", "</ol>"]),
         ('stokka', 'Con Stokka', "Si parte dal flusso più urgente.", ["<p>" + LOCAL + "</p>"])],
        [("Posso collegare il mio negozio online al magazzino?", "Sì, con i connettori dei canali o con API e webhook. Il collaudo si fa con le tue credenziali."),
         ("Serve un WMS con pochi ordini al giorno?", "Non sempre. Serve quando errori e ricerche costano più del software."),
         ("Come gestisco i resi?", "Con una zona dedicata e una decisione per riga: rimessa a stock, quarantena o scarto.")],
        [R_HUB, ('/servizi/e-commerce/', 'Realizzazione e-commerce', 'Il negozio online, dal catalogo ai pagamenti.'), R_EXCEL],
        "Hai un e-commerce che sta crescendo?", "Dicci su quali canali vendi e quanti ordini hai. Ti diciamo come organizzare il magazzino.", section='E-commerce'),

    art('digitalizzare-magazzino-piano-30-giorni',
        "Digitalizzare il magazzino in 30 giorni: un piano per una piccola impresa",
        "Un piano in quattro settimane per digitalizzare il magazzino di una piccola impresa: regole, indirizzi, codici, prova di un flusso. Senza fermare l'attività.",
        7, 'digitalizzare magazzino, digitalizzazione magazzino PMI, piano digitalizzazione, avviare WMS',
        "Digitalizzare il magazzino non significa comprare un software e sperare. Significa mettere ordine, scegliere un flusso e provarlo. Ecco un piano di quattro settimane, adattabile al tuo caso, pensato per non fermare l'attività.",
        [("Si procede per settimane.", "Una cosa alla volta."), ("Si parte dalle regole, poi dagli strumenti.", "Altrimenti il software eredita il disordine."),
         ("Si prova un solo flusso.", "Poi si estende."), ("Si decide con i numeri.", "Errori e tempi prima e dopo.")],
        [('piano', 'Il piano, settimana per settimana', "Indicativo: i tempi dipendono dalle dimensioni.",
          ["<ol>",
           "<li><strong>Settimana 1: capire.</strong> Mappa i flussi (ricevimento, stoccaggio, picking, spedizione), elenca gli articoli e raccogli gli errori ricorrenti.</li>",
           "<li><strong>Settimana 2: mettere ordine.</strong> Zone, indirizzi, codici articolo e cartelli. Il lavoro si fa anche senza software.</li>",
           "<li><strong>Settimana 3: provare un flusso.</strong> Carica articoli e ubicazioni, fai lavorare un operatore sul ricevimento o sul picking con scansione.</li>",
           "<li><strong>Settimana 4: misurare e decidere.</strong> Confronta errori e tempi con le due settimane di prima e decidi se estendere.</li>", "</ol>"]),
         ('prepara', 'Cosa preparare prima', "Poche cose.",
          checks([("Elenco articoli", "Anche un foglio Excel, con codice, descrizione, unità."), ("Pianta del magazzino", "Anche a mano, con le zone."), ("Un referente", "Una persona che decide e prova."), ("Un dispositivo", "Uno smartphone va bene per cominciare.")])),
         ('rischi', 'I rischi più comuni', "E come evitarli.",
          ["<p>Voler fare tutto subito, caricare dati sporchi, non coinvolgere gli operatori, non misurare. Si evitano partendo da un flusso, pulendo gli articoli prima di caricarli e confrontando i numeri.</p>"]),
         ('stokka', 'Come lo facciamo con Stokka', "Lo stesso piano, con noi.", ["<p>" + LOCAL + "</p>"])],
        [("Quanto tempo serve davvero?", "Per provare un flusso, due-quattro settimane. Per un magazzino intero, dipende da dimensioni e integrazioni."),
         ("Devo fermare il magazzino?", "No. Si procede per zone e per flussi, mentre si lavora."),
         ("Cosa succede ai dati che ho già?", "Articoli e ubicazioni si caricano da file, poi si verificano con un conteggio.")],
        [R_HUB, ('/blog/gestione-magazzino-piccole-imprese-guida/', 'Gestione del magazzino per piccole imprese', 'Sette passi.'), R_EXCEL],
        "Vuoi un piano per il tuo magazzino?", "Dicci com'è fatto e quante persone ci lavorano. Ti proponiamo un piano su misura.", section='Digitalizzazione'),

    art('magazzino-piccole-imprese-novara-provincia',
        "Magazzino per piccole imprese a Novara e provincia: da dove cominciare",
        "Come organizzare il magazzino di una piccola impresa a Novara e dintorni: ordine, ubicazioni, codici, software. Guida per aziende artigiane, distributori e piccoli produttori della zona.",
        6, 'magazzino piccole imprese Novara, gestione magazzino Novara, software magazzino Novara PMI',
        "Novara e la sua provincia sono piene di piccole imprese con un magazzino: artigiani, distributori, piccoli produttori, e-commerce. Spesso il magazzino è cresciuto da solo. Ecco da dove cominciare, e come possiamo aiutarti da vicino.",
        [("Si comincia dall'ordine.", "Zone, indirizzi, codici."), ("Si sceglie un flusso.", "Ricevimento o picking."),
         ("Il software viene dopo.", "E può partire in piccolo."), ("Siamo a Novara.", "Possiamo guardare il tuo magazzino sul posto.")],
        [('chi', 'Chi ha un magazzino a Novara e dintorni', "Realtà molto diverse.",
          ["<p>Artigiani con materie prime e prodotto finito, distributori con molti articoli, piccoli produttori con lotti e scadenze, negozi con un retro, e-commerce con uno stanzone. Hanno un punto in comune: il magazzino è una parte del lavoro, non il lavoro, e nessuno ha tempo da dedicargli.</p>"]),
         ('inizio', 'Da dove cominciare', "Tre passi.",
          ["<ol>", "<li>Disegna le zone e dai un indirizzo a ogni posto.</li>", "<li>Uniforma i codici degli articoli.</li>", "<li>Prova un flusso con scansione, anche con lo smartphone.</li>", "</ol>",
           "<p>Trovi il percorso completo in <a href=\"/blog/gestione-magazzino-piccole-imprese-guida/\">gestione del magazzino per piccole imprese</a> e il piano in <a href=\"/blog/digitalizzare-magazzino-piano-30-giorni/\">digitalizzare il magazzino in 30 giorni</a>.</p>"]),
         ('vicino', 'Il vantaggio di avere il fornitore vicino', "Si vede nei primi giorni.",
          ["<p>Per un magazzino piccolo il passaggio più delicato è l'avvio: capire i flussi, mettere a punto etichette e dispositivi, formare le persone. Se sei a Novara o nelle vicinanze possiamo venire in magazzino, vedere come lavori e provare insieme. Lavoriamo anche a distanza con aziende di tutta Italia.</p>"]),
         ('stokka', 'Con Stokka', "Sviluppato a Novara.", ["<p>" + LOCAL + " Vedi anche <a href=\"/stokka/wms-novara/\">Stokka WMS a Novara</a>.</p>"])],
        [("Venite in magazzino?", "Sì, se sei a Novara o in provincia possiamo incontrarci sul posto. Per il resto lavoriamo a distanza."),
         ("Il mio magazzino è piccolo: ha senso?", "Sì, si parte da un flusso. Vedi <a href=\"/stokka/wms-per-pmi/\">Stokka per le PMI</a>."),
         ("Cosa serve per cominciare?", "Un elenco degli articoli e una descrizione di un flusso. Il resto lo vediamo insieme.")],
        [R_HUB, ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Il WMS sviluppato a Novara.'), ('/blog/logistica-novara-magazzino-area-industriale/', 'Logistica a Novara', 'Magazzino e area industriale.')],
        "Parliamo del tuo magazzino a Novara", "Dicci cosa produci o vendi e come lavori oggi. Ti rispondiamo con una prima valutazione, anche di persona."),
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
