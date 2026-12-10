"""Builds the Stokka landing pages (/stokka/<slug>/) and three guides on the blog (Italian only).

Rules kept: no prices or price ranges, no competitor names, no invented clients or
figures. Every number about the product was measured on 2026-12-10 from the WMS
repository (see numeri-stokka-codice). "Primo" or "unico" claims are not made: the
pages state what Stokka does and let the reader compare.

Run: python tools/build_stokka_pages.py && python tools/build_stokka_guides.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stokka_page import build, cards, checks, facts, prose, section, steps, table, tiles  # noqa: E402

REL_WMS = ('/blog/cos-e-un-wms-definizione-funzioni/', "Cos'è un WMS: definizione e funzioni", "Cosa fa un software di magazzino e cosa no.")
REL_COST = ('/blog/quanto-costa-un-wms-in-italia/', 'Quanto costa un WMS in Italia', 'Da cosa dipende il costo, senza cifre inventate.')
REL_ERP = ('/blog/serve-un-wms-se-hai-un-erp/', 'Serve un WMS se hai già un ERP?', 'Dove finisce l\'ERP e dove comincia il magazzino.')
REL_WHY = ('/stokka/perche-scegliere-stokka/', 'Perché scegliere Stokka', 'Le ragioni, e dove siamo diversi.')
REL_CAN = ('/stokka/cosa-puo-fare-stokka/', 'Cosa può fare Stokka', 'Tutti i moduli, uno per uno.')
REL_CONN = ('/stokka/stokka-connection/', 'Stokka Connection', 'Il collegamento con TiTechERP.')
REL_NEW = ('/stokka/novita-stokka-wms/', 'Le novità di Stokka', 'Quello che per noi è diverso nel mondo dei WMS.')
REL_AUTH = ('/stokka/authenticator/', 'TiTech Authenticator', 'I codici a due passaggi, sul tuo dispositivo.')
REL_NUM = ('/stokka/numeri-stokka-codice/', 'Stokka in numeri', 'Quante righe di codice, moduli e test.')
REL_HELP = ('/stokka/in-cosa-aiuta-stokka/', 'In cosa aiuta Stokka', 'Cosa cambia per ogni ruolo del magazzino.')

PAGES = []

# ---------------------------------------------------------------- perché scegliere
PAGES.append({
    'slug': 'perche-scegliere-stokka', 'software': True,
    'title': 'Perché scegliere Stokka WMS: differenze con gli altri software di magazzino',
    'description': "Perché scegliere Stokka WMS: sviluppato a Novara, non rivenduto, con palmare offline, multi-azienda, ERP collegato e sicurezza documentata. Le differenze, senza slogan.",
    'h1': 'Perché scegliere Stokka WMS', 'eyebrow': 'Stokka WMS · Le ragioni',
    'lead': "Un WMS si sceglie per cosa fa oggi, per chi lo mantiene domani e per quanto è facile uscirne. Ecco in che cosa Stokka è diverso e dove non vogliamo promettere più di quanto facciamo.",
    'sections': [
        section('ragioni', 'Sette ragioni per sceglierci', tiles([
            ('Lo sviluppiamo noi, a Novara', "Stokka è un prodotto di TiTech Digital. Non rivendiamo software di altri: chi risponde al telefono è chi scrive il codice, e una modifica non passa da una catena di intermediari."),
            ('Copre tutto il magazzino, non un pezzo', "Ricevimento, stoccaggio, picking, imballaggio, spedizioni, resi, inventario, lotti e seriali, cross-docking, kit, fatturazione dei servizi. Un solo sistema, un solo dato."),
            ('Il palmare non si ferma senza rete', "Le operazioni restano sul dispositivo e arrivano al server quando la rete torna, una sola volta. In un capannone con zone d'ombra è la differenza tra lavorare e aspettare."),
            ('Più sedi e più aziende con un solo accesso', "Un gruppo o un operatore conto terzi lavora su più magazzini e più aziende senza uscire e rientrare, con trasferimenti tra siti e viste di rete."),
            ('Un ERP nostro in arrivo, già collegato', "TiTechERP è il nostro gestionale: il collegamento con Stokka (Stokka Connection) è già costruito e collaudato con scambi di articoli, ordini e spedizioni."),
            ('Sicurezza documentata', "Autovalutazione CSA STAR Level 1 e voce Level 2 pubblicate nel registro della Cloud Security Alliance; verifica in due passaggi, ruoli e registro delle operazioni."),
            ('Trasparenza sul perimetro', "Scriviamo cosa fa Stokka e cosa non fa ancora. Una prova con i tuoi dati prima di impegnarti, non una demo con dati di esempio."),
        ]), lead="Le prime tre riguardano il magazzino, le altre il rapporto con chi lo fornisce."),
        section('piccoli', 'Non solo per i magazzini grandi', prose(
            "Stokka non è pensato solo per i grandi centri di distribuzione. È fatto anche per il magazzino di una PMI con poche persone, qualche centinaio o qualche migliaio di articoli e un solo capannone: si parte da un flusso, si usa il browser e uno smartphone, non servono server né un progetto di mesi.",
            "Cresce con te: quando arrivano più persone, più sedi o più aziende, lo stesso sistema li gestisce. Vedi <a href=\"/stokka/wms-per-pmi/\">Stokka per piccole e medie imprese</a>.")),
        section('differenze', 'Dove siamo diversi',
                table("Confronto per categorie di fornitore: non citiamo nomi, perché le condizioni cambiano da prodotto a prodotto.",
                      ['Aspetto', 'Rivenditore o integratore di un WMS di terzi', 'Stokka'],
                      [('Chi scrive il codice', 'Il produttore del software, non chi lo installa.', 'TiTech Digital, la stessa squadra che ti assiste.'),
                       ('Modifiche e funzioni nuove', 'Passano dal produttore: i tempi non dipendono dal tuo referente.', 'Le valutiamo e le scriviamo noi, con una conversazione diretta.'),
                       ('Palmare senza rete', 'Dipende dal prodotto e dal terminale: va verificato.', 'Coda sul dispositivo con scritture idempotenti lato server.'),
                       ('Più aziende e più sedi', 'Spesso con licenze o installazioni separate.', 'Un solo accesso, più aziende e più siti nello stesso ambiente.'),
                       ('Collegamento con il gestionale', 'Un progetto di integrazione da costruire.', 'Con TiTechERP è già costruito (Stokka Connection); per altri gestionali API e webhook.'),
                       ('Prova prima di firmare', 'Dipende dal fornitore.', 'Prova guidata con i tuoi articoli e le tue ubicazioni.'),
                       ('Distribuzione', 'Server da installare e aggiornare, o servizio cloud, a seconda del prodotto.', 'Di norma servizio cloud (browser e palmare, senza server da gestire); su richiesta valutiamo l\'installazione sui tuoi server.')]),
                lead="Il confronto è per categorie e dice cosa ci distingue, non che gli altri siano peggiori: alcuni prodotti maturi hanno funzioni che noi aggiungiamo su richiesta."),
        section('limiti', 'Cosa aggiungiamo su richiesta', checks([
            ('Installazione sui tuoi server', "Stokka è offerto di norma come servizio cloud. Se hai policy interne o una rete isolata, valutiamo l'installazione sui tuoi server come progetto dedicato."),
            ('Connettori su misura', "Corrieri, marketplace ed EDI sono già nel prodotto; li attiviamo e li collaudiamo con le credenziali e i partner di ogni cliente, e ne aggiungiamo altri se servono."),
            ('Produzione', "Stokka gestisce il magazzino e i kit; la pianificazione di produzione resta nel gestionale, con cui Stokka scambia i dati."),
        ]), lead="Quello che non c'è nel prodotto di serie, lo costruiamo con te: lo sviluppiamo noi, senza passare da terzi. Ogni sviluppo si concorda prima, con tempi e perimetro."),
        section('come', 'Come si decide', steps([
            ('Descrivi il magazzino', "Articoli, ubicazioni, persone, gestionale, dove perdi tempo."),
            ('Proviamo sui tuoi dati', "Un flusso alla volta, con i tuoi operatori e il tuo palmare."),
            ('Decidi con i numeri', "Errori, tempi, ricerche: confronti prima e dopo, poi scegli."),
        ])),
    ],
    'faq': [
        ("Perché non scegliere un rivenditore di un software più diffuso?", "Può essere la scelta giusta, soprattutto per grandi installazioni con esigenze di automazione. Stokka è pensato per chi vuole un sistema moderno, cloud, adattabile e con un interlocutore diretto."),
        ("Siete i più grandi?", "No, e non lo diciamo. Siamo una squadra di Novara che sviluppa e assiste il proprio prodotto. Puoi misurarci con una prova."),
        ("Cosa succede se un giorno voglio andarmene?", "I dati possono essere esportati e le condizioni di uscita si chiariscono prima di iniziare."),
    ],
    'related': [REL_CAN, REL_NEW, REL_COST],
})

# ---------------------------------------------------------------- cosa può fare
PAGES.append({
    'slug': 'cosa-puo-fare-stokka', 'software': True,
    'title': 'Cosa può fare Stokka WMS: tutte le funzioni e i moduli',
    'description': "Cosa può fare Stokka WMS e cosa c'è dentro: giacenze, ubicazioni, ricevimento, picking, spedizioni, lotti, resi, inventario, palmare offline, multi-sito, API, EDI, corrieri e marketplace.",
    'h1': 'Cosa può fare Stokka WMS', 'eyebrow': 'Stokka WMS · Funzioni',
    'lead': "Stokka copre le operazioni fisiche del magazzino dal ricevimento alla spedizione, più gli strumenti per gestirle: regole, pianificazione, integrazioni e controllo. Questo è l'elenco di ciò che c'è già dentro.",
    'sections': [
        section('numeri', 'In breve', facts([('39', 'moduli di schermate'), ('58', 'migrazioni del database'), ('3', 'lingue: italiano, albanese, inglese')]),
                lead="Numeri misurati sul codice il 10 dicembre 2026. Il dettaglio è in <a href=\"/stokka/numeri-stokka-codice/\">Stokka in numeri</a>."),
        section('operazioni', 'Operazioni di magazzino', checks([
            ('Giacenze e ubicazioni', "Giacenza per sede, zona e ubicazione; planimetria interattiva del magazzino; blocco e attivazione ubicazioni; storico di ogni movimento (registro)."),
            ('Ricevimento (ASN)', "Arrivi attesi, righe con differenze, controllo qualità, stoccaggio con suggerimento dell'ubicazione, appuntamenti di porta e cross-docking."),
            ('Picking', "Prelievo con scansione di ubicazione e articolo, picking a ondate, percorso ottimizzato, mancanti e salti, scansione con fotocamera e picking vocale."),
            ('Imballaggio e spedizione', "Controllo del collo, scelta del cartone, etichette (formato ZPL), packing list, DDT, manifest corriere."),
            ('Inventario ciclico', "Conteggi ciechi per zona, analisi delle differenze, approvazione e rettifiche tracciate."),
            ('Resi e RMA', "Richiesta, autorizzazione, ricevimento con decisione per riga: rimessa a stock, quarantena o scarto."),
            ('Lotti, scadenze e seriali', "Tracciabilità dal ricevimento al cliente, FEFO, richiamo di un lotto con elenco degli ordini coinvolti, numeri di serie lungo tutto il ciclo."),
            ('LPN, kit e controllo qualità', "Unità di carico (sposta, dividi, unisci), composizione di kit, ispezioni a campione e segnalazione danni che bloccano la merce."),
        ])),
        section('controllo', 'Regole, pianificazione e controllo', checks([
            ('Regole modificabili', "Allocazione, ondate, stoccaggio e avvisi si configurano dall'interfaccia."),
            ('Simulazione', "Provi regole diverse sugli ordini aperti di oggi, accanto a quelle attuali, prima di applicare qualcosa."),
            ('Pianificazione', "Proposte di ondate, rifornimento, slotting e divisione degli ordini in arretrato."),
            ('Analisi e report', "Rotazione, accuratezza, evasione, tempi di picking, saturazione; report in CSV e pianificazione degli invii."),
            ('Fatturazione dei servizi', "Tariffario e fatture ai clienti per chi lavora in conto terzi."),
            ('Registro delle attività', "Ogni azione rilevante registrata con utente e momento."),
        ])),
        section('rete', 'Più sedi, più aziende, più persone', checks([
            ('Multi-sito', "Trasferimenti tra magazzini con merce in transito e ricevimento nella sede di arrivo, anche da palmare."),
            ('Multi-azienda', "Un solo accesso per più aziende, viste di rete e giacenze per cliente."),
            ('Ruoli e permessi', "Cinque ruoli e controllo dei permessi sul server, non solo nell'interfaccia."),
            ('Verifica in due passaggi', "Codice da applicazione di autenticazione, anche con la nostra <a href=\"/stokka/authenticator/\">TiTech Authenticator</a>."),
        ])),
        section('palmare', 'Palmare e dispositivi', checks([
            ('Applicazione web per palmare', "Si installa come app dal browser, senza negozi di applicazioni."),
            ('Funziona offline', "Le operazioni vengono accodate e inviate al ritorno della rete, senza duplicati."),
            ('Blocco con PIN', "Il dispositivo si blocca dopo l'inattività."),
            ('Stampa', "Editor visuale di etichette e documenti con stampa su stampanti termiche."),
        ])),
        section('integrazioni', 'Integrazioni', checks([
            ('API e webhook', "API con chiavi dedicate ed eventi in uscita firmati."),
            ('Stokka Connection', "Collegamento con TiTechERP: articoli, giacenze, ordini di vendita e spedizioni. <a href=\"/stokka/stokka-connection/\">Dettagli</a>."),
            ('EDI', "Messaggi EDIFACT e trasporto AS2 per partner che lo richiedono."),
            ('Corrieri', "Connettori per BRT, GLS, DHL, UPS, FedEx, SendCloud ed EasyPost, da attivare con le credenziali del cliente."),
            ('Canali di vendita', "Connettori per Shopify, WooCommerce, Amazon ed eBay, da attivare e collaudare caso per caso."),
            ('Tracking e portale', "Pagina pubblica di tracking per il destinatario e portale per il cliente committente."),
            ('Assistente AI', "Un assistente che risponde sui dati e propone azioni, che vengono eseguite solo dopo la conferma di una persona."),
        ], ), lead="I connettori sono nel prodotto; la verifica con i servizi reali (credenziali, account, contratti) si fa con ogni cliente."),
    ],
    'faq': [
        ("Stokka fa anche la produzione?", "No. Gestisce il magazzino. Per la produzione si usa il gestionale, con cui Stokka scambia dati."),
        ("Posso usarlo solo per alcune funzioni?", "Sì. Si parte da un flusso (per esempio ricevimento e stoccaggio) e si estende per gradi."),
        ("Le funzioni sono tutte pronte per l'uso in produzione?", "Il cuore operativo (giacenze, ricevimento, picking, spedizioni, resi, inventario, palmare) sì. I connettori verso servizi esterni richiedono un collaudo con le credenziali reali del cliente, e lo diciamo apertamente."),
    ],
    'related': [REL_WHY, REL_HELP, REL_WMS],
})

# ---------------------------------------------------------------- in cosa aiuta
PAGES.append({
    'slug': 'in-cosa-aiuta-stokka', 'software': True,
    'title': 'In cosa aiuta Stokka WMS: cosa cambia per ogni ruolo del magazzino',
    'description': "In cosa aiuta Stokka WMS: meno errori di picking, meno ricerche, giacenze affidabili, tracciabilità, meno telefonate dai clienti. Cosa cambia per responsabile, operatore e titolare.",
    'h1': 'In cosa aiuta Stokka WMS', 'eyebrow': 'Stokka WMS · Vantaggi',
    'lead': "Un WMS aiuta quando riduce errori, tempo perso e telefonate. Ecco cosa cambia in pratica, ruolo per ruolo, e come misurarlo prima e dopo, senza promettere percentuali che dipendono dal tuo magazzino.",
    'sections': [
        section('ruoli', 'Cosa cambia per chi', tiles([
            ('Responsabile di magazzino', "Sa cosa c'è e dove, vede gli ordini in ritardo, assegna il lavoro e controlla gli errori. Meno tempo a rincorrere informazioni."),
            ('Operatore', "Il palmare indica dove andare e cosa prendere. La scansione evita gli scambi tra articoli simili. Funziona anche dove la rete è debole."),
            ('Amministrazione', "Movimenti e rettifiche tracciati, collegamento con il gestionale, fatturazione dei servizi per il conto terzi."),
            ('Titolare', "Inventario affidabile, meno merce persa, clienti serviti puntuali e un sistema che cresce con più sedi o più aziende."),
            ('Cliente finale', "Una pagina di tracking per seguire la spedizione, senza telefonare."),
            ('Responsabile qualità', "Lotti, scadenze, quarantena e richiamo di un lotto in pochi passaggi."),
        ])),
        section('misure', 'Come misurare il vantaggio', checks([
            ('Righe preparate per ora', "Misura il picking prima e dopo, con gli stessi articoli."),
            ('Ordini con errore', "Quanti tornano indietro o richiedono correzioni."),
            ('Accuratezza di inventario', "Differenza tra giacenza di sistema e conteggio."),
            ('Tempo tra ordine e spedizione', "Dal rilascio al collo pronto per il corriere."),
            ('Telefonate di sollecito', "Quante richieste di stato spedizione arrivano ogni settimana."),
        ]), lead="Una prova di una o due settimane su un flusso solo basta per avere numeri tuoi."),
        section('dove', 'Dove si vede subito', prose(
            "Gli effetti più rapidi di solito sono nel ricevimento (differenze registrate subito invece del giorno dopo) e nel picking (articoli e ubicazioni scansionati). Il resto arriva con il tempo: inventario ciclico al posto dei fermi per inventario, tracciabilità dei lotti, regole di allocazione provate in simulazione.",
            "Non promettiamo percentuali: dipendono dal punto di partenza. Per questo proponiamo di misurare prima e dopo sul tuo magazzino.")),
    ],
    'faq': [
        ("Di quanto si riducono gli errori?", "Dipende da dove parti. Non pubblichiamo percentuali generiche: le misuriamo con te in una prova."),
        ("Serve cambiare il modo di lavorare?", "Poco. Il sistema si adatta ai flussi esistenti e le regole si configurano. Il cambiamento principale è la scansione."),
    ],
    'related': [REL_CAN, REL_WHY, REL_HELP if False else REL_COST],
})

# ---------------------------------------------------------------- Stokka Connection
PAGES.append({
    'slug': 'stokka-connection', 'software': True,
    'title': 'Stokka Connection: il collegamento diretto tra Stokka WMS e TiTechERP',
    'description': "Stokka Connection collega Stokka WMS a TiTechERP, il nostro ERP in arrivo: articoli, giacenze, ordini di vendita e spedizioni sincronizzati. Come funziona e cosa copre oggi.",
    'h1': 'Stokka Connection: Stokka WMS e TiTechERP', 'eyebrow': 'Stokka WMS · ERP',
    'lead': "Abbiamo un ERP: TiTechERP, che sarà presto online. Stokka Connection è il collegamento diretto tra il gestionale e il magazzino: l'ERP possiede articoli e ordini, Stokka le quantità reali e le spedizioni.",
    'sections': [
        section('come', 'Come funziona', steps([
            ('Abbinamento', "Da Stokka, un amministratore autorizza il collegamento con TiTechERP; i codici di accesso si mostrano una sola volta e vengono conservati cifrati."),
            ('Articoli e giacenze', "Gli articoli scelti nell'ERP diventano SKU in Stokka. Le quantità di Stokka (disponibili, riservate) tornano nell'ERP come dato di riferimento, ogni 15 minuti."),
            ('Ordini', "Un ordine di vendita dell'ERP si invia a Stokka con un clic; un nuovo invio uguale non crea doppioni."),
            ('Spedizioni', "Quando Stokka conferma la spedizione, l'ERP verifica le quantità spedite e prepara la bolla di consegna in bozza, da rivedere e confermare."),
        ]), lead="Il flusso è nato per dare a ogni sistema la responsabilità del proprio dato."),
        section('copre', 'Cosa copre oggi', checks([
            ('Ordini completi da un magazzino', "La prima versione gestisce spedizioni complete da un solo magazzino per ordine."),
            ('Articoli non tracciati', "Articoli senza lotto o seriale; lotti e seriali nell'ERP sono il passo successivo."),
            ('Recupero programmato', "Se l'ERP non è raggiungibile dall'esterno, un controllo pianificato recupera le spedizioni confermate."),
            ('Firma e idempotenza', "Gli eventi sono firmati e un evento ripetuto non produce documenti doppi."),
        ]), lead="Lo scriviamo con i limiti: partire da un flusso semplice e solido è meglio che promettere tutto subito."),
        section('erp', "Il nostro ERP: TiTechERP", prose(
            "TiTechERP è il gestionale di TiTech Digital, basato su una piattaforma open source consolidata, con localizzazione italiana. Sarà presto online e nasce già collegato a Stokka: chi lo usa non deve costruire un'integrazione, la attiva.",
            "Se hai già un altro gestionale, Stokka funziona lo stesso: si collega con API e webhook o con scambio di file. Vedi anche <a href=\"/blog/serve-un-wms-se-hai-un-erp/\">serve un WMS se hai già un ERP?</a>")),
    ],
    'faq': [
        ("Avete un ERP?", "Sì, TiTechERP. Sarà presto online e ha già il collegamento diretto con Stokka (Stokka Connection)."),
        ("Devo usare TiTechERP per usare Stokka?", "No. Stokka funziona da solo e si collega ad altri gestionali con API e webhook."),
        ("Cosa succede se l'ERP non è raggiungibile?", "Il recupero programmato controlla periodicamente le spedizioni confermate e prepara i documenti in bozza."),
        ("Quando sarà online l'ERP?", "Presto. Non diamo date finché non sono certe: scrivici se vuoi essere avvisato."),
    ],
    'related': [REL_ERP, REL_CAN, ('/blog/integrazione-wms-erp/', 'Integrazione WMS ed ERP', 'Cosa sincronizzare e come collaudarlo.')],
})

# ---------------------------------------------------------------- novità
PAGES.append({
    'slug': 'novita-stokka-wms', 'software': True,
    'title': 'Le novità di Stokka nel mondo dei WMS: cosa facciamo di diverso',
    'description': "Cosa c'è di nuovo in Stokka WMS: palmare offline con scritture idempotenti, un accesso per più aziende, simulazione delle regole, assistente AI con conferma, tracking, editor di etichette, authenticator.",
    'h1': 'Le novità di Stokka nel mondo dei WMS', 'eyebrow': 'Stokka WMS · Novità',
    'lead': "Un WMS moderno non è solo giacenze e ubicazioni. Queste sono le scelte con cui Stokka cerca di cambiare il modo di lavorare in magazzino. Non diciamo che siamo gli unici a farle: diciamo cosa facciamo e come.",
    'sections': [
        section('novita', 'Le scelte che ci distinguono', tiles([
            ('Palmare offline affidabile', "Non una cache: una coda di operazioni con chiavi di idempotenza. Se la rete cade, niente si perde; se un invio si ripete, niente si duplica."),
            ('Un accesso, più aziende', "Chi gestisce più clienti passa da un'azienda all'altra senza uscire, e vede la rete di magazzini in un colpo d'occhio."),
            ('Simula prima di applicare', "Provi nuove regole di allocazione, ondate e rifornimento sugli ordini di oggi, accanto a quelle attuali."),
            ('Assistente con conferma umana', "Un assistente AI risponde sui dati e propone azioni; nulla viene eseguito senza la conferma di una persona autorizzata."),
            ('Tracking per il destinatario', "Una pagina pubblica per ogni spedizione e aggiornamenti per email, con controlli per il personale."),
            ('Editor visuale di etichette e documenti', "Etichette, packing list e DDT disegnati in un editor, con stampa su stampanti termiche e più formati di codice a barre."),
            ('Inventario cieco', "Chi conta non vede la quantità attesa: le differenze vanno in revisione prima di toccare la giacenza."),
            ('Authenticator integrato', "La verifica in due passaggi si può fare con la nostra app, che tiene i codici sul tuo dispositivo."),
            ('Collegamento nativo con il nostro ERP', "Stokka Connection, senza progetto di integrazione."),
            ('Sicurezza pubblicata', "Documentazione CSA STAR nel registro pubblico, non solo una promessa commerciale."),
        ])),
        section('perche', 'Perché sono scelte da guardare', prose(
            "Molti problemi del magazzino non sono nelle funzioni, ma nei bordi: la rete che cade, il doppio invio, la regola cambiata e scoperta a posteriori, l'azione automatica non controllata. Abbiamo costruito Stokka partendo da qui.",
            "Se hai un magazzino con zone d'ombra, più clienti o un gestionale da collegare, queste scelte pesano più di una funzione in più sull'elenco.")),
    ],
    'faq': [
        ("Siete i primi a fare un WMS con palmare offline?", "Non lo affermiamo. Ti mostriamo come lo abbiamo fatto, con una prova sul tuo palmare e nella tua rete."),
        ("L'assistente AI può modificare le giacenze da solo?", "No. Propone azioni che una persona autorizzata conferma. Le azioni sensibili richiedono anche una verifica supplementare."),
    ],
    'related': [REL_CAN, REL_AUTH, REL_WHY],
})

# ---------------------------------------------------------------- authenticator
PAGES.append({
    'slug': 'authenticator', 'software': False,
    'title': 'TiTech Authenticator: app per codici a due passaggi, sul tuo dispositivo',
    'description': "TiTech Authenticator genera i codici a tempo (TOTP) per la verifica in due passaggi di Stokka e di altri servizi. Cifrati con AES-GCM e conservati solo sul tuo dispositivo.",
    'h1': 'TiTech Authenticator', 'eyebrow': 'Stokka WMS · Sicurezza',
    'lead': "Il secondo fattore di accesso a Stokka e ad altri servizi, in un'app che puoi installare dal browser. I codici si generano sul tuo dispositivo e non lasciano mai quel dispositivo.",
    'sections': [
        section('cosa', "Cos'è", prose(
            "TiTech Authenticator è un'applicazione web installabile che genera codici monouso a tempo, secondo lo standard TOTP (RFC 6238). Funziona con qualsiasi servizio che offre la verifica in due passaggi con app di autenticazione, non solo con Stokka.",
            "Si apre da <a href=\"https://wms.titechdigital.it/authenticatorapp\">wms.titechdigital.it/authenticatorapp</a> e si installa dal browser come un'app.")),
        section('come', 'Come funziona', checks([
            ('Aggiungi un account', "Incolli la chiave di configurazione o il collegamento otpauth del servizio."),
            ('Codici che cambiano', "Ogni codice dura pochi secondi, con algoritmi SHA-1, SHA-256 o SHA-512, 6 o più cifre."),
            ('Cifrato sul dispositivo', "L'elenco degli account è cifrato con AES-GCM; la chiave è generata sul dispositivo e non è estraibile."),
            ('Nessun invio ai server', "Il calcolo avviene nel browser con le funzioni crittografiche del dispositivo: i segreti non vengono inviati a Stokka."),
        ])),
        section('stokka', 'Con Stokka', prose(
            "Gli amministratori di Stokka possono attivare la verifica in due passaggi. Al momento dell'accesso, oltre alla password, si inserisce il codice dell'app. Per i palmari c'è anche il blocco con PIN dell'operatore.",
            "Per le regole generali sulla sicurezza leggi la <a href=\"/stokka/sicurezza/\">pagina dedicata</a>.")),
        section('limiti', 'Cosa devi sapere', prose(
            "I codici stanno solo sul dispositivo: se lo perdi senza aver salvato le chiavi di configurazione, dovrai reimpostare il secondo fattore con l'assistenza del servizio. Conserva le chiavi in un luogo sicuro.")),
    ],
    'faq': [
        ("Posso usarlo con servizi diversi da Stokka?", "Sì, con qualsiasi servizio che usa codici a tempo TOTP."),
        ("I miei codici sono salvati nei vostri server?", "No. Restano cifrati sul tuo dispositivo."),
        ("Cosa succede se cambio telefono?", "Devi riconfigurare gli account sul nuovo dispositivo con le chiavi di configurazione o dai servizi stessi."),
    ],
    'related': [('/stokka/sicurezza/', 'Sicurezza di Stokka', 'Perimetro e dettagli.'), REL_NEW, REL_CAN],
})

# ---------------------------------------------------------------- numeri
PAGES.append({
    'slug': 'numeri-stokka-codice', 'software': True,
    'title': 'Stokka in numeri: righe di codice, moduli, test e lingue',
    'description': "Quante righe di codice ha Stokka WMS: circa 71.000 righe tra TypeScript e SQL, 39 moduli, 58 migrazioni, oltre 150 file di test e 3 lingue. Come abbiamo misurato.",
    'h1': 'Stokka in numeri: quante righe di codice', 'eyebrow': 'Stokka WMS · Il prodotto',
    'lead': "Le righe di codice non misurano la qualità, ma dicono quanto lavoro c'è dietro un prodotto. Questi sono i numeri di Stokka, misurati sul codice il 10 dicembre 2026, con il metodo per rifarli.",
    'sections': [
        section('numeri', 'I numeri', facts([('71.000', 'righe di codice tra TypeScript e SQL'), ('39', 'moduli di schermate'), ('58', 'migrazioni del database')]),
                lead="Circa 69.100 righe di TypeScript e 1.900 di SQL, comprese le 14.900 righe di test."),
        section('dettaglio', 'Il dettaglio', table('Misure del 10 dicembre 2026 sul repository del prodotto.',
                ['Parte', 'Righe', 'Cosa contiene'],
                [('Backend (API)', '13.500', 'Server, regole di dominio, integrazioni, sicurezza, assistente AI, EDI, corrieri e canali.'),
                 ('Frontend', '40.000', "Applicazione web, palmare, pagine pubbliche, traduzioni e componenti."),
                 ('Test automatici', '14.900', 'Oltre 150 file: test unitari, di integrazione, end-to-end e di accessibilità. Sono in più rispetto a backend e frontend.'),
                 ('Database (SQL)', '1.900', '58 migrazioni, con isolamento dei dati per cliente a livello di database.'),
                 ('Traduzioni', '3.200', 'Per ciascuna delle lingue italiano e albanese, oltre all\'inglese di base.'),
                 ('Collegamento ERP', '1.700', 'Il lato TiTechERP di Stokka Connection e i controlli di verifica.')])),
        section('metodo', 'Come abbiamo misurato', prose(
            "Righe di tutti i file di codice tracciati nel repository (TypeScript, TSX, SQL), conteggio con <code>wc -l</code>, escluse dipendenze e file generati. Le righe comprendono commenti e righe vuote, quindi sono un'indicazione di dimensione, non di valore.",
            "I numeri crescono: ogni nuova funzione li cambia. Qui riportiamo la misura del giorno, non una promessa.")),
        section('direzione', 'Dove sta andando', prose(
            "Non facciamo previsioni di crescita in righe, perché non sono un obiettivo. Le direzioni sono funzionali: il collegamento con TiTechERP per lotti e seriali, più connettori collaudati con corrieri e canali di vendita, l'automazione dei flussi di ricevimento, nuove lingue. Ogni passo si dichiara quando è pronto, non prima.")),
    ],
    'faq': [
        ("Perché pubblicate le righe di codice?", "Perché mostrano che Stokka è un prodotto sviluppato, non un'interfaccia sopra software di altri. Non sono un criterio di qualità."),
        ("Posso vedere il codice?", "Il repository è pubblico su GitHub: <a href=\"https://github.com/TiTechDigital/WMS\">TiTechDigital/WMS</a>."),
    ],
    'related': [REL_CAN, REL_NEW, ('/blog/come-nasce-stokka-wms/', 'Come nasce Stokka WMS', 'La storia del prodotto.')],
})

# ---------------------------------------------------------------- PMI
PAGES.append({
    'slug': 'wms-per-pmi', 'software': True,
    'title': 'WMS per piccole e medie imprese: Stokka non è solo per i grandi magazzini',
    'description': "Stokka WMS per piccole e medie imprese: si parte da un flusso, si usa il browser e lo smartphone, niente server. Un WMS che cresce con il magazzino, senza progetti infiniti.",
    'h1': 'WMS per piccole e medie imprese', 'eyebrow': 'Stokka WMS · PMI',
    'lead': "Un WMS non è un lusso per i grandi centri logistici. Un magazzino con cinque persone e un solo capannone perde tempo ed errori quanto uno grande, in proporzione. Stokka è pensato anche per lui.",
    'sections': [
        section('perche', 'Perché una PMI ne ha bisogno', prose(
            "Nei magazzini piccoli la conoscenza sta nella testa di una o due persone: sanno dove sta tutto. Finché ci sono. Quando una è in ferie, il lavoro rallenta; quando arriva un nuovo operatore, gli errori salgono.",
            "Un WMS mette quella conoscenza nel sistema: ogni articolo ha un indirizzo, il palmare indica cosa prendere e la giacenza è aggiornata a ogni movimento.")),
        section('piccolo', 'Cosa cambia per un magazzino piccolo', tiles([
            ('Si parte da un flusso', "Ricevimento e stoccaggio, o solo il picking. Il resto si aggiunge quando serve."),
            ('Niente server', "Si usa dal browser e dal palmare. Non c'è un server da comprare e aggiornare."),
            ('Anche con lo smartphone', "La scansione dei codici a barre funziona con la fotocamera: puoi cominciare senza comprare terminali dedicati, e passare ai palmari quando vuoi. Con molto movimento al giorno un palmare dedicato è più veloce e resta la scelta consigliata."),
            ('Importi i dati che hai', "Articoli e ubicazioni si caricano da un file, anche da un foglio Excel."),
            ('Pochi utenti, ruoli semplici', "Cinque ruoli, dal sola lettura all'amministratore, per dare a ciascuno solo ciò che serve."),
            ('Una prova con i tuoi dati', "Un flusso per una o due settimane, con i tuoi articoli. Se non ti serve, lo vedi subito."),
        ])),
        section('crescere', 'Cresce con te', checks([
            ('Più persone', "Picking a ondate, assegnazione del lavoro, controllo degli errori per operatore."),
            ('Più sedi', "Trasferimenti tra magazzini con merce in transito."),
            ('Più aziende', "Un solo accesso per più società o più clienti in conto terzi."),
            ('Più integrazioni', "API, webhook e il collegamento con TiTechERP (Stokka Connection) quando il gestionale cresce."),
        ]), lead="Non devi cambiare sistema quando il magazzino diventa più grande."),
        section('guide', 'Guide per le piccole imprese', cards([
        ('/blog/gestione-magazzino-piccole-imprese-guida/', 'Gestione del magazzino per piccole imprese: guida pratica in sette passi', 'Come gestire il magazzino di una piccola impresa: ubicazioni, codici, ricevimento, picking, inventario e…'),
        ('/blog/software-magazzino-piccole-imprese-come-scegliere/', 'Software di magazzino per piccole imprese: come scegliere e cosa evitare', 'Come scegliere un software di gestione del magazzino per una piccola impresa: funzioni davvero utili, costi…'),
        ('/blog/errori-magazzino-pmi-come-evitarli/', 'Errori di magazzino nelle PMI: i dieci più comuni e come evitarli', 'I dieci errori più comuni nella gestione del magazzino di una piccola impresa: giacenze sbagliate, ricerche,…'),
        ('/blog/codici-a-barre-magazzino-piccole-imprese/', 'Codici a barre in magazzino per piccole imprese: da dove cominciare', 'Come introdurre i codici a barre in un piccolo magazzino: codici articolo, etichette di ubicazione, lettori o…'),
        ('/blog/ridurre-costi-magazzino-piccola-impresa/', 'Come ridurre i costi di magazzino in una piccola impresa', 'Dove si perdono i soldi in un piccolo magazzino: scorte ferme, ricerche, errori, spazio, resi. Come ridurre i…'),
        ('/blog/magazzino-ecommerce-piccole-dimensioni/', 'Magazzino per un piccolo e-commerce: quando passare dal garage a un sistema', 'Come organizzare il magazzino di un piccolo e-commerce: ordini da più canali, spedizioni giornaliere, resi.…'),
        ('/blog/digitalizzare-magazzino-piano-30-giorni/', 'Digitalizzare il magazzino in 30 giorni: un piano per una piccola impresa', 'Un piano in quattro settimane per digitalizzare il magazzino di una piccola impresa: regole, indirizzi,…'),
        ('/blog/magazzino-piccole-imprese-novara-provincia/', 'Magazzino per piccole imprese a Novara e provincia: da dove cominciare', 'Come organizzare il magazzino di una piccola impresa a Novara e dintorni: ordine, ubicazioni, codici,…'),
        ])),
        section('quando', 'Quando ha senso, e quando no', prose(
            "Ha senso quando gli errori di spedizione, il tempo perso a cercare o la mancanza di tracciabilità costano più del software. Se hai un solo magazzino piccolo, una persona e pochissime righe, un foglio ben tenuto può bastare: ne parliamo apertamente in <a href=\"/blog/da-excel-a-wms-quando-passare/\">da Excel a un WMS</a>.")),
    ],
    'faq': [
        ("Stokka è adatto a un magazzino piccolo?", "Sì. Si parte da un flusso solo, senza server e anche con lo smartphone come lettore. Non serve un progetto lungo."),
        ("Quanti utenti servono per averne bisogno?", "Non c'è una soglia fissa. Contano errori, ricerche e tracciabilità, più che il numero di persone."),
        ("Quanto costa per una PMI?", "Dipende da sedi, utenti e integrazioni. Non pubblichiamo cifre generiche: dopo una prima conversazione ti inviamo una proposta scritta. Leggi anche <a href=\"/blog/quanto-costa-un-wms-in-italia/\">quanto costa un WMS in Italia</a>."),
    ],
    'related': [REL_WHY, REL_COST, ('/stokka/wms-novara/', 'Stokka WMS a Novara', 'Il WMS sviluppato a Novara.')],
})

if __name__ == '__main__':
    for p in PAGES:
        build(p)
