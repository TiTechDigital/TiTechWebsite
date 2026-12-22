# -*- coding: utf-8 -*-
"""The Semaforo product page: /semaforo/ (IT) and /en/semaforo/ (EN).

The try-it box runs assets/js/semaforo.js, the same calculation as the product. It is built in the WMS
repository (apps/semaforo, npm run build -> dist/site.js); pass that file as an argument to refresh it.
The first answer is written in the page too, so it reads well without scripts: keep it equal to the default values.
Run: python tools/build_semaforo_page.py [path/to/site.js]   (then build_sitemap.py)"""
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stokka_page import esc, section, table, prose, checks, steps, strip_tags  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'
DATE = '2026-12-22'
PATHS = {'it': '/semaforo/', 'en': '/en/semaforo/'}
LOGO = ('<svg viewBox="16 12 88 96" width="34" height="37" aria-hidden="true"><path fill="currentColor" d="M100 16H34L20 30V56L34 70H46L66 50H40V36H80Z"/>'
        '<path fill="#6f93ff" d="M20 104H86L100 90V64L86 50H74L54 70H80V84H40Z"/></svg>')

IT = dict(
    lang='it', title='Semaforo: sai se un ordine ti fa guadagnare o perdere',
    description="Semaforo calcola quanto resta davvero di ogni ordine, dopo lavoro, corriere e attesa dei soldi. Per grossisti e distributori. Provalo qui con un tuo ordine.",
    crumbs=('Home', 'Prodotti', 'Semaforo'), crumbs_label='Percorso',
    h1="Sai se un ordine conviene prima di accettarlo",
    lead="Il gestionale ti dice quanto guadagni sulla merce. Semaforo toglie anche il lavoro, il corriere, i resi e l'attesa dei soldi, e ti mostra quanto resta. È pensato per grossisti e distributori che spediscono tanti ordini, anche piccoli.",
    cta1=('#prova', 'Prova con un tuo ordine'), cta2=('/contatti/?per=semaforo&amp;cosa=info', "Chiedi l'analisi delle tue vendite"),
    try_title='Prova un ordine', try_lead="Cambia i numeri: il colore e il consiglio cambiano subito.",
    fields=[('value', "Valore dell'ordine", '60', '€'), ('cost', 'Quanto ti è costata la merce', '48', '€'), ('courier', 'Quanto paghi il corriere', '9', '€'),
            ('charged', 'Trasporto pagato dal cliente', '0', '€'), ('lines', 'Articoli diversi', '2', ''), ('pieces', 'Pezzi in tutto', '6', '')],
    first=('In perdita', 'Con questo ordine perdi 1,26 €', ['Arriva almeno a 70 € di merce per non perdere.', 'Oppure fai pagare 1,50 € di trasporto.'],
           [('Guadagno sulla merce', '+12,00 €'), ('Lavoro, 12 minuti', '−3,87 €'), ('Corriere', '−9,00 €'), ('Incasso dopo 30 giorni', '−0,39 €')], ('Resta', '−1,26 €')),
    try_note="<strong>I costi qui sono un esempio:</strong> lavoro a 20 € l'ora, 8 minuti per ogni ordine più 1,5 per articolo e 0,1 per pezzo, denaro all'8% l'anno. Nel programma metti i tuoi. Quello che scrivi resta in questa pagina: non viene inviato a nessuno.",
    lights_title='Tre colori, una risposta', lights_lead="Chi prende l'ordine non deve fare conti: guarda la luce e legge cosa fare.",
    lights_cap='Cosa vuol dire ogni colore', lights_head=['Luce', 'Vuol dire', 'Cosa fai'],
    lights_rows=[('Verde', "L'ordine lascia un guadagno.", 'Lo accetti.'),
                 ('Giallo', "Resta meno del 5% del valore dell'ordine. La soglia la scegli tu.", 'Lo accetti, ma se puoi proponi una quantità più alta.'),
                 ('Rosso', "Tolti tutti i costi, ci perdi.", "Leggi il consiglio: quanta merce serve, o quanto trasporto far pagare.")],
    in_title="Dentro l'ordine, in TiTechERP", in_lead="La luce appare su preventivi e ordini mentre li scrivi. Se è rossa, prima della conferma il programma chiede se accettarlo lo stesso: decide sempre una persona.",
    figs=[('ordine-venditore', 999, "Schermata di un ordine in TiTechERP con la luce rossa e la domanda: vuoi accettarlo lo stesso?", "<strong>Chi vende</strong> vede il colore e il consiglio. Costi e margini non li vede."),
          ('ordine-titolare', 999, "La stessa schermata vista dal titolare: con questo ordine perdi 1,46 euro.", "<strong>Il titolare</strong> vede anche la cifra, e da lì apre il riepilogo di clienti e ordini.")],
    two_title='Due modi per iniziare', two_lead="Si può partire dall'analisi e fermarsi lì. Serve a capire se il problema c'è, e quanto vale.",
    two_cap='Analisi e programma a confronto', two_head=['', 'Analisi da un Excel', 'Semaforo in TiTechERP'],
    two_rows=[('Quale gestionale serve', "Qualsiasi, se esporta le vendite in Excel o CSV.", 'TiTechERP.'),
              ('Cosa ottieni', "Quali clienti e quali ordini ti fanno perdere, e cosa cambiare. Con un rapporto da stampare.", "La luce su ogni ordine e il riepilogo aggiornato ogni ora."),
              ('Quando lo sai', 'Dopo, sulle vendite già fatte.', "Prima, mentre prendi l'ordine."),
              ('Quanto costa', 'Gratis per le prime tre aziende.', 'Un canone mensile, oltre a quello di TiTechERP. La cifra è scritta nella proposta.')],
    how_title="Come si fa l'analisi", how_lead="La facciamo insieme, da te o in videochiamata.",
    how=[("Esporti le vendite", "Dal tuo gestionale, in Excel o CSV: una riga per articolo, con cliente, data o numero d'ordine, quantità, prezzo e costo. Tre mesi bastano per iniziare."),
         ("Scrivi i tuoi costi", "Quanto costa un'ora di lavoro, quanto tempo serve per preparare un ordine, quanto paghi il corriere."),
         ("Leggi il risultato", "Clienti in ordine di perdita, ordini in rosso e un consiglio per ciascuno: ordine minimo, trasporto, consegne raggruppate."),
         ("Decidi tu", "Provi una regola, per esempio un contributo sotto i 60 €, e vedi quanto sarebbe cambiato sulle vendite vere.")],
    shot=('riepilogo', 840, "Riepilogo di Semaforo con il guadagno sulla merce, i costi e quanto resta.", "Il riepilogo, con i dati di un'azienda inventata."),
    data_title='I tuoi dati', data_lead=None,
    data=[("Nell'analisi restano sul tuo computer", "Semaforo si apre nel browser e legge il file lì. Le vendite non vengono caricate su internet."),
          ('In TiTechERP restano con il gestionale', "Semaforo gira sullo stesso server, nell'Unione europea. I conti li apre solo chi ha il ruolo scelto dal titolare."),
          ('Nessun controllo sulle persone', "I minuti di preparazione che arrivano da Stokka WMS riguardano l'ordine, mai chi l'ha preparato. Da TiTech HR arriva solo un costo medio di reparto, e solo se il titolare vuole."),
          ('Se Semaforo si ferma, si vende lo stesso', "Senza la luce, gli ordini si confermano come sempre.")],
    more_title='Guide per fare i conti', more_lead="Anche senza Semaforo: formule, esempi e un modello Excel gratuito.",
    more=[('/semaforo/guida/', 'Guida a Semaforo', "Come funziona, dall'Excel alla luce sull'ordine."),
          ('/blog/quanto-costa-evadere-un-ordine/', 'Quanto costa evadere un ordine', 'Le quattro voci da contare e come misurare i minuti.'),
          ('/blog/ordine-minimo-b2b-come-calcolarlo/', 'Ordine minimo B2B', 'La formula, la tabella e un calcolatore.'),
          ('/blog/margine-per-cliente-excel-modello/', 'Margine per cliente in Excel', 'Cinque passi e il modello da scaricare.'),
          ('/blog/cost-to-serve-clienti-in-perdita/', 'I clienti che costano più di quanto rendono', 'Come riconoscerli e cosa proporre.'),
          ('/blog/porto-franco-soglia-consegna-gratuita/', 'Consegna gratuita: da che importo', 'Soglia, contributo o ordine minimo.'),
          ('/blog/costo-orario-magazziniere-come-calcolarlo/', "Quanto costa un'ora di magazzino", 'Dallo stipendio al costo vero.')],
    faq_title='Domande frequenti',
    faq=[("Uso un altro gestionale. Mi serve?", "L'analisi sì: basta un file Excel o CSV delle vendite. La luce dentro l'ordine oggi c'è solo in TiTechERP."),
         ("Non posso farlo da solo in Excel?", "Sì, e per iniziare va benissimo: c'è un <a href=\"/blog/margine-per-cliente-excel-modello/\">modello gratuito</a>. Semaforo serve quando i costi cambiano per articolo o per peso, e quando vuoi saperlo prima di confermare l'ordine."),
         ("Devo dire di no ai clienti piccoli?", "Quasi mai. Di solito basta una quantità minima, un contributo per il trasporto o una consegna a settimana al posto di tre. Semaforo ti dice quale delle strade basta."),
         ("E se non conosco i miei costi?", "Si parte da valori di esempio e si correggono. I due che contano di più sono il costo del corriere, che trovi in fattura, e i minuti per preparare un ordine, che misuri con un orologio su dieci ordini."),
         ("I conti sono quelli della contabilità?", "No. Semaforo aiuta a decidere sul singolo ordine: non conta affitto, uffici e tasse, e non sostituisce il bilancio né il commercialista."),
         ("È già in uso?", "È pronto e aperto ai primi clienti. Per questo non trovi ancora storie di aziende: quando ci saranno, saranno vere."),
         ("Quanto dura il contratto?", "Lo vediamo insieme nella proposta, che ricevi scritta prima di decidere. Per averla, <a href=\"/contatti/?per=semaforo&amp;cosa=preventivo\">scrivici dal modulo</a>.")],
    end_title='Scopriamo quali ordini ti costano', end_text="Dicci cosa vendi, quanti ordini spedisci al mese e quale gestionale usi. Per le prime tre aziende l'analisi è gratis.",
    end_cta=('/contatti/?per=semaforo&amp;cosa=info', "Chiedi l'analisi"),
)

EN = dict(
    lang='en', title='Semaforo: know if an order earns or loses money',
    description='Semaforo works out what is really left of every order after labour, courier and waiting to be paid. For wholesalers and distributors. Try it here with your own order.',
    crumbs=('Home', 'Products', 'Semaforo'), crumbs_label='Breadcrumb',
    h1='Know if an order pays before you accept it',
    lead='Your ERP tells you the margin on the goods. Semaforo also takes away labour, courier, returns and the wait to be paid, and shows you what is left. It is made for wholesalers and distributors who ship many orders, small ones included.',
    cta1=('#try', 'Try it with your own order'), cta2=('/en/contact/?per=semaforo&amp;cosa=info', 'Ask for an analysis of your sales'),
    try_title='Try an order', try_lead='Change the numbers: the colour and the advice change at once.',
    fields=[('value', 'Value of the order', '60', '€'), ('cost', 'What the goods cost you', '48', '€'), ('courier', 'What you pay the courier', '9', '€'),
            ('charged', 'Delivery paid by the customer', '0', '€'), ('lines', 'Different items', '2', ''), ('pieces', 'Pieces in total', '6', '')],
    first=('Loses money', 'You lose €1.26 on this order', ['Reach at least €70 of goods to stop losing.', 'Or charge €1.50 for delivery.'],
           [('Margin on the goods', '+€12.00'), ('Labour, 12 minutes', '−€3.87'), ('Courier', '−€9.00'), ('Paid after 30 days', '−€0.39')], ('What is left', '−€1.26')),
    try_note='<strong>The costs here are an example:</strong> labour at €20 an hour, 8 minutes per order plus 1.5 per item and 0.1 per piece, money at 8% a year. In the program you enter your own. What you type stays on this page: it is not sent to anyone.',
    lights_title='Three colours, one answer', lights_lead='Whoever takes the order has no sums to do: they look at the light and read what to do.',
    lights_cap='What each colour means', lights_head=['Light', 'It means', 'What you do'],
    lights_rows=[('Green', 'The order leaves a profit.', 'You accept it.'),
                 ('Yellow', 'Less than 5% of the order value is left. You choose the threshold.', 'You accept it, but suggest a larger quantity if you can.'),
                 ('Red', 'Once all the costs are taken away, you lose money.', 'Read the advice: how much more to sell, or how much to charge for delivery.')],
    in_title='Inside the order, in TiTechERP', in_lead='The light appears on quotations and orders while you write them. If it is red, the program asks before confirming whether to accept it anyway: a person always decides.',
    figs=[('ordine-venditore', 999, 'An order in TiTechERP, in Italian, with the red light and the question: do you want to accept it anyway?', '<strong>The salesperson</strong> sees the colour and the advice, not the costs and margins. The screen is in Italian.'),
          ('ordine-titolare', 999, 'The same order as the owner sees it: you lose 1.46 euros on this order.', '<strong>The owner</strong> also sees the amount, and opens the summary of customers and orders from there.')],
    two_title='Two ways to start', two_lead='You can start with the analysis and stop there. It shows whether the problem exists, and what it is worth.',
    two_cap='Analysis and program compared', two_head=['', 'Analysis from an Excel file', 'Semaforo in TiTechERP'],
    two_rows=[('Which ERP you need', 'Any, if it exports sales to Excel or CSV.', 'TiTechERP.'),
              ('What you get', 'Which customers and which orders lose money, and what to change. With a report to print.', 'The light on every order and a summary updated every hour.'),
              ('When you know', 'Afterwards, on sales already made.', 'Before, while you take the order.'),
              ('What it costs', 'Free for the first three companies.', 'A monthly fee, on top of the TiTechERP one. The amount is written in the proposal.')],
    how_title='How the analysis works', how_lead='We do it together, at your place or on a video call.',
    how=[('Export your sales', 'From your ERP, to Excel or CSV: one row per item, with customer, date or order number, quantity, price and cost. Three months are enough to start.'),
         ('Enter your costs', 'What an hour of work costs, how long it takes to prepare an order, what you pay the courier.'),
         ('Read the result', 'Customers sorted by loss, orders in red and advice for each one: minimum order, delivery charge, grouped deliveries.'),
         ('You decide', 'Try a rule, for example a charge below €60, and see how much it would have changed on your real sales.')],
    shot=('riepilogo', 840, 'The Semaforo summary, in Italian, with the margin on the goods, the costs and what is left.', 'The summary, with data from an invented company. The program is in Italian today.'),
    data_title='Your data', data_lead=None,
    data=[('In the analysis it stays on your computer', 'Semaforo opens in the browser and reads the file there. Your sales are not uploaded to the internet.'),
          ('In TiTechERP it stays with the ERP', 'Semaforo runs on the same server, in the European Union. Only people with the role chosen by the owner can open the figures.'),
          ('No monitoring of people', 'The picking minutes that come from Stokka WMS belong to the order, never to the person who prepared it. TiTech HR only sends an average department cost, and only if the owner wants it.'),
          ('If Semaforo stops, you keep selling', 'Without the light, orders are confirmed as usual.')],
    more_title='Guides to do the sums', more_lead='Even without Semaforo: formulas, examples and a free Excel template.',
    more=[('/en/semaforo/guide/', 'Guide to Semaforo', 'How it works, from Excel to the light on the order.'),
          ('/en/blog/cost-to-process-an-order/', 'What it costs to process an order', 'The four items to count and how to time the work.'),
          ('/en/blog/b2b-minimum-order-value-how-to-calculate/', 'B2B minimum order value', 'The formula, the table and a calculator.'),
          ('/en/blog/customer-profitability-excel-template/', 'Margin per customer in Excel', 'Five steps and the template to download.'),
          ('/en/blog/cost-to-serve-unprofitable-customers/', 'Customers who cost more than they bring', 'How to spot them and what to offer.'),
          ('/en/blog/free-delivery-threshold-wholesale/', 'Free delivery: from what amount', 'Threshold, charge or minimum order.'),
          ('/en/blog/warehouse-labour-cost-per-hour/', 'What an hour in the warehouse costs', 'From the salary to the real cost.')],
    faq_title='Frequently asked questions',
    faq=[('I use another ERP. Is it useful for me?', 'The analysis is: an Excel or CSV file of your sales is enough. The light inside the order is only in TiTechERP today.'),
         ("Can't I do it myself in Excel?", 'Yes, and it is a good way to start: there is a <a href="/en/blog/customer-profitability-excel-template/">free template</a>. Semaforo helps when costs change by item or weight, and when you want to know before confirming the order.'),
         ('Do I have to say no to small customers?', 'Hardly ever. A minimum quantity, a delivery charge or one delivery a week instead of three is usually enough. Semaforo tells you which of these will do.'),
         ("What if I don't know my costs?", 'You start from example values and correct them. The two that matter most are the courier cost, which is on the invoice, and the minutes to prepare an order, which you can time on ten orders.'),
         ('Are these the figures from my accounts?', 'No. Semaforo helps you decide on a single order: it leaves out rent, offices and taxes, and it does not replace your accounts or your accountant.'),
         ('Is it already in use?', 'It is ready and open to the first customers. That is why you find no customer stories yet: when there are some, they will be real.'),
         ('How long is the contract?', 'We agree it together in the proposal, which you receive in writing before you decide. To get one, <a href="/en/contact/?per=semaforo&amp;cosa=preventivo">write to us through the form</a>.')],
    end_title="Let's find out which orders cost you money", end_text='Tell us what you sell, how many orders you ship a month and which ERP you use. The analysis is free for the first three companies.',
    end_cta=('/en/contact/?per=semaforo&amp;cosa=info', 'Ask for the analysis'),
)

CSS = """<style>
.sem-name{display:flex;align-items:center;gap:12px;font-family:var(--font-1);font-size:26px;font-weight:700;letter-spacing:-.02em}
.sem-page .head__title{max-width:17ch;font-size:clamp(42px,7.2vw,112px)}
.sem-page .head__lead{max-width:58ch}
.sem-try{display:grid;gap:clamp(32px,5vw,72px)}
.sem-form{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 28px;align-content:start}
.sem-form .field{align-content:end}
.sem-form .field>span{color:var(--color-6);font-size:15px;line-height:1.3}
.sem-form .m-field{font-size:22px;font-variant-numeric:tabular-nums}
.sem-money{display:flex;align-items:baseline;gap:8px}
.sem-money b{font-weight:500;color:var(--color-6)}
.sem-answer{display:grid;grid-template-columns:auto minmax(0,1fr);gap:24px clamp(20px,2.6vw,36px);align-items:start}
.sem-lamp{display:grid;gap:9px;padding:11px;border-radius:14px;background:var(--color-1)}
.sem-lamp i{width:clamp(34px,3.4vw,46px);aspect-ratio:1;border-radius:50%;background:#2b3743;transition:background-color .25s}
.sem-lamp[data-lamp=red] i:nth-child(1){background:#f0453a}
.sem-lamp[data-lamp=yellow] i:nth-child(2){background:#ffc02e}
.sem-lamp[data-lamp=green] i:nth-child(3){background:#2fb36b}
.sem-says{display:grid;gap:12px;min-height:clamp(120px,11vw,156px);align-content:start}
.sem-says p{font-family:var(--font-1);font-size:clamp(26px,2.7vw,40px);font-weight:700;letter-spacing:-.03em;line-height:1.05;text-wrap:balance}
.sem-says ul{display:grid;gap:4px;padding:0;margin:0;list-style:none;font-size:17px;line-height:1.45}
.sem-sums{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) auto;margin:0;font-size:17px;font-variant-numeric:tabular-nums}
.sem-sums dt,.sem-sums dd{padding:9px 0;margin:0;border-top:1px solid var(--line-paper)}
.sem-sums dd{text-align:right;padding-left:20px}
.sem-sums .sum{font-weight:700;border-top:2px solid var(--color-1)}
.sem-figs{display:grid;gap:28px}
.sem-page .figure{margin:0}
.sem-page .figure figcaption{font-size:16px}
.sem-page .figure strong{color:var(--color-2)}
.sem-page .table td,.sem-page .table td:last-child{white-space:normal;color:var(--color-5);line-height:1.5}
.sem-page .table thead th{letter-spacing:0;text-transform:none;font-size:14px}
.sem-key{display:inline-block;width:14px;height:14px;margin-right:10px;border-radius:50%}
@media (min-width:900px){.sem-try{grid-template-columns:minmax(0,5fr) minmax(0,6fr)}.sem-figs{grid-template-columns:repeat(2,minmax(0,1fr))}.sem-two .table th:first-child{width:22%}.sem-two .table td{width:39%}}
@media (max-width:560px){.sem-page .head__title{max-width:none}}
@media (prefers-reduced-motion:reduce){.sem-lamp i{transition:none}}
</style>
<script src="/assets/js/semaforo.js?v=20261222" defer></script>
"""


def figure(f, sizes):
    name, height, alt, caption = f
    img = '/assets/img/semaforo/%s' % name
    return ('<figure class="figure"><img src="%s-1400.webp" srcset="%s-700.webp 700w, %s-1400.webp 1400w" sizes="%s" width="1400" height="%d" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>'
            % (img, img, img, sizes, height, esc(alt), caption))


def try_it(p):
    label, title, advice, rows, left = p['first']
    fields = '\n'.join(
        '      <label class="field"><span>%s</span><span class="sem-money"><input class="m-field" name="%s" value="%s" inputmode="%s" autocomplete="off" maxlength="12">%s</span></label>'
        % (esc(t), n, v, 'decimal' if unit else 'numeric', '<b aria-hidden="true">€</b>' if unit else '') for n, t, v, unit in p['fields'])
    sums = ''.join('<dt>%s</dt><dd>%s</dd>' % (esc(a), b) for a, b in rows) + '<dt class="sum">%s</dt><dd class="sum">%s</dd>' % (esc(left[0]), left[1])
    return '''  <div class="sem-try" data-semaforo>
    <form class="sem-form">
%s
    </form>
    <div class="sem-answer">
      <div class="sem-lamp" data-lamp="red" role="img" aria-label="%s"><i></i><i></i><i></i></div>
      <div class="sem-says" role="status"><p data-title>%s</p><ul data-advice>%s</ul></div>
      <dl class="sem-sums" data-sums>%s</dl>
    </div>
  </div>
  <p class="note">%s</p>''' % (fields, esc(label), esc(title), ''.join('<li>%s</li>' % esc(a) for a in advice), sums, p['try_note'])


def faq_list(p):
    return section('faq', p['faq_title'], '<div class="faq">\n' + '\n'.join(
        '  <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a)
        for q, a in p['faq']) + '\n</div>')


def cards(items):
    return '<div class="cards">%s</div>' % ''.join('<article class="card card--link"><h3 class="card__title"><a href="%s">%s</a></h3><p class="card__text">%s</p></article>' % (u, esc(t), esc(x)) for u, t, x in items)


def render(p, body, paths, about, css=CSS):
    """Writes one page: body inside the shell of the Stokka page. paths: the two addresses; about: JSON-LD nodes of this page."""
    lang, it = p['lang'], p['lang'] == 'it'
    src = open(os.path.join(ROOT, 'stokka' if it else 'en/stokka', 'index.html'), encoding='utf-8').read()
    head = src[:src.index('<script type="application/ld+json">')]
    nav = src[src.index('<body>'):src.index('<main id="main">')]
    foot = src[src.index('<footer id="footer"'):]
    url = SITE + paths[lang]
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(p['title']), head, flags=re.S)
    for k, v in (('name="description"', p['description']), ('property="og:title"', p['title']), ('property="og:description"', p['description'])):
        head = re.sub(r'(<meta %s content=")[^"]*(")' % k, lambda m: m.group(1) + esc(v) + m.group(2), head, count=1)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*"[^>]*>', '', head)
    head = head.replace('<link rel="icon" href="/favicon.ico"', ''.join(
        '<link rel="alternate" hreflang="%s" href="%s">\n' % (h, SITE + paths[k]) for h, k in (('it-IT', 'it'), ('en', 'en'), ('x-default', 'it'))) + '<link rel="icon" href="/favicon.ico"', 1)
    home, up = ('/', '/prodotti/') if it else ('/en/', '/en/products/')
    crumbs = (home, up, PATHS[lang], paths[lang])[:len(p['crumbs'])]
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'TiTech Digital', 'url': SITE + '/'},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(zip(p['crumbs'], crumbs))]},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'description': p['description'], 'inLanguage': 'it-IT' if it else 'en',
         'datePublished': DATE, 'dateModified': DATE, 'publisher': {'@id': SITE + '/#organization'}},
        *about,
        {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in p['faq']]},
    ]}
    ld = '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=2) + '\n</script>\n' + css + '</head>\n'
    trail = ''.join('<li><a href="%s">%s</a></li>' % (u, esc(n)) for n, u in zip(p['crumbs'][:-1], crumbs)) + '<li aria-current="page">%s</li>' % esc(p['crumbs'][-1])
    main = '''<main id="main">
  <div class="shell page stokka-page sem-page">
    <nav aria-label="%(crumbs_label)s"><ol class="crumbs">%(trail)s</ol></nav>

    <div class="head">
      <p class="sem-name">%(logo)sSemaforo</p>
      <h1 class="m-text-3 head__title">%(h1)s<span class="m-dot" aria-hidden="true"></span></h1>
      <p class="m-text-5 head__lead">%(lead)s</p>
      <div class="head__actions">
        <a class="m-btn" href="%(a1)s"><span>%(t1)s</span></a>
        <a class="m-link" href="%(a2)s"><span class="m-link__label">%(t2)s</span></a>
      </div>
    </div>

%(body)s

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">%(end_title)s<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">%(end_text)s</p>
        <div class="cta__actions"><a class="m-btn-2" href="%(ea)s"><span>%(et)s</span></a></div>
      </div>
    </section>
  </div>
</main>
''' % dict(crumbs_label=p['crumbs_label'], trail=trail, logo=LOGO, h1=esc(p['h1']), lead=esc(p['lead']),
           a1=p['cta1'][0], t1=esc(p['cta1'][1]), a2=p['cta2'][0], t2=esc(p['cta2'][1]), body=body,
           end_title=esc(p['end_title']), end_text=esc(p['end_text']), ea=p['end_cta'][0], et=esc(p['end_cta'][1]))
    other = paths['en' if it else 'it']
    nav = re.sub(r'(class="(?:nav|menu)__lang" href=")[^"]*(")', r'\g<1>%s\2' % other, nav)
    out = os.path.join(ROOT, paths[lang].strip('/'))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + ld + nav + main + foot)
    print('wrote', paths[lang])


def build(p):
    it = p['lang'] == 'it'
    lights = table(p['lights_cap'], p['lights_head'], p['lights_rows'])
    for (name, *_), colour in zip(p['lights_rows'], ('#2fb36b', '#ffc02e', '#f0453a')):
        lights = lights.replace('<th scope="row">%s' % name, '<th scope="row"><span class="sem-key" style="background:%s"></span>%s' % (colour, name))
    body = '\n\n'.join([
        section('prova' if it else 'try', p['try_title'], try_it(p), lead=p['try_lead']).replace('class="sect"', 'class="sect sect--paper"', 1),
        section('colori' if it else 'colours', p['lights_title'], lights, lead=p['lights_lead']),
        section('ordine' if it else 'order', p['in_title'], '<div class="sem-figs">%s</div>' % ''.join(figure(f, '(min-width: 900px) 48vw, 94vw') for f in p['figs']), lead=p['in_lead']),
        section('iniziare' if it else 'start', p['two_title'], '<div class="sem-two">%s</div>' % table(p['two_cap'], p['two_head'], p['two_rows']), lead=p['two_lead']),
        section('analisi' if it else 'analysis', p['how_title'], steps(p['how']), figure(p['shot'], '94vw'), lead=p['how_lead']),
        section('dati' if it else 'data', p['data_title'], checks(p['data']), lead=p['data_lead']),
        section('guide' if it else 'guides', p['more_title'], cards(p['more']), lead=p['more_lead']),
        faq_list(p),
    ])
    render(p, body, PATHS, [{'@type': 'SoftwareApplication', 'name': 'Semaforo', 'url': SITE + PATHS[p['lang']], 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Web', 'description': p['description'],
                             'publisher': {'@id': SITE + '/#organization'}}])


if __name__ == '__main__':
    if len(sys.argv) > 1:
        shutil.copy(sys.argv[1], os.path.join(ROOT, 'assets', 'js', 'semaforo.js'))
    build(IT)
    build(EN)
