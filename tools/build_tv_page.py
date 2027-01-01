# -*- coding: utf-8 -*-
"""Builds the TV app service page in both languages, with the generator of the mobile app page.

  /servizi/app-smart-tv/            (Italian)
  /en/services/smart-tv-apps/       (English twin)

Like the mobile page it claims no delivered app, no partnership with a TV maker and no price.
Platform facts come from the makers' own documentation (checked 1 Jan 2027):
- Samsung: developer.samsung.com/smarttv/develop/distribute/seller-office/membership/becoming-partner.html
  (outside the United States an app needs a Partner Seller membership, which needs a contract with Samsung);
- Fire TV: developer.amazon.com/docs/adbt/port-fire-os-app-to-vega (Vega OS runs no Android packages);
- Titan OS: docs.titanos.tv (hosted HTML5 app, terms agreed with their business team).

Run: python tools/build_tv_page.py
Then: python tools/check_site.py
"""
from build_app_page import SITE, build

DATE = '2027-01-01'
IT_PATH, EN_PATH = '/servizi/app-smart-tv/', '/en/services/smart-tv-apps/'

PAGES = {
    'it': {
        'template': 'servizi/software-su-misura/index.html',
        'old_self': SITE + '/servizi/software-su-misura/',
        'old_twin': SITE + '/en/services/custom-software/',
        'old_twin_path': '/en/services/custom-software/',
        'new_twin_path': EN_PATH,
        'out': 'servizi/app-smart-tv/index.html',
        'url': SITE + IT_PATH, 'lang': 'it-IT',
        'title': 'Sviluppo app per Smart TV: Samsung, LG, Google TV | TiTech',
        'description': "Sviluppo di app per TV: Samsung, LG, Android TV e Google TV, Fire TV, Apple TV, Hisense, Philips e schermi aziendali. Cosa comprende il progetto.",
        'service_name': 'Sviluppo di app per Smart TV',
        'service_type': 'Sviluppo di app per Smart TV, TV box e schermi aziendali',
        'service_desc': "Progettazione e sviluppo di app per televisori: Samsung Tizen, LG webOS, Android TV e Google TV, Amazon Fire TV, Apple TV, VIDAA, Titan OS e schermi professionali. Interfaccia per telecomando, test su TV reali, pubblicazione negli store e aggiornamenti.",
        'crumbs_home': 'Home', 'crumbs_services': 'Servizi', 'crumb': 'App per Smart TV',
        'services_url': SITE + '/servizi/',
        'eyebrow': 'Servizi · 07',
        'h1': 'Sviluppo di app per Smart TV, su tutti i tipi di televisore',
        'lead': "Samsung, LG, Sony, Philips, Hisense, Fire TV, Apple TV: ogni televisore ha il suo sistema e il suo store. Progettiamo un'app sola, pensata per il divano e per il telecomando, e la portiamo sulle TV che usano davvero i tuoi clienti.",
        'cta1': ("Racconta cosa deve fare l'app", '/contatti/'),
        'cta2': ('App mobile', '/servizi/app-mobile/'),
        'byline_role': 'CEO, TiTech Digital', 'byline_date': 'Aggiornato il 1° gennaio 2027',
        'when': ('quando', "Quando serve un'app per la TV", "La TV è lo schermo più grande che hai a disposizione. Vale la pena quando c'è qualcosa da guardare, non da compilare.", [
            ('Video e dirette', "Corsi, eventi, canali, archivi video: chi li segue dal telefono spesso li vuole anche sul televisore di casa."),
            ('Alberghi e strutture', "Benvenuto, servizi, orari e informazioni sulla TV della camera, aggiornati da un pannello e non stanza per stanza."),
            ('Negozi, palestre, sale d\'attesa', "Listini, corsi, turni, promozioni: uno schermo sempre aggiornato al posto della chiavetta con le immagini."),
            ('Numeri in azienda', "Ordini, produzione e magazzino su una TV in reparto, letti dal gestionale senza che nessuno tocchi niente."),
        ], "<p><strong>Quando basta altro.</strong> Se devi solo mostrare una pagina su una TV in ufficio, un browser a schermo intero può bastare. Se i tuoi video sono pochi e pubblici, un canale YouTube è già su quasi tutte le TV. Lo diciamo prima di preventivare.</p>"),
        'choices': ('piattaforme', 'Su quali TV lavoriamo', "Le marche sono tante, i sistemi da coprire sono meno. Questi sono quelli che contano.", [
            ('Samsung (Tizen)', "App costruite con tecnologie web. Per pubblicarle fuori dagli Stati Uniti serve un accordo da partner con Samsung: conviene muoversi per tempo."),
            ('LG (webOS)', "Anche qui tecnologie web, quindi gran parte del lavoro fatto per Samsung si riusa. Ogni versione passa dal controllo qualità di LG."),
            ('Android TV e Google TV', "Sony, TCL, Xiaomi e molte altre marche, più i box da collegare. L'app passa da Google Play, con requisiti specifici per la TV."),
            ('Amazon Fire TV', "Chiavette e televisori. I modelli con Fire OS usano app Android; quelli nuovi con Vega OS no, e richiedono una versione dedicata."),
            ('Apple TV (tvOS)', "Un'app nativa, scritta con gli strumenti di Apple e pubblicata su App Store. Può condividere parte del codice con quella per iPhone."),
            ('Hisense, Philips e altre', "VIDAA, oggi chiamata V, e Titan OS usano app web. Si entra con un accordo con chi gestisce la piattaforma."),
            ('Schermi professionali e box', "TV per hotel, monitor per negozi e box collegati a qualsiasi televisore con HDMI. Spesso l'app si installa sui tuoi schermi senza passare dallo store pubblico."),
        ]),
        'includes': ('comprende', 'Cosa comprende il progetto', "Un'app per TV non è l'app del telefono ingrandita. Cambiano la distanza, i comandi e la potenza disponibile.", [
            ('Scelta delle piattaforme', "Partiamo da quali TV hanno i tuoi clienti o i tuoi locali. Meglio due sistemi fatti bene che sette a metà."),
            ('Interfaccia da telecomando', "Frecce, OK e Indietro: ogni schermata si usa solo con quelli. Testi leggibili da tre metri e poche scelte per volta."),
            ('Video e contenuti', "Riproduzione stabile, qualità che si adatta alla connessione, sottotitoli e protezione dei contenuti quando serve."),
            ('Pannello e collegamenti', "Un pannello per aggiornare i contenuti da soli, accessi, abbonamenti e collegamento con il gestionale tramite API."),
            ('Test su TV reali', "L'emulatore non basta: un televisore di qualche anno fa è molto più lento di un computer. Si prova su modelli e anni diversi."),
            ('Pubblicazione e aggiornamenti', "Materiali per gli store, invio, risposte alle revisioni e nuove versioni quando cambiano i sistemi."),
        ]),
        'process': ('svolgimento', 'Come si svolge', 'Una piattaforma alla volta, per vedere presto qualcosa di vero sullo schermo.', [
            ('Analisi', "Una call per capire chi guarda, cosa e su quali TV. Poi un perimetro scritto con piattaforme, funzioni e criteri di riuscita."),
            ('Prototipo sul televisore', "Le schermate principali da provare con il telecomando in mano, non sul monitor del computer."),
            ('Prima piattaforma', "Sviluppo completo sul sistema più importante per te, con versioni intermedie da provare."),
            ('Le altre TV', "Si porta l'app sugli altri sistemi riusando quello che si può e adattando il resto."),
            ('Pubblicazione e cura', "Invio agli store o installazione sui tuoi schermi, poi correzioni e aggiornamenti concordati."),
        ]),
        'limits': ('limiti', 'Cosa non decidiamo noi', 'Tre cose che conviene sapere prima di cominciare.', [
            "<p><strong>L'approvazione spetta ai produttori.</strong> Samsung, LG, Google, Amazon e Apple controllano ogni app con le loro regole e i loro tempi. Possono chiedere modifiche o respingerla, e alcune piattaforme richiedono un contratto prima ancora dell'invio.</p>",
            "<p><strong>I televisori invecchiano.</strong> Una TV resta in casa per molti anni con il software con cui è nata, o poco più. Prima di iniziare si stabilisce insieme da quale anno in poi l'app deve funzionare.</p>",
            "<p><strong>I diritti sui contenuti sono tuoi.</strong> Sviluppiamo app per contenuti che hai il diritto di trasmettere. Gli store possono chiedere i documenti che lo dimostrano.</p>",
        ]),
        'faq_title': 'Domande frequenti',
        'faq': [
            ("Un'app sola funziona su tutte le TV?", "No, non da sola. Samsung, LG, VIDAA e Titan OS usano tecnologie web e condividono molto codice; Android TV, Fire TV e Apple TV richiedono versioni proprie. Design, contenuti e lato server restano in comune, e il costo di ogni piattaforma in più è minore della prima."),
            ("Quanto costa un'app per Smart TV?", "Dipende da quante piattaforme copre, dal tipo di video, da accessi e pagamenti e da quanto vecchie sono le TV da supportare. Non pubblichiamo un listino: dopo l'analisi ricevi un preventivo scritto. I fattori sono spiegati in <a href=\"/blog/quanto-costa-app-smart-tv/\">quanto costa un'app per Smart TV</a>."),
            ("Abbiamo già un'app per telefono: si può portare sulla TV?", "In parte. Il lato server, gli accessi e i contenuti si riusano. L'interfaccia va ripensata, perché sulla TV non si tocca lo schermo e si guarda da lontano."),
            ("Si può installare l'app solo sulle nostre TV, senza store?", "Spesso sì, con schermi professionali, TV per hotel o box dedicati. Dipende dal modello: lo verifichiamo prima di acquistare gli apparecchi."),
            ("Quanto tempo serve per la pubblicazione?", "Da pochi giorni ad alcune settimane dopo l'invio, secondo lo store e le correzioni richieste. Gli accordi da partner possono richiedere più tempo, quindi si avviano mentre l'app è in sviluppo."),
        ],
        'related_title': 'Vicino a questo servizio',
        'related': [
            ('/blog/app-smart-tv-quale-piattaforma-scegliere/', 'Quale piattaforma scegliere', "Samsung, LG, Google TV e le altre a confronto, e da dove conviene partire."),
            ('/blog/pubblicare-app-samsung-lg-google-tv/', 'Pubblicare negli store TV', "Account, accordi, controlli e i motivi più comuni per cui un'app torna indietro."),
            ('/blog/app-tv-aziende-hotel-palestre-negozi/', 'App TV per le aziende', "Hotel, palestre, negozi e reparti: quando lo schermo lavora per te."),
            ('/servizi/app-mobile/', 'App mobile', "La stessa idea sul telefono: spesso le due app condividono il lato server."),
            ('/servizi/software-su-misura/', 'Software su misura', "Il pannello e i collegamenti che tengono aggiornato quello che si vede sulla TV."),
        ],
        'cta_title': "Cosa vuoi far vedere sulla TV?",
        'cta_text': "Raccontaci chi guarderà e su quali televisori. Ti diciamo da quale piattaforma partire e se serve davvero un'app.",
        'cta_btn': 'Scrivi a TiTech', 'cta_link': ('Vedi il nostro portfolio', '/lavori/'),
    },
    'en': {
        'template': 'en/services/custom-software/index.html',
        'old_self': SITE + '/en/services/custom-software/',
        'old_twin': SITE + '/servizi/software-su-misura/',
        'old_twin_path': '/servizi/software-su-misura/',
        'new_twin_path': IT_PATH,
        'out': 'en/services/smart-tv-apps/index.html',
        'url': SITE + EN_PATH, 'lang': 'en',
        'title': 'Smart TV app development: Samsung, LG, Google TV | TiTech',
        'description': 'TV app development for Samsung, LG, Android TV and Google TV, Fire TV, Apple TV, Hisense, Philips and business screens. What a project includes.',
        'service_name': 'Smart TV app development',
        'service_type': 'App development for Smart TVs, TV boxes and business screens',
        'service_desc': 'Design and development of TV apps: Samsung Tizen, LG webOS, Android TV and Google TV, Amazon Fire TV, Apple TV, VIDAA, Titan OS and professional displays. Remote control interface, testing on real TVs, store publishing and updates.',
        'crumbs_home': 'Home', 'crumbs_services': 'Services', 'crumb': 'Smart TV apps',
        'services_url': SITE + '/en/services/',
        'eyebrow': 'Services · 07',
        'h1': 'Smart TV app development, for every kind of TV',
        'lead': 'Samsung, LG, Sony, Philips, Hisense, Fire TV, Apple TV: each television has its own system and its own store. We design one app, made for the sofa and the remote control, and bring it to the TVs your customers really use.',
        'cta1': ('Tell us what the app should do', '/en/contact/'),
        'cta2': ('Mobile apps', '/en/services/mobile-apps/'),
        'byline_role': 'CEO, TiTech Digital', 'byline_date': 'Updated 1 January 2027',
        'when': ('quando', 'When a TV app makes sense', 'The TV is the largest screen you can reach. It is worth it when there is something to watch, not something to fill in.', [
            ('Video and live streams', 'Courses, events, channels, video archives: people who follow them on a phone often want them on the television at home too.'),
            ('Hotels and accommodation', 'Welcome message, services, opening times and information on the room TV, updated from one panel and not room by room.'),
            ('Shops, gyms, waiting rooms', 'Price boards, classes, queues, offers: a screen that is always up to date instead of a USB stick full of pictures.'),
            ('Company figures', 'Orders, production and stock on a TV in the department, read from your management software with nobody touching anything.'),
        ], '<p><strong>When something else is enough.</strong> If you only need to show one page on an office TV, a full-screen browser may do. If you have a few public videos, a YouTube channel is already on almost every TV. We say so before quoting.</p>'),
        'choices': ('piattaforme', 'The TVs we work on', 'There are many brands, but fewer systems to cover. These are the ones that matter.', [
            ('Samsung (Tizen)', 'Apps built with web technology. Publishing them outside the United States requires a partner agreement with Samsung, so it pays to start early.'),
            ('LG (webOS)', 'Web technology here too, so much of the work done for Samsung is reused. Every version goes through LG quality control.'),
            ('Android TV and Google TV', 'Sony, TCL, Xiaomi and many other brands, plus plug-in boxes. The app goes through Google Play, with requirements specific to TV.'),
            ('Amazon Fire TV', 'Sticks and televisions. Models with Fire OS use Android apps; newer ones with Vega OS do not, and need a dedicated version.'),
            ('Apple TV (tvOS)', "A native app, written with Apple's tools and published on the App Store. It can share part of its code with an iPhone app."),
            ('Hisense, Philips and others', 'VIDAA, now called V, and Titan OS use web apps. You get in through an agreement with the company that runs the platform.'),
            ('Professional screens and boxes', 'Hotel TVs, shop displays and boxes that plug into any television over HDMI. The app can often be installed on your own screens without the public store.'),
        ]),
        'includes': ('comprende', 'What the project includes', 'A TV app is not a phone app made bigger. Distance, controls and available power all change.', [
            ('Choosing the platforms', 'We start from the TVs your customers or your premises have. Two systems done well beat seven half done.'),
            ('A remote control interface', 'Arrows, OK and Back: every screen works with those alone. Text readable from three metres, and few choices at a time.'),
            ('Video and content', 'Steady playback, quality that adapts to the connection, subtitles, and content protection when needed.'),
            ('Panel and connections', 'A panel to update the content yourself, sign-in, subscriptions and a link to your management software through APIs.'),
            ('Testing on real TVs', 'An emulator is not enough: a television from a few years ago is far slower than a computer. We test on different models and years.'),
            ('Publishing and updates', 'Store material, submission, answers to the reviews and new versions when the systems change.'),
        ]),
        'process': ('svolgimento', 'How it works', 'One platform at a time, so you soon see something real on the screen.', [
            ('Analysis', 'A call to understand who watches, what and on which TVs. Then a written scope with platforms, features and success criteria.'),
            ('Prototype on the TV', 'The main screens to try with the remote in your hand, not on a computer monitor.'),
            ('First platform', 'Full development on the system that matters most to you, with intermediate versions to try.'),
            ('The other TVs', 'The app moves to the other systems, reusing what can be reused and adapting the rest.'),
            ('Publishing and care', 'Submission to the stores or installation on your screens, then agreed fixes and updates.'),
        ]),
        'limits': ('limiti', 'What we do not decide', 'Three things worth knowing before you start.', [
            '<p><strong>Approval belongs to the makers.</strong> Samsung, LG, Google, Amazon and Apple check every app with their own rules and timing. They can ask for changes or reject it, and some platforms need a contract before you can even submit.</p>',
            '<p><strong>Televisions grow old.</strong> A TV stays in a home for many years with the software it was born with, or little more. Before starting we agree from which model year the app has to work.</p>',
            '<p><strong>The rights to the content are yours.</strong> We build apps for content you have the right to broadcast. The stores can ask for the documents that prove it.</p>',
        ]),
        'faq_title': 'Frequently asked questions',
        'faq': [
            ('Does one app run on every TV?', 'Not by itself. Samsung, LG, VIDAA and Titan OS use web technology and share a lot of code; Android TV, Fire TV and Apple TV need their own versions. Design, content and the server side stay in common, and each extra platform costs less than the first.'),
            ('How much does a Smart TV app cost?', 'It depends on how many platforms it covers, the kind of video, sign-in and payments, and how old the supported TVs are. We do not publish a price list: after the analysis you receive a written quote. The factors are explained in <a href="/en/blog/smart-tv-app-cost/">what a Smart TV app costs</a>.'),
            ('We already have a phone app: can it move to the TV?', 'In part. The server side, sign-in and content are reused. The interface has to be rethought, because on a TV nobody touches the screen and people watch from a distance.'),
            ('Can the app be installed only on our TVs, without a store?', 'Often yes, with professional displays, hotel TVs or dedicated boxes. It depends on the model: we check before you buy the devices.'),
            ('How long does publishing take?', 'From a few days to several weeks after submission, depending on the store and the corrections requested. Partner agreements can take longer, so they are started while the app is being built.'),
        ],
        'related_title': 'Close to this service',
        'related': [
            ('/en/blog/smart-tv-app-which-platform/', 'Which platform to choose', 'Samsung, LG, Google TV and the others compared, and where to start.'),
            ('/en/blog/publish-app-samsung-lg-google-tv/', 'Publishing on the TV stores', 'Accounts, agreements, checks and the usual reasons an app is sent back.'),
            ('/en/blog/tv-apps-for-business-hotels-gyms-shops/', 'TV apps for business', 'Hotels, gyms, shops and departments: when the screen works for you.'),
            ('/en/services/mobile-apps/', 'Mobile apps', 'The same idea on the phone: the two apps often share the server side.'),
            ('/en/services/custom-software/', 'Custom software', 'The panel and the connections that keep what is on the TV up to date.'),
        ],
        'cta_title': 'What do you want to show on the TV?',
        'cta_text': 'Tell us who will watch and on which televisions. We will tell you which platform to start from, and whether you need an app at all.',
        'cta_btn': 'Write to TiTech', 'cta_link': ('See our work', '/en/work/'),
    },
}

if __name__ == '__main__':
    for k in ('it', 'en'):
        build(k, PAGES, DATE)
