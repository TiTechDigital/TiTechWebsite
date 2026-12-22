# -*- coding: utf-8 -*-
"""The public guide to Semaforo: /semaforo/guida/ (IT) and /en/semaforo/guide/ (EN). Shell and style from build_semaforo_page.py.

No prices here. Amounts are the example order of the Semaforo page; the company in the screenshots is invented.
Run: python tools/build_semaforo_guide.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_semaforo_page import CSS, SITE, faq_list, cards, figure, render  # noqa: E402
from stokka_page import checks, prose, section, steps, table  # noqa: E402

PATHS = {'it': '/semaforo/guida/', 'en': '/en/semaforo/guide/'}
WIDE = '(min-width: 1100px) 1000px, 94vw'

IT = dict(
    lang='it', title='Guida a Semaforo: come funziona, passo per passo',
    description="Come usare Semaforo: preparare il file Excel delle vendite, scrivere i costi, leggere i risultati e decidere cosa fare con ordini e clienti in perdita.",
    crumbs=('Home', 'Prodotti', 'Semaforo', 'Guida'), crumbs_label='Percorso',
    h1='Guida a Semaforo', lead="Per il titolare e per chi prende gli ordini. Dalla preparazione del file Excel alla luce dentro l'ordine, con cosa fare quando è rossa.",
    cta1=('#excel', "Inizia dal file Excel"), cta2=('/semaforo/#prova', 'Prova con un tuo ordine'),
    faq_title='Domande frequenti',
    faq=[("Il totale non torna con la contabilità. È un errore?", "No, se la differenza viene da affitto, uffici, tasse o spese generali: Semaforo non li conta. Se invece non torna il valore delle vendite, controlla le righe lasciate fuori."),
         ("Perché un ordine grande è in rosso?", "Di solito perché il prezzo è vicino al costo, o perché pesa molto. Nella pagina «Ordini» le colonne merce, lavoro e corriere mostrano quale costo pesa di più."),
         ("Perché manca un ordine?", "In TiTechERP di solito perché un articolo non ha un costo in magazzino: Semaforo lo dice e non inventa. Le vendite al banco e i clienti interni sono esclusi."),
         ("Posso togliere la domanda sugli ordini rossi?", "Sì, in «Impostazioni Semaforo». La luce resta."),
         ("Ogni quanto rifaccio l'analisi da Excel?", "Ogni tre mesi basta, o un mese dopo aver cambiato una regola.")],
    end_title="Facciamo insieme l'analisi", end_text="Dicci cosa vendi, quanti ordini spedisci al mese e quale gestionale usi. Per le prime tre aziende l'analisi è gratis.",
    end_cta=('/contatti/?per=semaforo&amp;cosa=info', "Chiedi l'analisi"),
)
EN = dict(
    lang='en', title='Guide to Semaforo: how it works, step by step',
    description='How to use Semaforo: prepare the Excel file of your sales, enter your costs, read the results and decide what to do with orders and customers that lose money.',
    crumbs=('Home', 'Products', 'Semaforo', 'Guide'), crumbs_label='Breadcrumb',
    h1='Guide to Semaforo', lead='For the owner and for whoever takes the orders. From preparing the Excel file to the light inside the order, and what to do when it is red.',
    cta1=('#excel', 'Start from the Excel file'), cta2=('/en/semaforo/#try', 'Try it with your own order'),
    faq_title='Frequently asked questions',
    faq=[('The total does not match my accounts. Is it a mistake?', 'No, if the difference comes from rent, offices, taxes or overheads: Semaforo does not count them. If the value of the sales does not match, check the rows that were left out.'),
         ('Why is a large order red?', 'Usually because the price is close to the cost, or because it is heavy. On the orders page the columns for goods, labour and courier show which cost weighs most.'),
         ('Why is an order missing?', 'In TiTechERP it is usually because an item has no cost in stock: Semaforo says so and does not make one up. Counter sales and internal customers are excluded.'),
         ('Can I turn off the question on red orders?', 'Yes, in the Semaforo settings. The light stays.'),
         ('How often should I redo the Excel analysis?', 'Every three months is enough, or a month after changing a rule.')],
    end_title="Let's do the analysis together", end_text='Tell us what you sell, how many orders you ship a month and which ERP you use. The analysis is free for the first three companies.',
    end_cta=('/en/contact/?per=semaforo&amp;cosa=info', 'Ask for the analysis'),
)

BODY = {
    'it': lambda: [
        section('conto', 'Come fa i conti', table('Un ordine da 60 euro con merce costata 48, valori in euro', ['Voce', 'Importo'],
                [('Guadagno sulla merce, quello che vede il gestionale', '+12,00'), ("Lavoro: 12 minuti a 20 euro l'ora", '−3,87'), ('Corriere', '−9,00'), ('Incasso dopo 30 giorni', '−0,39'), ('Resta', '<strong>−1,26</strong>')]),
                prose("Il gestionale segna un guadagno, ma l'ordine è in perdita. Semaforo lo mostra in rosso e dice cosa fare: arrivare almeno a 70 euro di merce, oppure far pagare 1,50 euro di trasporto.",
                      "Se il cliente paga il trasporto, quella cifra si aggiunge. Se rende la merce, si toglie il costo del reso. Affitto, uffici e tasse restano fuori: il conto risponde alla domanda «questo ordine mi conviene?» e non sostituisce il bilancio."),
                lead="Parte dal guadagno sulla merce e toglie quello che spendi per consegnarla e per aspettare i soldi."),
        section('excel', "L'analisi da un file Excel", steps([
                ('Esporta le vendite', "Gli ultimi tre mesi, in Excel (.xlsx) o CSV, con una riga per ogni articolo venduto. I vecchi file .xls e i PDF non vanno bene."),
                ('Apri il file in Semaforo', "Il file viene letto nel browser e resta sul tuo computer. Se non sai come prepararlo, premi «Scarica il modello» e copia i dati lì dentro."),
                ('Controlla le colonne', "Semaforo le riconosce dai titoli e ti chiede se sono giuste. Se una è sbagliata, la cambi dalla lista."),
                ('Premi «Fai i conti»', "Le righe dei totali vengono ignorate. Se qualcosa resta fuori, per esempio un articolo senza costo, lo leggi scritto."),
                ('Scrivi i tuoi costi', "I risultati si aggiornano subito."),
                ('Stampa il rapporto', "O salvalo in PDF, per rivederlo con chi segue le vendite.")]),
                figure(('colonne', H['colonne'], "Controllo delle colonne in Semaforo: per ogni dato si vede la colonna del file scelta e la prima riga di esempio.", "Il controllo delle colonne: sotto ogni scelta vedi la prima riga del tuo file."), WIDE),
                table('Cosa deve esserci nel file', ['Colonna', 'Serve?', 'A cosa serve'],
                      [('Cliente', 'Sì', 'Dire quali clienti rendono e quali no'), ("Numero d'ordine o data", 'Sì, almeno uno', 'Capire quali righe sono partite insieme'), ('Totale della riga, oppure prezzo e quantità', 'Sì', "Il valore dell'ordine"),
                       ('Costo della merce', 'Consigliata', 'Senza, scrivi un margine medio e il risultato è meno preciso'), ('Peso', "Se c'è", 'Applicare le tariffe del corriere'), ('Trasporto addebitato e costo del corriere', 'Se ci sono', 'Usare le cifre vere al posto delle stime'),
                       ('Giorni o data di pagamento', 'Se ci sono', "Contare l'attesa dei soldi"), ('Tipo di documento', "Se c'è", 'Riconoscere le note di credito come resi')]),
                lead='Funziona con qualsiasi gestionale che esporta le vendite.'),
        section('costi', 'I tuoi costi', table('I costi da scrivere e dove trovarli', ['Costo', 'Valore di partenza', 'Dove trovi il tuo'],
                [('Corriere, a spedizione', '9 euro', 'Fattura del corriere: totale diviso spedizioni, oppure le tariffe per peso'), ('Tempo per ordine', '8 minuti', 'Si misura con un orologio su dieci ordini'), ('Tempo per ogni articolo diverso', '1,5 minuti', 'Come sopra'),
                 ('Tempo per ogni pezzo', '0,1 minuti', 'Come sopra'), ("Un'ora di lavoro", '20 euro', "Costo aziendale diviso ore lavorate: vedi <a href=\"/blog/costo-orario-magazziniere-come-calcolarlo/\">come si calcola</a>"), ('Un reso', '15 euro', 'Ritiro del corriere più il tempo per controllare e rimettere a posto'),
                 ('Denaro', "8% l'anno", "Il tasso del fido o dell'anticipo fatture"), ('Giorni di pagamento', '30', 'Quelli medi dei tuoi clienti, se il file non li ha')]),
                prose("I valori di partenza sono un esempio, non una media di mercato. Finché non scrivi i tuoi, leggi i risultati come un'indicazione."),
                lead='Due contano più degli altri: il corriere e i minuti per preparare un ordine. Inizia da questi.'),
        section('risultati', 'Leggere i risultati', figure(('riepilogo', 840, "Riepilogo di Semaforo con il guadagno sulla merce, i costi e quanto resta.", 'Il riepilogo. Azienda e clienti sono inventati.'), WIDE),
                table('Le pagine di Semaforo', ['Pagina', 'Cosa ci trovi'],
                      [('Riepilogo', 'Quanto resta del guadagno sulla merce, i clienti che costano più di quanto rendono e da dove iniziare'), ('Clienti', 'Ordini, valore medio, quanto resta e ordine minimo consigliato per ognuno'), ('Ordini', 'Ogni ordine con il suo colore. Puoi mettere prima quelli che perdono di più'),
                       ('Prova un ordine', 'Scrivi un ordine non ancora fatto e vedi il colore'), ('I tuoi costi', 'I valori usati nei conti')]),
                prose("Nel riepilogo puoi provare una regola: «E se facessi pagare il trasporto sugli ordini piccoli?». Scegli soglia e importo, e vedi quanto sarebbe cambiato sulle vendite già fatte. È un calcolo sul passato: non può dire come reagiranno i clienti."),
                lead='Parti dal riepilogo: la prima riga dice quanti ordini sono in perdita e quanto ti sono costati.'),
        section('erp', 'Semaforo dentro TiTechERP', table('Chi vede cosa', ['Chi', 'Cosa vede'],
                [('Chi vende', "Il colore e il consiglio. Mai i costi o i margini"), ('Il titolare, o chi ha il suo permesso', 'Anche la cifra, e il riepilogo di clienti e ordini')]),
                checks([('Verde', "L'ordine lascia un guadagno: si accetta."), ('Giallo', 'Resta meno del 5% del valore: si accetta e, se si può, si propone una quantità più alta. La soglia si cambia.'),
                        ('Rosso', "Tolti i costi si perde: si legge il consiglio e se ne parla con il cliente. Alla conferma il programma chiede «Vuoi accettarlo lo stesso?»."),
                        ('Più preciso con gli altri programmi', '<a href="/stokka/">Stokka WMS</a> manda i minuti veri di preparazione, <a href="https://hr.titechdigital.it/">TiTech HR</a> il costo medio del reparto, solo se il titolare vuole.')]),
                prose("Per accenderlo apri «Impostazioni Semaforo», scegli l'azienda, attiva e premi «Prova il collegamento». L'indirizzo e la chiave li prepariamo noi. Poi scrivi i tuoi costi: da quel momento le novità arrivano ogni ora."),
                lead="La luce compare su preventivi e ordini di vendita mentre li scrivi."),
        section('rosso', 'Cosa fare con un cliente in rosso', prose("Utensili Landi, un cliente inventato, fa 56 ordini in tre mesi, 63 euro in media. Il gestionale segna un guadagno, Semaforo segna −57 euro. Con la stessa merce in una consegna a settimana, cioè 13 consegne invece di 56, resterebbero 349 euro."),
                figure(('cliente', H['cliente'], "Pagina di un cliente in Semaforo, con quanto resta oggi e quanto resterebbe con meno consegne.", 'La stessa merce in meno consegne. Dati inventati.'), WIDE),
                steps([('Raggruppa le consegne', '«Ti consegno tutto il martedì, allo stesso prezzo».'), ('Metti un ordine minimo', 'Nella pagina del cliente trovi la cifra consigliata: qui è 70 euro.'),
                       ('Chiedi un contributo di trasporto', 'Solo sotto quella cifra.'), ('Rivedi il prezzo', 'Quando aumentare la quantità non basta.')]),
                prose("Prima di cambiare le regole per tutti, prova con due o tre clienti per un mese e confronta i risultati. Altri consigli in <a href=\"/blog/cost-to-serve-clienti-in-perdita/\">i clienti che costano più di quanto rendono</a>."),
                lead='Raramente è un cliente da lasciare. Di solito compra bene, ma troppo spesso e troppo poco per volta.'),
        section('dati', 'I tuoi dati', checks([('Analisi da Excel', "Il file viene letto dal browser e non viene caricato su internet. «Cambia file» toglie quello aperto."), ('In TiTechERP', "Semaforo gira sullo stesso server del gestionale, nell'Unione europea."),
                ('Le persone', "I tempi di preparazione appartengono all'ordine, mai a chi l'ha preparato. Semaforo non mostra stipendi."), ('Se si ferma', 'Gli ordini si confermano come sempre, senza la luce.')])),
        faq_list(IT),
        section('leggi', 'Per approfondire', cards([('/blog/quanto-costa-evadere-un-ordine/', 'Quanto costa evadere un ordine', 'Le voci, i minuti e un esempio.'), ('/blog/ordine-minimo-b2b-come-calcolarlo/', 'Ordine minimo B2B', 'Formula, tabella e calcolatore.'),
                ('/blog/margine-per-cliente-excel-modello/', 'Margine per cliente in Excel', 'Con il modello gratuito.')])),
    ],
    'en': lambda: [
        section('sums', 'How it does the sums', table('A 60 euro order with goods that cost 48, in euros', ['Item', 'Amount'],
                [('Margin on the goods, what the ERP shows', '+12.00'), ('Labour: 12 minutes at 20 euros an hour', '−3.87'), ('Courier', '−9.00'), ('Paid after 30 days', '−0.39'), ('What is left', '<strong>−1.26</strong>')]),
                prose('The ERP shows a profit, but the order loses money. Semaforo shows it in red and says what to do: reach at least 70 euros of goods, or charge 1.50 euros for delivery.',
                      'If the customer pays for delivery, that amount is added. If they return the goods, the cost of the return is taken away. Rent, offices and taxes are left out: the sums answer "is this order worth it?" and do not replace your accounts.'),
                lead='It starts from the margin on the goods and takes away what you spend to deliver them and to wait for the money.'),
        section('excel', 'The analysis from an Excel file', steps([
                ('Export your sales', 'The last three months, in Excel (.xlsx) or CSV, with one row for every item sold. Old .xls files and PDFs do not work.'),
                ('Open the file in Semaforo', 'The file is read in the browser and stays on your computer. If you are not sure how to prepare it, download the template and copy your data into it.'),
                ('Check the columns', 'Semaforo recognises them from the headings and asks you if they are right. If one is wrong, you change it from the list.'),
                ('Run the sums', 'Total rows are ignored. If something is left out, for example an item without a cost, it says so.'),
                ('Enter your costs', 'The results update at once.'), ('Print the report', 'Or save it as a PDF, to go through it with whoever handles sales.')]),
                figure(('colonne', H['colonne'], 'The column check in Semaforo, in Italian: for each piece of data you see the chosen column and the first example row.', 'The column check: under each choice you see the first row of your file. The program is in Italian today.'), WIDE),
                table('What the file needs', ['Column', 'Needed?', 'What it is for'],
                      [('Customer', 'Yes', 'To tell which customers pay off and which do not'), ('Order number or date', 'Yes, at least one', 'To know which rows left together'), ('Line total, or price and quantity', 'Yes', 'The value of the order'),
                       ('Cost of the goods', 'Recommended', 'Without it you enter an average margin and the result is less precise'), ('Weight', 'If you have it', 'To apply the courier rates'), ('Delivery charged and courier cost', 'If you have them', 'To use real figures instead of estimates'),
                       ('Payment days or date', 'If you have them', 'To count the wait for the money'), ('Document type', 'If you have it', 'To recognise credit notes as returns')]),
                lead='It works with any ERP that exports sales.'),
        section('costs', 'Your costs', table('The costs to enter and where to find them', ['Cost', 'Starting value', 'Where to find yours'],
                [('Courier, per shipment', '9 euros', 'Courier invoice: total divided by shipments, or the rates by weight'), ('Time per order', '8 minutes', 'Time ten orders with a watch'), ('Time per different item', '1.5 minutes', 'As above'),
                 ('Time per piece', '0.1 minutes', 'As above'), ('An hour of work', '20 euros', 'Company cost divided by hours worked: see <a href="/en/blog/warehouse-labour-cost-per-hour/">how to work it out</a>'), ('A return', '15 euros', 'Collection plus the time to check and put away'),
                 ('Money', '8% a year', 'The rate of your overdraft or invoice advance'), ('Days to be paid', '30', "Your customers' average, if the file does not have them")]),
                prose('The starting values are an example, not a market average. Until you enter your own, read the results as an indication.'),
                lead='Two matter more than the others: the courier and the minutes to prepare an order. Start from these.'),
        section('results', 'Reading the results', figure(('riepilogo', 840, 'The Semaforo summary, in Italian, with the margin on the goods, the costs and what is left.', 'The summary. The company and its customers are invented.'), WIDE),
                table('The pages of Semaforo', ['Page', 'What you find'],
                      [('Summary (Riepilogo)', 'What is left of the margin on the goods, the customers who cost more than they bring and where to start'), ('Customers (Clienti)', 'Orders, average value, what is left and suggested minimum order for each one'), ('Orders (Ordini)', 'Every order with its colour. You can put the ones that lose most first'),
                       ('Try an order (Prova un ordine)', 'Enter an order not yet made and see the colour'), ('Your costs (I tuoi costi)', 'The values used in the sums')]),
                prose('In the summary you can test a rule: what if you charged for delivery on small orders? Choose threshold and amount, and see how much it would have changed on past sales. It is a calculation on the past: it cannot tell how customers will react.'),
                lead='Start from the summary: the first line says how many orders lose money and how much they cost you.'),
        section('erp', 'Semaforo inside TiTechERP', table('Who sees what', ['Who', 'What they see'],
                [('The salesperson', 'The colour and the advice. Never costs or margins'), ('The owner, or whoever has their permission', 'The amount too, and the summary of customers and orders')]),
                checks([('Green', 'The order leaves a profit: accept it.'), ('Yellow', 'Less than 5% of the value is left: accept it and, if you can, suggest a larger quantity. You can change the threshold.'),
                        ('Red', 'Once the costs are taken away you lose money: read the advice and talk to the customer. On confirmation the program asks whether to accept it anyway.'),
                        ('More precise with the other programs', '<a href="/en/stokka/">Stokka WMS</a> sends the real picking minutes, <a href="https://hr.titechdigital.it/en/">TiTech HR</a> the average department cost, only if the owner wants it.')]),
                prose('To turn it on, open the Semaforo settings, choose the company, switch it on and test the connection. We prepare the address and the key. Then enter your costs: from that moment news arrives every hour.'),
                lead='The light appears on quotations and sales orders while you write them.'),
        section('red', 'What to do with a customer in the red', prose('Utensili Landi, an invented customer, places 56 orders in three months, 63 euros on average. The ERP shows a profit, Semaforo shows −57 euros. With the same goods in one delivery a week, 13 deliveries instead of 56, 349 euros would be left.'),
                figure(('cliente', H['cliente'], 'A customer page in Semaforo, in Italian, with what is left today and what would be left with fewer deliveries.', 'The same goods in fewer deliveries. Invented data.'), WIDE),
                steps([('Group the deliveries', '"I deliver everything on Tuesday, at the same price."'), ('Set a minimum order', "The customer's page shows the suggested amount: here it is 70 euros."),
                       ('Ask for a delivery charge', 'Only below that amount.'), ('Review the price', 'When a larger quantity is not enough.')]),
                prose('Before changing the rules for everyone, try with two or three customers for a month and compare the results. More advice in <a href="/en/blog/cost-to-serve-unprofitable-customers/">customers who cost more than they bring</a>.'),
                lead='It is rarely a customer to drop. They usually buy well, but too often and too little at a time.'),
        section('data', 'Your data', checks([('Analysis from Excel', 'The file is read by the browser and is not uploaded to the internet.'), ('In TiTechERP', 'Semaforo runs on the same server as the ERP, in the European Union.'),
                ('People', 'Picking times belong to the order, never to the person who prepared it. Semaforo does not show salaries.'), ('If it stops', 'Orders are confirmed as usual, without the light.')])),
        faq_list(EN),
        section('read', 'Read more', cards([('/en/blog/cost-to-process-an-order/', 'What it costs to process an order', 'The items, the minutes and an example.'), ('/en/blog/b2b-minimum-order-value-how-to-calculate/', 'B2B minimum order value', 'Formula, table and calculator.'),
                ('/en/blog/customer-profitability-excel-template/', 'Margin per customer in Excel', 'With the free template.')])),
    ],
}
# heights of the 1400 px screenshots made for this guide
H = {'colonne': 1050, 'cliente': 840}

if __name__ == '__main__':
    css = CSS[:CSS.index('<script')].replace('.sem-page .head__title{max-width:17ch;font-size:clamp(42px,7.2vw,112px)}', '')
    for p in (IT, EN):
        url = SITE + PATHS[p['lang']]
        render(p, '\n\n'.join(BODY[p['lang']]()), PATHS, [{'@type': 'TechArticle', '@id': url + '#article', 'headline': p['title'], 'description': p['description'], 'url': url,
               'mainEntityOfPage': {'@id': url + '#webpage'}, 'author': {'@id': SITE + '/#organization'}, 'publisher': {'@id': SITE + '/#organization'}}], css)
