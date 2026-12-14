# -*- coding: utf-8 -*-
"""Frequently-asked-question blocks for pages that had none (answers taken from each page's own text).
Applied to the built pages by tools/apply_faq.py (idempotent, also run in the daily workflow).
Keys are page folders; values are (question, answer) pairs. Italian pages first, then their English twins."""

IT = {
 'blog/automazione-ai-pmi-5-processi': [
  ("Da quale processo conviene partire con l'AI in una PMI?", "Da un processo ripetitivo che puoi osservare, misurare e correggere, non dal modello più innovativo. I cinque candidati migliori sono preventivi, fatture, email in ingresso, assistenza e report."),
  ("Quanto dura un progetto pilota di automazione?", "L'articolo propone un pilota in quattro settimane, con un perimetro stretto e un criterio di stop. Si parte da una settimana di mappa del processo e di misura di partenza (volume, tempo per caso, errori)."),
  ("Quali processi è meglio non automatizzare?", "Le decisioni sulle persone (assunzioni, valutazioni, licenziamenti) e altri casi in cui l'AI può assistere ma non decidere, come l'accesso a credito, assicurazioni e servizi. Il controllo umano resta il punto che rende accettabile l'automazione.")],
 'blog/case-study-sartoria-novara': [
  ("Che lavoro ha fatto TiTech Digital per la sartoria?", "Ha progettato il sito e la SEO locale: un'unica sede dichiarata ovunque (indirizzo, CAP, orari coerenti), prezzi pubblici, pagine separate per servizi, listino e contatti, e una SEO tecnica con title e description dedicati, canonical e dati strutturati."),
  ("I risultati citati nel case study sono verificati?", "Non tutti. L'articolo li divide in tre livelli: ciò che si può controllare sul sito, ciò che dichiara il titolare (prima posizione su nove ricerche locali, citazioni in ChatGPT, Claude e AI Overviews, circa 3.000 visite al mese) e ciò che ancora non è stato misurato."),
  ("Perché per una sartoria conta la ricerca locale?", "Chi ha un orlo da fare o una cerniera da sostituire cerca vicino a sé e sceglie tra i primi risultati. Prezzi chiari e orari visibili riducono la distanza tra la ricerca e la telefonata.")],
 'blog/e-commerce-b2b-quando-conviene': [
  ("Quando conviene un e-commerce B2B?", "Quando gli ordini si ripetono, il catalogo è abbastanza stabile da essere ordinato in autonomia e il costo di gestire gli ordini a mano supera quello di digitalizzarli."),
  ("Quando un portale B2B non conviene?", "Con pochi clienti e pochi ordini, o quando ogni vendita è un progetto: in quel caso serve un catalogo con richiesta di preventivo o un configuratore, non un carrello."),
  ("Qual è la parte più difficile di un portale B2B?", "Il dato, non il frontend: catalogo, listini, disponibilità e integrazione con gestionale e magazzino. Senza integrazione qualcuno deve ricopiare gli ordini nel gestionale.")],
 'blog/manutenzione-sito-web': [
  ("Cosa include la manutenzione di un sito web?", "Aggiornamenti di CMS, plugin e librerie provati in un ambiente di prova prima del sito live, backup, sicurezza, monitoraggio, contenuti e piccole correzioni."),
  ("Cosa succede se non si fa manutenzione?", "Il sito si degrada lentamente: pagine più lente, moduli rotti, posizioni che scendono. Plugin, librerie e certificati scadono, e il danno si vede dopo mesi, quando il traffico è già calato."),
  ("Quanto costa la manutenzione?", "L'articolo non pubblica cifre: il costo dipende dal sito, per esempio dalla complessità (plugin, integrazioni, personalizzazioni) e dal traffico. Cosa è incluso va concordato prima del lancio.")],
 'blog/shopify-vs-sito-su-misura': [
  ("Meglio Shopify o un sito su misura?", "Dipende da come vendi. Shopify è la scelta giusta per un catalogo standard, un team piccolo e un lancio rapido; il su misura vince quando prezzi, configurazioni, integrazioni e flussi non standard non entrano in un tema."),
  ("Esiste una via di mezzo?", "Sì, un modello ibrido: Shopify come motore di vendita e un'applicazione su misura per ciò che la piattaforma non fa. Funziona solo se i due sistemi si parlano."),
  ("Come si confrontano davvero i costi?", "Sul costo totale, non sul canone: abbonamento, tema, app, sviluppo, migrazione, commissioni di pagamento e manutenzione. Nella migrazione vanno mappate le URL per non perdere la SEO.")],
 'servizi/automazioni-ai': [
  ("Da dove si parte con un'automazione?", "Da un passaggio manuale che qualcuno ripete ogni giorno, non dall'intelligenza artificiale. Si lavora su un processo alla volta, misurato in ore risparmiate, e si collauda su 20 casi reali prima di estenderlo."),
  ("I dati dell'azienda servono ad addestrare modelli di terzi?", "No: la pagina indica zero dati aziendali usati per addestrare modelli di terzi."),
  ("Chi controlla i casi dubbi?", "Una persona. Nei documenti i casi incerti finiscono in una coda di controllo, i preventivi arrivano come bozza da rivedere e inviare, e nell'assistenza le richieste fuori copione passano subito a un operatore.")],
 'servizi/e-commerce': [
  ("Quanto tempo serve per realizzare un e-commerce?", "Da 6 a 12 settimane, con catalogo e testi già pronti. Il preventivo scritto arriva in 5 giorni lavorativi e sono inclusi due giri di revisione."),
  ("Quando un e-commerce non conviene?", "Quando il margine sul prodotto non regge il costo di acquisizione, spedizione e reso, con volumi piccoli. In quel caso è meglio un catalogo con richiesta di preventivo che un carrello che nessuno completa."),
  ("Cosa comprende un e-commerce?", "Non è un sito con il carrello: è un piccolo sistema operativo fatto di catalogo, prezzi, magazzino, pagamenti, spedizioni, resi e assistenza. Se una parte è fragile, il negozio perde ordini in silenzio.")],
 'servizi/seo': [
  ("Promettete la prima posizione su Google?", "No. Nessuna garanzia di posizione: nessuno controlla l'algoritmo. Non compriamo link e non pubblichiamo decine di articoli generici al mese."),
  ("Come lavorate sulla SEO?", "Su quattro fronti, in quest'ordine: tecnica, architettura, contenuti, misurazione. Una pagina per ogni intento di ricerca, senza cloni locali."),
  ("Quanto tempo richiede la SEO?", "Tempo: non è un interruttore. Una pagina che non porta nulla si valuta dopo sei mesi prima di chiuderla, e non c'è alcun contratto che impedisca al cliente di portare altrove il lavoro fatto.")],
 'servizi/siti-web': [
  ("Quanto tempo serve per un sito aziendale?", "Da 4 a 8 settimane per un sito completo. Il preventivo scritto arriva in 5 giorni lavorativi e dopo la messa online ci sono 30 giorni di assistenza."),
  ("Quando conviene rifare il sito?", "Quando il problema è strutturale, non estetico: il sito non porta richieste, non si può aggiornare, è lento o invisibile su Google, oppure il brand è cambiato."),
  ("In che ordine si lavora a un sito?", "Prima architettura e testi, poi design e accessibilità: i contenuti si definiscono prima del design, così il layout nasce dal messaggio e non il contrario.")],
 'servizi/software-su-misura': [
  ("Quando conviene un software su misura?", "Quando il processo è già stabile e il problema è lo strumento: il foglio di calcolo non basta più, il gestionale richiede troppi passaggi fuori, il portale del fornitore non si adatta, oppure il modo di lavorare è un vantaggio competitivo."),
  ("Quanto tempo richiede?", "Mesi, non settimane: un software si costruisce a fasi. Il preventivo arriva in 5 giorni dopo la mappatura e dopo la consegna ci sono 30 giorni di assistenza."),
  ("Da dove si parte?", "Non dal codice: dal passaggio che oggi vive su un foglio di calcolo e da chi lo compila ogni giorno.")],
 'settori/artigianato': [
  ("Cosa cerca chi compra da un artigiano?", "Vuole sapere chi ha fatto l'oggetto, come è fatto, quanto costa e quando arriva, e se può chiedere una variante come una misura, un colore o un'incisione."),
  ("Cosa mettere nel sito di un laboratorio?", "Foto reali del laboratorio e delle fasi di lavoro, misure, materiali, finiture e tempi scritti in modo leggibile, e un modo chiaro per chiedere una variante o un preventivo su misura."),
  ("Perché mostrare il processo di lavoro?", "Perché chi compra un oggetto fatto a mano compra anche la persona che lo ha fatto: un sito che mostra il banco, le mani e il processo vende più di un catalogo di foto su fondo bianco.")],
 'settori/professionisti': [
  ("Cosa valuta un cliente prima di chiamare un professionista?", "Tre domande implicite: ti occupi di casi come il mio? sei abbastanza esperto per gestirlo? quanto mi costerà questa prima conversazione? Un sito che risponde a queste tre riceve meno telefonate, ma migliori."),
  ("Come scrivere cosa fa lo studio?", "Con precisione. «Ci occupiamo di diritto societario» non aiuta; «assistiamo società di persone nella revisione dei contratti di fornitura» dice al visitatore in pochi secondi se è nel posto giusto."),
  ("Ci sono regole da rispettare nella comunicazione?", "Sì: molte professioni hanno regole proprie, per esempio limiti alla pubblicità comparativa o l'obbligo di indicare numero di iscrizione all'albo e sede. Prima di scrivere i testi si verifica cosa consente il codice deontologico.")],
 'settori/ristorazione': [
  ("Serve il sito se il ristorante è già su Google Maps?", "Sì, ma fa un lavoro diverso: la scheda Google Business Profile porta più contatti, mentre il sito tiene ciò che sulla scheda non ci sta, come il menu completo con i prezzi, le chiusure per ferie, la sala privata, il parcheggio e le indicazioni."),
  ("Quali informazioni mancano più spesso?", "Il menu con i prezzi, aggiornato (un PDF vecchio di due anni è peggio di nessun menu), gli allergeni e le alternative dichiarati in modo leggibile, e gli orari veri, chiusure comprese."),
  ("Cosa rischia un locale con gli orari sbagliati?", "Un cliente davanti a una porta chiusa: la pagina segnala locali con un bel sito ma una scheda Google con orari sbagliati.")],
 'stokka': [
  ("Che cos'è Stokka WMS?", "È il gestionale di magazzino cloud di TiTech Digital. Aiuta centri di distribuzione, operatori logistici e magazzini di produzione a seguire la merce dal ricevimento alla spedizione."),
  ("Cosa gestisce Stokka?", "Scorte e ubicazioni, ricevimento e stoccaggio, picking, imballaggio e spedizione, lotti e numeri di serie, resi e inventari ciclici."),
  ("Che garanzie di sicurezza ha?", "Sul registro della Cloud Security Alliance è pubblicata l'autovalutazione STAR Level 1 di Stokka (questionario CAIQ v4.1.0) insieme alla voce STAR Level 2 Attestation.")],
 'stokka/prova-stokka-live': [
  ("Che cosa è la prova dal vivo?", "Sei flussi di magazzino registrati mentre li esegue il test automatico che usiamo per verificare Stokka. Video, passaggi e codice sono gli stessi: niente montaggi."),
  ("Quali flussi si vedono?", "Inventario ciclico, resi (RMA), stoccaggio, prelievo, spostamento e ricevimento, da desktop e da palmare."),
  ("Posso provare Stokka da solo?", "Sì, la pagina rimanda a una demo da provare direttamente.")],
 'come-lavoriamo': [
  ("Come si forma un preventivo?", "Tre fattori spostano il numero più di tutti: quante pagine servono davvero, quanto è complesso il contenuto e quante integrazioni ci sono con sistemi già in uso. Il quarto fattore è il tempo: se la scadenza è urgente lo diciamo subito, con la differenza di prezzo in chiaro."),
  ("Fate preventivi a stima, senza aver visto nulla?", "No. Prima di scrivere numeri vogliamo capire cosa esiste già, cosa deve restare e cosa può cambiare."),
  ("Cosa è compreso sempre?", "Il codice e i contenuti sono tuoi (repository, dominio e pannelli restano intestati a te, senza vincoli tecnici per andare altrove) e due giri di revisione con commenti raccolti insieme.")],
 '': [
  ("Di cosa si occupa TiTech Digital?", "È un'agenzia web e software house di Novara: progetta e sviluppa siti web, e-commerce e software su misura per aziende in tutta Italia, dalla presenza online ai processi interni."),
  ("Avete prodotti propri?", "Sì: Stokka WMS, un software di magazzino in cloud, e TiTechERP, un gestionale. Sono sviluppati da TiTech Digital."),
  ("Come posso contattarvi?", "Dalla pagina Contatti o scrivendo a info@titechdigital.it: rispondiamo con una prima valutazione, senza impegno.")],
}

EN = {
 'en/blog/ai-automation-smes-5-processes': [
  ("Which process should a small business start with when adopting AI?", "A repetitive one that you can observe, measure and correct, not the most innovative model. The five best candidates are quotes, invoices, incoming email, support and reports."),
  ("How long does an automation pilot take?", "The article proposes a four-week pilot with a tight scope and a stop criterion. It starts with a week of mapping the process and measuring a baseline (volume, time per case, errors)."),
  ("Which processes are better left unautomated?", "Decisions about people (hiring, appraisals, dismissals) and other cases where AI can assist but not decide, such as access to credit, insurance and services. Human control is what makes automation acceptable.")],
 'en/blog/b2b-ecommerce-when-it-pays-off': [
  ("When does B2B e-commerce pay off?", "When orders repeat, the catalogue is stable enough to be ordered from independently, and handling orders by hand costs more than digitising them."),
  ("When does a B2B portal not pay off?", "With few customers and few orders, or when every sale is a project: then you need a catalogue with a quote request or a configurator, not a shopping cart."),
  ("What is the hardest part of a B2B portal?", "The data, not the front end: catalogue, price lists, availability and integration with the ERP and warehouse. Without integration someone has to retype orders into the ERP.")],
 'en/blog/shopify-vs-custom-website': [
  ("Shopify or a custom website?", "It depends on how you sell. Shopify is right for a standard catalogue, a small team and a fast launch; custom wins when prices, configurations, integrations and non-standard flows do not fit a theme."),
  ("Is there a middle way?", "Yes, a hybrid: Shopify as the sales engine and a custom application for what the platform does not do. It only works if the two systems talk to each other."),
  ("How should costs really be compared?", "On total cost, not the fee: subscription, theme, apps, development, migration, payment commissions and maintenance. In a migration the URLs must be mapped so SEO is not lost.")],
 'en/blog/website-maintenance': [
  ("What does website maintenance include?", "CMS, plugin and library updates tested in a staging environment before the live site, backups, security, monitoring, content and small fixes."),
  ("What happens without maintenance?", "The site degrades slowly: slower pages, broken forms, falling rankings. Plugins, libraries and certificates expire, and the damage shows months later, when traffic has already dropped."),
  ("How much does maintenance cost?", "The article does not publish figures: the cost depends on the site, for example its complexity (plugins, integrations, customisations) and traffic. What is included should be agreed before launch.")],
 'en/services/ai-automation': [
  ("Where do you start with automation?", "From a manual step someone repeats every day, not from artificial intelligence. We work on one process at a time, measured in hours saved, and test it on 20 real cases before extending it."),
  ("Is company data used to train third-party models?", "No: the page states zero company data used to train third-party models."),
  ("Who checks the doubtful cases?", "A person. In documents, uncertain cases go to a review queue; quotes arrive as drafts to review and send; in support, requests outside the script go straight to an operator.")],
 'en/services/ecommerce': [
  ("How long does an e-commerce project take?", "From 6 to 12 weeks with the catalogue and texts ready. The written quote comes within 5 working days and two rounds of revisions are included."),
  ("When is e-commerce not worth it?", "When the margin on the product does not cover acquisition, shipping and return costs, with small volumes. A catalogue with a quote request is then better than a cart nobody completes."),
  ("What does an e-commerce project cover?", "It is not a website with a cart: it is a small operating system made of catalogue, prices, stock, payments, shipping, returns and support. If one part is fragile, the shop loses orders silently.")],
 'en/services/seo': [
  ("Do you promise a first-place ranking on Google?", "No. There is no guarantee of position: nobody controls the algorithm. We do not buy links and we do not publish dozens of generic articles a month."),
  ("How do you work on SEO?", "On four fronts, in this order: technical, architecture, content, measurement. One page for each search intent, no local clones."),
  ("How long does SEO take?", "Time: it is not a switch. A page that brings nothing is evaluated after six months before it is closed, and there is no contract that stops the client from taking the work elsewhere.")],
 'en/services/website-design': [
  ("How long does a business website take?", "From 4 to 8 weeks for a complete site. The written quote arrives within 5 working days and there are 30 days of support after launch."),
  ("When is it right to rebuild the website?", "When the problem is structural, not cosmetic: the site brings no enquiries, cannot be updated, is slow or invisible on Google, or the brand has changed."),
  ("In what order do you work on a site?", "First architecture and copy, then design and accessibility: content is defined before design, so the layout comes from the message and not the other way round.")],
 'en/services/custom-software': [
  ("When does custom software make sense?", "When the process is already stable and the problem is the tool: the spreadsheet is no longer enough, the ERP needs too many steps outside it, the supplier portal does not fit, or the way you work is a competitive advantage."),
  ("How long does it take?", "Months, not weeks: software is built in phases. The quote arrives within 5 days of the mapping and there are 30 days of support after delivery."),
  ("Where do you start?", "Not from code: from the step that today lives in a spreadsheet and from the person who fills it in every day.")],
 'en/industries/craft-manufacturing': [
  ("What do people look for when buying from a craftsperson?", "They want to know who made the object, how it is made, how much it costs and when it arrives, and whether they can ask for a variant such as a different size, colour or engraving."),
  ("What should a workshop website show?", "Real photos of the workshop and the stages of work, sizes, materials, finishes and lead times written clearly, and a clear way to ask for a variant or a made-to-measure quote."),
  ("Why show the working process?", "Because people buying a handmade object are also buying the person who made it: a site that shows the bench, the hands and the process sells more than a catalogue of photos on a white background.")],
 'en/industries/professional-services': [
  ("What does a client assess before calling a professional?", "Three unspoken questions: do you handle cases like mine? are you experienced enough? how much will this first conversation cost me? A site that answers these three gets fewer calls, but better ones."),
  ("How should a firm describe what it does?", "Precisely. \"We deal with company law\" helps nobody; \"we assist partnerships in reviewing supply contracts\" tells the visitor in seconds whether they are in the right place."),
  ("Are there communication rules to respect?", "Yes: many professions have their own rules, for example limits on comparative advertising or the duty to state the professional register number and office. Before writing the text we check what the code of conduct allows.")],
 'en/industries/restaurants': [
  ("Does a restaurant need a website if it is already on Google Maps?", "Yes, but it does a different job: the Google Business Profile listing brings the most contacts, while the site holds what does not fit on the listing, such as the full menu with prices, holiday closures, the private room, parking and directions."),
  ("Which information is most often missing?", "The menu with up-to-date prices (a two-year-old PDF is worse than no menu), allergens and alternatives declared legibly, and true opening hours, closures included."),
  ("What does a venue risk with wrong opening hours?", "A customer standing in front of a closed door: the page points to venues with a beautiful site but a Google listing with wrong hours.")],
 'en/stokka': [
  ("What is Stokka WMS?", "It is TiTech Digital's cloud warehouse management system. It helps distribution centres, logistics operators and manufacturing warehouses follow goods from receiving to shipping."),
  ("What does Stokka manage?", "Stock and locations, receiving and putaway, picking, packing and shipping, lots and serial numbers, returns and cycle counts."),
  ("What security assurance does it have?", "The Cloud Security Alliance registry publishes Stokka's STAR Level 1 self-assessment (CAIQ v4.1.0 questionnaire) together with the STAR Level 2 Attestation entry.")],
 'en/stokka/try-stokka-live': [
  ("What is the live trial?", "Six warehouse flows recorded while the automated test we use to verify Stokka runs them. Video, steps and code are the same: no editing."),
  ("Which flows can I see?", "Cycle count, returns (RMA), putaway, picking, transfer and receiving, on desktop and on handheld."),
  ("Can I try Stokka myself?", "Yes, the page links to a demo you can try directly.")],
 'en/how-we-work': [
  ("How is a quote built?", "Three factors move the number most: how many pages are really needed, how complex the content is and how many integrations with existing systems there are. The fourth factor is time: if the deadline is urgent we say so at once, with the price difference in the open."),
  ("Do you give estimates without having seen anything?", "No. Before writing numbers we want to understand what already exists, what must stay and what can change."),
  ("What is always included?", "The code and the content are yours (repository, domain and panels stay in your name, with no technical lock-in) and two rounds of revisions with comments gathered together.")],
 'en': [
  ("What does TiTech Digital do?", "It is a web agency and software house in Novara: it designs and builds websites, e-commerce and custom software for companies across Italy, from online presence to internal processes."),
  ("Do you have your own products?", "Yes: Stokka WMS, a cloud warehouse system, and TiTechERP, an ERP. Both are developed by TiTech Digital."),
  ("How can I contact you?", "Through the Contact page or by writing to info@titechdigital.it: we reply with a first assessment, no commitment.")],
}
