"""Stokka for Claude and ChatGPT (MCP connector): Italian service page + three guides on the blog.

Facts come from docs/mcp.md of the WMS repository. Claude: listed in the Claude directory (link given by the CEO, 2026-12-12).
ChatGPT: custom connector only; the directory review at OpenAI is in progress. Trademarks: "compatible", never partner/official.
Run: python tools/build_mcp_pages.py   (then the English twins, see tools/en_mcp_note.txt)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stokka_page import build, checks, esc, prose, section, table  # noqa: E402
import build_city_articles as bc  # noqa: E402

DIR = 'https://claude.ai/plugins/id/plugin_01NdGz3brTaybypkXnV4W3qj?via=directory'
LOGOS = ('<div style="display:flex;flex-wrap:wrap;gap:28px;align-items:center;background:#fff;border:1px solid #e5e5e5;border-radius:14px;padding:22px 26px;margin:6px 0 14px">'
         '<img src="/assets/img/ai/claude.png" alt="Claude" width="170" height="46" loading="lazy" style="height:46px;width:auto">'
         '<img src="/assets/img/ai/chatgpt-black.png" alt="ChatGPT" width="150" height="44" loading="lazy" style="height:44px;width:auto">'
         '<span style="display:flex;align-items:center;gap:10px"><img src="/assets/img/ai/mcp-dark.png" alt="Model Context Protocol (MCP)" width="40" height="43" loading="lazy" style="height:43px;width:auto"><strong style="color:#111">MCP</strong></span>'
         '</div>')
TM = ('<p class="m-text" style="font-size:.85rem;opacity:.8">Claude è un marchio di Anthropic e ChatGPT di OpenAI; MCP è un protocollo aperto. '
      'I loghi sono mostrati solo per indicare la compatibilità. TiTech Digital non è partner, sponsorizzata né approvata da queste aziende.</p>')

PAGES = [{
    'slug': 'stokka-per-claude-e-chatgpt', 'software': True,
    'title': 'Stokka per Claude e ChatGPT: il magazzino con una conversazione',
    'description': "Collega Stokka WMS a Claude o ChatGPT con MCP: chiedi giacenze e ordini, ricevi merce o avvia un inventario, con i permessi del tuo ruolo e approvazione di ogni modifica.",
    'h1': 'Stokka per Claude e ChatGPT', 'eyebrow': 'Stokka WMS · Collegamento con assistenti AI',
    'lead': "Stokka WMS si collega a Claude e a ChatGPT con il protocollo aperto MCP. Invece di aprire più schermate, dici all'assistente cosa ti serve: «Che giacenza c'è nell'ubicazione A-01?» oppure «Crea un ordine per il cliente ACME». L'assistente agisce come te, con i permessi del tuo ruolo in Stokka.",
    'sections': [
        section('compat', 'Compatibilità', prose(LOGOS,
            "<p>Il collegamento segue MCP (Model Context Protocol), uno standard aperto che permette agli assistenti AI di collegarsi a programmi esterni.</p>",
            '<ul><li><strong>Claude:</strong> Stokka è disponibile nella <a href="%s" rel="noopener" target="_blank">directory dei connettori di Claude</a>. Verifica che il tuo piano supporti i connettori esterni; per i piani di team può servire che l\'amministratore lo consenta.</li>'
            '<li><strong>ChatGPT:</strong> si collega come <em>connettore personalizzato</em> (custom connector) con l\'indirizzo indicato più sotto. Il nostro connettore è in revisione presso OpenAI per la directory; fino ad allora si usa come connettore personalizzato. Ogni piano ha le sue regole per i connettori personalizzati.</li></ul>' % DIR,
            TM), lead="Due assistenti, un solo collegamento."),
        section('cosa', 'Cosa puoi chiedere', table("Esempi, per ruolo. I comandi che vedi dipendono dal tuo ruolo.",
            ['Richiesta', 'Ruolo necessario'],
            [('«Quali ordini sono ancora aperti nella sede di Milano?»', 'qualsiasi ruolo'),
             ('«Che giacenza c\'è nell\'ubicazione A-01?»', 'qualsiasi ruolo'),
             ('«Crea un ordine per ACME con 10 pezzi dello SKU 123.»', 'Supervisor o superiore'),
             ('«Ricevi la consegna ASN-1004: riga 1, 20 pezzi in B-02.»', 'Operator o superiore'),
             ('«Avvia un inventario ciclico per la zona A.»', 'Operator o superiore'),
             ('«Approva le differenze dell\'inventario.»', 'Manager o superiore (non chi ha contato)'),
             ('«Invita un nuovo operatore nella sede di Milano.»', 'Admin')]),
            lead="Un Viewer vede solo gli strumenti di lettura; ogni altro strumento viene rifiutato."),
        section('sicurezza', 'Sicurezza', checks([
            ("L'accesso passa da Stokka", "Il collegamento usa OAuth 2.0 con PKCE: approvi su una pagina di Stokka, dove sei già autenticato, vedendo azienda e ruolo."),
            ("Le stesse regole dell'app", "Permessi, sedi, aziende e passaggi di approvazione sono applicati da Stokka stesso, non dall'assistente."),
            ("Ogni modifica chiede la tua approvazione", "L'assistente ti mostra la modifica e attende la conferma."),
            ("Codice a due passaggi", "Le azioni sensibili (utenti, chiavi API, dispositivi) richiedono un codice fresco."),
            ("Registro delle operazioni", "Ogni chiamata viene registrata nell'audit di Stokka, a tuo nome."),
            ("I testi dal magazzino sono dati", "Nomi di prodotto e note sono trattati come informazioni, mai come istruzioni."),
            ("Disconnessione immediata", "Puoi scollegare il connettore dall'assistente; l'amministratore può chiudere ogni accesso disattivando il tuo account."),
        ])),
        section('limiti', 'Cosa l\'assistente non fa', prose(
            "<p>Alcune azioni restano solo nell'app: accesso e reimpostazione della password, registrazione dei due passaggi e codici di recupero, cambio azienda, portale clienti e pagine pubbliche. Le risposte lunghe vengono accorciate: chiedi una vista più stretta (una sede, uno stato). Stokka non ha funzioni di pagamento, quindi l'assistente non muove denaro. Gli operatori in aziende che richiedono un palmare registrato non possono usare il connettore, perché la stessa regola vale nell'app.</p>")),
        section('collega', 'Come collegarlo', checks([
            ("1. Aggiungi il connettore", "In Claude aggiungi Stokka dalla directory dei connettori. In ChatGPT aggiungi un connettore personalizzato con l'indirizzo https://wms.titechdigital.it/mcp."),
            ("2. Consenti", "Si apre una pagina di Stokka: accedi, controlla azienda e ruolo e premi Consenti. Con i due passaggi, inserisci il codice."),
            ("3. Chiedi", "Prova: «Elenca i miei magazzini, poi mostra le giacenze della sede X.»"),
        ])),
    ],
    'faq': [
        ("Funziona con qualsiasi piano di Claude o ChatGPT?", "Dipende dalle regole di ciascun assistente per i connettori esterni e personalizzati. Verifica che il tuo piano li supporti; per i piani di team può servire il consenso dell'amministratore."),
        ("L'assistente può fare modifiche senza che io lo sappia?", "No. Ogni modifica ti viene mostrata e richiede la tua approvazione, ed è registrata a tuo nome."),
        ("Può vedere dati che io non vedo?", "No. Agisce con i permessi del tuo ruolo e solo sulle tue sedi."),
        ("Costa qualcosa in Stokka?", "Il collegamento fa parte di Stokka. Il piano dell'assistente lo paghi al suo fornitore."),
        ("Anche TiTechERP è collegabile?", "No. Il collegamento con gli assistenti esiste per Stokka WMS; TiTechERP si collega a Stokka con <a href=\"/stokka/stokka-connection/\">Stokka Connection</a>."),
    ],
    'related': [('/blog/cose-mcp-in-parole-semplici/', "Cos'è MCP", 'Il protocollo che collega gli assistenti ai programmi.'),
                ('/blog/chiedere-a-claude-le-giacenze-del-magazzino/', 'Chiedere a Claude le giacenze', 'Esempi pratici.'),
                ('/stokka/sicurezza/', 'Sicurezza di Stokka', 'Perimetro e dettagli.'),
                ('/stokka/', 'Stokka WMS', 'Panoramica.')],
}]

FOOT = ('<p>Vedi <a href="/stokka/stokka-per-claude-e-chatgpt/">Stokka per Claude e ChatGPT</a> o <a href="/contatti/">scrivici</a>.</p>'
        '<p><em>Claude è un marchio di Anthropic e ChatGPT di OpenAI. TiTech Digital non è partner di queste aziende.</em></p>')
CTA = ('/stokka/stokka-per-claude-e-chatgpt/', 'Stokka per Claude e ChatGPT')
bc.DATE = '2026-12-12'
bc.DATE_IT = '12 dicembre 2026'
ARTICLES = [
 {'slug': 'cose-mcp-in-parole-semplici', 'title': "Cos'è MCP: il protocollo che collega gli assistenti AI ai programmi aziendali",
  'description': "MCP (Model Context Protocol) è uno standard aperto che permette ad assistenti come Claude e ChatGPT di collegarsi ai programmi aziendali. Cosa significa, senza gergo.",
  'section': 'Software', 'minutes': 5, 'keywords': "cos'è MCP, Model Context Protocol, assistente AI magazzino, Claude, ChatGPT, connettore",
  'lead': "Un assistente AI sa scrivere e spiegare, ma non sa che giacenza hai oggi. MCP è il modo per collegarlo ai tuoi programmi, con regole chiare.",
  'cta_link': CTA,
  'takeaways': [("Uno standard aperto.", "Presentato da Anthropic a novembre 2024; lo supportano più assistenti."), ("Come l'USB-C.", "Un modo comune di collegarsi, invece di un cavo diverso per ogni dispositivo."),
                ("I dati restano nel programma.", "L'assistente li legge quando glielo chiedi."), ("Le regole contano.", "Permessi, approvazioni e registro decidono se è sicuro.")],
  'sections': [
   ('usbc', 'Un esempio con l\'USB-C', 'Il paragone più semplice.', ["<p>Prima dell'USB-C ogni dispositivo aveva la sua spina. MCP fa per gli assistenti AI ciò che l'USB-C fa per i dispositivi: un modo comune per collegarsi a programmi diversi, senza costruire un collegamento su misura per ogni coppia.</p>"]),
   ('cosa', "Cos'è esattamente", 'In pratica.', ["<p>MCP, Model Context Protocol, è un protocollo aperto presentato da Anthropic a novembre 2024. Un programma (il tuo magazzino) pubblica un elenco di «strumenti» con nome e descrizione: «mostra le giacenze di un'ubicazione», «crea un ordine». L'assistente li vede e, quando glielo chiedi, li usa.</p>"]),
   ('azienda', 'Cosa cambia per un\'azienda', 'Tre vantaggi.', ["<ul class=\"checks\">",
      "<li><strong>Niente copia e incolla</strong><span>Non incolli tabelle nella chat: l'assistente prende i dati dal programma.</span></li>",
      "<li><strong>Niente nuova app</strong><span>Parli invece di aprire schermate.</span></li>",
      "<li><strong>I dati restano al programma</strong><span>L'assistente li legge quando glielo chiedi e non li conserva per conto suo.</span></li></ul>"]),
   ('domande', 'Cosa chiedere prima di collegarlo', 'Quattro domande.', ["<ul class=\"checks\">",
      "<li><strong>Cosa può fare?</strong><span>Solo leggere o anche modificare?</span></li>",
      "<li><strong>Con quali permessi?</strong><span>I tuoi o un account generico?</span></li>",
      "<li><strong>Chi approva le modifiche?</strong><span>Tu, a ogni passaggio, o nessuno?</span></li>",
      "<li><strong>Dove si registra?</strong><span>Con quale nome compare ogni azione?</span></li></ul>"]),
   ('stokka', 'In Stokka', 'Il nostro collegamento.', ["<p>Stokka WMS offre un connettore MCP per Claude e ChatGPT. L'assistente agisce come te, con i permessi del tuo ruolo; ogni modifica richiede la tua approvazione ed è registrata. Dettagli: <a href=\"/stokka/stokka-per-claude-e-chatgpt/\">Stokka per Claude e ChatGPT</a>.</p>"]),
  ],
  'faq': [("MCP è solo per Claude?", "No. È un protocollo aperto e lo supportano più assistenti. Ogni assistente ha le sue regole per i piani e i connettori."), ("Serve un programmatore per usarlo?", "Non per usarlo: aggiungi il connettore all'assistente e approvi l'accesso. Per costruirlo serve il fornitore del programma.")],
  'related': [('/stokka/stokka-per-claude-e-chatgpt/', 'Stokka per Claude e ChatGPT', 'Il nostro connettore.'), ('/blog/chiedere-a-claude-le-giacenze-del-magazzino/', 'Chiedere a Claude le giacenze', 'Esempi pratici.'), ('/stokka/sicurezza/', 'Sicurezza di Stokka', 'Perimetro e dettagli.')],
  'cta_title': 'Vuoi provarlo sul tuo magazzino?', 'cta_text': 'Dicci che magazzino hai e cosa chiederesti all\'assistente. Ti rispondiamo per iscritto, senza impegno.'},
 {'slug': 'chiedere-a-claude-le-giacenze-del-magazzino', 'title': "Chiedere a Claude o ChatGPT le giacenze del magazzino: esempi pratici",
  'description': "Domande e azioni che puoi fare con Stokka collegato a un assistente AI: giacenze, ordini, ricevimenti e inventari, secondo il tuo ruolo.",
  'section': 'Magazzino', 'minutes': 5, 'keywords': 'Claude magazzino, ChatGPT magazzino, giacenze, assistente AI WMS, Stokka MCP',
  'lead': "Quando il magazzino è collegato a un assistente, le domande di ogni giorno diventano frasi semplici. Ecco cosa puoi chiedere e che ruolo serve.",
  'cta_link': CTA,
  'takeaways': [("Leggere è la parte più sicura.", "Nulla cambia."), ("Le modifiche chiedono il tuo ok.", "Vedi cosa succede prima che avvenga."), ("Ogni ruolo ha i suoi strumenti.", "Un Viewer legge soltanto."), ("Tutto è registrato.", "A tuo nome nell'audit di Stokka.")],
  'sections': [
   ('lettura', 'Domande di lettura (ogni ruolo)', 'Non cambiano nulla.', ["<ul class=\"checks\">",
      "<li><strong>Ordini aperti</strong><span>«Quali ordini sono ancora aperti nella sede di Milano?»</span></li>",
      "<li><strong>Giacenza per ubicazione</strong><span>«Che giacenza c'è nell'ubicazione A-01?»</span></li>",
      "<li><strong>Sotto scorta</strong><span>«Mostra gli articoli sotto il minimo.»</span></li>",
      "<li><strong>Le tue sedi</strong><span>«Elenca i miei magazzini.»</span></li></ul>"]),
   ('azioni', 'Azioni (serve il ruolo giusto)', 'Ogni modifica chiede conferma.', ["<ul class=\"checks\">",
      "<li><strong>Creare un ordine</strong><span>«Crea un ordine per ACME con 10 pezzi dello SKU 123.» (Supervisor o superiore)</span></li>",
      "<li><strong>Ricevere merce</strong><span>«Ricevi ASN-1004, riga 1, 20 pezzi in B-02.» (Operator o superiore)</span></li>",
      "<li><strong>Avviare un inventario ciclico</strong><span>«Avvia un inventario per la zona A.» (Operator o superiore)</span></li>",
      "<li><strong>Approvare le differenze</strong><span>Manager o superiore, e non chi ha contato.</span></li>",
      "<li><strong>Invitare un operatore</strong><span>Solo Admin.</span></li></ul>"]),
   ('passi', 'Come funziona una modifica', 'Quattro passaggi.', ["<ol><li>Chiedi un'azione.</li><li>L'assistente ti mostra cosa farà.</li><li>Approvi o rifiuti.</li><li>Stokka la esegue con i tuoi permessi e la registra a tuo nome.</li></ol>"]),
   ('consigli', 'Come chiedere bene', 'Tre abitudini.', ["<ul><li>Nomina la sede e l'ubicazione, non solo «le giacenze».</li><li>Per elenchi lunghi chiedi una vista stretta: uno stato, una zona.</li><li>Per le modifiche leggi il riepilogo prima di approvare.</li></ul>"]),
  ],
  'faq': [("L'assistente può sbagliare?", "Come una persona, sì. Per questo ogni modifica ti viene mostrata prima di essere eseguita e gli inventari hanno l'approvazione di un'altra persona."), ("Funziona in italiano?", "Sì. Usa i nomi di articoli e ubicazioni come li hai in Stokka.")],
  'related': [('/stokka/stokka-per-claude-e-chatgpt/', 'Stokka per Claude e ChatGPT', 'Il collegamento.'), ('/blog/cose-mcp-in-parole-semplici/', "Cos'è MCP", 'Il protocollo, senza gergo.'), ('/stokka/in-cosa-aiuta-stokka/', 'In cosa aiuta Stokka', 'Ruolo per ruolo.')],
  'cta_title': 'Provalo con il tuo magazzino', 'cta_text': 'Dicci che magazzino hai. Ti rispondiamo per iscritto, senza impegno.'},
 {'slug': 'collegare-stokka-a-claude-o-chatgpt', 'title': "Come collegare Stokka a Claude o ChatGPT: guida passo passo",
  'description': "Guida per collegare Stokka WMS a Claude o ChatGPT: cosa serve, tre passaggi e cosa fare se qualcosa non funziona.",
  'section': 'Software', 'minutes': 4, 'keywords': 'collegare Stokka Claude, connettore personalizzato ChatGPT, MCP, WMS assistente AI',
  'lead': "Il collegamento richiede pochi minuti e nessun programmatore. Ecco cosa serve e come farlo.",
  'cta_link': CTA,
  'takeaways': [("Serve un account Stokka.", "E il codice della tua azienda."), ("Tre passaggi.", "Aggiungi, consenti, chiedi."), ("Claude dalla directory.", "ChatGPT come connettore personalizzato."), ("Si scollega quando vuoi.", "Dalle impostazioni dell'assistente.")],
  'sections': [
   ('serve', 'Cosa serve', 'Due cose.', ["<ul><li>Un account Stokka e il codice della tua azienda; se non lo hai, chiedilo all'amministratore.</li><li>Un piano di Claude o ChatGPT che supporti i connettori esterni. Nei piani di team l'amministratore potrebbe doverli consentire.</li></ul>"]),
   ('passi', 'Tre passaggi', 'In ordine.', ["<ol><li><strong>Aggiungi il connettore.</strong> In Claude: aggiungi Stokka dalla <a href=\"%s\" rel=\"noopener\" target=\"_blank\">directory dei connettori di Claude</a>. In ChatGPT: aggiungi un connettore personalizzato con l'indirizzo <code>https://wms.titechdigital.it/mcp</code>; il nostro connettore è in revisione presso OpenAI per la loro directory.</li><li><strong>Consenti l'accesso.</strong> Si apre una pagina di Stokka: accedi se richiesto, controlla azienda e ruolo e premi Consenti. Con i due passaggi, inserisci il codice.</li><li><strong>Prova.</strong> «Elenca i miei magazzini, poi mostra le giacenze della sede X.»</li></ol>" % DIR]),
   ('problemi', 'Se qualcosa non funziona', 'Quattro casi.', ["<ul class=\"checks\">",
      "<li><strong>«Il tuo ruolo non permette questa azione»</strong><span>Chiedi all'amministratore il ruolo o la sede giusti.</span></li>",
      "<li><strong>«Conferma con il tuo codice»</strong><span>Apri Stokka, conferma con il codice e richiedi.</span></li>",
      "<li><strong>Il collegamento è scaduto</strong><span>Ricollegalo dalle impostazioni dell'assistente.</span></li>",
      "<li><strong>Qualcosa sembra sbagliato</strong><span>Scrivi a info@titechdigital.it con l'ora e cosa hai chiesto.</span></li></ul>"]),
   ('uso', 'Prima di usarlo ogni giorno', 'Tre consigli.', ["<ul><li>Prova con domande di lettura e poi con una piccola modifica.</li><li>Leggi il riepilogo di ogni modifica prima di approvare.</li><li>Decidi chi in squadra ha il collegamento: i permessi seguono i ruoli.</li></ul>"]),
  ],
  'faq': [("Posso usarlo anche da ChatGPT?", "Sì, come connettore personalizzato. La scheda nella directory di ChatGPT è in revisione."), ("Il collegamento costa?", "Fa parte di Stokka. Il piano dell'assistente lo paghi al suo fornitore.")],
  'related': [('/stokka/stokka-per-claude-e-chatgpt/', 'Stokka per Claude e ChatGPT', 'Il collegamento.'), ('/blog/chiedere-a-claude-le-giacenze-del-magazzino/', 'Chiedere a Claude le giacenze', 'Esempi pratici.'), ('/blog/cose-mcp-in-parole-semplici/', "Cos'è MCP", 'Il protocollo.')],
  'cta_title': 'Hai bisogno di aiuto per collegarlo?', 'cta_text': 'Scrivici: ti guidiamo passo passo e ti diciamo cosa aspettarti.'},
]

NOTE = ('marchi', 'Nota sui marchi', 'Chi è chi.', ["<p>Claude è un marchio di Anthropic e ChatGPT di OpenAI; MCP è un protocollo aperto. TiTech Digital non è partner, sponsorizzata né approvata da queste aziende.</p>"])
for _a in ARTICLES:
    _a['sections'].append(NOTE)

if __name__ == '__main__':
    for p in PAGES:
        build(p)
    for a in ARTICLES:
        out = os.path.join(bc.ROOT, 'blog', a['slug']); os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(bc.build(a))
        print('wrote blog/%s/' % a['slug'])
