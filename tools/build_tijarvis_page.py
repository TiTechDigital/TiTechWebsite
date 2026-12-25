# -*- coding: utf-8 -*-
"""The TiJarvis page: /tijarvis/ (IT) and /en/tijarvis/ (EN).

What it says comes from the README of github.com/TiTechDigital/Jarvis: when the program changes, change it here too.
The Italian sentences to say to him were tried with the program itself. The wave and the answers: assets/js/tijarvis.js,
his recorded voice in assets/audio/tijarvis/, the film with its subtitles in assets/video/tijarvis/.
Run: python tools/build_tijarvis_page.py   (then build_products_page.py if the products changed, build_csp.py --check, build_sitemap.py)"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stokka_page import esc, section, table, checks, strip_tags  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'
DATE = '2026-12-25'
ALBANIAN = 'https://www.titech.al/tijarvis/'  # its twin, built in the TiTechAlbania repository
PATHS = {'it': '/tijarvis/', 'en': '/en/tijarvis/'}
GET = 'https://github.com/TiTechDigital/Jarvis/releases/latest'
CODE = 'https://github.com/TiTechDigital/Jarvis'
SHARE = CODE + '/blob/main/docs/SHARING.md'
SEEN = 'https://meet.tijarvis.titechdigital.it/seen.html'
VERSION = '20261226'
LOGO = '<svg viewBox="6 18 100 84" width="38" height="32" aria-hidden="true"><path fill="currentColor" d="M48 18H82L72 28V82L52 102H26L6 82V66H30V72L36 78H42L48 72Z"/><path fill="#38bdf8" d="M90 18H106V42H78V30Z"/></svg>'

IT = dict(
    lang='it', title="TiJarvis: l'assistente vocale che usa il computer per te",
    description="TiJarvis è un assistente vocale gratuito per Windows e Arch Linux. Dici “Jarvis” e gli chiedi di aprire programmi, leggere le mail o fare un sito.",
    crumbs=('Home', 'Prodotti', 'TiJarvis'), crumbs_label='Percorso',
    h1='Di’ al computer cosa fare',
    lead="TiJarvis è un assistente vocale gratuito per Windows e Arch Linux. Dici “Jarvis” e gli chiedi: apri Spotify, leggi la posta, fammi un sito. Per le cose difficili usa il tuo abbonamento a Claude o ChatGPT.",
    cta1=('#installa', 'Scarica gratis'), cta2=('#film', 'Guarda il video'),
    try_label='Prova a parlargli', try_hint="Tocca una frase per sentirlo.", try_note="Sono risposte registrate. Il tuo microfono non viene usato.", mute='Muto',
    first=('Ci sono mail nuove?', 'Hai una mail nuova. Anna: venerdì alle dieci? La leggo?'), yes=('Sì', 'Sì, inviala.', "L'ho inviata ad Anna."), no=('No', 'No.', 'Va bene, non la invio.'),
    says=[('Ci sono mail nuove?', 'm1', 'Hai una mail nuova. Anna: venerdì alle dieci? La leggo?', '', False),
          ('Di’ ad Anna che venerdì alle dieci va benissimo.', 'm2', 'Ad Anna: venerdì alle dieci va benissimo. La invio?', '', True),
          ('Accendi le luci in soggiorno.', 'h1', 'Le luci sono accese.', '', False),
          ('Metti il riscaldamento a 21.', 'h2', 'Il riscaldamento è a 21 gradi.', '21°', False),
          ('Prendi appunti di questa riunione.', 't1', "Vorrei prendere appunti. Lo faccio solo se tutti i presenti sono d'accordo.", '', False),
          ('Stanotte confronta le tre offerte nei miei download.', 'n1', 'Bene. Lo faccio stanotte, appena non ci sei.', '', False)],
    film_title='Guardalo all’opera', film_lead='',
    film_label='Il film di TiJarvis 2.0', film_name='TiJarvis 2.0, il film', subs='Italiano', film_play='Fai partire il video', film_open='Apri il video',
    can_title='Cosa sa fare', can_lead='',
    watch='Vedilo nel video', say='Di’',
    eyes=('La webcam', "Riconosce viso, corpo, gesti delle mani e 80 oggetti di tutti i giorni. TiTech Man, un'armatura 3D sullo schermo, copia i tuoi movimenti. È tutto spento finché non dici di sì.",
          'Apri gli occhi', "TiTech Man, l'armatura 3D blu e argento, alza un braccio insieme alla persona davanti alla webcam."),
    big=[('hand', 'La mano fa da mouse', "Punta per muovere, unisci le dita per cliccare. La mano aperta lo ferma, il pollice in su vuol dire sì.", 'Attiva il mouse con la mano', 28,
          'Una mano con il guanto di TiTech Man pizzica un punto luminoso davanti a una persona disegnata dalla luce.'),
         ('cup', 'Chiedigli cos’hai in mano', "Alza una tazza, un libro o un telefono e chiediglielo. Li riconosce sul tuo computer.", 'Cosa ho in mano?', 43,
          'La persona tiene una tazza e Jarvis la segna con la scritta Tazza.'),
         ('mail', 'La posta', "Legge le mail nuove e scrive la risposta che detti, con Gmail o Outlook nel tuo browser. Te la rilegge e la invia solo se dici sì. La password non la vede.", 'Ci sono mail nuove?', 71,
          "Lo schermo di Jarvis con la risposta ad Anna e la domanda: inviare la mail ad Anna? Sì, fallo, oppure No."),
         ('meet', 'Appunti delle riunioni', "Prima chiede a tutti se va bene. Poi annota chi ha detto cosa, e alla fine hai le decisioni e i compiti. L'audio non viene salvato.", 'Prendi appunti di questa riunione', 89,
          'Un portatile sul tavolo di una riunione: quattro persone riconosciute dalla voce e le frasi che hanno detto.'),
         ('phone', 'Il computer sul telefono', "Inquadri un codice e vedi il tuo computer, ovunque sei. Tocchi, scrivi o gli parli. Niente app e niente account. Il computer deve essere acceso.", None, 105,
          'Un telefono mostra lo schermo del computer di casa e la risposta di Jarvis: il negozio apre il primo marzo.'),
         ('home', 'Luci, riscaldamento e TV', "Funziona con Philips Hue, Home Assistant e le TV LG e Samsung della tua rete di casa. Per porte, serrature e allarmi serve sempre il tuo sì.", 'Accendi le luci in soggiorno', 115,
          'Un soggiorno la sera: la lampada accanto al divano si è accesa, Jarvis è sul tavolino.'),
         ('mission', 'Ti fa un sito', "Prima ti mostra il piano. Claude lo costruisce, Jarvis lo apre, lo controlla e fa correggere gli errori. Puoi metterlo in pausa o aggiungere cose quando vuoi.", 'Crea un sito per la mia pizzeria', 48,
          "La missione di Jarvis: cinque passi, dal trovare lo stile al provarlo su un telefono, e l'anteprima del sito di una pizzeria."),
         ('report', 'Lavora di notte', "La sera gli dai un lavoro. Ti chiede subito quello che gli serve e al mattino ti dice com'è andata. Se serve il tuo sì, aspetta.", 'Stanotte confronta le tre offerte nei miei download', 132,
          'Al mattino Jarvis dice: buongiorno, mentre dormivi ho finito un lavoro, confronto delle tre offerte.')],
    more_title='E ancora', more_lead="Quasi tutto si accende e si spegne nelle impostazioni.",
    more=[('Sul computer', [
              ('Apre le cose', 'Programmi, siti, file, musica e impostazioni. Quelle semplici le fa subito, senza Claude.'),
              ('Mouse e tastiera', 'Trova pulsanti e menu sullo schermo e clicca, trascina, scorre e scrive al posto tuo.'),
              ('Spiega gli errori', 'Chiedigli cosa vuol dire un errore e cosa fare.'),
              ('Annulla', "I file spostati e le modifiche di Claude a un progetto si possono rimettere a posto per sette giorni."),
              ('Riprende da dove eri', "Se glielo permetti, riapre i programmi, i file e le pagine dell'ultima volta."),
              ('Si adatta al computer', 'Controlla processore, memoria e scheda grafica e si regola per andare veloce.')]),
          ('Impara', [
              ('I tuoi comandi', '“Quando dico serata film, apri Netflix e metti il volume a 40.”'),
              ('Guardandoti', 'Fai un lavoro una volta, lui segna i passaggi e la volta dopo lo fa lui. Su Linux serve X11.'),
              ('Da Claude e ChatGPT', "Si scrive come hanno risolto una cosa e la riusa."),
              ('La tua voce', 'Dopo cinque frasi ascolta solo te. È comodo, ma non è una serratura.'),
              ('Skill', "Guide scritte da altri. Le controlla, ti mostra cosa contengono e chiede prima di usarle."),
              ('Gli altri Jarvis', 'Se dici sì, scorciatoie e soluzioni si condividono. Mai i tuoi nomi, file o frasi.')]),
          ('Ogni giorno', [
              ('Buongiorno', "Ora, meteo, riunioni e mail da leggere."),
              ('Sveglia', "Ti sveglia all'ora che dici, anche col computer in sospensione. Da spento no."),
              ('Ti avvisa lui', 'Pioggia, riunione in arrivo, download finito. Durante giochi, film e chiamate tace.'),
              ('Tre lingue', 'Italiano, inglese e albanese: ascolto, voce e tutte le schermate.'),
              ('Colori', 'Cambia colore con il sole e il meteo della tua città.'),
              ('Aggiornamenti', 'Ti chiede, scarica la versione nuova, la controlla e tiene la memoria.')])],
    say_title='Frasi da provare', say_lead="Non ci sono comandi da imparare: parla normalmente. Per esempio:",
    say_cap='Esempi di frasi', say_head=['Per', 'Di’ “Jarvis” e poi'],
    say_rows=[('Aprire qualcosa', 'Apri Spotify | Cerca musica lo-fi su YouTube'), ('Musica e suono', 'Metti il volume a 30 | Canzone successiva'), ('Usare lo schermo', 'Clicca su Invia | Scorri in basso | Trascina report.pdf in Documenti'),
              ('Capire un errore', 'Cosa c’è che non va sul mio schermo?'), ('Creare qualcosa', 'Crea un sito per la mia pizzeria | Come va la missione?'), ('Tornare indietro', 'Rimetti com’era'),
              ('Insegnargli un lavoro', 'Guardami | Fatto'), ('Farlo studiare', 'Impara da Claude come si usa Excel'), ('Farti svegliare', 'Svegliami alle sette'), ('Ricordare', 'Ricordati che il lancio è a marzo'),
              ('Riprendere il lavoro', 'Riprendi da dove ero'), ('Cambiare lingua', 'Parla albanese | Parla inglese'), ('Aggiornarlo', 'Aggiornati | Che novità ci sono?')],
    rule_title='Comandi tu', rule_lead=None,
    rules=[('Prima chiede', 'Per inviare, cancellare, installare o comprare. Se lo interrompi, si ferma e ti ascolta.'),
           ('Quanto chiede lo scegli tu', "Con “Accetta sempre” chiede molto meno mentre Claude programma. Con “Hai il controllo totale” non chiede niente finché non dici “Chiedimi di nuovo”."),
           ('Il pulsante Stop', 'Ferma tutto. Ctrl+Alt+Backspace fa lo stesso.'),
           ('Password e carte no', 'Non le scrive. Le digiti tu.')],
    data_title='I tuoi dati', data_lead='',
    data_cap='Dove vanno i tuoi dati', data_head=['Cosa', 'Dove va'],
    data_rows=[('La tua voce', 'Resta sul computer. Non viene registrata né inviata.'),
               ('La webcam', 'Resta sul computer e non si salva niente. Se gli chiedi di guardare qualcosa, quella foto va alla tua AI.'),
               ('Quello che chiedi', "Le cose semplici le fa da solo. Il resto va a Claude o ChatGPT, a volte con un'immagine dello schermo."),
               ('Ricordi e appunti', 'File di testo sul tuo computer: li leggi, li cambi, li cancelli.'),
               ('Apprendimento condiviso, se dici sì', '<span>Righe brevi, come una scorciatoia che funziona, vanno su un nostro server. Niente di personale: <a href="%s">ecco cosa parte</a>.</span>' % SHARE),
               ('La tua città', 'Va a Open-Meteo.com per il meteo.'),
               ('Collegamento dal telefono', '<span>È cifrato. Un nostro piccolo server fa trovare i due dispositivi e, se serve, passa i dati cifrati: <a href="%s">ecco cosa vede</a>.</span>' % SEEN)],
    get_title='Installazione', get_lead="Il download è di 150–180 MB. Al primo avvio scarica la voce, altre centinaia di MB.",
    get=[('Windows 10 e 11', ["Apri la pagina dei download e prendi il file che inizia con <strong>TiJarvis-Setup</strong>.", "Aprilo. Non è firmato, quindi Windows avvisa: scegli “Ulteriori informazioni” e poi “Esegui comunque”."], None, 'Scarica per Windows'),
         ('Arch Linux', ["Apri la pagina dei download e prendi il file che finisce con <strong>.pkg.tar.zst</strong>.", "Installalo con questo comando e riavvia. Con Wayland aggiungi <strong>grim</strong>, <strong>spectacle</strong> o <strong>gnome-screenshot</strong> per fargli vedere lo schermo."], 'sudo pacman -U jarvis-*-x86_64.pkg.tar.zst', 'Scarica per Arch Linux')],
    start_title='Primo avvio', start=[('Il tuo nome', "E la città, per il meteo."), ('La voce', 'Maschile o femminile. Le senti prima di scegliere.'),
           ('Claude o ChatGPT', "Premi Collega e accedi. Ne basta uno: un piano Claude a pagamento o un piano ChatGPT."), ('Di’ “Jarvis”', 'Quando la voce è pronta ti saluta.')],
    state="<strong>È un programma giovane.</strong> Lo proviamo soprattutto su Arch Linux con X11. Windows, Wayland e telefoni sono meno provati. In albanese capisce bene i comandi di tutti i giorni, meno le frasi lunghe.",
    faq_title='Domande',
    faq=[('È gratis?', 'Sì, e il codice è pubblico su <a href="%s">GitHub</a>. Ti serve un tuo abbonamento a Claude o ChatGPT, con i suoi limiti.' % CODE),
         ('Mac o altri Linux?', 'Per ora no. Solo Windows 10, Windows 11 e Arch Linux.'),
         ('Ascolta sempre?', "Da acceso aspetta il suo nome, sul tuo computer. Un piccolo Jarvis in un angolo ti mostra quando ti sente. Puoi nasconderlo o chiuderlo."),
         ('Funziona senza internet?', 'Le cose semplici sì: aprire programmi, volume, timer. Per ragionare serve Claude o ChatGPT.'),
         ('Può fare danni?', "Prima dei passi delicati chiede, molte cose si annullano e Stop ferma tutto. Col controllo totale non chiede più, quindi usalo solo mentre guardi."),
         ('TiJarvis o Jarvis?', 'Il programma è TiJarvis. Lui risponde a “Jarvis”.'),
         ('Siete partner di Anthropic o OpenAI?', 'No. TiJarvis usa i loro programmi ufficiali con il tuo account.')],
    end_title='Prova TiJarvis', end_text="Scaricalo, scegli una voce e di’ “Jarvis”. Se qualcosa non va, scrivicelo su GitHub.",
    end_cta=(GET, 'Scarica TiJarvis'), end_link=(CODE + '/issues/new/choose', 'Segnala un problema'),
)

EN = dict(
    lang='en', title='TiJarvis: the voice assistant that runs your computer',
    description='TiJarvis is a free voice assistant for Windows and Arch Linux. Say “Jarvis” and ask him to open programs, read your email or build a website.',
    crumbs=('Home', 'Products', 'TiJarvis'), crumbs_label='Breadcrumb',
    h1='Tell your computer what to do',
    lead='TiJarvis is a free voice assistant for Windows and Arch Linux. Say “Jarvis” and ask: open Spotify, read my email, build me a website. For the harder things he uses your own Claude or ChatGPT plan.',
    cta1=('#install', 'Download for free'), cta2=('#film', 'Watch the video'),
    try_label='Try talking to him', try_hint='Tap a line to hear him.', try_note='These are recorded answers. Your microphone is not used.', mute='Mute',
    first=('Any new email?', 'You have one new mail. Anna: Friday at ten? Shall I read it?'), yes=('Yes', 'Yes, send it.', 'Sent to Anna.'), no=('No', 'No.', 'All right, I will not send it.'),
    says=[('Any new email?', 'm1', 'You have one new mail. Anna: Friday at ten? Shall I read it?', '', False),
          ('Tell Anna Friday at ten is perfect.', 'm2', 'To Anna: Friday at ten is perfect. Shall I send it?', '', True),
          ('Turn on the living room lights.', 'h1', 'The lights in the living room are on.', '', False),
          ('Set the heating to 21.', 'h2', 'The heating is set to 21 degrees.', '21°', False),
          ('Take notes of this meeting.', 't1', 'I would like to take notes. I only do it when everybody here agrees.', '', False),
          ('Tonight, compare the three offers in my downloads.', 'n1', 'Good. I do that tonight, as soon as you are away.', '', False)],
    film_title='See him at work', film_lead='',
    film_label='The TiJarvis 2.0 film', film_name='TiJarvis 2.0, the film', subs='English', film_play='Play the video', film_open='Open the video',
    can_title='What he can do', can_lead='',
    watch='See it in the video', say='Say',
    eyes=('The webcam', 'He knows your face, your body, your hand gestures and 80 everyday objects. TiTech Man, a 3D suit on screen, copies your movements. All of it stays off until you say yes.',
          'Open your eyes', 'TiTech Man, the blue and silver 3D suit, raises an arm together with the person in front of the webcam.'),
    big=[('hand', 'Your hand is the mouse', 'Point to move, pinch to click. An open hand stops him, a thumb up means yes.', 'Use my hand as the mouse', 28,
          'A hand in the glove of TiTech Man pinches a point of light in front of a person drawn in light.'),
         ('cup', 'Ask what you are holding', 'Hold up a cup, a book or a phone and ask. He recognises it on your computer.', 'What am I holding?', 43,
          'The person holds a cup and Jarvis marks it with the word Cup.'),
         ('mail', 'Email', 'He reads your new email and writes the reply you dictate, using Gmail or Outlook in your browser. He reads it back and sends it only when you say yes. He never sees your password.', 'Read my new emails', 71,
          'The screen of Jarvis with the answer to Anna and the question: send the mail to Anna? Yes, do it, or No.'),
         ('meet', 'Meeting notes', 'He asks everyone first if it is OK. Then he writes down who said what and gives you the decisions and the to-dos. No recording is kept.', 'Take notes of this meeting', 89,
          'A laptop on a meeting table: four people told apart by their voice, and the sentences they said.'),
         ('phone', 'Your computer on your phone', 'Scan a code and you see your computer, wherever you are. Tap, type or talk to him. No app, no account. The computer has to be on.', None, 105,
          'A phone shows the screen of the computer at home and the answer of Jarvis: the shop opens on the first of March.'),
         ('home', 'Lights, heating and TV', 'Works with Philips Hue, Home Assistant and LG and Samsung TVs on your home network. Doors, locks and alarms always need your yes.', 'Turn on the living room lights', 115,
          'A living room in the evening: the lamp next to the sofa is on, Jarvis is on the small table.'),
         ('mission', 'He builds you a website', 'First he shows you the plan. Claude builds it, then Jarvis opens it, checks it and gets the mistakes fixed. Pause him or add things any time.', 'Build a website for my pizza shop', 48,
          'A mission of Jarvis: five steps, from finding a look to testing it on a phone, and the preview of a pizza shop website.'),
         ('report', 'Jobs overnight', 'Give him a job in the evening. He asks what he needs right away and tells you how it went in the morning. Anything that needs your yes waits.', 'Tonight, compare the three offers in my downloads', 132,
          'In the morning Jarvis says: good morning, while you slept I finished one job, compare the three offers.')],
    more_title='Also', more_lead='Most of this can be switched on or off in the settings.',
    more=[('On your computer', [
              ('Opens things', 'Programs, websites, files, music and settings. Simple ones happen at once, without Claude.'),
              ('Mouse and keyboard', 'He finds buttons and menus on screen, then clicks, drags, scrolls and types for you.'),
              ('Explains errors', 'Ask what an error means and what to do about it.'),
              ('Undo', 'Moved files and Claude’s changes to a project can be put back for seven days.'),
              ('Where you left off', 'If you allow it, he reopens your programs, files and pages from last time.'),
              ('Fits your computer', 'He checks processor, memory and graphics card and sets himself up to run fast.')]),
          ('Learning', [
              ('Your own commands', '“When I say movie night, open Netflix and set the volume to 40.”'),
              ('Show him once', 'Do a job once, he notes the steps and does it next time. On Linux this needs X11.'),
              ('From Claude and ChatGPT', 'He writes down how they solved something and reuses it.'),
              ('Your voice', 'After five sentences he only listens to you. Handy, but not a security lock.'),
              ('Skills', 'Guides other people wrote. He checks them, shows you what is inside and asks before using them.'),
              ('Other Jarvises', 'If you say yes, working shortcuts and fixes are shared. Never your names, files or sentences.')]),
          ('Every day', [
              ('Good morning', 'Time, weather, meetings and unread email.'),
              ('Wake-up', 'He wakes you at the time you say, even if the computer is asleep. Not if it is off.'),
              ('Heads-ups', 'Rain, a meeting about to start, a finished download. Quiet during games, films and calls.'),
              ('Three languages', 'English, Italian and Albanian, for listening, speaking and every screen.'),
              ('Colours', 'He changes colour with the sun and weather in your city.'),
              ('Updates', 'He asks, downloads the new version, checks it and keeps his memory.')])],
    say_title='Things to say', say_lead='There are no commands to memorise. Just talk, for example:',
    say_cap='Example sentences', say_head=['To', 'Say “Jarvis” and then'],
    say_rows=[('Open something', 'Open Spotify | Search for lo-fi on YouTube'), ('Music and sound', 'Volume 30 | Next song'), ('Use the screen', 'Click send | Scroll down | Drag report.pdf into Documents'),
              ('Understand an error', 'What is wrong on my screen?'), ('Make something', 'Build a website for my pizza shop | How is the mission going?'), ('Go back', 'Undo that'),
              ('Teach him a job', 'Watch me | Done'), ('Let him study', 'Learn from Claude how to use Excel'), ('Be woken up', 'Wake me up at 7'), ('Remember', 'Remember that the launch is in March'),
              ('Pick up your work', 'Continue where I stopped'), ('Change the language', 'Speak Italian | Speak Albanian'), ('Update him', 'Update yourself | What’s new?')],
    rule_title='You’re in charge', rule_lead=None,
    rules=[('He asks first', 'Before sending, deleting, installing or buying. Talk over him and he stops to listen.'),
           ('You pick how much he asks', 'With “Auto accept” he asks far less while Claude codes. With “You have full control” he asks nothing until you say “Ask me again”.'),
           ('A Stop button', 'It stops everything. Ctrl+Alt+Backspace does the same.'),
           ('No passwords or cards', 'He won’t type them. You do.')],
    data_title='Your data', data_lead='',
    data_cap='Where your data goes', data_head=['What', 'Where it goes'],
    data_rows=[('Your voice', 'Stays on your computer. It is not recorded or sent.'),
               ('The webcam', 'Stays on your computer and nothing is saved. If you ask him to look at something, that one picture goes to your AI.'),
               ('What you ask', 'Simple things he handles himself. The rest goes to Claude or ChatGPT, sometimes with a picture of your screen.'),
               ('Memory and notes', 'Text files on your computer. Read, change or delete them.'),
               ('Shared learning, if you say yes', '<span>Short lines, like a shortcut that works, go to our server. Nothing personal: <a href="%s">see what is sent</a>.</span>' % SHARE),
               ('Your city', 'Goes to Open-Meteo.com for the weather.'),
               ('Phone connection', '<span>It is encrypted. Our small server helps the two find each other and, if needed, passes the encrypted data on: <a href="%s">see what it sees</a>.</span>' % SEEN)],
    get_title='Install', get_lead='The download is 150 to 180 MB. On first start he also gets his voice, a few hundred MB more.',
    get=[('Windows 10 and 11', ['Open the download page and get the file that starts with <strong>TiJarvis-Setup</strong>.', 'Open it. It is not signed, so Windows warns you: choose “More info” and then “Run anyway”.'], None, 'Download for Windows'),
         ('Arch Linux', ['Open the download page and get the file that ends with <strong>.pkg.tar.zst</strong>.', 'Install it with this command and restart. On Wayland add <strong>grim</strong>, <strong>spectacle</strong> or <strong>gnome-screenshot</strong> so he can see the screen.'], 'sudo pacman -U jarvis-*-x86_64.pkg.tar.zst', 'Download for Arch Linux')],
    start_title='First start', start=[('Your name', 'And your city, for the weather.'), ('A voice', 'Male or female. You hear it before you choose.'),
           ('Claude or ChatGPT', 'Press Connect and sign in. One is enough: a paid Claude plan or a ChatGPT plan.'), ('Say “Jarvis”', 'Once his voice is ready, he says hello.')],
    state='<strong>He is still young.</strong> We test mostly on Arch Linux with X11. Windows, Wayland and phones have had less testing. In Albanian he understands everyday commands well, long sentences less.',
    faq_title='Questions',
    faq=[('Is it free?', 'Yes, and the code is public on <a href="%s">GitHub</a>. You need your own Claude or ChatGPT plan, with its limits.' % CODE),
         ('Mac or other Linux?', 'Not yet. Only Windows 10, Windows 11 and Arch Linux.'),
         ('Is he always listening?', 'While he is on he waits for his name, on your computer. A small Jarvis in a corner shows when he hears you. You can hide or close it.'),
         ('Does it work without internet?', 'Simple things do: opening programs, volume, timers. Thinking needs Claude or ChatGPT.'),
         ('Can he break something?', 'He asks before risky steps, many things can be undone and Stop ends everything. With full control he stops asking, so use it only while you watch.'),
         ('TiJarvis or Jarvis?', 'The program is TiJarvis. He answers to “Jarvis”.'),
         ('Are you partners with Anthropic or OpenAI?', 'No. TiJarvis uses their official programs with your account.')],
    end_title='Try TiJarvis', end_text='Download it, pick a voice and say “Jarvis”. If something breaks, tell us on GitHub.',
    end_cta=(GET, 'Download TiJarvis'), end_link=(CODE + '/issues/new/choose', 'Report a problem'),
)

CSS = """<style>
.tj-page{--tj-sky:#0a1333;--tj-ground:#101f4d;--tj-light:#dbe6ff;--tj-glow:#5b86ff}
.tj-hero{position:relative;isolation:isolate;margin:calc(clamp(92px,14svh,152px) * -1) calc(var(--space-1) * -1) 0;padding:clamp(92px,14svh,152px) var(--space-1) clamp(36px,5vw,64px);--tj-sky:#0a1333;--tj-ground:#101f4d;--tj-light:#dbe6ff;--tj-glow:#5b86ff}
.tj-hero[data-hour=morning]{--tj-sky:#14304a;--tj-ground:#3a2c44;--tj-light:#ffe0b0;--tj-glow:#6fd0e6}
.tj-hero[data-hour=afternoon]{--tj-sky:#06303f;--tj-ground:#0b4a59;--tj-light:#e6fbff;--tj-glow:#39bfe0}
.tj-hero[data-hour=evening]{--tj-sky:#1b1440;--tj-ground:#47203f;--tj-light:#ffc79a;--tj-glow:#a07bff}
.tj-hero::before,.tj-hero canvas{content:"";position:absolute;z-index:-1;inset:0;width:100%;height:100%;-webkit-mask:linear-gradient(#0000,#000 22%,#000 82%,#0000);mask:linear-gradient(#0000,#000 22%,#000 82%,#0000)}
.tj-hero::before{background:linear-gradient(var(--tj-sky),var(--tj-ground))}
.tj-hero.is-live::before{display:none}
.tj-hero .head{margin-top:clamp(22px,3.4vh,40px)}
.tj-one-line{display:block}
.tj-hero .head__title{max-width:none;font-size:clamp(42px,7.6vw,118px)}
.tj-hero .head__lead{max-width:60ch}
.tj-name{display:flex;align-items:center;gap:12px;font-family:var(--font-1);font-size:26px;font-weight:700;letter-spacing:-.02em}
.tj-wave{height:clamp(190px,25vw,340px)}
.tj-talk{display:grid;gap:22px}
.tj-stage{display:flex;flex-direction:column;gap:16px;min-height:158px}
.tj-lines{display:grid;gap:6px;align-content:start}
.tj-you{color:color-mix(in srgb,var(--color-2) 78%,transparent);font-size:17px}
.tj-him{font-family:var(--font-1);font-size:clamp(25px,2.4vw,40px);font-weight:700;letter-spacing:-.03em;line-height:1.08;text-wrap:balance}
.tj-ask{display:flex;gap:10px}
.tj-ask[hidden]{display:none}
.tj-ask button,.tj-says button,.tj-mute{min-height:44px;border:1px solid color-mix(in srgb,var(--color-2) 34%,transparent);border-radius:999px;background:color-mix(in srgb,var(--color-1) 42%,transparent);color:var(--color-2);font:500 16px/1.25 var(--font-2);cursor:pointer;transition:background-color .2s,border-color .2s}
.tj-ask button{min-width:84px;padding:0 24px;font-weight:600}
.tj-ask button:first-child{border-color:#b79dff;background:#b79dff;color:#140c33}
.tj-says{display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:0;list-style:none}
.tj-says button{padding:9px 18px;text-align:left}
.tj-says .is-on{border-color:var(--color-2);background:color-mix(in srgb,var(--color-2) 18%,transparent)}
@media (hover:hover){.tj-says button:hover,.tj-mute:hover{border-color:var(--color-2)}}
.tj-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 24px;color:color-mix(in srgb,var(--color-2) 78%,transparent);font-size:15px}
.tj-foot p{max-width:62ch}
.tj-try{display:grid;gap:12px}
.tj-hint{font-weight:600}
.tj-mute{padding:0 18px;font-size:15px}
.tj-mute[aria-pressed=true]{border-color:var(--color-2);background:var(--color-2);color:var(--color-1)}
.tj-page .tj-hero+.sect{margin-top:clamp(56px,9vh,110px)}
.tj-film{display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--radius-1);background:#000;scroll-margin-top:90px}
.tj-screen{position:relative}
.tj-cover{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;border-radius:var(--radius-1);overflow:hidden;background:#000;cursor:pointer}
.tj-cover[hidden]{display:none}
.tj-cover img{display:block;width:100%;height:100%;object-fit:cover}
.tj-cover span{position:absolute;left:50%;top:50%;width:72px;height:72px;transform:translate(-50%,-50%);border-radius:50%;background:rgba(8,12,22,.72);border:2px solid #fff}
.tj-cover span::after{content:"";position:absolute;left:54%;top:50%;transform:translate(-50%,-50%);border-style:solid;border-width:13px 0 13px 21px;border-color:transparent transparent transparent #fff}
@media (max-width:480px){.tj-cover span{width:60px;height:60px}.tj-cover span::after{border-width:11px 0 11px 18px}}
.tj-open{margin-top:12px;font-size:15px}
.tj-open a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.tj-can{display:grid;gap:clamp(44px,5.4vw,76px) clamp(20px,2.6vw,40px)}
.tj-one{display:grid;gap:12px;align-content:start;justify-items:start}
.tj-one img{display:block;width:100%;height:auto;margin-bottom:6px;border-radius:var(--radius-1);background:var(--color-7)}
.tj-one p{max-width:56ch;color:var(--color-5)}
.tj-one .tj-said{color:var(--color-2);font-weight:600}
.tj-one h3{text-wrap:balance}
.tj-wide .tj-txt{display:grid;gap:12px;justify-items:start}
.tj-more{display:grid;gap:clamp(40px,5vw,64px)}
.tj-group{display:grid;gap:16px}
.tj-page .table td,.tj-page .table td:last-child{white-space:normal;color:var(--color-5);line-height:1.5}
.tj-page .sect--paper .table td,.tj-page .sect--paper .table td:last-child{color:var(--color-1)}
.tj-page .table thead th{letter-spacing:0;text-transform:none;font-size:14px}
.tj-q{display:block}
.tj-page .table a{color:var(--color-2);text-underline-offset:3px}
.tj-get{display:grid;gap:clamp(36px,4vw,56px) clamp(28px,4vw,64px)}
.tj-sys{display:flex;flex-direction:column;align-items:flex-start;gap:18px;min-width:0;padding-top:18px;border-top:1px solid var(--line)}
.tj-sys ol{display:grid;gap:12px;padding-left:1.2em;margin:0;list-style:decimal;color:var(--color-5)}
.tj-sys li::marker{color:var(--color-2);font-weight:600}
.tj-sys strong{color:var(--color-2);font-weight:600}
.tj-sys pre{width:100%;margin:0;padding:14px 16px;overflow-x:auto;border-radius:var(--radius-1);background:#0a1118;font-size:15px}
.tj-sys code{font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;font-weight:400}
.tj-sys .m-btn{margin-top:auto}
.tj-first{display:grid;gap:22px;margin-top:clamp(20px,3vw,36px)}
@media (min-width:860px){
.tj-stage{flex-direction:row;align-items:flex-end;gap:32px;min-height:78px}
.tj-talk{gap:30px}
.tj-ask{flex:none}
.tj-can{grid-template-columns:repeat(2,minmax(0,1fr))}
.tj-wide{grid-column:1/-1}
.tj-wide .tj-txt{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:clamp(20px,2.6vw,40px);width:100%}
.tj-wide .tj-txt>div{display:grid;gap:12px;justify-items:start;align-content:start}
.tj-group{grid-template-columns:minmax(0,1fr) minmax(0,3fr);gap:clamp(20px,2.6vw,40px)}
.tj-get{grid-template-columns:repeat(2,minmax(0,1fr))}
.tj-say .table th:first-child,.tj-data .table th:first-child{width:28%}
}
@media (max-width:860px){
.tj-page .tj-say .table tbody tr{margin:0;padding:14px 0;border:0;border-top:1px solid var(--line-paper);border-radius:0;background:none}
.tj-page .tj-say .table tbody th{padding:0 0 4px;border:0}
.tj-page .tj-say .table tbody td{padding:0;border:0}
.tj-page .tj-say .table tbody td::before{display:none}
}
@media (max-width:560px){.tj-hero .head__title{max-width:none}.tj-says button{width:100%;border-radius:16px}}
</style>
<noscript><style>.tj-try,.tj-foot{display:none}</style></noscript>
<script type="module" src="/assets/js/tijarvis.js?v=VERSION"></script>
""".replace('VERSION', VERSION)


def button(text, clip, answer, show='', asks=False, label=None):
    return '<button type="button" data-say="%s" data-clip="%s" data-he="%s"%s%s>%s</button>' % (esc(text), clip, esc(answer), ' data-show="%s"' % esc(show) if show else '', ' data-asks' if asks else '', esc(label or text))


def title(text):
    """The first sentence on its own line, the dot stays with the second."""
    a, dot, b = text.partition('. ')
    return '<span class="tj-one-line">%s.</span> %s' % (esc(a), esc(b)) if dot else esc(a)


def hero(p, trail):
    return '''<div class="tj-hero" data-tijarvis>
      <canvas aria-hidden="true"></canvas>
      <nav aria-label="%s"><ol class="crumbs">%s</ol></nav>
      <div class="head">
        <p class="tj-name">%sTiJarvis</p>
        <h1 class="m-text-3 head__title">%s<span class="m-dot" aria-hidden="true"></span></h1>
        <p class="m-text-5 head__lead">%s</p>
        <div class="head__actions">
          <a class="m-btn" href="%s"><span>%s</span></a>
          <a class="m-link" href="%s"><span class="m-link__label">%s</span></a>
        </div>
      </div>
      <div class="tj-wave" data-wave></div>
      <div class="tj-talk" data-box role="group" aria-label="%s">
        <div class="tj-stage"><div class="tj-lines"><p class="tj-you" data-you>%s</p><p class="tj-him" data-him role="status">%s</p></div><div class="tj-ask" data-ask hidden>%s%s</div></div>
        <div class="tj-try"><p class="tj-hint">%s</p><ul class="tj-says">%s</ul></div>
        <div class="tj-foot"><p>%s</p><button class="tj-mute" type="button" data-mute aria-pressed="false">%s</button></div>
      </div>
    </div>''' % (p['crumbs_label'], trail, LOGO, title(p['h1']), esc(p['lead']), p['cta1'][0], esc(p['cta1'][1]), p['cta2'][0], esc(p['cta2'][1]), esc(p['try_label']), esc(p['first'][0]), esc(p['first'][1]),
                 button(p['yes'][1], 'm3', p['yes'][2], label=p['yes'][0]), button(p['no'][1], 'no', p['no'][2], label=p['no'][0]), esc(p['try_hint']), ''.join('<li>%s</li>' % button(*s) for s in p['says']), esc(p['try_note']), esc(p['mute']))


def picture(p, name, alt, sizes, wide=False):
    n = '/assets/img/tijarvis/' + (name if name in ('suit', 'hand', 'home') else '%s-%s' % (name, p['lang']))
    return '<img src="%s-1400.webp" srcset="%s-700.webp 700w, %s-1400.webp 1400w%s" sizes="%s" width="1400" height="788" alt="%s" loading="lazy" decoding="async">' % (n, n, n, ', %s-1920.webp 1920w' % n if wide else '', sizes, esc(alt))


def watch(p, at, what):
    return '<a class="m-link-2" href="#film" data-at="%d" aria-label="%s: %s">%s</a>' % (at, esc(p['watch']), esc(what), esc(p['watch']))


def said(p, text):
    return '<p class="tj-said">%s</p>' % esc('%s “%s”' % (p['say'], text)) if text else ''


def abilities(p):
    t, text, say, alt = p['eyes']
    out = ['<article class="tj-one tj-wide">%s<div class="tj-txt"><h3 class="m-text-4">%s</h3><div><p>%s</p>%s%s</div></div></article>' % (picture(p, 'suit', alt, '94vw', True), esc(t), esc(text), said(p, say), watch(p, 8, t))]
    out += ['<article class="tj-one">%s<h3 class="m-text-7">%s</h3><p>%s</p>%s%s</article>' % (picture(p, n, alt, '(min-width: 860px) 46vw, 94vw'), esc(t), esc(text), said(p, say), watch(p, at, t)) for n, t, text, say, at, alt in p['big']]
    return '<div class="tj-can">\n%s\n</div>' % '\n'.join(out)


def film(p):
    """A plain picture with a play button lies over the player: some phones draw an unplayed video as a black box."""
    v = '/assets/video/tijarvis/film-%s' % p['lang']
    pic = '/assets/img/tijarvis/cover-1400.webp'
    return ('<div class="tj-screen"><video class="tj-film" data-film controls playsinline preload="metadata" width="1280" height="720" poster="%s" aria-label="%s"><source src="%s.mp4?v=2" type="video/mp4"><track kind="captions" src="%s.vtt" srclang="%s" label="%s"></video>'
            '<button type="button" class="tj-cover" data-cover hidden aria-label="%s"><img src="%s" width="1400" height="788" alt="" decoding="async"><span aria-hidden="true"></span></button></div>'
            '\n<p class="tj-open"><a href="%s.mp4?v=2">%s</a></p>') % (pic, esc(p['film_label']), v, v, p['lang'], p['subs'], esc(p['film_play']), pic, v, esc(p['film_open']))


def install(p):
    one = lambda s: '<div class="tj-sys"><h3 class="m-text-7">%s</h3><ol>%s</ol>%s<a class="m-btn" href="%s"><span>%s</span></a></div>' % (esc(s[0]), ''.join('<li>%s</li>' % x for x in s[1]), '<pre tabindex="0"><code>%s</code></pre>' % esc(s[2]) if s[2] else '', GET, esc(s[3]))
    return '<div class="tj-get">%s</div>\n<div class="tj-first"><h3 class="m-text-7">%s</h3>%s</div>\n<p class="note"><span>%s</span></p>' % (''.join(one(s) for s in p['get']), esc(p['start_title']), checks([(a, esc(b)) for a, b in p['start']]), p['state'])


def build(p):
    lang, it = p['lang'], p['lang'] == 'it'
    src = open(os.path.join(ROOT, 'stokka' if it else 'en/stokka', 'index.html'), encoding='utf-8').read()
    head, nav, foot = src[:src.index('<script type="application/ld+json">')], src[src.index('<body>'):src.index('<main id="main">')], src[src.index('<footer id="footer"'):]
    url = SITE + PATHS[lang]
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(p['title']), head, flags=re.S)
    for k, v in (('name="description"', p['description']), ('property="og:title"', p['title']), ('property="og:description"', p['description']), ('property="og:url"', url)):
        head = re.sub(r'(<meta %s content=")[^"]*(")' % k, lambda m: m.group(1) + esc(v) + m.group(2), head, count=1)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', r'\g<1>%s\2' % (SITE + '/assets/img/tijarvis/share-1200x630.jpg'), head)
    head = head.replace('property="og:image:type" content="image/png"', 'property="og:image:type" content="image/jpeg"')
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*"[^>]*>', '', head)
    head = head.replace('<link rel="icon" href="/favicon.ico"', ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % x for x in (('it-IT', SITE + PATHS['it']), ('en', SITE + PATHS['en']), ('sq-AL', ALBANIAN), ('x-default', SITE + PATHS['it']))) + '<link rel="icon" href="/favicon.ico"', 1)
    crumbs = (('/', '/prodotti/') if it else ('/en/', '/en/products/')) + (PATHS[lang],)
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'TiTech Digital', 'url': SITE + '/'},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(zip(p['crumbs'], crumbs))]},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'description': p['description'], 'inLanguage': 'it-IT' if it else 'en', 'datePublished': DATE, 'dateModified': DATE, 'publisher': {'@id': SITE + '/#organization'}},
        {'@type': 'SoftwareApplication', '@id': url + '#software', 'name': 'TiJarvis', 'url': url, 'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Windows 10, Windows 11, Arch Linux', 'description': p['description'], 'inLanguage': ['it', 'en', 'sq'],
         'isAccessibleForFree': True, 'downloadUrl': GET, 'sameAs': CODE, 'image': SITE + '/assets/img/tijarvis/film-1400.webp', 'publisher': {'@id': SITE + '/#organization'}},
        {'@type': 'VideoObject', '@id': url + '#film', 'name': p['film_name'], 'description': p['description'], 'thumbnailUrl': SITE + '/assets/img/tijarvis/film-1400.webp', 'uploadDate': DATE + 'T12:00:00+01:00', 'duration': 'PT2M43S', 'contentUrl': SITE + '/assets/video/tijarvis/film-%s.mp4' % lang, 'inLanguage': 'it-IT' if it else 'en', 'publisher': {'@id': SITE + '/#organization'}},
        {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(b)}} for a, b in p['faq']]}]}
    trail = ''.join('<li><a href="%s">%s</a></li>' % (u, esc(n)) for n, u in zip(p['crumbs'][:-1], crumbs)) + '<li aria-current="page">%s</li>' % esc(p['crumbs'][-1])
    phrases = [(a, ''.join('<span class="tj-q">“%s”</span>' % esc(x) for x in b.split(' | '))) for a, b in p['say_rows']]
    body = '\n\n'.join([
        section('film', p['film_title'], film(p), lead=esc(p['film_lead'])),
        section('cosa-fa' if it else 'what-he-does', p['can_title'], abilities(p), lead=esc(p['can_lead'])),
        section('ogni-giorno' if it else 'every-day', p['more_title'], '<div class="tj-more">%s</div>' % ''.join('<div class="tj-group"><h3 class="m-text-7">%s</h3>%s</div>' % (esc(g), checks([(a, esc(b)) for a, b in l])) for g, l in p['more']), lead=esc(p['more_lead'])),
        section('frasi' if it else 'sentences', p['say_title'], '<div class="tj-say">%s</div>' % table(p['say_cap'], p['say_head'], phrases), lead=esc(p['say_lead'])).replace('class="sect"', 'class="sect sect--paper"', 1),
        section('controllo' if it else 'control', p['rule_title'], checks([(a, esc(b)) for a, b in p['rules']]), lead=p['rule_lead']),
        section('dati' if it else 'data', p['data_title'], '<div class="tj-data">%s</div>' % table(p['data_cap'], p['data_head'], p['data_rows']), lead=esc(p['data_lead'])),
        section('installa' if it else 'install', p['get_title'], install(p), lead=esc(p['get_lead'])),
        section('faq', p['faq_title'], '<div class="faq">\n%s\n</div>' % '\n'.join('  <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(a), b) for a, b in p['faq'])),
    ])
    main = '''<main id="main">
  <div class="shell page stokka-page tj-page">
    %s

%s

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">%s<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">%s</p>
        <div class="cta__actions"><a class="m-btn-2" href="%s"><span>%s</span></a><a class="m-link" href="%s" style="color:inherit"><span class="m-link__label">%s</span></a></div>
      </div>
    </section>
  </div>
</main>
''' % (hero(p, trail), body, esc(p['end_title']), esc(p['end_text']), p['end_cta'][0], esc(p['end_cta'][1]), p['end_link'][0], esc(p['end_link'][1]))
    nav = re.sub(r'(class="(?:nav|menu)__lang" href=")[^"]*(")', r'\g<1>%s\2' % PATHS['en' if it else 'it'], nav)
    ld = '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=2) + '\n</script>\n'
    out = os.path.join(ROOT, PATHS[lang].strip('/')); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + ld + CSS + '</head>\n' + nav + main + foot)
    print('wrote', PATHS[lang])


if __name__ == '__main__':
    build(IT)
    build(EN)
