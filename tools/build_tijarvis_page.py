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
VERSION = '20261225'
LOGO = '<svg viewBox="6 18 100 84" width="38" height="32" aria-hidden="true"><path fill="currentColor" d="M48 18H82L72 28V82L52 102H26L6 82V66H30V72L36 78H42L48 72Z"/><path fill="#38bdf8" d="M90 18H106V42H78V30Z"/></svg>'

IT = dict(
    lang='it', title="TiJarvis: l'assistente vocale che usa il computer per te",
    description="Di' il suo nome e Jarvis apre programmi, risponde alle mail, prende appunti e crea siti. Gratis per Windows e Arch Linux, in italiano, inglese e albanese. Ascoltalo qui.",
    crumbs=('Home', 'Prodotti', 'TiJarvis'), crumbs_label='Percorso',
    h1='Tu parli. Il computer lo usa lui',
    lead="TiJarvis è un assistente vocale gratuito per Windows e Arch Linux. Dici “Jarvis” e lui apre programmi, muove il mouse, risponde alle mail, prende appunti e crea siti. Per pensare usa il tuo abbonamento a Claude o ChatGPT.",
    cta1=('#installa', 'Scarica gratis'), cta2=('#film', 'Guarda il film'),
    try_label='Prova a parlargli', try_hint="Tocca una frase e ascolta come risponde.", try_note="È un esempio con la sua voce registrata: il microfono qui resta spento.", mute='Senza voce',
    first=('Leggimi le mie nuove mail.', 'Hai una mail nuova. Anna: venerdì alle dieci? La leggo?'), yes=('Sì', 'Sì, inviala pure.', "L'ho inviata ad Anna."), no=('No', 'No.', 'Va bene, non la invio.'),
    says=[('Leggimi le mie nuove mail.', 'm1', 'Hai una mail nuova. Anna: venerdì alle dieci? La leggo?', '', False),
          ('Rispondi ad Anna: venerdì alle dieci va benissimo.', 'm2', 'Ad Anna: venerdì alle dieci va benissimo. La invio?', '', True),
          ('Accendi le luci in soggiorno.', 'h1', 'Le luci sono accese.', '', False),
          ('Metti il riscaldamento a 21.', 'h2', 'Il riscaldamento è a 21 gradi.', '21°', False),
          ('Prendi appunti di questa riunione.', 't1', "Vorrei prendere appunti. Lo faccio solo se tutti i presenti sono d'accordo.", '', False),
          ('Stanotte confronta le tre offerte nei miei download.', 'n1', 'Bene. Lo faccio stanotte, appena non ci sei.', '', False)],
    film_title='Quasi tre minuti con Jarvis', film_lead="Le schermate vengono dal programma, con mail e nomi inventati. Le stanze e la persona sono in 3D.",
    film_label='Il film di TiJarvis 2.0', film_name='TiJarvis 2.0, il film', subs='Italiano',
    can_title='Cosa sa fare', can_lead="Le cose più grandi, una per una. Sotto ogni immagine trovi il punto del film in cui le vedi.",
    watch='Guardalo nel film', say='Di’',
    eyes=('Ti vede, se lo vuoi', "Con la webcam riconosce viso, corpo, gesti e 80 tipi di oggetti. Quando ti muovi, si muove anche TiTech Man, un'armatura in 3D fatta di 291 piastre. Te lo chiede prima, una funzione alla volta, e puoi saltarle tutte.",
          'Apri gli occhi', "TiTech Man, l'armatura 3D blu e argento, alza un braccio insieme alla persona davanti alla webcam."),
    big=[('hand', 'La tua mano diventa il mouse', "Punti con la mano e pizzichi l'aria per cliccare. La mano aperta vuol dire stop, il pollice in su vuol dire sì.", 'Attiva il mouse con la mano', 28,
          'Una mano con il guanto di TiTech Man pizzica un punto luminoso davanti a una persona disegnata dalla luce.'),
         ('cup', 'Sa cosa hai in mano', "Una tazza, un libro, un telefono: gli chiedi cos'è e ti risponde. Lo riconosce da solo, sul tuo computer.", 'Cosa ho in mano?', 43,
          'La persona tiene una tazza e Jarvis la segna con la scritta Tazza.'),
         ('mail', 'Le mail, a voce', "Ti legge quelle nuove e scrive la risposta che gli detti. Usa Gmail o Outlook nel tuo browser, quindi la password non la vede mai. Prima di inviare ti rilegge tutto e aspetta il tuo sì.", 'Leggimi le mie nuove mail', 71,
          "Lo schermo di Jarvis con la risposta ad Anna e la domanda: inviare la mail ad Anna? Sì, fallo, oppure No."),
         ('meet', 'Gli appunti delle riunioni', "Prima chiede a tutti se sono d'accordo. Poi scrive chi ha detto cosa, e alla fine ti dà le decisioni e chi deve fare cosa. L'audio non viene mai salvato.", 'Prendi appunti di questa riunione', 89,
          'Un portatile sul tavolo di una riunione: quattro persone riconosciute dalla voce e le frasi che hanno detto.'),
         ('phone', 'Il tuo computer dal telefono', "Inquadri un codice e vedi il tuo computer, anche da fuori casa. Lo tocchi, ci scrivi e parli con Jarvis. Non serve un'app e non serve un account: basta che il computer sia acceso.", None, 105,
          'Un telefono mostra lo schermo del computer di casa e la risposta di Jarvis: il negozio apre il primo marzo.'),
         ('home', 'Luci, riscaldamento e TV', "Parla con Philips Hue, Home Assistant e i televisori LG e Samsung, dentro la tua rete di casa. Porte, serrature e allarmi aspettano sempre il tuo sì.", 'Accendi le luci in soggiorno', 115,
          'Un soggiorno la sera: la lampada accanto al divano si è accesa, Jarvis è sul tavolino.'),
         ('mission', 'Un sito intero, passo per passo', "Per i lavori grandi ti mostra prima un piano. Claude costruisce, Jarvis apre il risultato, cerca gli errori e li fa correggere. Tu guardi, metti in pausa o aggiungi qualcosa.", 'Crea un sito per la mia pizzeria', 48,
          "La missione di Jarvis: cinque passi, dal trovare lo stile al provarlo su un telefono, e l'anteprima del sito di una pizzeria."),
         ('report', 'Lavora mentre dormi', "Gli dai un lavoro la sera e lui ti chiede subito quello che deve sapere. Al mattino ti racconta cosa ha fatto. Quello che ha bisogno del tuo sì ti aspetta.", 'Stanotte confronta le tre offerte nei miei download', 132,
          'Al mattino Jarvis dice: buongiorno, mentre dormivi ho finito un lavoro, confronto delle tre offerte.')],
    more_title='E poi, ogni giorno', more_lead="Tutto il resto, in breve. Quasi ogni cosa si accende e si spegne nelle impostazioni.",
    more=[('Sul computer', [
              ('Apre quello che ti serve', 'Programmi, siti, file, musica e impostazioni. Le cose semplici le fa subito, senza Claude.'),
              ('Usa mouse e tastiera', 'Vede pulsanti, menu e parole sullo schermo e li raggiunge da solo: clicca, trascina, scorre, scrive.'),
              ('Ti spiega lo schermo', 'Gli chiedi cosa vuol dire un errore e ti dice cosa fare.'),
              ('Torna indietro', "Rimette a posto i file che ha spostato e quello che Claude ha cambiato in un progetto, fino a sette giorni dopo."),
              ('Riprende da dove eri', "Se glielo permetti, riapre i programmi, i file e le pagine dell'ultima volta."),
              ('Si adatta al tuo computer', 'Guarda processore, memoria e scheda grafica e si regola per essere veloce.')]),
          ('Impara da te', [
              ('I tuoi comandi', '“Quando dico serata film, apri Netflix e metti il volume a 40.”'),
              ('Un lavoro guardandoti', 'Lo fai una volta, lui scrive i passaggi e la volta dopo lo fa lui. Su Linux serve X11.'),
              ('Da Claude e ChatGPT', "Prende appunti su come hanno risolto un problema e la volta dopo parte da lì."),
              ('La tua voce', 'Dopo cinque frasi prende ordini solo da te. È una comodità, non una serratura.'),
              ('Con le skill', "Sono guide scritte da altri. Prima le controlla, ti mostra cosa c'è dentro e aspetta il tuo sì."),
              ('Dagli altri Jarvis, se dici sì', 'Scorciatoie e soluzioni passano da uno all’altro. Nomi, file e frasi tue non partono mai.')]),
          ('Durante la giornata', [
              ('Buongiorno', "L'ora, il meteo, le riunioni e quante mail non hai letto."),
              ('Ti sveglia', "All'ora che dici, anche se il computer è in sospensione. Da spento non può."),
              ('Parla per primo', 'Se sta per piovere, se inizia una riunione, se un download è finito. Durante giochi, film e chiamate tace.'),
              ('Parla tre lingue', 'Italiano, inglese e albanese: ascolto, voce e tutte le pagine. Cambia quando glielo dici.'),
              ('Cambia colore con il cielo', 'Segue il sole, le nuvole, la pioggia e la neve della tua città.'),
              ('Si aggiorna', 'Ti chiede, scarica la versione nuova, la controlla e torna con tutti i suoi ricordi.')])],
    say_title='Cosa puoi dirgli', say_lead="Non ci sono formule da imparare: parla come parli a una persona. Questi sono esempi.",
    say_cap='Esempi di frasi', say_head=['Se vuoi', 'Di’ “Jarvis” e poi'],
    say_rows=[('Aprire qualcosa', 'Apri Spotify | Cerca musica lo-fi su YouTube'), ('Musica e suono', 'Metti il volume a 30 | Canzone successiva'), ('Usare lo schermo', 'Clicca su Invia | Scorri in basso | Trascina report.pdf in Documenti'),
              ('Capire un errore', 'Cosa c’è che non va sul mio schermo?'), ('Creare qualcosa', 'Crea un sito per la mia pizzeria | Come va la missione?'), ('Tornare indietro', 'Rimetti com’era'),
              ('Insegnargli un lavoro', 'Guardami | Fatto'), ('Farlo studiare', 'Impara da Claude come si usa Excel'), ('Farti svegliare', 'Svegliami alle sette'), ('Ricordare', 'Ricordati che il lancio è a marzo'),
              ('Riprendere il lavoro', 'Riprendi da dove ero'), ('Cambiare lingua', 'Parla albanese | Parla inglese'), ('Aggiornarlo', 'Aggiornati | Che novità ci sono?')],
    rule_title='Decidi sempre tu', rule_lead=None,
    rules=[('Chiede prima', 'Inviare, cancellare, installare e comprare aspettano il tuo sì. Se lo interrompi mentre parla, si ferma e ti ascolta.'),
           ('Scegli tu quanto è libero', "Con “Accetta sempre” chiede molto meno mentre Claude programma. Con “Hai il controllo totale” non chiede più niente, finché non dici “Chiedimi di nuovo”."),
           ('Un pulsante rosso', 'Stop ferma tutto subito, e lo fa anche la tastiera con Ctrl, Alt e Backspace.'),
           ('Password e carte, mai', 'Si rifiuta di scrivere password e numeri di carta. Le digiti tu.')],
    data_title='Cosa resta sul tuo computer', data_lead="Qui trovi scritto anche quello che esce.",
    data_cap='Dove vanno i tuoi dati', data_head=['Cosa', 'Dove va'],
    data_rows=[('La tua voce', 'Resta sul computer. Sentire e parlare funzionano lì, e nessuna registrazione esce.'),
               ('Quello che vedono i suoi occhi', 'Resta sul computer, senza salvare immagini. Solo se gli chiedi di guardare con la webcam per una domanda, una foto va all’AI che hai collegato.'),
               ('Le frasi per lui', "Le cose semplici le capisce da solo. Le altre vanno a Claude o ChatGPT, con il testo o un'immagine dello schermo quando serve."),
               ('Ricordi e appunti', 'File di testo sul tuo computer: li puoi leggere, cambiare e cancellare.'),
               ('Quello che impara, se dici sì', '<span>Righe brevi, come una scorciatoia che funziona, vanno su un nostro server e servono a tutti i Jarvis. Niente di personale: <a href="%s">ecco cosa parte</a>.</span>' % SHARE),
               ('La tua città', 'Va a Open-Meteo.com, che gli dà il meteo.'),
               ('Il collegamento dal telefono', '<span>Immagine e suono viaggiano cifrati. Un nostro piccolo server fa trovare i due dispositivi e, se la rete non li lascia parlare direttamente, passa i dati cifrati: <a href="%s">ecco cosa vede</a>.</span>' % SEEN)],
    get_title='Come si installa', get_lead="Il file pesa tra 150 e 180 MB. Al primo avvio scarica anche la voce e l'udito, altre centinaia di MB, mentre tu scegli il resto.",
    get=[('Windows 10 e 11', ["Apri la pagina dei download e scarica il file che inizia con <strong>TiJarvis-Setup</strong>.", "Aprilo. Non è firmato, quindi Windows ti avvisa: scegli “Ulteriori informazioni” e poi “Esegui comunque”."], None, 'Scarica per Windows'),
         ('Arch Linux', ["Apri la pagina dei download e scarica il file che finisce con <strong>.pkg.tar.zst</strong>.", "Installalo con questo comando, poi riavvia una volta. Con Wayland aggiungi <strong>grim</strong>, <strong>spectacle</strong> o <strong>gnome-screenshot</strong> per fargli vedere lo schermo."], 'sudo pacman -U jarvis-*-x86_64.pkg.tar.zst', 'Scarica per Arch Linux')],
    start_title='La prima volta', start=[('Ti chiede come ti chiami', "E in quale città sei, per il meteo e i colori."), ('Scegli la voce', 'Ce ne sono di maschili e femminili. Le ascolti tutte prima di decidere.'),
           ('Colleghi Claude o ChatGPT', "Premi Collega e accedi sulla loro pagina. Ne basta uno: un piano Claude a pagamento o un piano ChatGPT."), ('Dici il suo nome', 'Quando voce e udito sono pronti si sveglia e ti saluta.')],
    state="<strong>A che punto è.</strong> TiJarvis è un programma giovane. Lo proviamo soprattutto su Arch Linux con X11; su Windows, su Wayland e con telefoni diversi le prove sono ancora poche. In albanese capisce bene i comandi di ogni giorno, meno le frasi lunghe.",
    faq_title='Domande frequenti',
    faq=[('È davvero gratis?', 'Sì. Il programma è gratuito e il codice è pubblico su <a href="%s">GitHub</a>. Ti serve però un tuo abbonamento a Claude o ChatGPT, e valgono i limiti di quel piano.' % CODE),
         ('Funziona su Mac o su altri Linux?', 'No. Oggi ci sono solo le versioni per Windows 10 e 11 e per Arch Linux.'),
         ('Mi ascolta sempre?', "Quando è acceso aspetta il suo nome, e lo fa sul tuo computer. Un piccolo Jarvis rotondo resta nell'angolo dello schermo: vedi quando ti sente, e puoi nasconderlo o chiudere il programma."),
         ('Funziona senza internet?', 'Le cose semplici sì, come aprire un programma, cambiare il volume o mettere un timer. Per ragionare gli serve Claude o ChatGPT, quindi la rete.'),
         ('Può fare danni?', "Prima dei passi delicati chiede, molte cose si possono annullare e il pulsante Stop ferma tutto. Se gli dai il controllo totale non chiede più: usalo solo quando sei lì a guardare."),
         ('Perché si chiama TiJarvis se rispondo a Jarvis?', 'TiJarvis è il programma, Jarvis è chi ti risponde. Per chiamarlo basta “Jarvis”.'),
         ('Lavorate con Anthropic o OpenAI?', 'No. Claude è di Anthropic e ChatGPT è di OpenAI: TiJarvis usa i loro programmi ufficiali con il tuo account, ma TiTech Digital non è loro partner.')],
    end_title='Fagli dire buongiorno', end_text="Scaricalo, scegli una voce e di' il suo nome. Se qualcosa non funziona, scrivilo su GitHub: è l'aiuto più grande che puoi darci.",
    end_cta=(GET, 'Scarica TiJarvis'), end_link=(CODE + '/issues/new/choose', 'Segnala un problema'),
)

EN = dict(
    lang='en', title='TiJarvis: the voice assistant that runs your computer',
    description='Say his name and Jarvis opens programs, answers your mails, takes notes and builds websites. Free for Windows and Arch Linux, in English, Italian and Albanian. Hear him here.',
    crumbs=('Home', 'Products', 'TiJarvis'), crumbs_label='Breadcrumb',
    h1='You talk. He runs the computer',
    lead='TiJarvis is a free voice assistant for Windows and Arch Linux. Say “Jarvis” and he opens programs, moves the mouse, answers your mails, takes notes and builds websites. For his thinking he uses your own Claude or ChatGPT plan.',
    cta1=('#install', 'Download for free'), cta2=('#film', 'Watch the film'),
    try_label='Try talking to him', try_hint='Tap a sentence and hear how he answers.', try_note='This is an example with his recorded voice: the microphone stays off here.', mute='No voice',
    first=('Read me my new mails.', 'You have one new mail. Anna: Friday at ten? Shall I read it?'), yes=('Yes', 'Yes, do it.', 'Sent to Anna.'), no=('No', 'No.', 'All right, I will not send it.'),
    says=[('Read me my new mails.', 'm1', 'You have one new mail. Anna: Friday at ten? Shall I read it?', '', False),
          ('Tell Anna that Friday at ten is perfect.', 'm2', 'To Anna: Friday at ten is perfect. Shall I send it?', '', True),
          ('Turn on the lights in the living room.', 'h1', 'The lights in the living room are on.', '', False),
          ('Set the heating to 21.', 'h2', 'The heating is set to 21 degrees.', '21°', False),
          ('Take notes of this meeting.', 't1', 'I would like to take notes. I only do it when everybody here agrees.', '', False),
          ('Tonight, compare the three offers in my downloads.', 'n1', 'Good. I do that tonight, as soon as you are away.', '', False)],
    film_title='Almost three minutes with Jarvis', film_lead='The screens come from the program, with invented mails and names. The rooms and the person are 3D.',
    film_label='The TiJarvis 2.0 film', film_name='TiJarvis 2.0, the film', subs='English',
    can_title='What he can do', can_lead='The biggest things, one by one. Below each picture is the place in the film where you see it.',
    watch='Watch it in the film', say='Say',
    eyes=('He sees you, if you like', 'With the webcam he recognises your face, your body, gestures and 80 kinds of objects. When you move, TiTech Man moves too, a 3D suit made of 291 plates. He asks first, one ability at a time, and you can skip them all.',
          'Open your eyes', 'TiTech Man, the blue and silver 3D suit, raises an arm together with the person in front of the webcam.'),
    big=[('hand', 'Your hand becomes the mouse', 'Point with your hand and pinch the air to click. An open hand means stop, a thumb up means yes.', 'Use my hand as the mouse', 28,
          'A hand in the glove of TiTech Man pinches a point of light in front of a person drawn in light.'),
         ('cup', 'He knows what you are holding', 'A cup, a book, a phone: ask what it is and he tells you. He recognises it by himself, on your computer.', 'What am I holding?', 43,
          'The person holds a cup and Jarvis marks it with the word Cup.'),
         ('mail', 'Your mails, by voice', 'He reads you the new ones and writes the answer you dictate. He uses Gmail or Outlook in your own browser, so he never sees the password. Before sending he reads it back and waits for your yes.', 'Read me my new mails', 71,
          'The screen of Jarvis with the answer to Anna and the question: send the mail to Anna? Yes, do it, or No.'),
         ('meet', 'The notes of a meeting', 'First he asks everybody if they agree. Then he writes who said what, and at the end you get the decisions and who does what. The sound is never saved.', 'Take notes of this meeting', 89,
          'A laptop on a meeting table: four people told apart by their voice, and the sentences they said.'),
         ('phone', 'Your computer on your phone', 'Scan a code and see your computer, also when you are out. Touch it, type on it and talk to Jarvis. You need no app and no account: the computer only has to be on.', None, 105,
          'A phone shows the screen of the computer at home and the answer of Jarvis: the shop opens on the first of March.'),
         ('home', 'Lights, heating and TV', 'He talks to Philips Hue, Home Assistant and televisions from LG and Samsung, inside your own network. Doors, locks and alarms always wait for your yes.', 'Turn on the lights in the living room', 115,
          'A living room in the evening: the lamp next to the sofa is on, Jarvis is on the small table.'),
         ('mission', 'A whole website, step by step', 'For big jobs he shows you a plan first. Claude builds, Jarvis opens the result, looks for mistakes and has them repaired. You watch, pause it or add something.', 'Build a website for my pizza shop', 48,
          'A mission of Jarvis: five steps, from finding a look to testing it on a phone, and the preview of a pizza shop website.'),
         ('report', 'He works while you sleep', 'Give him a job in the evening and he asks at once what he needs to know. In the morning he tells you what he did. Whatever needs your yes waits for you.', 'Tonight, compare the three offers in my downloads', 132,
          'In the morning Jarvis says: good morning, while you slept I finished one job, compare the three offers.')],
    more_title='And then, every day', more_lead='Everything else, in short. You switch almost all of it on and off in the settings.',
    more=[('On the computer', [
              ('He opens what you need', 'Programs, websites, files, music and settings. Simple things he does at once, without Claude.'),
              ('He uses mouse and keyboard', 'He sees buttons, menus and words on the screen and reaches them by himself: click, drag, scroll, type.'),
              ('He explains your screen', 'Ask what an error means and he tells you what to do.'),
              ('He takes things back', 'He puts back the files he moved and what Claude changed in a project, up to seven days later.'),
              ('He continues where you stopped', 'If you allow it, he opens the programs, files and pages of last time again.'),
              ('He adapts to your computer', 'He looks at the processor, the memory and the graphics card and sets himself up to be fast.')]),
          ('He learns from you', [
              ('Your own commands', '“When I say movie night, open Netflix and set the volume to 40.”'),
              ('A job, by watching', 'You do it once, he writes down the steps, and next time he does it. On Linux this needs X11.'),
              ('From Claude and ChatGPT', 'He takes notes on how they solved a problem and starts from there next time.'),
              ('Your voice', 'After five sentences he takes orders only from you. It is a convenience, not a lock.'),
              ('With skills', 'Guides that other people wrote. He checks them first, shows you what is inside and waits for your yes.'),
              ('From other Jarvises, if you say yes', 'Shortcuts and solutions travel from one to the other. Your names, files and sentences never do.')]),
          ('During the day', [
              ('Good morning', 'The time, the weather, your meetings and how many mails are unread.'),
              ('He wakes you up', 'At the time you say, even when the computer is asleep. Not when it is shut down.'),
              ('He speaks first', 'When rain is coming, a meeting begins or a download is finished. During games, films and calls he is quiet.'),
              ('He speaks three languages', 'English, Italian and Albanian: hearing, voice and every page. He changes over when you say so.'),
              ('He changes colour with the sky', 'He follows the sun, the clouds, the rain and the snow of your city.'),
              ('He keeps himself new', 'He asks you, downloads the new version, checks it and comes back with all his memories.')])],
    say_title='What you can say', say_lead='There are no commands to learn: talk as you would to a person. These are examples.',
    say_cap='Example sentences', say_head=['If you want', 'Say “Jarvis” and then'],
    say_rows=[('Open something', 'Open Spotify | Search for lo-fi on YouTube'), ('Music and sound', 'Volume 30 | Next song'), ('Use the screen', 'Click send | Scroll down | Drag report.pdf into Documents'),
              ('Understand an error', 'What is wrong on my screen?'), ('Make something', 'Build a website for my pizza shop | How is the mission going?'), ('Go back', 'Undo that'),
              ('Teach him a job', 'Watch me | Done'), ('Let him study', 'Learn from Claude how to use Excel'), ('Be woken up', 'Wake me up at 7'), ('Remember', 'Remember that the launch is in March'),
              ('Pick up your work', 'Continue where I stopped'), ('Change the language', 'Speak Italian | Speak Albanian'), ('Update him', 'Update yourself | What’s new?')],
    rule_title='You always decide', rule_lead=None,
    rules=[('He asks first', 'Sending, deleting, installing and buying wait for your yes. If you talk over him, he stops and listens.'),
           ('You choose how free he is', 'With “Auto accept” he asks far less while Claude is coding. With “You have full control” he asks nothing at all, until you say “Ask me again”.'),
           ('One red button', 'Stop ends everything at once, and so does the keyboard with Ctrl, Alt and Backspace.'),
           ('Passwords and cards, never', 'He refuses to type passwords and card numbers. You type them yourself.')],
    data_title='What stays on your computer', data_lead='What leaves it is written here too.',
    data_cap='Where your data goes', data_head=['What', 'Where it goes'],
    data_rows=[('Your voice', 'It stays on the computer. Hearing and speaking run there, and no recording leaves it.'),
               ('What his eyes see', 'It stays on the computer, and no picture is saved. Only when you ask him to look through the webcam for a question, one picture goes to the AI you connected.'),
               ('Sentences meant for him', 'Simple things he understands by himself. The others go to Claude or ChatGPT, with text or a picture of the screen when he needs it.'),
               ('Memories and notes', 'Text files on your computer: you can read, change and delete them.'),
               ('What he learns, if you say yes', '<span>Short lines, such as a shortcut that works, go to a server of ours and help every Jarvis. Nothing personal: <a href="%s">see what is sent</a>.</span>' % SHARE),
               ('Your city', 'It goes to Open-Meteo.com, which gives him the weather.'),
               ('The connection from your phone', '<span>Picture and sound travel encrypted. A small server of ours helps the two devices find each other and, when the network does not let them talk directly, passes the encrypted data on: <a href="%s">see what it sees</a>.</span>' % SEEN)],
    get_title='How to install it', get_lead='The file is between 150 and 180 MB. At the first start he also downloads his voice and hearing, some hundred MB more, while you choose the rest.',
    get=[('Windows 10 and 11', ['Open the download page and get the file that begins with <strong>TiJarvis-Setup</strong>.', 'Open it. It is not signed, so Windows warns you: choose “More info” and then “Run anyway”.'], None, 'Download for Windows'),
         ('Arch Linux', ['Open the download page and get the file that ends with <strong>.pkg.tar.zst</strong>.', 'Install it with this command, then restart once. On Wayland add <strong>grim</strong>, <strong>spectacle</strong> or <strong>gnome-screenshot</strong> so he can see the screen.'], 'sudo pacman -U jarvis-*-x86_64.pkg.tar.zst', 'Download for Arch Linux')],
    start_title='The first time', start=[('He asks your name', 'And your city, for the weather and his colours.'), ('You choose the voice', 'There are male and female ones. You hear them before you decide.'),
           ('You connect Claude or ChatGPT', 'Press Connect and sign in on their own page. One is enough: a paid Claude plan or a ChatGPT plan.'), ('You say his name', 'Once his voice and hearing are there, he wakes up and greets you.')],
    state='<strong>How far along it is.</strong> TiJarvis is young software. We test it mostly on Arch Linux with X11; on Windows, on Wayland and with different phones it has had fewer tests so far. In Albanian he understands everyday commands well, long sentences less so.',
    faq_title='Frequently asked questions',
    faq=[('Is it really free?', 'Yes. The program is free and the code is public on <a href="%s">GitHub</a>. You do need your own Claude or ChatGPT plan, and the limits of that plan apply.' % CODE),
         ('Does it run on a Mac or on other Linux systems?', 'No. Today there are only versions for Windows 10 and 11 and for Arch Linux.'),
         ('Does he always listen?', 'While he is on he waits for his name, and he does that on your computer. A small round Jarvis stays in the corner of the screen: you see when he hears you, and you can hide it or close the program.'),
         ('Does it work without the internet?', 'Simple things do, such as opening a program, changing the volume or setting a timer. For thinking he needs Claude or ChatGPT, so he needs the internet.'),
         ('Can he break something?', 'He asks before delicate steps, many things can be undone and the Stop button ends everything. If you give him full control he no longer asks: use it only while you are there watching.'),
         ('Why is it called TiJarvis if he answers to Jarvis?', 'TiJarvis is the program, Jarvis is the one who answers you. To call him, “Jarvis” is enough.'),
         ('Do you work with Anthropic or OpenAI?', 'No. Claude belongs to Anthropic and ChatGPT to OpenAI: TiJarvis uses their official programs with your account, but TiTech Digital is not their partner.')],
    end_title='Let him say good morning', end_text='Download it, choose a voice and say his name. If something does not work, write it on GitHub: that is the best way to help us.',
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
    a, b = text.split('. ', 1)
    return '<span class="tj-one-line">%s.</span> %s' % (esc(a), esc(b))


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
    v = '/assets/video/tijarvis/film-%s' % p['lang']
    return '<video class="tj-film" data-film controls playsinline preload="none" width="1280" height="720" poster="/assets/img/tijarvis/film-1400.webp" aria-label="%s"><source src="%s.mp4" type="video/mp4"><track kind="captions" src="%s.vtt" srclang="%s" label="%s"></video>' % (esc(p['film_label']), v, v, p['lang'], p['subs'])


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
