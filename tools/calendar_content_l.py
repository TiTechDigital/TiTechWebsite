# -*- coding: utf-8 -*-
"""Calendar articles, batch L (1 Jan 2027): the Smart TV app cluster around /servizi/app-smart-tv/.
Which platform, what it costs, how to publish, and TV apps for business premises.

No price, no delivered app and no partnership is claimed. Sources (checked 1 Jan 2027):
- Samsung: developer.samsung.com/smarttv/develop/distribute/seller-office/membership/becoming-partner.html (public seller = US only)
  and developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html (web engine per model year);
- LG: webostv.developer.lge.com/distribute/app-approval-process (three stages, updates approved again);
- Google: developer.android.com/docs/quality-guidelines/tv-app-quality and support.google.com/googleplay/android-developer/answer/14151465;
- Amazon: developer.amazon.com/docs/adbt/port-fire-os-app-to-vega;  Titan OS: docs.titanos.tv;
- Apple: developer.apple.com/design/human-interface-guidelines/web-views (no web views on tvOS);
- Europe: Omdia, April 2026, omdia.tech.informa.com."""
from calendar_content import checks
from stokka_page import table


def ext(url, text):
    return '<a href="%s" rel="noopener" target="_blank">%s</a>' % (url, text)


SAMSUNG_PARTNER = 'https://developer.samsung.com/smarttv/develop/distribute/seller-office/membership/becoming-partner.html'
SAMSUNG_ENGINE = 'https://developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html'
LG = 'https://webostv.developer.lge.com/distribute/app-approval-process'
GOOGLE_TV = 'https://developer.android.com/docs/quality-guidelines/tv-app-quality'
GOOGLE_TEST = 'https://support.google.com/googleplay/android-developer/answer/14151465'
VEGA = 'https://developer.amazon.com/docs/adbt/port-fire-os-app-to-vega'
TITAN = 'https://docs.titanos.tv/publishing'
APPLE_WEB = 'https://developer.apple.com/design/human-interface-guidelines/web-views'
OMDIA = 'https://omdia.tech.informa.com/pr/2026/apr/vidaa-set-to-overtake-lgs-webos-in-europe-as-chinese-tv-brands-gain-ground'

ARTICLES = [
    # ---------------------------------------------------------------- which platform
    {'day': 116, 'pub': '2027-01-01', 'slot': 'A',
     'it': {'slug': 'app-smart-tv-quale-piattaforma-scegliere', 'section': 'App per TV', 'minutes': 5,
            'title': 'App per Smart TV: quale piattaforma scegliere per prima',
            'description': "Samsung Tizen, LG webOS, Google TV, Fire TV, Apple TV, VIDAA e Titan OS a confronto: cosa cambia per chi fa sviluppare un'app e da quale TV partire.",
            'card': "Samsung, LG, Google TV, Fire TV, Apple TV, Hisense e Philips a confronto, e il metodo per decidere da dove partire.",
            'keywords': 'app per smart tv, sviluppo app smart tv, app samsung tizen, app lg webos, app android tv, app google tv',
            'lead': "Chi vuole un'app per la TV scopre presto che «la TV» non esiste: esistono sette sistemi diversi, ognuno con il suo store. La buona notizia è che non servono tutti il primo giorno.",
            'takeaways': [("Conta il sistema, non la marca.", "Sony e TCL usano lo stesso sistema, Samsung e LG no."),
                          ("Si parte da una o due piattaforme.", "Quelle che il tuo pubblico ha già in casa."),
                          ("Il codice web si riusa.", "Samsung, LG, VIDAA e Titan OS si somigliano."),
                          ("Apple TV e Fire TV con Vega fanno storia a sé.", "Richiedono un lavoro dedicato.")],
            'sections': [
                ('mappa', "La mappa dei sistemi", "Quale TV usa cosa.", [
                    table("I principali sistemi per TV, visti da chi deve sviluppare un'app.", ['Sistema', 'Dove si trova', "Come si costruisce l'app", 'Dove si pubblica'], [
                        ['Tizen', 'Samsung', 'Tecnologie web', 'Store Samsung'],
                        ['webOS', 'LG', 'Tecnologie web', 'Store LG'],
                        ['Android TV e Google TV', 'Sony, TCL, Xiaomi, molti box', 'App Android per TV', 'Google Play'],
                        ['Fire OS e Vega OS', 'Amazon Fire TV', 'App Android per Fire OS, React Native per Vega', 'Amazon Appstore'],
                        ['tvOS', 'Apple TV', 'App nativa Apple', 'App Store'],
                        ['VIDAA, oggi V', 'Hisense, Toshiba e altre', 'Tecnologie web', 'Store VIDAA'],
                        ['Titan OS', 'Philips e altre', 'Tecnologie web', 'Store Titan OS']]),
                    "<p>La stessa marca può cambiare sistema da un anno all'altro. Philips, per esempio, ha in giro sia televisori con Android TV sia modelli con Titan OS. Per questo si guarda il modello, non il logo.</p>"]),
                ('gruppi', "Tre famiglie di app", "Il vero motivo per cui il costo non si moltiplica per sette.", checks([
                    ("App web", "Tizen, webOS, VIDAA e Titan OS fanno girare pagine web speciali. Una base comune, con adattamenti per telecomando, video e store."),
                    ("App Android", "Android TV, Google TV e Fire OS. Il codice si condivide in gran parte, lo store cambia."),
                    ("App dedicate", "Apple TV, dove le pagine web dentro le app non sono ammesse, e Fire TV con Vega OS.")]) + [
                    "<p>Su Apple TV la regola è scritta nelle %s: i componenti che mostrano pagine web non sono disponibili su tvOS. Su Vega OS lo dice la %s: le app Android non si installano, vanno convertite o riscritte.</p>"
                    % (ext(APPLE_WEB, 'linee guida di Apple'), ext(VEGA, 'documentazione di Amazon'))]),
                ('europa', "Cosa c'è nelle case europee", "Il mercato si muove.", [
                    "<p>Secondo la società di analisi Omdia, in Europa Google TV e Android TV sono davanti per televisori venduti, Samsung resta tra i primi e il sistema di Hisense è %s. Sono stime sulle vendite in tutta Europa: dicono dove va il mercato, non quali TV ha il tuo pubblico.</p>"
                    % ext(OMDIA, 'vicino a superare quello di LG'),
                    "<p>Il dato che conta è il tuo. Se hai già un sito o un'app, le statistiche mostrano da quali TV arrivano le visite. Se non hai dati, bastano venti clienti e una domanda: «che televisore hai in salotto?».</p>"]),
                ('scelta', "Come decidere da dove partire", "Quattro domande, in quest'ordine.", [
                    "<ol><li><strong>Chi guarda?</strong> Pubblico a casa o schermi tuoi? Se gli schermi sono tuoi puoi scegliere un solo modello, e il problema si dimezza.</li>"
                    "<li><strong>Quali TV hanno?</strong> Prendi le due più presenti e comincia da lì.</li>"
                    "<li><strong>Quanto sono vecchie?</strong> Ogni anno in più all'indietro aggiunge prove e limiti.</li>"
                    "<li><strong>Cosa esiste già?</strong> Con un'app Android pronta, Google TV è il passo più breve. Con una web app, lo sono Samsung e LG.</li></ol>"]),
                ('esempi', "Tre casi tipici", "Scenari di esempio, non clienti.", [
                    "<ul><li><strong>Una scuola con corsi video</strong>: Samsung e LG per prime, perché gli abbonati guardano dal salotto, poi Google TV.</li>"
                    "<li><strong>Una catena di palestre</strong>: un solo tipo di box Android in ogni sala, installato e aggiornato da remoto. Nessuno store pubblico.</li>"
                    "<li><strong>Un canale con dirette</strong>: tre piattaforme al lancio e le altre dopo, quando si sa chi guarda davvero.</li></ul>",
                    "<p>Per le aziende con schermi propri c'è una guida a parte: <a href=\"/blog/app-tv-aziende-hotel-palestre-negozi/\">app TV per hotel, palestre e negozi</a>.</p>"]),
                ('errori', "Errori da evitare", "Costano più di una piattaforma in meno.", [
                    "<ul><li>Promettere «tutte le TV» al lancio e consegnarne sette fatte a metà.</li><li>Copiare l'app del telefono: sulla TV non si tocca lo schermo.</li><li>Provare solo sull'emulatore, che è più veloce di un televisore vero.</li><li>Scoprire alla fine che per uno store serve un contratto. Ne parliamo in <a href=\"/blog/pubblicare-app-samsung-lg-google-tv/\">come pubblicare un'app sugli store TV</a>.</li></ul>"])],
            'faq': [("Si può fare un'app unica per tutte le TV?", "Un progetto unico sì, un file unico no. Design, contenuti e lato server sono comuni; ogni famiglia di sistemi ha poi la sua versione."),
                    ("Meglio Samsung o Google TV per iniziare?", "Dipende da cosa esiste già e da chi guarda. Con un'app Android pronta conviene Google TV; con una web app e un pubblico di famiglie, spesso Samsung e LG."),
                    ("Chromecast e AirPlay possono bastare?", "A volte. Se gli utenti hanno già la tua app sul telefono, trasmettere alla TV costa molto meno di un'app dedicata, ma il telefono deve restare in mano."),
                    ("Le TV vecchie sono un problema?", "Sì. Il motore che fa girare le app web resta quasi sempre quello dell'anno di uscita, quindi si decide prima da quale anno partire.")],
            'related': [('/servizi/app-smart-tv/', 'App per Smart TV', 'Su quali TV lavoriamo e cosa comprende il progetto.'), ('/blog/quanto-costa-app-smart-tv/', "Quanto costa un'app per TV", 'Cosa fa salire e scendere il preventivo.'), ('/blog/pubblicare-app-samsung-lg-google-tv/', 'Pubblicare negli store TV', 'Account, accordi e controlli.')],
            'cta_title': "Non sai da quale TV partire?", 'cta_text': "Dicci chi guarda e cosa vuoi mostrare. Ti indichiamo le prime due piattaforme e perché.", 'cta_link': ('/servizi/app-smart-tv/', 'App per Smart TV')},
     'en': {'slug': 'smart-tv-app-which-platform', 'section': 'TV apps', 'minutes': 5,
            'title': 'Smart TV apps: which platform to choose first',
            'description': 'Samsung Tizen, LG webOS, Google TV, Fire TV, Apple TV, VIDAA and Titan OS compared: what changes when you commission an app, and which TV to start from.',
            'card': 'Samsung, LG, Google TV, Fire TV, Apple TV, Hisense and Philips compared, and a method to decide where to start.',
            'keywords': 'smart tv app development, tizen app, webos app, android tv app, google tv app, tv app platforms',
            'lead': 'Anyone who wants a TV app soon finds out that "the TV" does not exist: there are seven different systems, each with its own store. The good news is that you do not need them all on day one.',
            'takeaways': [("The system matters, not the brand.", "Sony and TCL share one system, Samsung and LG do not."),
                          ("Start with one or two platforms.", "The ones your audience already has at home."),
                          ("Web code is reused.", "Samsung, LG, VIDAA and Titan OS are similar."),
                          ("Apple TV and Fire TV with Vega stand apart.", "They need dedicated work.")],
            'sections': [
                ('map', 'The map of the systems', 'Which TV uses what.', [
                    table('The main TV systems, seen by someone who has to build an app.', ['System', 'Where you find it', 'How the app is built', 'Where it is published'], [
                        ['Tizen', 'Samsung', 'Web technology', 'Samsung store'],
                        ['webOS', 'LG', 'Web technology', 'LG store'],
                        ['Android TV and Google TV', 'Sony, TCL, Xiaomi, many boxes', 'Android app for TV', 'Google Play'],
                        ['Fire OS and Vega OS', 'Amazon Fire TV', 'Android app for Fire OS, React Native for Vega', 'Amazon Appstore'],
                        ['tvOS', 'Apple TV', 'Native Apple app', 'App Store'],
                        ['VIDAA, now V', 'Hisense, Toshiba and others', 'Web technology', 'VIDAA store'],
                        ['Titan OS', 'Philips and others', 'Web technology', 'Titan OS store']]),
                    '<p>The same brand can change system from one year to the next. Philips, for example, has both Android TV sets and Titan OS models in circulation. That is why you look at the model, not the logo.</p>']),
                ('groups', 'Three families of apps', 'The real reason the cost is not multiplied by seven.', checks([
                    ('Web apps', 'Tizen, webOS, VIDAA and Titan OS run special web pages. One common base, adapted for remote control, video and store.'),
                    ('Android apps', 'Android TV, Google TV and Fire OS. Most of the code is shared, the store changes.'),
                    ('Dedicated apps', 'Apple TV, where web pages inside apps are not allowed, and Fire TV with Vega OS.')]) + [
                    "<p>For Apple TV the rule is in the %s: components that show web pages are not available on tvOS. For Vega OS it is in %s: Android apps do not install, they have to be converted or rewritten.</p>"
                    % (ext(APPLE_WEB, 'Apple guidelines'), ext(VEGA, "Amazon's documentation"))]),
                ('europe', 'What European homes have', 'The market is moving.', [
                    "<p>According to the research firm Omdia, in Europe Google TV and Android TV lead on televisions sold, Samsung stays near the top and Hisense's system is %s. These are estimates of sales across Europe: they show where the market is going, not which TVs your audience owns.</p>"
                    % ext(OMDIA, "close to overtaking LG's"),
                    '<p>The figure that counts is yours. If you already have a website or an app, its statistics show which TVs the visits come from. If you have no data, twenty customers and one question are enough: "which TV do you have in the living room?"</p>']),
                ('choice', 'How to decide where to start', 'Four questions, in this order.', [
                    '<ol><li><strong>Who is watching?</strong> People at home, or your own screens? If the screens are yours you can pick a single model, and the problem is halved.</li>'
                    '<li><strong>Which TVs do they have?</strong> Take the two most common and start there.</li>'
                    '<li><strong>How old are they?</strong> Every extra year back adds tests and limits.</li>'
                    '<li><strong>What already exists?</strong> With an Android app ready, Google TV is the shortest step. With a web app, Samsung and LG are.</li></ol>']),
                ('examples', 'Three typical cases', 'Example scenarios, not clients.', [
                    '<ul><li><strong>A school with video courses</strong>: Samsung and LG first, because subscribers watch from the living room, then Google TV.</li>'
                    '<li><strong>A chain of gyms</strong>: one type of Android box in every room, installed and updated remotely. No public store.</li>'
                    '<li><strong>A channel with live streams</strong>: three platforms at launch and the others later, once you know who really watches.</li></ul>',
                    '<p>For companies with their own screens there is a separate guide: <a href="/en/blog/tv-apps-for-business-hotels-gyms-shops/">TV apps for hotels, gyms and shops</a>.</p>']),
                ('mistakes', 'Mistakes to avoid', 'They cost more than one platform fewer.', [
                    '<ul><li>Promising "every TV" at launch and delivering seven half-finished ones.</li><li>Copying the phone app: nobody touches the screen of a TV.</li><li>Testing only on an emulator, which is faster than a real television.</li><li>Finding out at the end that a store needs a contract. We cover it in <a href="/en/blog/publish-app-samsung-lg-google-tv/">how to publish an app on the TV stores</a>.</li></ul>'])],
            'faq': [('Can one app cover every TV?', 'One project yes, one file no. Design, content and server side are shared; each family of systems then has its own version.'),
                    ('Is it better to start with Samsung or Google TV?', 'It depends on what already exists and who watches. With an Android app ready, Google TV; with a web app and a family audience, often Samsung and LG.'),
                    ('Can Chromecast and AirPlay be enough?', 'Sometimes. If users already have your app on the phone, casting to the TV costs far less than a dedicated app, but the phone has to stay in hand.'),
                    ('Are old TVs a problem?', 'Yes. The engine that runs web apps almost always stays the one from the year of release, so you decide first which year to start from.')],
            'related': [('/en/services/smart-tv-apps/', 'Smart TV apps', 'The TVs we work on and what the project includes.'), ('/en/blog/smart-tv-app-cost/', 'What a TV app costs', 'What pushes the quote up and down.'), ('/en/blog/publish-app-samsung-lg-google-tv/', 'Publishing on the TV stores', 'Accounts, agreements and checks.')],
            'cta_title': 'Not sure which TV to start from?', 'cta_text': 'Tell us who watches and what you want to show. We will point to the first two platforms, and say why.', 'cta_link': ('/en/services/smart-tv-apps/', 'Smart TV apps')}},

    # ---------------------------------------------------------------- cost
    {'day': 117, 'pub': '2027-01-01', 'slot': 'B',
     'it': {'slug': 'quanto-costa-app-smart-tv', 'section': 'App per TV', 'minutes': 5,
            'title': "Quanto costa un'app per Smart TV: cosa fa salire il preventivo",
            'description': "Quanto costa sviluppare un'app per Smart TV? Le sette voci che pesano sul preventivo, i costi dopo il lancio e come ridurre la spesa senza rovinare l'app.",
            'card': "Le sette voci che pesano davvero, i costi che arrivano dopo il lancio e dove si può risparmiare senza fare danni.",
            'keywords': "quanto costa app smart tv, costo sviluppo app tv, preventivo app smart tv, app samsung tv costo, app android tv costo",
            'lead': "«Quanto costa un'app per la TV?» è una domanda giusta con una risposta scomoda: dipende. Qui trovi da cosa, voce per voce, così puoi leggere un preventivo e capire se ti stanno chiedendo il giusto.",
            'takeaways': [("La prima piattaforma costa più delle altre.", "Contiene design, contenuti e lato server."),
                          ("Il video è la voce che inganna.", "Dirette e contenuti protetti cambiano il lavoro."),
                          ("Le TV vecchie costano.", "Ogni anno in più all'indietro sono prove e correzioni."),
                          ("L'app va mantenuta.", "Metti in conto il dopo, non solo il lancio.")],
            'sections': [
                ('voci', "Le sette voci che pesano", "Dalla più pesante alla più leggera, di solito.", [
                    table("Cosa tiene basso il costo e cosa lo fa salire.", ['Voce', 'Costa meno', 'Costa di più'], [
                        ['Piattaforme', 'Una o due', 'Cinque o più, con Apple TV'],
                        ['Video', 'File registrati', 'Dirette, pubblicità, contenuti protetti'],
                        ['Accesso', 'Aperto a tutti', 'Account, abbonamenti, acquisti dalla TV'],
                        ['Lato server', 'Esiste già', 'Da costruire, con pannello di gestione'],
                        ['Design', 'Elenco e riproduttore', 'Animazioni e schermate su misura'],
                        ['Età delle TV', 'Ultimi tre anni', 'Televisori di sette anni fa'],
                        ['Lingue', 'Una', 'Diverse, con sottotitoli']])]),
                ('prima', "Perché la seconda TV costa meno", "Ma non zero.", [
                    "<p>Nella prima piattaforma ci sono le decisioni: schermate, percorsi, contenuti, collegamento con il server. Nella seconda si riusa tutto questo e si adatta il resto. Passare da Samsung a LG è breve, perché entrambe usano tecnologie web. Passare da Samsung ad Apple TV vuol dire riscrivere l'app, tenendo design e server.</p>",
                    "<p>Chiedi sempre che il preventivo separi la parte comune dalle singole piattaforme. Così puoi decidere di rimandarne una senza rifare i conti. Per scegliere l'ordine c'è la guida alle <a href=\"/blog/app-smart-tv-quale-piattaforma-scegliere/\">piattaforme per Smart TV</a>.</p>"]),
                ('eta', "Il costo nascosto: le TV vecchie", "Un televisore non si aggiorna come un telefono.", [
                    "<p>Le app per Samsung girano su un motore web che dipende dall'anno del modello. Nella %s una TV del 2018 ha Chromium 56, una del 2024 Chromium 108: sei anni di differenza nelle funzioni disponibili.</p>" % ext(SAMSUNG_ENGINE, 'tabella ufficiale di Samsung'),
                    "<p>Supportare i modelli più vecchi si può, ma significa più prove, più correzioni e meno effetti. La domanda utile è: quante persone in più raggiungo con ogni anno che aggiungo?</p>"]),
                ('dopo', "I costi dopo il lancio", "Quelli che nei preventivi si leggono in piccolo.", [
                    "<ul><li><strong>Account degli store</strong>: alcuni chiedono una quota, una volta sola o ogni anno.</li><li><strong>Traffico video</strong>: più persone guardano, più dati si pagano. Con le dirette è spesso la voce più alta.</li><li><strong>Nuovi modelli</strong>: ogni anno escono TV nuove e l'app va riprovata.</li><li><strong>Nuove regole degli store</strong>: Google, per esempio, aggiorna i requisiti tecnici e chiede di adeguarsi entro una data.</li><li><strong>Protezione dei contenuti</strong>: se serve, può avere un canone.</li></ul>"]),
                ('risparmio', "Dove si può risparmiare", "Senza rovinare l'app.", checks([
                    ("Meno piattaforme, non meno qualità", "Due TV fatte bene portano recensioni migliori di cinque con problemi."),
                    ("Accesso con codice", "Si legge un codice sulla TV e si conferma dal telefono: meno sviluppo e meno fatica per chi guarda."),
                    ("Pagamenti dal sito", "Dove le regole dello store lo permettono, l'abbonamento si fa sul web e la TV riconosce l'account."),
                    ("Componenti collaudati per il video", "Riscrivere un riproduttore da zero quasi mai conviene.")])),
                ('preventivo', "Cosa deve esserci nel preventivo", "Sei righe da cercare.", [
                    "<ol><li>Piattaforme e anno minimo dei modelli supportati.</li><li>Elenco delle funzioni della prima versione.</li><li>Modelli di TV su cui si faranno le prove.</li><li>Chi prepara i materiali per gli store e chi segue le revisioni.</li><li>A chi sono intestati account e codice: devono essere della tua azienda.</li><li>Cosa comprende la manutenzione e per quanto.</li></ol>",
                    "<p>Se mancano le righe sui modelli e sulle prove, il prezzo è più basso perché quel lavoro arriverà dopo. Noi non pubblichiamo un listino: dopo una call ricevi un preventivo scritto con queste voci. Come lavoriamo è spiegato nella pagina <a href=\"/servizi/app-smart-tv/\">app per Smart TV</a>.</p>"])],
            'faq': [("Costa di più un'app per TV o per telefono?", "A parità di funzioni, una sola piattaforma TV è spesso paragonabile a una per telefono. Il totale sale quando le TV da coprire sono molte o vecchie."),
                    ("Quanto tempo serve?", "Dipende dal perimetro. Una prima versione semplice su una piattaforma è questione di settimane; più piattaforme con abbonamenti e dirette richiedono mesi."),
                    ("Posso partire da un modello già pronto?", "Sì, esistono servizi in abbonamento per canali video. Vanno bene per provare un'idea. Diventano stretti quando servono funzioni proprie o il collegamento con i tuoi sistemi."),
                    ("Perché non scrivete un prezzo?", "Perché due app per TV possono differire di dieci volte. Un numero senza perimetro ti farebbe confrontare cose diverse.")],
            'related': [('/servizi/app-smart-tv/', 'App per Smart TV', 'Cosa comprende il progetto e come si svolge.'), ('/blog/app-smart-tv-quale-piattaforma-scegliere/', 'Quale piattaforma scegliere', 'Samsung, LG, Google TV e le altre.'), ('/blog/app-mobile-aziendale-quando-conviene/', "App mobile: quando conviene", 'La stessa domanda, per il telefono.')],
            'cta_title': "Vuoi un preventivo che si capisca?", 'cta_text': "Scrivici cosa deve fare l'app e su quali TV. Ricevi un preventivo scritto, con la parte comune separata da ogni piattaforma.", 'cta_link': ('/servizi/app-smart-tv/', 'App per Smart TV')},
     'en': {'slug': 'smart-tv-app-cost', 'section': 'TV apps', 'minutes': 5,
            'title': 'What a Smart TV app costs: what pushes the quote up',
            'description': 'How much does it cost to build a Smart TV app? The seven items that weigh on the quote, the costs after launch and how to spend less without harming the app.',
            'card': 'The seven items that really weigh, the costs that arrive after launch, and where you can save without doing damage.',
            'keywords': 'smart tv app cost, tv app development cost, samsung tv app cost, android tv app cost, tv app quote',
            'lead': '"How much does a TV app cost?" is a fair question with an awkward answer: it depends. Here is what it depends on, item by item, so you can read a quote and tell whether you are being asked the right amount.',
            'takeaways': [("The first platform costs more than the others.", "It contains design, content and server side."),
                          ("Video is the deceptive item.", "Live streams and protected content change the work."),
                          ("Old TVs cost money.", "Every extra year back means tests and fixes."),
                          ("The app has to be maintained.", "Budget for afterwards, not only for launch.")],
            'sections': [
                ('items', 'The seven items that weigh', 'Usually from the heaviest to the lightest.', [
                    table('What keeps the cost down and what pushes it up.', ['Item', 'Costs less', 'Costs more'], [
                        ['Platforms', 'One or two', 'Five or more, with Apple TV'],
                        ['Video', 'Recorded files', 'Live streams, advertising, protected content'],
                        ['Access', 'Open to everyone', 'Accounts, subscriptions, purchases on the TV'],
                        ['Server side', 'Already exists', 'To be built, with a management panel'],
                        ['Design', 'A list and a player', 'Animations and tailor-made screens'],
                        ['Age of the TVs', 'Last three years', 'Televisions from seven years ago'],
                        ['Languages', 'One', 'Several, with subtitles']])]),
                ('first', 'Why the second TV costs less', 'But not zero.', [
                    '<p>The first platform holds the decisions: screens, flows, content, connection to the server. The second reuses all of that and adapts the rest. Moving from Samsung to LG is short, because both use web technology. Moving from Samsung to Apple TV means rewriting the app while keeping design and server.</p>',
                    '<p>Always ask for a quote that separates the shared part from each platform. You can then postpone one without redoing the sums. To choose the order, see the guide to <a href="/en/blog/smart-tv-app-which-platform/">Smart TV platforms</a>.</p>']),
                ('age', 'The hidden cost: old TVs', 'A television is not updated like a phone.', [
                    "<p>Samsung apps run on a web engine that depends on the model year. In %s a 2018 TV has Chromium 56 and a 2024 one Chromium 108: six years of difference in the features available.</p>" % ext(SAMSUNG_ENGINE, "Samsung's official table"),
                    '<p>Supporting the oldest models is possible, but it means more tests, more fixes and fewer effects. The useful question is: how many more people do I reach with each year I add?</p>']),
                ('after', 'The costs after launch', 'The ones quotes put in small print.', [
                    '<ul><li><strong>Store accounts</strong>: some charge a fee, once or every year.</li><li><strong>Video traffic</strong>: the more people watch, the more data you pay for. With live streams it is often the largest item.</li><li><strong>New models</strong>: new TVs come out every year and the app has to be tested again.</li><li><strong>New store rules</strong>: Google, for example, updates its technical requirements and asks for changes by a set date.</li><li><strong>Content protection</strong>: if you need it, it may carry a fee.</li></ul>']),
                ('saving', 'Where you can save', 'Without harming the app.', checks([
                    ('Fewer platforms, not less quality', 'Two TVs done well earn better reviews than five with problems.'),
                    ('Sign-in with a code', 'Read a code on the TV and confirm on the phone: less development and less effort for the viewer.'),
                    ('Payments on the website', 'Where the store rules allow it, the subscription is taken on the web and the TV recognises the account.'),
                    ('Proven video components', 'Rewriting a player from scratch is almost never worth it.')])),
                ('quote', 'What the quote must contain', 'Six lines to look for.', [
                    '<ol><li>Platforms and the oldest model year supported.</li><li>The list of features in the first version.</li><li>The TV models used for testing.</li><li>Who prepares the store material and who handles the reviews.</li><li>Who owns the accounts and the code: it has to be your company.</li><li>What maintenance includes and for how long.</li></ol>',
                    '<p>If the lines on models and testing are missing, the price is lower because that work will turn up later. We do not publish a price list: after a call you receive a written quote with these items. How we work is explained on the <a href="/en/services/smart-tv-apps/">Smart TV apps</a> page.</p>'])],
            'faq': [('Does a TV app cost more than a phone app?', 'With the same features, a single TV platform is often comparable to a phone one. The total goes up when there are many TVs to cover, or old ones.'),
                    ('How long does it take?', 'It depends on the scope. A simple first version on one platform is a matter of weeks; several platforms with subscriptions and live streams take months.'),
                    ('Can I start from a ready-made template?', 'Yes, there are subscription services for video channels. They are fine for testing an idea. They become tight when you need your own features or a link to your systems.'),
                    ('Why do you not write a price?', 'Because two TV apps can differ by a factor of ten. A number without a scope would have you comparing different things.')],
            'related': [('/en/services/smart-tv-apps/', 'Smart TV apps', 'What the project includes and how it works.'), ('/en/blog/smart-tv-app-which-platform/', 'Which platform to choose', 'Samsung, LG, Google TV and the others.'), ('/en/blog/business-mobile-app-when-worth-it/', 'Mobile app: when it is worth it', 'The same question, for the phone.')],
            'cta_title': 'Want a quote you can read?', 'cta_text': 'Write to us what the app should do and on which TVs. You receive a written quote, with the shared part separate from each platform.', 'cta_link': ('/en/services/smart-tv-apps/', 'Smart TV apps')}},

    # ---------------------------------------------------------------- publishing
    {'day': 118, 'pub': '2027-01-01', 'slot': 'C',
     'it': {'slug': 'pubblicare-app-samsung-lg-google-tv', 'section': 'App per TV', 'minutes': 5,
            'title': "Come pubblicare un'app su Samsung, LG e Google TV",
            'description': "Come si pubblica un'app negli store delle Smart TV: account, accordo da partner con Samsung, controlli di LG e Google, tempi e motivi di rifiuto più comuni.",
            'card': "Account, accordi e controlli, store per store. E il dettaglio su Samsung che blocca molti progetti italiani alla fine.",
            'keywords': "pubblicare app samsung tv, pubblicare app lg tv, pubblicare app google tv, samsung tv seller office, lg seller lounge, store smart tv",
            'lead': "L'app funziona, sul televisore di prova è bellissima, e adesso? Arrivare nello store è un lavoro a parte, con regole diverse per ogni produttore. Alcune conviene conoscerle mesi prima.",
            'takeaways': [("Samsung in Italia richiede un accordo.", "Un account normale pubblica solo negli Stati Uniti."),
                          ("LG prova l'app a mano.", "E ricontrolla ogni aggiornamento."),
                          ("Google vuole tutto a telecomando.", "Compresa la pagina di accesso."),
                          ("Gli account devono essere tuoi.", "Non di chi sviluppa.")],
            'sections': [
                ('samsung', "Samsung: prima il contratto", "Il punto che si scopre troppo tardi.", [
                    "<p>Chi si registra sul portale di Samsung parte come venditore pubblico, e un venditore pubblico può distribuire l'app <strong>solo negli Stati Uniti</strong>. Per l'Italia e gli altri Paesi serve il livello partner. Le %s chiedono:</p>" % ext(SAMSUNG_PARTNER, 'istruzioni di Samsung'),
                    "<ol><li>un contratto firmato con Samsung o con la sua sede locale;</li><li>i dati dell'azienda registrati nel portale;</li><li>una richiesta approvata dal referente Samsung per i contenuti.</li></ol>",
                    "<p>L'accordo indica anche in quali Paesi puoi pubblicare. Non è automatico e i tempi li decide Samsung: la richiesta va avviata quando si comincia a sviluppare, non a lavoro finito.</p>"]),
                ('lg', "LG: tre passaggi", "Invio, prova, approvazione.", [
                    "<p>LG descrive %s. Con l'app si consegnano uno scenario d'uso, cioè cosa fa ogni schermata, e una lista di controllo compilata da te. Chi prova l'app segue quei documenti: se sono vaghi, arrivano domande e si perde tempo.</p>" % ext(LG, 'un percorso in tre fasi'),
                    "<p>Se qualcosa non va, ricevi l'elenco dei problemi e rispedisci. Anche gli aggiornamenti passano dallo stesso controllo, quindi raggruppa le correzioni invece di mandarne una al giorno.</p>"]),
                ('google', "Google TV e Android TV", "Lo stesso Google Play, con requisiti in più.", checks([
                    ("Solo frecce e OK", "Ogni funzione si deve raggiungere con il telecomando, senza mouse e senza tocco."),
                    ("Il tasto Indietro", "Premendolo si deve tornare, passo dopo passo, alla schermata iniziale della TV."),
                    ("Un'immagine per la TV", "Il riquadro 320 per 180 pixel con il nome dell'app, diverso dall'icona del telefono."),
                    ("Niente testi tagliati", "I bordi di alcuni televisori nascondono una parte dell'immagine.")]) + [
                    "<p>L'elenco completo è nelle %s. Attenzione al tipo di account: a chi ne apre uno <strong>personale</strong>, Google chiede %s prima della pubblicazione. Un'azienda apre un account aziendale.</p>"
                    % (ext(GOOGLE_TV, 'regole di qualità per TV'), ext(GOOGLE_TEST, 'un test con almeno 12 persone per 14 giorni'))]),
                ('altri', "Fire TV, Apple TV, Hisense e Philips", "In breve.", [
                    "<ul><li><strong>Amazon Fire TV</strong>: si passa dall'Appstore di Amazon. Per i modelli con Vega OS serve un pacchetto diverso da quello Android.</li><li><strong>Apple TV</strong>: stesso account e stessa revisione delle app per iPhone, con regole proprie per lo schermo grande.</li><li><strong>Hisense (VIDAA, oggi V)</strong>: si lavora attraverso il portale per i partner.</li><li><strong>Philips e altre con Titan OS</strong>: l'app resta su un tuo indirizzo web e si consegna il link. Le %s prevedono due giri di prove e condizioni da concordare con la loro squadra commerciale.</li></ul>" % ext(TITAN, 'regole di pubblicazione')]),
                ('rifiuti', "Perché un'app torna indietro", "I motivi che si possono evitare.", [
                    "<ul><li>Mancano le credenziali di prova per chi controlla l'app.</li><li>Il riquadro selezionato non si vede, e non si capisce dove si è.</li><li>Un punto da cui con il telecomando non si esce.</li><li>Un messaggio vuoto o una schermata nera quando manca la rete.</li><li>Immagini e testi dello store che non corrispondono all'app.</li><li>Contenuti di cui non si dimostrano i diritti.</li></ul>",
                    "<p>Una prova semplice: dai il telecomando a una persona che non ha mai visto l'app e non dire niente. I punti in cui si blocca sono gli stessi in cui si bloccherà chi la controlla.</p>"]),
                ('calendario', "Un calendario che funziona", "Cosa fare mentre si sviluppa.", [
                    "<ol><li><strong>All'inizio</strong>: aprire gli account a nome dell'azienda e chiedere gli accordi da partner.</li><li><strong>A metà</strong>: preparare icone, immagini, descrizioni, informativa sulla privacy.</li><li><strong>Verso la fine</strong>: compilare scenario d'uso e liste di controllo, creare gli account di prova.</li><li><strong>Dopo l'invio</strong>: tenere libero qualche giorno di sviluppo per le correzioni richieste.</li></ol>",
                    "<p>Non fissare la data del lancio pubblico prima dell'approvazione. Se non hai ancora deciso da dove partire, leggi <a href=\"/blog/app-smart-tv-quale-piattaforma-scegliere/\">quale piattaforma scegliere</a>.</p>"])],
            'faq': [("Posso pubblicare su Samsung TV in Italia senza contratto?", "No. Secondo la documentazione di Samsung, senza il livello partner l'app si distribuisce solo negli Stati Uniti."),
                    ("Quanto dura l'approvazione?", "Varia da pochi giorni ad alcune settimane, secondo lo store e le correzioni. I produttori non garantiscono un tempo, quindi conviene tenere margine."),
                    ("L'account può essere intestato a chi sviluppa?", "Meglio di no. Se l'account è dello sviluppatore, l'app è legata a lui. Intestalo all'azienda e dai a chi sviluppa un accesso da collaboratore."),
                    ("Si può evitare lo store?", "Per le TV di casa dei clienti, in pratica no. Per schermi tuoi, come TV per hotel, monitor professionali o box, spesso sì.")],
            'related': [('/servizi/app-smart-tv/', 'App per Smart TV', 'Sviluppo, prove e pubblicazione.'), ('/blog/quanto-costa-app-smart-tv/', "Quanto costa un'app per TV", 'Le voci del preventivo, spiegate.'), ('/blog/app-smart-tv-quale-piattaforma-scegliere/', 'Quale piattaforma scegliere', 'Da quale TV conviene partire.')],
            'cta_title': "Hai un'app ferma davanti allo store?", 'cta_text': "Raccontaci su quale piattaforma e cosa ti hanno risposto. Ti diciamo cosa manca per ripartire.", 'cta_link': ('/servizi/app-smart-tv/', 'App per Smart TV')},
     'en': {'slug': 'publish-app-samsung-lg-google-tv', 'section': 'TV apps', 'minutes': 5,
            'title': 'How to publish an app on Samsung, LG and Google TV',
            'description': 'How to publish an app on the Smart TV stores: accounts, the partner agreement with Samsung, LG and Google checks, timing and the usual reasons for rejection.',
            'card': 'Accounts, agreements and checks, store by store. And the Samsung detail that stops many European projects at the end.',
            'keywords': 'publish samsung tv app, publish lg tv app, publish google tv app, samsung tv seller office, lg seller lounge, smart tv store',
            'lead': 'The app works, it looks great on the test television, and now? Getting into the store is a job of its own, with different rules for each maker. Some are worth knowing months in advance.',
            'takeaways': [("Samsung in Europe needs an agreement.", "An ordinary account publishes only in the United States."),
                          ("LG tests the app by hand.", "And checks every update again."),
                          ("Google wants everything on the remote.", "Including the sign-in page."),
                          ("The accounts must be yours.", "Not the developer's.")],
            'sections': [
                ('samsung', 'Samsung: the contract comes first', 'The point people discover too late.', [
                    "<p>Whoever signs up on Samsung's portal starts as a public seller, and a public seller can distribute the app <strong>only in the United States</strong>. For Italy and every other country you need partner level. %s ask for:</p>" % ext(SAMSUNG_PARTNER, "Samsung's instructions"),
                    '<ol><li>a contract signed with Samsung or its local office;</li><li>your company details registered on the portal;</li><li>a request approved by the Samsung content manager.</li></ol>',
                    '<p>The agreement also sets the countries where you can publish. It is not automatic and Samsung decides the timing: start the request when development starts, not when it ends.</p>']),
                ('lg', 'LG: three steps', 'Submission, testing, approval.', [
                    "<p>LG describes %s. Along with the app you hand in a usage scenario, meaning what each screen does, and a checklist you fill in yourself. The testers follow those documents: if they are vague, questions come back and time is lost.</p>" % ext(LG, 'a three-stage process'),
                    '<p>If something is wrong, you receive the list of issues and submit again. Updates go through the same check, so group your fixes instead of sending one a day.</p>']),
                ('google', 'Google TV and Android TV', 'The same Google Play, with extra requirements.', checks([
                    ('Arrows and OK only', 'Every function must be reachable with the remote, with no mouse and no touch.'),
                    ('The Back button', 'Pressing it must lead, step by step, to the home screen of the TV.'),
                    ('An image for the TV', 'The 320 by 180 pixel banner with the name of the app, different from the phone icon.'),
                    ('No cropped text', 'The edges of some televisions hide part of the picture.')]) + [
                    "<p>The full list is in the %s. Mind the type of account: if you open a <strong>personal</strong> one, Google asks for %s before publishing. A company opens an organisation account.</p>"
                    % (ext(GOOGLE_TV, 'TV quality rules'), ext(GOOGLE_TEST, 'a test with at least 12 people for 14 days'))]),
                ('others', 'Fire TV, Apple TV, Hisense and Philips', 'In short.', [
                    "<ul><li><strong>Amazon Fire TV</strong>: you go through the Amazon Appstore. Models with Vega OS need a different package from the Android one.</li><li><strong>Apple TV</strong>: the same account and review as iPhone apps, with its own rules for the big screen.</li><li><strong>Hisense (VIDAA, now V)</strong>: you work through the partner portal.</li><li><strong>Philips and others with Titan OS</strong>: the app stays at your own web address and you hand in the link. Their %s include two rounds of testing and terms to agree with their business team.</li></ul>" % ext(TITAN, 'publishing rules')]),
                ('rejections', 'Why an app is sent back', 'The reasons you can avoid.', [
                    '<ul><li>No test credentials for the person checking the app.</li><li>The selected item is not visible, so nobody knows where they are.</li><li>A point the remote cannot get out of.</li><li>An empty message or a black screen when the network is down.</li><li>Store images and texts that do not match the app.</li><li>Content whose rights cannot be proved.</li></ul>',
                    '<p>A simple test: give the remote to someone who has never seen the app and say nothing. The points where they get stuck are the ones where the reviewer will get stuck too.</p>']),
                ('calendar', 'A calendar that works', 'What to do while the app is being built.', [
                    '<ol><li><strong>At the start</strong>: open the accounts in the company name and ask for the partner agreements.</li><li><strong>Halfway</strong>: prepare icons, images, descriptions and the privacy notice.</li><li><strong>Near the end</strong>: fill in the usage scenario and checklists, create the test accounts.</li><li><strong>After submission</strong>: keep a few development days free for the corrections requested.</li></ol>',
                    '<p>Do not set the public launch date before approval. If you have not decided where to start, read <a href="/en/blog/smart-tv-app-which-platform/">which platform to choose</a>.</p>'])],
            'faq': [('Can I publish on Samsung TVs in Europe without a contract?', "No. According to Samsung's documentation, without partner level the app is distributed only in the United States."),
                    ('How long does approval take?', 'It ranges from a few days to several weeks, depending on the store and the corrections. The makers do not guarantee a time, so leave a margin.'),
                    ('Can the account be in the developer\'s name?', 'Better not. If the account belongs to the developer, the app is tied to them. Put it in the company name and give the developer access as a collaborator.'),
                    ('Can the store be avoided?', "For customers' TVs at home, in practice no. For your own screens, such as hotel TVs, professional displays or boxes, often yes.")],
            'related': [('/en/services/smart-tv-apps/', 'Smart TV apps', 'Development, testing and publishing.'), ('/en/blog/smart-tv-app-cost/', 'What a TV app costs', 'The items of the quote, explained.'), ('/en/blog/smart-tv-app-which-platform/', 'Which platform to choose', 'Which TV to start from.')],
            'cta_title': 'Is your app stuck at the store?', 'cta_text': 'Tell us which platform and what they answered. We will tell you what is missing to move again.', 'cta_link': ('/en/services/smart-tv-apps/', 'Smart TV apps')}},

    # ---------------------------------------------------------------- business premises
    {'day': 119, 'pub': '2027-01-01', 'slot': 'D',
     'it': {'slug': 'app-tv-aziende-hotel-palestre-negozi', 'section': 'App per TV', 'minutes': 5,
            'title': "App TV per aziende: hotel, palestre, negozi e reparti",
            'description': "Come usare la TV in azienda con un'app: camere d'albergo, palestre, negozi, sale d'attesa e reparti. Quale schermo scegliere, quanto lavoro serve e quando no.",
            'card': "Camere d'albergo, sale corsi, vetrine e reparti: cosa mostrare, quale schermo comprare e quando basta una chiavetta.",
            'keywords': "app tv aziende, app tv hotel, digital signage negozio, schermi informativi azienda, tv palestra, dashboard tv reparto",
            'lead': "In molte aziende c'è già un televisore acceso che non dice niente di utile: un canale qualsiasi, o un cartello in PowerPoint di due anni fa. Con un'app può mostrare la cosa giusta, al momento giusto, senza che nessuno la aggiorni a mano.",
            'takeaways': [("Gli schermi sono tuoi: è un vantaggio.", "Scegli un modello solo e semplifichi tutto."),
                          ("Il valore è nei dati aggiornati.", "Uno schermo fermo smette di essere guardato."),
                          ("Serve un pannello semplice.", "Chi aggiorna non è un tecnico."),
                          ("A volte basta meno di un'app.", "Una pagina web o un servizio pronto.")],
            'sections': [
                ('usi', "Cinque usi che hanno senso", "Dove uno schermo cambia qualcosa.", checks([
                    ("Camere d'albergo", "Benvenuto con il nome, orari della colazione, servizi, cosa fare in zona, richieste alla reception."),
                    ("Palestre e centri sportivi", "Corsi del giorno, posti liberi, timer, video degli esercizi in sala."),
                    ("Negozi e ristoranti", "Listini e menu che cambiano con l'ora, promozioni, prodotti finiti che spariscono da soli."),
                    ("Sale d'attesa", "Numero di turno, ritardi, informazioni utili prima della visita."),
                    ("Reparti e magazzini", "Ordini da evadere, avanzamento della produzione, scorte sotto soglia.")]) + [
                    "<p>Il filo comune: l'informazione cambia spesso e serve a chi è davanti allo schermo, non a chi lo ha comprato.</p>"]),
                ('schermo', "Quale schermo scegliere", "Tre strade, con limiti diversi.", [
                    table("Le opzioni più comuni per uno schermo aziendale.", ['Opzione', 'Va bene per', 'A cosa fare attenzione'], [
                        ['TV domestica con box collegato', 'Pochi schermi, budget contenuto', 'Non è pensata per stare accesa tutto il giorno'],
                        ['Monitor professionale', 'Vetrine, reparti, uso continuo', "Costa di più, dura di più, l'app si installa dal gestore"],
                        ['TV per hotel', 'Camere e strutture ricettive', "Serve un impianto che le gestisca tutte insieme"]]),
                    "<p>Una TV domestica si compra al supermercato, ma spesso la garanzia non copre l'uso commerciale continuo: leggi le condizioni prima di comprarne dieci. Se puoi, scegli lo schermo dopo aver deciso l'app.</p>"]),
                ('pannello', "Come si aggiorna", "La parte che decide se lo schermo vivrà.", [
                    "<p>L'app sulla TV è metà del lavoro. L'altra metà è da dove arrivano i contenuti:</p>",
                    "<ul><li><strong>Da un pannello</strong>: chi sta alla reception cambia un orario dal computer o dal telefono e lo schermo si aggiorna.</li><li><strong>Dal gestionale</strong>: prezzi, giacenze, prenotazioni e ordini si leggono da soli, tramite API. È la soluzione più comoda, perché nessuno deve ricordarsi niente.</li><li><strong>Da un calendario</strong>: il menu del pranzo esce alle 15, la promozione finisce domenica sera.</li></ul>",
                    "<p>Se usi <a href=\"/stokka/\">Stokka WMS</a> o un altro programma con API, i numeri del magazzino possono arrivare su una TV in reparto senza copiarli a mano.</p>"]),
                ('rete', "Cosa succede quando manca la rete", "Succederà, di sabato.", [
                    "<p>Uno schermo nero in vetrina è peggio di nessuno schermo. L'app deve salvare gli ultimi contenuti e continuare a mostrarli, ripartire da sola dopo un'interruzione di corrente e avvisare qualcuno se un apparecchio non risponde da qualche ora. Chiedi che queste tre cose siano scritte nel preventivo.</p>"]),
                ('privacy', "Attenzione a cosa si mostra", "Lo schermo lo guardano tutti.", [
                    "<ul><li><strong>Nomi e salute</strong>: in una sala d'attesa si usa un numero, non il nome del paziente.</li><li><strong>Camere d'albergo</strong>: messaggi e account dell'ospite si cancellano alla partenza.</li><li><strong>Dati sulle persone in reparto</strong>: mostrare le prestazioni dei singoli dipendenti tocca regole precise sul lavoro. Meglio i numeri del reparto.</li><li><strong>Musica e video</strong>: in un locale aperto al pubblico servono le licenze adatte, diverse da quelle di casa.</li></ul>",
                    "<p>È un quadro generale: per i casi delicati senti il tuo consulente.</p>"]),
                ('basta', "Quando un'app non serve", "Lo diciamo volentieri.", [
                    "<p>Se hai uno schermo e cambi le immagini una volta al mese, una chiavetta va bene. Se ti servono solo immagini e video a rotazione su qualche schermo, esistono servizi pronti in abbonamento. Se vuoi mostrare una tabella in ufficio, una pagina web a schermo intero può bastare.</p>",
                    "<p>Un'app su misura conviene quando gli schermi sono diversi, i dati arrivano dai tuoi sistemi o il cliente deve interagire con il telecomando. In quel caso la pagina <a href=\"/servizi/app-smart-tv/\">app per Smart TV</a> spiega come lavoriamo.</p>"])],
            'faq': [("Posso usare le TV che ho già?", "Spesso sì, aggiungendo un box alla presa HDMI. Mandaci marca e modello e lo verifichiamo."),
                    ("Devo pubblicare l'app in uno store?", "Di solito no, se gli schermi sono tuoi: box e monitor professionali permettono di installarla direttamente. Dipende dal modello."),
                    ("Quanti schermi si possono gestire?", "Da uno in su. Il pannello è lo stesso: cambia il modo di installare e controllare gli apparecchi quando diventano molti."),
                    ("Lo schermo può essere interattivo?", "Sì, con il telecomando o con un codice da inquadrare con il telefono. Per il tocco serve un monitor adatto.")],
            'related': [('/servizi/app-smart-tv/', 'App per Smart TV', 'Tutti i tipi di TV, con un solo progetto.'), ('/blog/app-smart-tv-quale-piattaforma-scegliere/', 'Quale piattaforma scegliere', 'Se le TV sono quelle dei clienti.'), ('/servizi/software-su-misura/', 'Software su misura', 'Il pannello e i collegamenti dietro allo schermo.')],
            'cta_title': "Hai uno schermo che non dice niente?", 'cta_text': "Raccontaci dove si trova e chi lo guarda. Ti diciamo cosa mostrare e se serve un'app o qualcosa di più semplice.", 'cta_link': ('/servizi/app-smart-tv/', 'App per Smart TV')},
     'en': {'slug': 'tv-apps-for-business-hotels-gyms-shops', 'section': 'TV apps', 'minutes': 5,
            'title': 'TV apps for business: hotels, gyms, shops and departments',
            'description': 'How to use the TV in a business with an app: hotel rooms, gyms, shops, waiting rooms and departments. Which screen to choose, and when you do not need one.',
            'card': 'Hotel rooms, class studios, shop windows and departments: what to show, which screen to buy and when a USB stick is enough.',
            'keywords': 'business tv app, hotel tv app, digital signage shop, information screens company, gym tv, department tv dashboard',
            'lead': 'Many companies already have a television that says nothing useful: a random channel, or a two-year-old PowerPoint sign. With an app it can show the right thing at the right time, with nobody updating it by hand.',
            'takeaways': [("The screens are yours: that helps.", "Choose a single model and everything gets simpler."),
                          ("The value is in fresh data.", "People stop looking at a screen that never changes."),
                          ("You need a simple panel.", "The person updating it is not a technician."),
                          ("Sometimes less than an app is enough.", "A web page or a ready-made service.")],
            'sections': [
                ('uses', 'Five uses that make sense', 'Where a screen changes something.', checks([
                    ('Hotel rooms', 'A welcome by name, breakfast times, services, things to do nearby, requests to reception.'),
                    ('Gyms and sports centres', "Today's classes, free places, timers, exercise videos in the room."),
                    ('Shops and restaurants', 'Price boards and menus that change with the time of day, offers, sold-out items that disappear by themselves.'),
                    ('Waiting rooms', 'Queue number, delays, useful information before the appointment.'),
                    ('Departments and warehouses', 'Orders to fulfil, production progress, stock below the minimum.')]) + [
                    '<p>The common thread: the information changes often and serves the person in front of the screen, not the one who bought it.</p>']),
                ('screen', 'Which screen to choose', 'Three routes, with different limits.', [
                    table('The most common options for a business screen.', ['Option', 'Good for', 'What to watch'], [
                        ['Home TV with a plug-in box', 'A few screens, a small budget', 'Not designed to stay on all day'],
                        ['Professional display', 'Shop windows, departments, continuous use', 'Costs more, lasts longer, the app is installed by the operator'],
                        ['Hotel TV', 'Rooms and accommodation', 'Needs a system that manages them all together']]),
                    '<p>A home TV can be bought at the supermarket, but the warranty often does not cover continuous commercial use: read the terms before buying ten. If you can, choose the screen after deciding on the app.</p>']),
                ('panel', 'How it is updated', 'The part that decides whether the screen will live.', [
                    '<p>The app on the TV is half the work. The other half is where the content comes from:</p>',
                    '<ul><li><strong>From a panel</strong>: reception changes a time from a computer or phone and the screen updates.</li><li><strong>From your management software</strong>: prices, stock, bookings and orders are read automatically through APIs. It is the most convenient option, because nobody has to remember anything.</li><li><strong>From a calendar</strong>: the lunch menu goes away at 3 pm, the offer ends on Sunday evening.</li></ul>',
                    '<p>If you use <a href="/en/stokka/">Stokka WMS</a> or another program with an API, warehouse figures can reach a TV in the department without anyone copying them.</p>']),
                ('network', 'What happens when the network is down', 'It will happen, on a Saturday.', [
                    '<p>A black screen in a shop window is worse than no screen. The app must save the latest content and keep showing it, restart by itself after a power cut and warn someone if a device has not answered for a few hours. Ask for these three things to be written in the quote.</p>']),
                ('privacy', 'Mind what you show', 'Everybody looks at the screen.', [
                    "<ul><li><strong>Names and health</strong>: in a waiting room you use a number, not the patient's name.</li><li><strong>Hotel rooms</strong>: the guest's messages and accounts are wiped at check-out.</li><li><strong>Data about people in the department</strong>: showing the performance of individual employees touches precise labour rules. Department figures are safer.</li><li><strong>Music and video</strong>: premises open to the public need the right licences, different from the ones at home.</li></ul>",
                    '<p>This is a general overview: for delicate cases ask your adviser.</p>']),
                ('enough', 'When you do not need an app', 'We are happy to say so.', [
                    '<p>If you have one screen and change the pictures once a month, a USB stick is fine. If you only need images and videos in rotation on a few screens, there are ready-made subscription services. If you want to show a table in the office, a full-screen web page may do.</p>',
                    '<p>A tailor-made app is worth it when the screens differ, the data comes from your own systems or the customer has to interact with the remote. In that case the <a href="/en/services/smart-tv-apps/">Smart TV apps</a> page explains how we work.</p>'])],
            'faq': [('Can I use the TVs I already have?', 'Often yes, by adding a box to the HDMI port. Send us brand and model and we will check.'),
                    ('Do I have to publish the app on a store?', 'Usually not, if the screens are yours: boxes and professional displays let you install it directly. It depends on the model.'),
                    ('How many screens can be managed?', 'From one upwards. The panel is the same: what changes is how the devices are installed and monitored when there are many.'),
                    ('Can the screen be interactive?', 'Yes, with the remote or with a code to scan with the phone. Touch needs a suitable display.')],
            'related': [('/en/services/smart-tv-apps/', 'Smart TV apps', 'Every kind of TV, with a single project.'), ('/en/blog/smart-tv-app-which-platform/', 'Which platform to choose', "If the TVs are your customers'."), ('/en/services/custom-software/', 'Custom software', 'The panel and the connections behind the screen.')],
            'cta_title': 'Do you have a screen that says nothing?', 'cta_text': 'Tell us where it is and who looks at it. We will tell you what to show, and whether you need an app or something simpler.', 'cta_link': ('/en/services/smart-tv-apps/', 'Smart TV apps')}},
]
