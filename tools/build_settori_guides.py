"""Five blog guides that show Stokka is not only for big warehouses with trucks:
a hub article and one guide each for shops, dental and medical practices, restaurants,
and workshops/installers. Italian only. Every claim matches what Stokka does today;
no compliance or certification claims (HACCP, medical devices) are made.

Run: python tools/build_settori_guides.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_city_articles as bc  # noqa: E402

bc.DATE = '2026-12-10'
bc.DATE_IT = '10 dicembre 2026'
CTA = ('/stokka/', 'Che cos\'è Stokka')
LOCAL = ("Stokka lo sviluppiamo noi, a Novara. Se vuoi capire se fa al caso tuo, "
         "<a href=\"/contatti/\">scrivici</a>: guardiamo insieme i tuoi articoli e come lavori oggi.")
HUB = '/blog/wms-per-ogni-settore/'

ARTICLES = [
    {
        'slug': 'wms-per-ogni-settore',
        'title': "Stokka non è solo per i capannoni: un WMS per ogni settore",
        'description': "Un software di magazzino non è solo per la logistica con camion e banchine. Negozi, studi medici, ristoranti, officine e laboratori hanno scorte da tenere in ordine: ecco come Stokka si adatta.",
        'section': 'Logistica', 'minutes': 6,
        'keywords': 'WMS per piccole imprese, software magazzino per ogni settore, gestione scorte negozio, gestione scorte studio, magazzino ristorante, Stokka',
        'lead': "Quando si dice “WMS” si pensa a un capannone, ai camion in banchina e ai muletti. Ma chiunque abbia uno scaffale di roba da comprare, contare e ritrovare ha un magazzino: un negozio con il retro, uno studio dentistico con l’armadio dei materiali, un ristorante con la dispensa, un impiantista con i furgoni. Stokka è pensato anche per loro.",
        'cta_link': CTA,
        'takeaways': [
            ("Un magazzino è uno scaffale con delle regole.", "Non conta la dimensione: conta sapere cosa c’è, dove e quando finisce."),
            ("Le funzioni sono le stesse, cambia il peso.", "Ubicazioni, scorte minime, lotti e scadenze servono a un ristorante quanto a un distributore."),
            ("Si usa dal telefono.", "Niente palmari obbligatori: la fotocamera del telefono legge i codici a barre."),
            ("Si parte piccoli.", "Un armadio, una dispensa, un furgone. Poi si allarga se serve."),
        ],
        'sections': [
            ('chi', 'Chi ha un magazzino senza saperlo',
             "Alcuni esempi che vediamo spesso.",
             ["<ul class=\"checks\">",
              "<li><strong>Negozi e punti vendita</strong><span>Il retrobottega, i riordini ai fornitori, la merce tra due negozi. <a href=\"/blog/gestione-scorte-negozio-punto-vendita/\">Leggi la guida</a>.</span></li>",
              "<li><strong>Studi dentistici e medici</strong><span>Materiali di consumo, lotti e scadenze, più sedi dello stesso studio. <a href=\"/blog/gestione-materiali-studio-dentistico-medico/\">Leggi la guida</a>.</span></li>",
              "<li><strong>Ristoranti, bar e catering</strong><span>Dispensa, celle, scadenze e il primo che scade che esce per primo. <a href=\"/blog/magazzino-ristorante-scorte-scadenze/\">Leggi la guida</a>.</span></li>",
              "<li><strong>Officine, impiantisti ed edilizia</strong><span>Ricambi, materiale in cantiere e furgoni che sono piccoli magazzini su ruote. <a href=\"/blog/magazzino-officina-impiantisti-furgoni/\">Leggi la guida</a>.</span></li>",
              "<li><strong>Laboratori e artigiani</strong><span>Materie prime, semilavorati e prodotto finito. <a href=\"/blog/gestionale-magazzino-aziende-manifatturiere-novarese/\">Leggi la guida</a>.</span></li>",
              "<li><strong>E-commerce piccoli</strong><span>Una stanza di scaffali e gli ordini di ogni giorno. <a href=\"/blog/magazzino-ecommerce-piccole-dimensioni/\">Leggi la guida</a>.</span></li>",
              "</ul>"]),
            ('stesse', 'Le stesse funzioni, con un peso diverso',
             "Quello che serve davvero, settore per settore.",
             ["<p>Un distributore usa Stokka soprattutto per il prelievo guidato e le spedizioni. Uno studio dentistico lo usa per non restare senza un materiale e per sapere quale lotto è stato usato. Un ristorante per far uscire prima quello che scade prima. Le funzioni sono le stesse: <strong>ubicazioni</strong>, <strong>scorte minime e avvisi</strong>, <strong>lotti e scadenze</strong>, <strong>conteggi a rotazione</strong>, <strong>più sedi</strong>. Cambia quali accendi e quanto le usi.</p>",
              "<p>Trovi l’elenco completo in <a href=\"/stokka/cosa-puo-fare-stokka/\">cosa può fare Stokka</a>.</p>"]),
            ('telefono', 'Basta un telefono',
             "Niente hardware da comprare per cominciare.",
             ["<p>Stokka si usa dal browser. Sul telefono la fotocamera legge i codici a barre come farebbe un lettore, e le operazioni restano sul dispositivo anche se la rete cade, per poi sincronizzarsi. Se un giorno servono palmari dedicati, si aggiungono senza cambiare nulla del resto.</p>"]),
            ('piccoli', 'Si parte da uno scaffale',
             "Il modo più sicuro di cominciare.",
             ["<p>Non serve mappare tutto il primo giorno. Si caricano gli articoli da un file, si definiscono poche ubicazioni (un armadio, una dispensa, un furgone) e si lavora così per qualche settimana. Se funziona, si allarga. Se non serve, si è speso poco tempo.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Stokka va bene anche se non ho un vero magazzino?", "Sì. Un armadio, una dispensa o un furgone sono ubicazioni come le altre."),
            ("Servono palmari?", "No per cominciare: si usa il telefono, che legge i codici a barre con la fotocamera."),
            ("Posso gestire più negozi o più studi?", "Sì. Ogni sede ha le sue giacenze e la merce si trasferisce da una sede all’altra."),
        ],
        'related': [
            ('/blog/gestione-scorte-negozio-punto-vendita/', 'Negozi e punti vendita', 'Retrobottega, riordini e più negozi.'),
            ('/blog/gestione-materiali-studio-dentistico-medico/', 'Studi dentistici e medici', 'Materiali, lotti e scadenze.'),
            ('/blog/magazzino-ristorante-scorte-scadenze/', 'Ristoranti e catering', 'Dispensa e scadenze.'),
        ],
        'cta_title': "Hai scorte da tenere in ordine, anche senza un capannone?",
        'cta_text': "Raccontaci cosa conservi e come lo gestisci oggi. Ti diciamo se Stokka ti serve, e da dove partire.",
    },
    {
        'slug': 'gestione-scorte-negozio-punto-vendita',
        'title': "Gestione scorte per negozi e punti vendita: retrobottega, riordini e più negozi",
        'description': "Come tenere in ordine le scorte di un negozio: retrobottega con ubicazioni, scorte minime e riordini, inventario senza chiudere, merce tra più punti vendita. Con un software di magazzino semplice.",
        'section': 'Logistica', 'minutes': 6,
        'keywords': 'gestione scorte negozio, magazzino negozio, software magazzino punto vendita, riordino merce negozio, inventario negozio',
        'lead': "In un negozio il magazzino è il retrobottega: scatoloni, scaffali e la memoria di chi ci lavora da più tempo. Funziona finché la merce è poca e le persone sono sempre le stesse. Quando i fornitori diventano tanti, o i negozi diventano due, servono regole che non dipendano dalla memoria.",
        'cta_link': CTA,
        'takeaways': [
            ("Il retrobottega va indirizzato.", "Scaffale e ripiano: chiunque trova un articolo senza chiedere."),
            ("Le scorte minime lavorano per te.", "L’avviso arriva prima che il cliente chieda un articolo finito."),
            ("L’inventario non chiude il negozio.", "Si conta un pezzo di scaffale alla volta, nei momenti tranquilli."),
            ("Due negozi, una sola vista.", "La merce si sposta tra i punti vendita e resta tracciata."),
        ],
        'sections': [
            ('retro', 'Il retrobottega con un indirizzo',
             "Il primo passo, e il più utile.",
             ["<p>Dai a ogni scaffale un codice semplice (per esempio R1, R2, ripiano A, B) e registra in Stokka dove sta ogni articolo. Quando arriva merce, si scansiona il codice dell’articolo e quello dello scaffale. Da quel momento la domanda “dov’è?” ha una risposta che non dipende da una persona.</p>"]),
            ('riordini', 'Scorte minime e riordini',
             "Smettere di accorgersene quando è troppo tardi.",
             ["<p>Per gli articoli che vendi di più imposti una soglia. Quando la giacenza scende sotto, Stokka lo segnala. La lista di cosa riordinare è pronta, invece di essere ricostruita girando tra gli scaffali.</p>"]),
            ('inventario', 'Inventario senza chiudere',
             "Il conteggio a rotazione.",
             ["<p>Invece di chiudere un giorno all’anno per contare tutto, si conta un pezzo di scaffale alla volta. Il conteggio è “cieco”: chi conta non vede la quantità attesa, quindi conta davvero. Le differenze vanno approvate e restano scritte. Approfondimento: <a href=\"/blog/inventario-ciclico-magazzino/\">inventario ciclico</a>.</p>"]),
            ('negozi', 'Più punti vendita',
             "Quando i negozi diventano due o tre.",
             ["<p>Ogni negozio è una sede con le sue giacenze. Se un articolo manca in uno ma c’è nell’altro, si crea un trasferimento: la merce risulta “in viaggio” finché non arriva, così non si conta due volte e non sparisce. Da un solo accesso si vedono tutte le sedi.</p>",
              "<p>Se vendi anche online, la guida sul <a href=\"/blog/magazzino-ecommerce-piccole-dimensioni/\">magazzino per e-commerce piccoli</a> spiega come tenere insieme negozio e ordini web. " + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Stokka sostituisce la cassa?", "No. Stokka gestisce il magazzino; la cassa e i documenti fiscali restano al tuo gestionale o registratore."),
            ("Posso usare i codici a barre dei fornitori?", "Sì, se gli articoli li hanno. Altrimenti Stokka genera e stampa le etichette."),
            ("Quanto tempo serve per cominciare?", "Dipende da quanti articoli hai. Si parte caricando un file e qualche scaffale, poi si allarga."),
        ],
        'related': [
            (HUB, 'Stokka per ogni settore', 'Non serve un capannone.'),
            ('/blog/inventario-ciclico-magazzino/', 'Inventario ciclico', 'Contare senza chiudere.'),
            ('/blog/codici-a-barre-magazzino-piccole-imprese/', 'Codici a barre per piccole imprese', 'Da dove cominciare.'),
        ],
        'cta_title': "Il tuo retrobottega vive nella memoria di qualcuno?",
        'cta_text': "Dicci quanti articoli e quanti fornitori hai. Ti mostriamo come metterlo in ordine con Stokka.",
    },
    {
        'slug': 'gestione-materiali-studio-dentistico-medico',
        'title': "Gestione dei materiali in uno studio dentistico o medico: scorte, lotti e scadenze",
        'description': "Come gestire i materiali di consumo di uno studio dentistico, medico o fisioterapico: scorte minime, lotti e scadenze, armadi e più sedi, con un software di magazzino da telefono.",
        'section': 'Logistica', 'minutes': 6,
        'keywords': 'gestione magazzino studio dentistico, materiali di consumo studio medico, scadenze materiali dentista, lotti materiali, software scorte studio',
        'lead': "In uno studio il magazzino è un armadio, a volte due. Dentro ci sono materiali che costano, che scadono e che non possono mancare a metà giornata. Spesso se ne occupa la stessa persona che risponde al telefono e accoglie i pazienti: un motivo in più per non affidarsi alla memoria.",
        'cta_link': CTA,
        'takeaways': [
            ("Prima scade, prima si usa.", "Con lotti e scadenze registrati, Stokka propone il materiale più vicino alla scadenza."),
            ("Niente più materiale finito in poltrona.", "Le scorte minime avvisano prima che manchi."),
            ("Sai quale lotto hai usato.", "Il lotto resta collegato a ogni prelievo."),
            ("Un armadio basta per cominciare.", "Si usa dal telefono, senza hardware dedicato."),
        ],
        'sections': [
            ('armadi', 'Armadi e cassetti come ubicazioni',
             "Ogni cosa al suo posto, anche quando le sale sono tre.",
             ["<p>Ogni armadio, cassetto o carrello diventa un’ubicazione. Il materiale si registra dove viene messo e, quando si preleva, si scansiona. Se lo studio ha più sale, ogni sala ha i suoi armadi e la giacenza si vede per sala e in totale.</p>"]),
            ('scadenze', 'Lotti e scadenze',
             "La parte che costa di più quando si sbaglia.",
             ["<p>Quando arriva il materiale si registrano lotto e scadenza. Stokka propone per primo quello che scade prima e mostra cosa sta per scadere, così si usa invece di buttarlo. Se un fornitore richiama un lotto, si sa subito se è in armadio e dove.</p>",
              "<p>Stokka tiene traccia dei lotti e delle scadenze, ma <strong>non sostituisce gli obblighi di legge</strong> dello studio su registri, dispositivi medici e tracciabilità verso il paziente: quelli restano in capo allo studio e ai suoi sistemi.</p>"]),
            ('scorte', 'Scorte minime e ordini ai fornitori',
             "Riordinare prima di restare senza.",
             ["<p>Per i materiali di uso quotidiano si imposta una soglia. Sotto quella soglia arriva l’avviso e la lista di cosa riordinare è pronta. I conteggi a rotazione, un cassetto alla volta, tengono la giacenza allineata senza fermare lo studio.</p>"]),
            ('sedi', 'Più sedi dello stesso studio',
             "Quando lo studio apre una seconda sede.",
             ["<p>Ogni sede ha le sue giacenze e il materiale si può spostare da una all’altra con un trasferimento tracciato. Da un solo accesso si vede tutto.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Stokka è un software medico?", "No. È un software di magazzino: gestisce materiali, lotti e scadenze. Non gestisce pazienti, cartelle cliniche o obblighi regolatori."),
            ("Serve un lettore di codici a barre?", "No, basta la fotocamera del telefono."),
            ("Posso sapere quale lotto ho usato in un certo giorno?", "Sì: ogni prelievo registra lotto, data e operatore."),
        ],
        'related': [
            (HUB, 'Stokka per ogni settore', 'Non serve un capannone.'),
            ('/blog/sito-web-dentista-novara/', 'Sito web per dentisti a Novara', 'Se cerchi anche un sito.'),
            ('/blog/inventario-ciclico-magazzino/', 'Inventario ciclico', 'Contare un cassetto alla volta.'),
        ],
        'cta_title': "Il materiale dello studio finisce sempre nel momento sbagliato?",
        'cta_text': "Dicci quanti materiali usi e quante sedi hai. Ti mostriamo come tenerli sotto controllo con Stokka.",
    },
    {
        'slug': 'magazzino-ristorante-scorte-scadenze',
        'title': "Magazzino del ristorante: dispensa, celle e scadenze sotto controllo",
        'description': "Come gestire il magazzino di un ristorante, bar o catering: dispensa e celle come ubicazioni, lotti e scadenze, il primo che scade esce per primo, scorte minime e più locali.",
        'section': 'Logistica', 'minutes': 6,
        'keywords': 'magazzino ristorante, gestione scorte ristorante, scadenze dispensa, software magazzino bar, gestione magazzino catering',
        'lead': "In un ristorante il magazzino si chiama dispensa, cella, cantina. Cambia nome ma il problema è lo stesso: sapere cosa c’è, usare prima quello che scade prima e non scoprire alle otto di sera che manca un ingrediente.",
        'cta_link': CTA,
        'takeaways': [
            ("Dispensa, cella e cantina sono ubicazioni.", "Ogni prodotto ha il suo posto, anche se cambia stanza."),
            ("Il primo che scade esce per primo.", "Lotti e scadenze registrati all’arrivo della merce."),
            ("Gli avvisi arrivano prima del servizio.", "Scorte minime per gli ingredienti che non possono mancare."),
            ("Più locali, un solo accesso.", "Trasferimenti tracciati tra cucina centrale e locali."),
        ],
        'sections': [
            ('posti', 'Dispensa, celle e cantina',
             "Ogni stanza è un’ubicazione.",
             ["<p>Si registra ogni zona di conservazione: dispensa secca, cella positiva, cella negativa, cantina, bar. Quando arriva la merce si scansiona e si mette al suo posto. Chi entra in turno sa dove trovare le cose senza chiedere.</p>"]),
            ('scadenze', 'Scadenze: il primo che scade esce per primo',
             "Meno sprechi, meno sorprese.",
             ["<p>All’arrivo si registrano lotto e scadenza. Stokka propone per primo il lotto che scade prima e mostra cosa sta per scadere nei prossimi giorni, così si usa in tempo. Se un fornitore richiama un lotto, si sa subito se c’è e dove.</p>",
              "<p>Stokka aiuta a tenere in ordine lotti e scadenze, ma <strong>non sostituisce il piano di autocontrollo HACCP</strong> e i suoi registri: quelli restano responsabilità del locale.</p>"]),
            ('scorte', 'Scorte minime prima del servizio',
             "Niente piatti tolti dal menu all’ultimo momento.",
             ["<p>Per gli ingredienti che non possono mancare si imposta una soglia. L’avviso arriva quando la giacenza scende, e la lista di cosa ordinare è pronta per il fornitore. I conteggi a rotazione, una zona alla volta, tengono i numeri allineati.</p>"]),
            ('locali', 'Più locali e cucina centrale',
             "Quando la merce si sposta.",
             ["<p>Con più locali, o con una cucina centrale che rifornisce i punti vendita, ogni sede ha le sue giacenze e la merce viaggia con un trasferimento tracciato. Si vede cosa è partito, cosa è arrivato e cosa è ancora in viaggio.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Stokka calcola il food cost?", "No. Gestisce le quantità, i lotti e le scadenze; i costi e le ricette restano al tuo gestionale."),
            ("Serve hardware in cucina?", "No: basta un telefono, che legge i codici a barre con la fotocamera."),
            ("Funziona se in cantina non c’è segnale?", "Sì. Le operazioni restano sul telefono e si sincronizzano quando la rete torna."),
        ],
        'related': [
            (HUB, 'Stokka per ogni settore', 'Non serve un capannone.'),
            ('/blog/errori-magazzino-pmi-come-evitarli/', 'Errori di magazzino nelle PMI', 'I più comuni e come evitarli.'),
            ('/blog/ridurre-costi-magazzino-piccola-impresa/', 'Ridurre i costi di magazzino', 'Dove si perde davvero.'),
        ],
        'cta_title': "Butti merce scaduta più spesso di quanto vorresti?",
        'cta_text': "Raccontaci come è organizzata la tua dispensa. Ti mostriamo come gestirla con Stokka.",
    },
    {
        'slug': 'magazzino-officina-impiantisti-furgoni',
        'title': "Magazzino per officine e impiantisti: ricambi, cantieri e furgoni",
        'description': "Come gestire ricambi e materiale di officine, idraulici, elettricisti e imprese edili: il furgone come magazzino, materiale per cantiere, numeri di serie e scorte minime, dal telefono.",
        'section': 'Logistica', 'minutes': 6,
        'keywords': 'magazzino officina, gestione ricambi officina, magazzino impiantisti, materiale furgone, gestione materiale cantiere',
        'lead': "Per un’officina o un impiantista il magazzino non sta fermo: è in officina, nel furgone, in cantiere. Il materiale si sposta tutti i giorni e spesso nessuno sa con certezza cosa c’è su quale furgone. È qui che un software di magazzino fa risparmiare viaggi e telefonate.",
        'cta_link': CTA,
        'takeaways': [
            ("Il furgone è un magazzino.", "Ogni mezzo ha la sua giacenza, come una sede."),
            ("Il materiale segue il lavoro.", "Si vede cosa è uscito per un cantiere e cosa è rientrato."),
            ("Numeri di serie dove contano.", "Caldaie, pompe, apparecchi: si sa dove è finito ogni pezzo."),
            ("Si usa dal telefono, anche senza rete.", "In cantiere o in un seminterrato le operazioni non si perdono."),
        ],
        'sections': [
            ('furgoni', 'Il furgone come magazzino',
             "Il punto in cui si perde di più.",
             ["<p>In Stokka ogni furgone si può impostare come una sede o un’ubicazione con la sua giacenza. Quando si carica, si registra il trasferimento dall’officina al mezzo; quando si usa il materiale, lo si scarica. A fine giornata si sa cosa c’è su ogni furgone, senza aprire i portelloni.</p>"]),
            ('cantieri', 'Materiale per cantiere',
             "Cosa è uscito, cosa è rientrato.",
             ["<p>Il materiale che esce per un lavoro si registra con un riferimento al cantiere o al cliente. Quello che avanza rientra e torna disponibile. Il registro dei movimenti dice chi ha preso cosa e quando.</p>"]),
            ('seriali', 'Ricambi e numeri di serie',
             "Per i pezzi che hanno una storia.",
             ["<p>Per caldaie, pompe, quadri e apparecchi con numero di serie, Stokka registra il seriale all’arrivo e lo segue fino all’installazione. Se serve una garanzia o un richiamo, si sa dove è finito il pezzo.</p>"]),
            ('scorte', 'Scorte minime e riordini',
             "Per i pezzi che servono ogni giorno.",
             ["<p>Raccordi, cavi, guarnizioni, filtri: per il materiale di uso continuo si imposta una soglia e arriva l’avviso prima di restare senza. Le operazioni si fanno dal telefono e restano salvate anche dove la rete non arriva.</p>",
              "<p>" + LOCAL + "</p>"]),
        ],
        'faq': [
            ("Posso vedere cosa c’è su ogni furgone?", "Sì, se ogni furgone è impostato come sede o ubicazione: ognuno ha la sua giacenza."),
            ("Stokka fa preventivi o fatture?", "No. Gestisce il materiale; preventivi e fatture restano al tuo gestionale."),
            ("Funziona nei seminterrati senza segnale?", "Sì. Le operazioni restano sul telefono e si sincronizzano dopo."),
        ],
        'related': [
            (HUB, 'Stokka per ogni settore', 'Non serve un capannone.'),
            ('/blog/codici-a-barre-magazzino-piccole-imprese/', 'Codici a barre per piccole imprese', 'Etichette e scansione.'),
            ('/blog/sito-web-idraulico-elettricista-impresa-edile/', 'Sito web per impiantisti', 'Se cerchi anche un sito.'),
        ],
        'cta_title': "Non sai mai cosa c’è sul furgone?",
        'cta_text': "Dicci quanti mezzi e quanti articoli gestisci. Ti mostriamo come tenerli in ordine con Stokka.",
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
