# -*- coding: utf-8 -*-
"""Articles of the Semaforo cluster (22 Dec 2026), pillar /semaforo/. One question each:
what an order costs, the minimum order, cost to serve, margin per customer in Excel, free delivery threshold, hourly cost.

Every figure is an example and says so. The amounts come from the Semaforo calculation (WMS repository, apps/semaforo)
with its starting values: 20 euros an hour, 8 minutes per order plus 1.5 per item and 0.1 per piece, courier 9 euros,
money at 8% a year, paid after 30 days, 20% margin. Change them there first, then here."""
import math

from calendar_content import checks
from stokka_page import table

CTA_IT = "Dicci cosa vendi, quanti ordini spedisci al mese e quale gestionale usi. Per le prime tre aziende l'analisi delle vendite è gratis."
CTA_EN = 'Tell us what you sell, how many orders you ship a month and which ERP you use. The sales analysis is free for the first three companies.'
R = {
    'it': {
        'sem': ('/semaforo/', 'Semaforo', 'Prova il conto su un tuo ordine.'),
        'guida': ('/semaforo/guida/', 'Guida a Semaforo', 'Come funziona, passo per passo.'),
        'ordine': ('/blog/quanto-costa-evadere-un-ordine/', 'Quanto costa evadere un ordine', 'Le voci, i minuti e un esempio.'),
        'minimo': ('/blog/ordine-minimo-b2b-come-calcolarlo/', 'Ordine minimo B2B', 'Formula, tabella e calcolatore.'),
        'serve': ('/blog/cost-to-serve-clienti-in-perdita/', 'Cost to serve', 'I clienti che costano più di quanto rendono.'),
        'excel': ('/blog/margine-per-cliente-excel-modello/', 'Margine per cliente in Excel', 'Guida e modello gratuito.'),
        'franco': ('/blog/porto-franco-soglia-consegna-gratuita/', 'Porto franco: da che importo', 'Come fissare la soglia.'),
        'ora': ('/blog/costo-orario-magazziniere-come-calcolarlo/', 'Costo orario di un magazziniere', 'Dallo stipendio al costo vero.'),
    },
    'en': {
        'sem': ('/en/semaforo/', 'Semaforo', 'Try the sums on your own order.'),
        'guida': ('/en/semaforo/guide/', 'Guide to Semaforo', 'How it works, step by step.'),
        'ordine': ('/en/blog/cost-to-process-an-order/', 'What it costs to process an order', 'The items, the minutes and an example.'),
        'minimo': ('/en/blog/b2b-minimum-order-value-how-to-calculate/', 'B2B minimum order value', 'Formula, table and calculator.'),
        'serve': ('/en/blog/cost-to-serve-unprofitable-customers/', 'Cost to serve', 'Customers who cost more than they bring.'),
        'excel': ('/en/blog/customer-profitability-excel-template/', 'Margin per customer in Excel', 'Guide and free template.'),
        'franco': ('/en/blog/free-delivery-threshold-wholesale/', 'Free delivery: from what amount', 'How to set the threshold.'),
        'ora': ('/en/blog/warehouse-labour-cost-per-hour/', 'Warehouse labour cost per hour', 'From the salary to the real cost.'),
    },
}


def rel(lang, *keys):
    return [R[lang][k] for k in keys]


def p(*paras):
    return ['<p>%s</p>' % x for x in paras]


def ul(*items):
    return ['<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>']


def ol(*items):
    return ['<ol>' + ''.join('<li>%s</li>' % i for i in items) + '</ol>']


MIN_ROWS = [(c, [math.ceil(c / m - 1e-9) for m in (.15, .20, .25, .30, .40)]) for c in (8, 10, 12, 15, 20)]


def minimum_box(lang):
    """The calculator of the minimum order. First answer written in the page: 9 + 12 minutes at 20 euros = 13; 13 / 20% = 65; 13 / 15% = 87."""
    it = lang == 'it'
    fields = (('margin', 'Margine sulla merce, in % sul prezzo di vendita' if it else 'Margin on the goods, as % of the selling price', '20'),
              ('courier', 'Corriere, in euro a spedizione' if it else 'Courier, in euros per shipment', '9'),
              ('minutes', 'Minuti per preparare un ordine' if it else 'Minutes to prepare an order', '12'),
              ('hour', "Costo di un'ora di lavoro, in euro" if it else 'Cost of an hour of work, in euros', '20'),
              ('target', 'Guadagno che vuoi, in % sul valore' if it else 'Profit you want, as % of the value', '5'))
    box = '<label class="field" for="mo-%s"><span>%s</span><input class="m-field" id="mo-%s" name="%s" value="%s" inputmode="decimal" autocomplete="off" maxlength="8"></label>'
    cells = [box % (n, t, n, n, v) for n, t, v in fields]
    result = (('Ordine minimo per non perdere', '65 euro', 'Per guadagnare quanto vuoi', '87 euro', 'Costo di un ordine', '13,00 euro') if it else
              ('Minimum order to break even', '65 euros', 'To earn what you want', '87 euros', 'Cost of an order', '13.00 euros'))
    return ['<form class="calc" data-min-order><div class="calc__inputs"><div class="calc__pair">%s</div><div class="calc__pair">%s</div>%s</div>'
            '<div class="calc__result" role="status"><p class="calc__label">%s</p><p class="calc__range" data-min-order-out="even">%s</p>'
            '<p class="calc__meta">%s: <strong data-min-order-out="goal">%s</strong></p><p class="calc__meta">%s: <strong data-min-order-out="fixed">%s</strong></p></div></form>' % (''.join(cells[:2]), ''.join(cells[2:4]), cells[4], *result),
            '<script src="/assets/js/minimum-order.js?v=20261222" defer></script>']


ORDER_TABLE = {
    'it': table('Quattro ordini con margine del 20%, valori in euro. Costi di esempio.', ['Voce', 'Ordine da 40', 'Ordine da 60', 'Ordine da 120', 'Ordine da 300'],
                [('Guadagno sulla merce', '8,00', '12,00', '24,00', '60,00'), ('Lavoro', '−3,80', '−3,87', '−4,07', '−6,17'), ('Corriere', '−9,00', '−9,00', '−9,00', '−9,00'),
                 ('Incasso dopo 30 giorni', '−0,26', '−0,39', '−0,79', '−1,97'), ('Resta', '<strong>−5,06</strong>', '<strong>−1,26</strong>', '<strong>10,14</strong>', '<strong>42,86</strong>')]),
    'en': table('Four orders with a 20% margin, in euros. Example costs.', ['Item', 'Order of 40', 'Order of 60', 'Order of 120', 'Order of 300'],
                [('Margin on the goods', '8.00', '12.00', '24.00', '60.00'), ('Labour', '−3.80', '−3.87', '−4.07', '−6.17'), ('Courier', '−9.00', '−9.00', '−9.00', '−9.00'),
                 ('Paid after 30 days', '−0.26', '−0.39', '−0.79', '−1.97'), ('What is left', '<strong>−5.06</strong>', '<strong>−1.26</strong>', '<strong>10.14</strong>', '<strong>42.86</strong>')]),
}

ARTICLES = [
    # ------------------------------------------------------------ 1. what an order costs
    {'day': 107, 'pub': '2026-12-22', 'slot': 'A',
     'it': {'slug': 'quanto-costa-evadere-un-ordine', 'section': 'Margini', 'minutes': 8,
            'title': 'Quanto costa evadere un ordine: come calcolarlo',
            'description': "Lavoro, corriere, resi e attesa dei soldi: come calcolare il costo di evasione di un ordine per un grossista, con formula, tempi da misurare ed esempio.",
            'card': "Le voci da contare, come misurare i minuti e un esempio su quattro ordini: con il 20% di margine quello da 60 euro perde.",
            'keywords': 'costo evasione ordine, quanto costa evadere un ordine, costo gestione ordine, costo per ordine grossista, margine reale ordine',
            'lead': "Preparare un ordine da 60 euro costa quasi quanto prepararne uno da 300. Per questo un distributore può vendere tanto e guadagnare poco. Ecco quali costi contare, come misurarli in una mattina e come capire sotto quale importo un ordine perde.",
            'takeaways': [("Il costo di un ordine è quasi fisso.", "Dipende poco dall'importo: cambia di più il margine che lo copre."),
                          ("Le voci sono quattro.", "Lavoro, corriere, resi e attesa del pagamento."),
                          ("I minuti si misurano.", "Dieci ordini cronometrati valgono più di una stima."),
                          ("Il confronto giusto è con il margine.", "Mai con il fatturato.")],
            'sections': [
                ('formula', 'La formula', 'Una somma e una sottrazione.',
                 p("<strong>Costo di evasione</strong> = lavoro + corriere + quota dei resi + attesa del pagamento.",
                   "<strong>Quanto resta</strong> = prezzo di vendita − costo della merce + trasporto pagato dal cliente − costo di evasione.",
                   "Il gestionale di solito si ferma alla prima parte: prezzo meno costo della merce. È un numero giusto, ma non dice se consegnare quell'ordine è convenuto.")),
                ('voci', 'Le quattro voci', 'Cosa mettere e dove trovarlo.',
                 checks([("Lavoro", "I minuti per ricevere l'ordine, prelevare, controllare, imballare e fare i documenti, moltiplicati per il costo di un'ora. Il calcolo dell'ora è in <a href=\"/blog/costo-orario-magazziniere-come-calcolarlo/\">costo orario di un magazziniere</a>."),
                         ("Corriere", "Il totale della fattura diviso il numero di spedizioni. Se le tariffe vanno a peso, usa quelle. Togli la parte che il cliente ti paga."),
                         ("Resi", "Quanto costa un reso, tra ritiro e lavoro, diviso su tutti gli ordini di quel cliente."),
                         ("Attesa dei soldi", "Se il cliente paga a 60 giorni, per 60 giorni quei soldi li anticipi tu. Valore dell'ordine × tasso annuo della banca × giorni ÷ 365.")])),
                ('minuti', 'Come misurare i minuti', 'Una mattina, un orologio e dieci ordini.',
                 ol("Scegli dieci ordini diversi: qualcuno piccolo, qualcuno grande.", "Per ognuno segna l'ora in cui viene stampato e l'ora in cui il pacco è chiuso.",
                    "Accanto scrivi quante righe ha e quanti pezzi.", "Aggiungi il tempo in ufficio: inserimento, documento di trasporto, prenotazione del corriere, fattura.",
                    "Separa la parte che c'è sempre (per esempio 8 minuti) da quella che cresce con le righe (per esempio 1 minuto e mezzo a riga).")
                 + p("Se il magazzino lavora con un <a href=\"/stokka/\">WMS</a>, i tempi di prelievo ci sono già: ogni missione ha un inizio e una fine.")),
                ('esempio', 'Un esempio: quattro ordini', "Stesso margine, importi diversi.",
                 [ORDER_TABLE['it']] + p("I costi usati: lavoro a 20 euro l'ora, 8 minuti per ordine più 1,5 per riga e 0,1 per pezzo, corriere 9 euro, denaro all'8% l'anno.",
                   "L'ordine da 60 euro ha 12 euro di margine e ne perde 1,26. Quello da 300 ne lascia quasi 43. Tra i due il lavoro cambia di poco più di 2 euro e il corriere non cambia affatto.")),
                ('spezzati', "Due ordini piccoli o uno solo", 'La stessa merce, due conti.',
                 p("Due ordini da 60 euro nella stessa settimana perdono 2,52 euro. La stessa merce in un ordine da 120 euro ne lascia 10,14. Il cliente compra uguale e paga lo stesso prezzo: cambia solo quante volte la consegni.",
                   "Per questo la prima domanda non è «quanto margine faccio?», ma «quante consegne faccio per arrivarci?».")),
                ('usare', 'Cosa fare con questo numero', 'Tre usi, dal più semplice.',
                 ul("<strong>Fissare un ordine minimo</strong>: si ricava dal costo di un ordine e dal margine. Formula e calcolatore in <a href=\"/blog/ordine-minimo-b2b-come-calcolarlo/\">ordine minimo B2B</a>.",
                    "<strong>Decidere chi paga il trasporto</strong>: vedi <a href=\"/blog/porto-franco-soglia-consegna-gratuita/\">porto franco, da che importo</a>.",
                    "<strong>Rivedere i clienti</strong>: sommando gli ordini di ognuno si vede chi costa più di quanto rende. Il metodo è in <a href=\"/blog/margine-per-cliente-excel-modello/\">margine per cliente in Excel</a>.")
                 + p("Se preferisci non farlo a mano, <a href=\"/semaforo/\">Semaforo</a> fa questo conto su ogni ordine. Sulla sua pagina puoi provarlo con i tuoi numeri, senza registrarti.")),
            ],
            'faq': [("Quanto costa in media evadere un ordine?", "Dipende da corriere, minuti e costo del lavoro, quindi una media presa da altri serve a poco. Con i valori di esempio di questo articolo, un ordine piccolo costa circa 13 euro."),
                    ("Devo contare anche affitto e uffici?", "Per decidere sul singolo ordine no: li paghi anche se quell'ordine non arriva. Contano nel bilancio e quando fissi i prezzi di tutto l'anno."),
                    ("Il lavoro va contato anche se i magazzinieri li pago comunque?", "Sì, se quel tempo può servire ad altri ordini. Se nel breve periodo resta inutilizzato, guarda anche il conto senza lavoro: dice se l'ordine copre almeno corriere e merce."),
                    ("Quanto spesso va rifatto il calcolo?", "Quando cambiano le tariffe del corriere o il costo del lavoro, e almeno una volta l'anno.")],
            'related': rel('it', 'minimo', 'serve', 'sem'), 'cta_title': 'Scopri quali dei tuoi ordini perdono', 'cta_text': CTA_IT, 'cta_link': ('/semaforo/#prova', 'Prova con un tuo ordine')},
     'en': {'slug': 'cost-to-process-an-order', 'section': 'Margins', 'minutes': 8,
            'title': 'What it costs to process an order: how to work it out',
            'description': 'Labour, courier, returns and waiting to be paid: how a wholesaler can work out the cost of fulfilling an order, with a formula, times to measure and an example.',
            'card': 'What to count, how to time the work and an example with four orders: at a 20% margin, the 60 euro one loses money.',
            'keywords': 'cost per order, order processing cost, order fulfilment cost wholesale, real margin per order',
            'lead': 'Preparing a 60 euro order costs almost as much as preparing a 300 euro one. That is how a distributor can sell a lot and earn little. Here is what to count, how to measure it in a morning and how to find the amount below which an order loses money.',
            'takeaways': [('The cost of an order is almost fixed.', 'It hardly depends on the amount: the margin that has to cover it does.'),
                          ('There are four items.', 'Labour, courier, returns and waiting to be paid.'),
                          ('Minutes can be measured.', 'Ten timed orders are worth more than a guess.'),
                          ('Compare it with the margin.', 'Never with the turnover.')],
            'sections': [
                ('formula', 'The formula', 'One sum and one subtraction.',
                 p('<strong>Cost of the order</strong> = labour + courier + share of returns + waiting to be paid.',
                   '<strong>What is left</strong> = selling price − cost of the goods + delivery paid by the customer − cost of the order.',
                   'An ERP usually stops at the first part: price minus cost of the goods. The number is right, but it does not say whether delivering that order was worth it.')),
                ('items', 'The four items', 'What to include and where to find it.',
                 checks([('Labour', 'The minutes to receive the order, pick, check, pack and do the paperwork, times the cost of an hour. The hour is worked out in <a href="/en/blog/warehouse-labour-cost-per-hour/">warehouse labour cost per hour</a>.'),
                         ('Courier', 'The total of the invoice divided by the number of shipments. If you pay by weight, use those rates. Take away what the customer pays you.'),
                         ('Returns', "What a return costs, collection and work together, spread over all of that customer's orders."),
                         ('Waiting to be paid', 'If the customer pays after 60 days, you advance that money for 60 days. Order value × yearly bank rate × days ÷ 365.')])),
                ('minutes', 'How to measure the minutes', 'A morning, a watch and ten orders.',
                 ol('Pick ten different orders: some small, some large.', 'For each one, write down when it is printed and when the parcel is closed.',
                    'Next to it, write how many lines and how many pieces it has.', 'Add the office time: entering the order, delivery note, booking the courier, invoice.',
                    'Separate the part that is always there (say 8 minutes) from the part that grows with the lines (say a minute and a half per line).')
                 + p('If the warehouse works with a <a href="/en/stokka/">WMS</a>, picking times are already there: every task has a start and an end.')),
                ('example', 'An example: four orders', 'Same margin, different amounts.',
                 [ORDER_TABLE['en']] + p('Costs used: labour at 20 euros an hour, 8 minutes per order plus 1.5 per line and 0.1 per piece, courier 9 euros, money at 8% a year.',
                   'The 60 euro order has a 12 euro margin and loses 1.26. The 300 euro one leaves almost 43. Between the two, labour changes by little more than 2 euros and the courier does not change at all.')),
                ('split', 'Two small orders or one', 'The same goods, two results.',
                 p('Two 60 euro orders in the same week lose 2.52 euros. The same goods in one 120 euro order leave 10.14. The customer buys the same and pays the same price: the only change is how many times you deliver.',
                   'So the first question is not "what margin do I make?" but "how many deliveries do I make to get there?".')),
                ('use', 'What to do with this number', 'Three uses, the easiest first.',
                 ul('<strong>Set a minimum order</strong>: it follows from the cost of an order and the margin. Formula and calculator in <a href="/en/blog/b2b-minimum-order-value-how-to-calculate/">B2B minimum order value</a>.',
                    '<strong>Decide who pays for delivery</strong>: see <a href="/en/blog/free-delivery-threshold-wholesale/">free delivery, from what amount</a>.',
                    '<strong>Review your customers</strong>: adding up the orders of each one shows who costs more than they bring. The method is in <a href="/en/blog/customer-profitability-excel-template/">margin per customer in Excel</a>.')
                 + p('If you would rather not do it by hand, <a href="/en/semaforo/">Semaforo</a> does these sums on every order. You can try it on its page with your own numbers, without signing up.')),
            ],
            'faq': [('What does it cost on average to process an order?', "It depends on the courier, the minutes and the cost of labour, so someone else's average is of little use. With the example values of this article a small order costs about 13 euros."),
                    ('Should I count rent and offices too?', 'Not to decide on a single order: you pay them even if that order never arrives. They matter in the accounts and when you set prices for the year.'),
                    ('Do I count labour even if I pay the staff anyway?', 'Yes, if that time could serve other orders. If in the short term it stays unused, also look at the sum without labour: it tells you if the order at least covers courier and goods.'),
                    ('How often should I redo it?', 'When courier rates or labour costs change, and at least once a year.')],
            'related': rel('en', 'minimo', 'serve', 'sem'), 'cta_title': 'Find out which of your orders lose money', 'cta_text': CTA_EN, 'cta_link': ('/en/semaforo/#try', 'Try it with your own order')}},

    # ------------------------------------------------------------ 2. minimum order
    {'day': 108, 'pub': '2026-12-22', 'slot': 'B',
     'it': {'slug': 'ordine-minimo-b2b-come-calcolarlo', 'section': 'Margini', 'minutes': 7,
            'title': 'Ordine minimo B2B: come calcolarlo, con calcolatore',
            'description': "Come si calcola l'ordine minimo per i clienti aziendali: formula, tabella per margine e costo, calcolatore e consigli per introdurlo senza perdere clienti.",
            'card': "Una formula, una tabella già pronta e un calcolatore. Più il modo di dirlo ai clienti senza perderli.",
            'keywords': 'ordine minimo B2B, come calcolare ordine minimo, importo minimo ordine grossista, minimo ordinabile clienti, calcolo ordine minimo',
            'lead': "Molti distributori hanno un ordine minimo scelto a occhio: 50 euro, 100 euro, «come fanno gli altri». Il numero giusto si calcola in un minuto, perché dipende solo da quanto costa un ordine e dal margine che fai. Ecco la formula, una tabella e un calcolatore.",
            'takeaways': [("La formula è una divisione.", "Costo di un ordine diviso margine percentuale."),
                          ("Margine e ricarico non sono la stessa cosa.", "Con quello sbagliato il minimo esce troppo basso."),
                          ("Il minimo per non perdere non basta.", "Serve anche quello per guadagnare."),
                          ("Si introduce per gradi.", "Prima su pochi clienti, con un'alternativa.")],
            'sections': [
                ('formula', 'La formula', 'Due numeri bastano.',
                 p("<strong>Ordine minimo per non perdere</strong> = costo di un ordine ÷ margine percentuale.",
                   "Il costo di un ordine è quello che spendi qualunque sia l'importo: il corriere e il tempo per prepararlo. Se paghi 9 euro di corriere e servono 12 minuti a 20 euro l'ora, sono 13 euro. Con il 20% di margine: 13 ÷ 0,20 = <strong>65 euro</strong>.",
                   "Se vuoi che resti anche un guadagno, per esempio il 5% del valore, togli quel 5% dal margine prima di dividere: 13 ÷ (0,20 − 0,05) = <strong>87 euro</strong>.")),
                ('calcolatore', 'Il calcolatore', 'Scrivi i tuoi numeri: il risultato cambia subito e resta in questa pagina.', minimum_box('it')),
                ('tabella', 'La tabella pronta', 'Se conosci il costo di un ordine e il margine, il minimo è qui.',
                 [table('Ordine minimo per non perdere, in euro, secondo il costo di un ordine e il margine sul prezzo di vendita', ['Un ordine costa', 'Margine 15%', 'Margine 20%', 'Margine 25%', 'Margine 30%', 'Margine 40%'],
                        [('%d euro' % c, *[str(v) for v in row]) for c, row in MIN_ROWS])]
                 + p("Con margini bassi il minimo sale in fretta: a parità di costo, passare dal 30% al 15% di margine lo raddoppia. È il motivo per cui un distributore di alimentari e uno di ricambi non possono copiarsi la soglia.")),
                ('margine', 'Attenzione: margine, non ricarico', "L'errore più comune.",
                 p("Il <strong>margine</strong> si calcola sul prezzo di vendita, il <strong>ricarico</strong> sul costo. Compri a 48 e vendi a 60: il guadagno è 12. Il margine è 12 ÷ 60 = 20%, il ricarico è 12 ÷ 48 = 25%.",
                   "Nella formula va il margine. Con il ricarico, nello stesso esempio, il minimo uscirebbe 52 euro invece di 65: ogni ordine tra 52 e 65 euro perderebbe soldi con la regola rispettata.")),
                ('dire', 'Come introdurlo senza perdere clienti', 'Un minimo si propone, non si impone il lunedì mattina.',
                 ol("<strong>Guarda quanti ordini tocca.</strong> Se sono la metà, la soglia è giusta ma va raggiunta per gradi.", "<strong>Parti da due o tre clienti</strong> che ordinano spesso e poco. Parlane a voce.",
                    "<strong>Offri un'alternativa</strong>: sotto la soglia si ordina lo stesso, ma con un contributo di trasporto o con la consegna del giorno fisso.", "<strong>Dai una data</strong>, con almeno un mese di anticipo.",
                    "<strong>Scrivilo</strong> nelle condizioni di vendita, nel listino e nella conferma d'ordine.")
                 + p("Un testo che funziona: «Dal 1° marzo l'ordine minimo è di 70 euro. Sotto questa cifra puoi ordinare lo stesso con 6 euro di contributo per la consegna, oppure aggiungere la merce alla tua consegna del martedì».")),
                ('uguale', 'Un minimo uguale per tutti?', 'Spesso no.',
                 p("Il cliente a cinque minuti dal magazzino che ritira da solo non ti costa il corriere: per lui il minimo può essere molto più basso. Quello lontano, o che ordina merce pesante, ne ha bisogno uno più alto. Se le differenze sono grandi, usa due o tre fasce per zona o per peso, non venti eccezioni a memoria.",
                   "<a href=\"/semaforo/\">Semaforo</a> calcola il minimo cliente per cliente partendo dalle vendite vere, e sull'ordine dice quanto manca per arrivarci.")),
            ],
            'faq': [("Qual è un ordine minimo normale nel B2B?", "Non c'è una cifra normale: dipende da margine, corriere e tempi. Con un costo di 13 euro a ordine e il 20% di margine sono 65 euro; con il 40% ne bastano 33."),
                    ("Meglio un minimo in euro o in pezzi?", "In euro se vendi articoli molto diversi. In pezzi o in cartoni se il problema è aprire le confezioni."),
                    ("Posso accettare un ordine sotto il minimo?", "Sì, se è una scelta: un cliente nuovo, un'urgenza, un cliente che nel complesso rende. Il minimo serve a non farlo per abitudine."),
                    ("L'ordine minimo può farmi perdere clienti?", "Qualcuno può andarsene. Prima di decidere guarda quanto resta davvero su quei clienti: se la risposta è meno di zero, il rischio è più piccolo di quanto sembra.")],
            'related': rel('it', 'franco', 'ordine', 'sem'), 'cta_title': 'Il minimo giusto per ogni cliente', 'cta_text': CTA_IT, 'cta_link': ('/semaforo/', 'Scopri Semaforo')},
     'en': {'slug': 'b2b-minimum-order-value-how-to-calculate', 'section': 'Margins', 'minutes': 7,
            'title': 'B2B minimum order value: how to calculate it',
            'description': 'How to calculate the minimum order for business customers: the formula, a table by margin and cost, a calculator and advice on introducing it without losing customers.',
            'card': 'A formula, a ready-made table and a calculator. Plus how to tell customers without losing them.',
            'keywords': 'B2B minimum order value, how to calculate minimum order, wholesale minimum order amount, MOV calculator',
            'lead': 'Many distributors chose their minimum order by eye: 50 euros, 100 euros, "like the others". The right number takes a minute to work out, because it only depends on what an order costs you and on your margin. Here are the formula, a table and a calculator.',
            'takeaways': [('The formula is a division.', 'Cost of an order divided by the margin percentage.'),
                          ('Margin and markup are not the same.', 'With the wrong one, the minimum comes out too low.'),
                          ('Breaking even is not enough.', 'You also need the amount at which you earn.'),
                          ('Introduce it step by step.', 'A few customers first, with an alternative.')],
            'sections': [
                ('formula', 'The formula', 'Two numbers are enough.',
                 p('<strong>Minimum order to break even</strong> = cost of an order ÷ margin percentage.',
                   'The cost of an order is what you spend whatever the amount: the courier and the time to prepare it. If you pay 9 euros for the courier and it takes 12 minutes at 20 euros an hour, that is 13 euros. With a 20% margin: 13 ÷ 0.20 = <strong>65 euros</strong>.',
                   'If you also want a profit, say 5% of the value, take that 5% off the margin before dividing: 13 ÷ (0.20 − 0.05) = <strong>87 euros</strong>.')),
                ('calculator', 'The calculator', 'Type your numbers: the result changes at once and stays on this page.', minimum_box('en')),
                ('table', 'The ready-made table', 'If you know the cost of an order and your margin, the minimum is here.',
                 [table('Minimum order to break even, in euros, by cost of an order and margin on the selling price', ['An order costs', 'Margin 15%', 'Margin 20%', 'Margin 25%', 'Margin 30%', 'Margin 40%'],
                        [('%d euros' % c, *[str(v) for v in row]) for c, row in MIN_ROWS])]
                 + p('With low margins the minimum climbs fast: at the same cost, going from a 30% to a 15% margin doubles it. That is why a food distributor and a spare parts distributor cannot copy each other.')),
                ('margin', 'Careful: margin, not markup', 'The most common mistake.',
                 p('The <strong>margin</strong> is calculated on the selling price, the <strong>markup</strong> on the cost. You buy at 48 and sell at 60: the profit is 12. The margin is 12 ÷ 60 = 20%, the markup is 12 ÷ 48 = 25%.',
                   'The formula needs the margin. With the markup, in the same example, the minimum would come out at 52 euros instead of 65: every order between 52 and 65 euros would lose money while respecting the rule.')),
                ('tell', 'How to introduce it without losing customers', 'A minimum is proposed, not imposed on a Monday morning.',
                 ol('<strong>See how many orders it affects.</strong> If it is half of them, the threshold is right but you should get there in steps.', '<strong>Start with two or three customers</strong> who order often and little. Talk to them.',
                    '<strong>Offer an alternative</strong>: below the threshold they can still order, with a delivery charge or on a fixed delivery day.', '<strong>Give a date</strong>, at least a month ahead.',
                    '<strong>Write it down</strong> in the terms of sale, the price list and the order confirmation.')
                 + p('Wording that works: "From 1 March the minimum order is 70 euros. Below that you can still order with a 6 euro delivery charge, or add the goods to your Tuesday delivery."')),
                ('same', 'The same minimum for everyone?', 'Often not.',
                 p('A customer five minutes away who collects the goods costs you no courier: their minimum can be much lower. One who is far away, or orders heavy goods, needs a higher one. If the differences are large, use two or three bands by area or weight, not twenty exceptions kept in your head.',
                   '<a href="/en/semaforo/">Semaforo</a> works out the minimum customer by customer from your real sales, and on the order it says how much is missing to get there.')),
            ],
            'faq': [('What is a normal minimum order in B2B?', 'There is no normal figure: it depends on margin, courier and time. At 13 euros per order and a 20% margin it is 65 euros; at 40% it is 33.'),
                    ('Is it better to set it in euros or in pieces?', 'In euros if you sell very different items. In pieces or cartons if the problem is opening the packs.'),
                    ('Can I accept an order below the minimum?', 'Yes, if it is a choice: a new customer, an emergency, a customer who is profitable overall. The minimum stops you doing it out of habit.'),
                    ('Can a minimum order cost me customers?', 'Some may leave. Before deciding, look at what is really left from those customers: if the answer is less than zero, the risk is smaller than it looks.')],
            'related': rel('en', 'franco', 'ordine', 'sem'), 'cta_title': 'The right minimum for each customer', 'cta_text': CTA_EN, 'cta_link': ('/en/semaforo/', 'Discover Semaforo')}},

    # ------------------------------------------------------------ 3. cost to serve
    {'day': 109, 'pub': '2026-12-22', 'slot': 'C',
     'it': {'slug': 'cost-to-serve-clienti-in-perdita', 'section': 'Margini', 'minutes': 8,
            'title': 'Cost to serve: i clienti che costano più di quanto rendono',
            'description': "Cos'è il cost to serve, perché due clienti con lo stesso fatturato rendono in modo opposto e cosa fare con quelli in perdita, prima di pensare a lasciarli.",
            'card': "Due clienti comprano per 3.600 euro: uno lascia 514 euro, l'altro ne perde 76. Perché succede e cosa cambiare.",
            'keywords': 'cost to serve, clienti in perdita, redditività per cliente, clienti non redditizi, costo di servire un cliente',
            'lead': "Due clienti comprano gli stessi articoli, agli stessi prezzi, per lo stesso totale. Uno ti fa guadagnare, l'altro ti costa. La differenza si chiama cost to serve: quanto spendi per servirli. Ecco come si legge e cosa fare con chi è in rosso.",
            'takeaways': [("Il fatturato non dice chi rende.", "Conta quante volte prepari e consegni."), ("Il cliente in rosso di solito compra bene.", "Ma troppo spesso e troppo poco per volta."),
                          ("La prima mossa è raggruppare le consegne.", "Stesso prezzo, meno viaggi."), ("Lasciare un cliente è l'ultima.", "Quasi sempre ne bastano altre.")],
            'sections': [
                ('cosa', "Cos'è il cost to serve", 'Quello che spendi oltre alla merce.',
                 p("Il <strong>cost to serve</strong> è la somma dei costi per servire un cliente: preparare i suoi ordini, consegnarli, gestire i suoi resi, aspettare i suoi pagamenti, rispondere alle sue richieste. Non compare nella scheda cliente del gestionale, perché è sparso tra fatture del corriere, stipendi e interessi della banca.",
                   "Si toglie dal guadagno sulla merce. Quello che resta dice se quel cliente ti conviene così com'è.")),
                ('esempio', 'Stesso fatturato, risultato opposto', 'Due clienti di esempio, tre mesi, 20% di margine.',
                 [table('Due clienti da 3.600 euro in tre mesi, valori in euro. Costi di esempio.', ['Voce', 'Cliente A', 'Cliente B'],
                        [('Ordini', '60 da 60', '12 da 300'), ('Guadagno sulla merce', '720,00', '720,00'), ('Lavoro', '−232,20', '−74,04'), ('Corriere', '−540,00', '−108,00'), ('Incasso dopo 30 giorni', '−23,40', '−23,64'),
                         ('Resta', '<strong>−75,60</strong>', '<strong>514,32</strong>')])]
                 + p("Nella classifica per fatturato A e B sono alla pari. In quella vera ci sono quasi 590 euro di differenza in tre mesi, e nessuno dei due ha fatto niente di sbagliato: A ordina quando gli serve, perché nessuno gli ha mai chiesto di fare diversamente.",
                   "I costi sono quelli spiegati in <a href=\"/blog/quanto-costa-evadere-un-ordine/\">quanto costa evadere un ordine</a>.")),
                ('segnali', 'Come riconoscerli prima dei conti', 'Quattro segnali.',
                 ul("Ordina più di una volta a settimana, per importi piccoli.", "Chiama per aggiungere un articolo quando il pacco è già chiuso.", "Rende spesso merce giusta, perché ha ordinato in fretta.", "Paga tardi, e nessuno conta quei giorni come un costo.")
                 + p("Un segnale non basta per decidere. Serve il conto, che puoi fare con il <a href=\"/blog/margine-per-cliente-excel-modello/\">modello Excel gratuito</a>.")),
                ('mosse', 'Le mosse, in ordine', 'Dalla più facile da accettare alla più difficile.',
                 ol("<strong>Raggruppare le consegne.</strong> «Ti consegno tutto il martedì, allo stesso prezzo». Il cliente A, con 13 consegne al posto di 60, passerebbe da −76 a circa 500 euro.",
                    "<strong>Mettere un ordine minimo</strong>, calcolato sul tuo costo: vedi <a href=\"/blog/ordine-minimo-b2b-come-calcolarlo/\">come si calcola</a>.",
                    "<strong>Chiedere un contributo di trasporto</strong> solo sotto quella soglia.", "<strong>Chiarire i resi</strong>: entro quanti giorni, in che stato, chi paga il ritiro.",
                    "<strong>Rivedere il prezzo</strong>, quando il margine è così basso che nemmeno gli ordini grandi bastano.", "<strong>Lasciare il cliente</strong>, solo se nessuna delle altre funziona.")),
                ('parlarne', 'Come parlarne al cliente', 'Senza numeri tuoi e senza accuse.',
                 p("Non serve dirgli che ti fa perdere. Serve proporgli qualcosa di comodo anche per lui: «Ho visto che ti consegniamo quasi ogni giorno. Se fissiamo il martedì e il venerdì ricevi tutto insieme, controlli una volta sola e il prezzo non cambia. Proviamo per un mese?».",
                   "Prova con due o tre clienti, poi confronta il mese prima e il mese dopo. Se funziona, diventa la regola.")),
                ('attenzione', "Quando un cliente in rosso va tenuto com'è", 'Il conto non decide da solo.',
                 p("Un cliente nuovo può partire in perdita e crescere. Uno piccolo può portarne altri tre. Uno può comprare proprio gli articoli che ti riempiono il magazzino. Il conto serve a saperlo, così è una scelta e non una sorpresa a fine anno.",
                   "<a href=\"/semaforo/\">Semaforo</a> fa questa classifica da un Excel delle vendite e per ogni cliente in rosso propone la prima mossa da provare.")),
            ],
            'faq': [("Cosa vuol dire cost to serve?", "Vuol dire costo di servire un cliente: tutto quello che spendi per lui oltre alla merce, come preparazione, consegna, resi e attesa del pagamento."),
                    ("Che differenza c'è con il margine per cliente?", "Il margine di solito si ferma a prezzo meno costo della merce. Togliendo il cost to serve si vede quanto resta davvero."),
                    ("Conviene eliminare i clienti in perdita?", "Quasi mai come prima mossa. Meno consegne, un ordine minimo o un contributo spesso bastano a riportarli in guadagno."),
                    ("Quanti mesi di vendite servono?", "Tre mesi bastano per iniziare. Se il lavoro è stagionale, guarda un anno intero.")],
            'related': rel('it', 'excel', 'minimo', 'sem'), 'cta_title': 'Scopri i tuoi clienti in rosso', 'cta_text': CTA_IT, 'cta_link': ('/semaforo/', 'Scopri Semaforo')},
     'en': {'slug': 'cost-to-serve-unprofitable-customers', 'section': 'Margins', 'minutes': 8,
            'title': 'Cost to serve: customers who cost more than they bring',
            'description': 'What cost to serve is, why two customers with the same turnover give opposite results, and what to do with the unprofitable ones before thinking of dropping them.',
            'card': 'Two customers buy 3,600 euros of goods: one leaves 514 euros, the other loses 76. Why it happens and what to change.',
            'keywords': 'cost to serve, unprofitable customers, customer profitability, wholesale customer margin',
            'lead': 'Two customers buy the same items, at the same prices, for the same total. One earns you money, the other costs you money. The difference is called cost to serve: what you spend to serve them. Here is how to read it and what to do with the ones in the red.',
            'takeaways': [('Turnover does not say who is profitable.', 'What counts is how many times you pick and deliver.'), ('An unprofitable customer usually buys well.', 'Just too often and too little at a time.'),
                          ('The first move is grouping deliveries.', 'Same price, fewer trips.'), ('Dropping a customer comes last.', 'Something else is nearly always enough.')],
            'sections': [
                ('what', 'What cost to serve is', 'What you spend besides the goods.',
                 p('<strong>Cost to serve</strong> is the sum of what it takes to serve a customer: preparing their orders, delivering them, handling their returns, waiting for their payments, answering their requests. It does not appear on the customer record in the ERP, because it is scattered across courier invoices, salaries and bank interest.',
                   'You take it away from the margin on the goods. What is left tells you if that customer pays off as things are.')),
                ('example', 'Same turnover, opposite result', 'Two example customers, three months, 20% margin.',
                 [table('Two customers of 3,600 euros in three months, in euros. Example costs.', ['Item', 'Customer A', 'Customer B'],
                        [('Orders', '60 of 60', '12 of 300'), ('Margin on the goods', '720.00', '720.00'), ('Labour', '−232.20', '−74.04'), ('Courier', '−540.00', '−108.00'), ('Paid after 30 days', '−23.40', '−23.64'),
                         ('What is left', '<strong>−75.60</strong>', '<strong>514.32</strong>')])]
                 + p('Ranked by turnover, A and B are level. In reality there are almost 590 euros between them in three months, and neither did anything wrong: A orders when they need something, because nobody ever asked them to do otherwise.',
                   'The costs are the ones explained in <a href="/en/blog/cost-to-process-an-order/">what it costs to process an order</a>.')),
                ('signs', 'How to spot them before the sums', 'Four signs.',
                 ul('They order more than once a week, for small amounts.', 'They call to add an item when the parcel is already closed.', 'They often return correct goods, because they ordered in a hurry.', 'They pay late, and nobody counts those days as a cost.')
                 + p('One sign is not enough to decide. You need the sums, which you can do with the <a href="/en/blog/customer-profitability-excel-template/">free Excel template</a>.')),
                ('moves', 'The moves, in order', 'From the easiest to accept to the hardest.',
                 ol('<strong>Group the deliveries.</strong> "I deliver everything on Tuesday, at the same price." Customer A, with 13 deliveries instead of 60, would go from −76 to about 500 euros.',
                    '<strong>Set a minimum order</strong> based on your own cost: see <a href="/en/blog/b2b-minimum-order-value-how-to-calculate/">how to calculate it</a>.',
                    '<strong>Ask for a delivery charge</strong> only below that threshold.', '<strong>Make returns clear</strong>: within how many days, in what condition, who pays for collection.',
                    '<strong>Review the price</strong>, when the margin is so low that even large orders are not enough.', '<strong>Drop the customer</strong>, only if none of the others work.')),
                ('talk', 'How to talk to the customer', 'Without your numbers and without blame.',
                 p('There is no need to tell them they lose you money. Offer something that suits them too: "I noticed we deliver to you almost every day. If we fix Tuesdays and Fridays you get everything together, check it once, and the price stays the same. Shall we try for a month?".',
                   'Try it with two or three customers, then compare the month before with the month after. If it works, make it the rule.')),
                ('careful', 'When to keep an unprofitable customer as is', 'The sums do not decide alone.',
                 p('A new customer can start at a loss and grow. A small one can bring three more. Another may buy exactly the items that fill up your warehouse. The sums let you know, so that it is a choice and not a surprise at the end of the year.',
                   '<a href="/en/semaforo/">Semaforo</a> builds this ranking from an Excel file of your sales and suggests the first move to try for each customer in the red.')),
            ],
            'faq': [('What does cost to serve mean?', 'It is what you spend on a customer besides the goods: preparation, delivery, returns and waiting to be paid.'),
                    ('How is it different from customer margin?', 'The margin usually stops at price minus cost of the goods. Taking away the cost to serve shows what is really left.'),
                    ('Should I drop unprofitable customers?', 'Hardly ever as a first move. Fewer deliveries, a minimum order or a delivery charge are often enough to bring them back into profit.'),
                    ('How many months of sales do I need?', 'Three months are enough to start. If your work is seasonal, look at a whole year.')],
            'related': rel('en', 'excel', 'minimo', 'sem'), 'cta_title': 'Find your customers in the red', 'cta_text': CTA_EN, 'cta_link': ('/en/semaforo/', 'Discover Semaforo')}},
]
for a in ARTICLES:  # the buttons open the contact form with Semaforo already chosen
    a['it']['contact'], a['en']['contact'] = '/contatti/?per=semaforo&amp;cosa=info', '/en/contact/?per=semaforo&amp;cosa=info'
