"""Five guides on erp.titechdigital.it aimed at real 'gestionale' searches (Italian only).
Template: erp-site/blog/cose-un-erp-guida-pmi/index.html. Facts only from erp-site (status table, FAQ):
monthly fee, 14-day free trial, Italian parts, Stokka Connection; no prices, no client names, no ranking promises.
Run: python tools/build_erp_queries.py   (then add the sitemap entries, see main())"""
import html, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'erp-site')
TPL = os.path.join(ROOT, 'blog', 'cose-un-erp-guida-pmi', 'index.html')
OLD = 'cose-un-erp-guida-pmi'
BASE = 'https://erp.titechdigital.it'
DATE, DATE_IT = '2026-12-13', '13 dicembre 2026'
CTA = 'https://www.titechdigital.it/contatti/'

REL = {
 'erp': ('/blog/cose-un-erp-guida-pmi/', "Cos'è un ERP e a chi serve: guida per piccole e medie imprese", "Cosa fa un ERP, quando serve a una PMI e come scegliere."),
 'costo': ('/blog/quanto-costa-un-erp-cosa-incide/', 'Quanto costa un ERP: cosa incide sul prezzo', 'Utenti, moduli, integrazioni, dati da migrare, assistenza.'),
 'excel': ('/blog/da-excel-a-erp-importare-dati/', 'Da Excel a un ERP: come importare articoli, clienti, fornitori e giacenze', 'Preparare i dati e fare una prova a vuoto.'),
 'conn': ('/blog/collegare-erp-e-wms-stokka-connection/', 'Collegare ERP e WMS con Stokka Connection', 'Cosa passa tra gestionale e magazzino.'),
 'semplice': ('/blog/erp-piccole-imprese-modalita-semplice/', 'ERP per piccole imprese: modalità semplice', 'Le azioni di ogni giorno in una schermata.'),
 'fe': ('/blog/fattura-elettronica-erp-invio-sdi/', 'Fattura elettronica e invio al SdI da un ERP', 'Cosa è pronto e cosa è ancora in prova.'),
 'cloud': ('/blog/erp-cloud-backup-accessi-sicurezza/', 'ERP in cloud: backup, accessi e sicurezza', 'Cosa chiedere a chi ospita i tuoi dati.'),
 'prod': ('/blog/erp-aziende-manifatturiere-distinta-base-ordini-di-lavoro/', 'ERP per aziende manifatturiere', 'Distinta base e ordini di lavoro.'),
}


def li(items): return '<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'


def P(*t): return ''.join('<p>%s</p>' % x for x in t)


A = [
 {'slug': 'gestionale-o-erp-differenza', 'title': 'Gestionale o ERP: qual è la differenza e cosa serve alla tua azienda',
  'desc': "Gestionale o ERP? Cosa cambia tra un programma per una sola area e un sistema unico per contabilità, vendite, acquisti e magazzino, e come capire cosa serve a una PMI.",
  'kw': 'gestionale o ERP, differenza gestionale ERP, gestionale aziendale, software gestionale PMI', 'min': 6,
  'lead': "Nel linguaggio di tutti i giorni «gestionale» ed «ERP» si usano come sinonimi. Tra i due, però, c'è una differenza pratica che pesa quando l'azienda cresce.",
  'take': [('Il gestionale è il nome comune.', 'Può essere un programma di fatturazione o un sistema completo.'), ('Un ERP ha un archivio unico.', 'Vendite, acquisti, magazzino e contabilità usano gli stessi dati.'), ('Dipende dai flussi.', 'Non dal nome sulla scatola.'), ('Si può crescere per gradi.', 'Si parte da un flusso e si aggiunge il resto.')],
  'sec': [('diff', 'La differenza in pratica', 'Un archivio o più archivi.', P("Un <strong>gestionale</strong> è, in senso largo, un programma che aiuta a gestire l'azienda. Molti si occupano di una sola area: la fatturazione, il magazzino, le presenze. Un <strong>ERP</strong> è un gestionale che copre più aree con gli stessi dati.", "La conseguenza si vede nel lavoro: con più programmi separati ogni dato va ricopiato o importato; con un ERP l'ordine di vendita diventa documento di trasporto e poi fattura, senza ribattere nulla.")),
          ('quando', 'Quando basta un gestionale semplice', 'Non sempre serve un ERP.', li(["Fatturi e incassi, il magazzino è minimo.", "Una persona segue tutto e i dati stanno in un posto solo.", "Non hai produzione, lotti o più sedi."])),
          ('erp', 'Quando passare a un ERP', 'Segnali che i programmi separati non bastano.', li(["Le giacenze non tornano tra magazzino e contabilità.", "Gli stessi dati sono ricopiati in più fogli.", "Per sapere cosa pagare o incassare chiedi a qualcuno.", "Hai produzione, lotti o seriali da tracciare.", "Vuoi collegare un magazzino a barcode e palmari."])),
          ('tite', 'Il caso di TiTechERP', 'Come lo abbiamo impostato.', P("TiTechERP è il nostro gestionale: copre contabilità, vendite, acquisti, magazzino e produzione in un unico sistema, con le parti italiane (piano dei conti, fattura elettronica). Alcune funzioni sono ancora in prova: lo stato di ciascuna è scritto nella pagina <a href=\"/funzioni/\">Funzioni</a>.", "Per chi vuole semplicità c'è la <a href=\"/blog/erp-piccole-imprese-modalita-semplice/\">modalità semplice</a>, con le azioni di ogni giorno in una schermata."))],
  'faq': [("Gestionale e ERP sono la stessa cosa?", "Nell'uso comune sì. In senso stretto un ERP copre più aree aziendali con un archivio unico, mentre un gestionale può occuparsi di una sola."), ("Una piccola azienda ha bisogno di un ERP?", "Non sempre. Serve quando programmi e fogli separati fanno perdere tempo o creano errori; la dimensione conta meno dei flussi."), ("Posso partire da poco e aggiungere dopo?", "Sì: si parte da un flusso (per esempio vendite e magazzino) e si aggiunge il resto per gradi.")],
  'rel': ['erp', 'semplice', 'costo']},
 {'slug': 'gestionale-open-source-pro-e-contro', 'title': 'Gestionale open source per aziende: pro, contro e cosa chiedere',
  'desc': "Cosa significa davvero gestionale open source, cosa cambia rispetto a un software chiuso e quali domande fare su assistenza, aggiornamenti e dati prima di scegliere.",
  'kw': 'gestionale open source, ERP open source, software gestionale open source, ERP open source italiano', 'min': 6,
  'lead': "Open source non vuol dire «gratis e senza assistenza». Vuol dire che il codice è consultabile e modificabile secondo una licenza: ecco cosa implica per un'azienda.",
  'take': [('Il codice è aperto.', 'Si può controllare e, secondo licenza, adattare.'), ('Non è sinonimo di gratis.', 'Il costo sta in avvio, adattamenti e assistenza.'), ('Conta chi ti segue.', 'Aggiornamenti e supporto pesano più della licenza.'), ('I dati devono restare tuoi.', 'Chiedi sempre come si esportano.')],
  'sec': [('cosa', "Cosa significa open source", 'In poche parole.', P("Un software open source pubblica il suo codice con una licenza che dice cosa si può fare: usarlo, studiarlo, modificarlo, a volte ridistribuirlo. Per un gestionale vuol dire meno dipendenza da un solo fornitore e più trasparenza su come funziona.")),
          ('pro', 'I vantaggi', 'Perché lo si sceglie.', li(["Nessun blocco totale su un fornitore: il codice esiste anche fuori da chi te lo propone.", "Si può adattare ai propri flussi.", "Una comunità che lo usa e lo migliora.", "Più facile da collegare ad altri sistemi."])),
          ('contro', 'I limiti', 'Cosa va valutato.', li(["Gli adattamenti richiedono competenze: la licenza non basta.", "Gli aggiornamenti vanno gestiti con metodo.", "Le parti italiane (fattura elettronica, ritenute, F24) vanno verificate caso per caso.", "L'assistenza non è inclusa dal fatto di essere aperto: dipende da chi la offre."])),
          ('domande', 'Cosa chiedere prima di scegliere', 'Cinque domande.', li(["Su quale piattaforma si basa e con quale licenza?", "Chi segue gli aggiornamenti e l'assistenza?", "Come esporto i miei dati se cambio idea?", "Quali parti italiane sono pronte e quali in prova?", "Dove sono ospitati i dati e chi fa i backup?"])),
          ('tite', 'Il nostro caso', 'TiTechERP.', P("Chiariamo subito: <strong>TiTechERP è un servizio a pagamento, non è gratuito e non lo distribuiamo come software open source</strong>. Si basa su una piattaforma open source consolidata, con localizzazione italiana, e lo sviluppiamo e lo seguiamo noi a Novara. Lo offriamo con canone mensile e 14 giorni di prova gratuita. Lo stato di ogni funzione è pubblico nella pagina <a href=\"/funzioni/\">Funzioni</a>."))],
  'faq': [("Open source significa gratuito?", "No. Il software può non avere un costo di licenza, ma avvio, adattamenti, hosting e assistenza hanno un costo."), ("Un gestionale open source è sicuro?", "Dipende da come è ospitato e gestito: accessi, backup e aggiornamenti contano più della licenza."), ("Posso uscire e portare via i dati?", "Chiedilo prima di iniziare: un buon sistema permette di esportare i dati in formati aperti.")],
  'rel': ['cloud', 'costo', 'erp']},
 {'slug': 'gestionale-con-magazzino-integrato', 'title': 'Gestionale con magazzino integrato: come funziona e quando conviene',
  'desc': "Gestionale con magazzino integrato o collegato a un WMS? Differenze, vantaggi e limiti, e come passano articoli, ordini e giacenze tra gestionale e magazzino.",
  'kw': 'gestionale con magazzino, gestionale magazzino integrato, gestionale e WMS, software gestionale con magazzino', 'min': 7,
  'lead': "Quasi ogni gestionale ha un modulo magazzino. La domanda utile è un'altra: ti basta una giacenza contabile o ti serve sapere dov'è la merce?",
  'take': [('Magazzino contabile.', 'Sa quanti pezzi hai, non dove sono.'), ('Magazzino operativo (WMS).', 'Gestisce ubicazioni, picking e spedizioni.'), ('Possono convivere.', 'Il gestionale tiene articoli e fatture, il WMS la merce.'), ('Il collegamento va definito.', 'Chi possiede cosa, e come passano i dati.')],
  'sec': [('mod', 'Il modulo magazzino del gestionale', 'Cosa fa bene.', P("Il magazzino di un gestionale registra carichi e scarichi e mantiene la giacenza per articolo (e a volte per deposito). Per molte piccole realtà basta.")),
          ('wms', 'Quando serve un WMS', 'I segnali.', li(["Più ubicazioni e scaffali, e si perde tempo a cercare.", "Picking con palmare e barcode.", "Lotti, scadenze, resi.", "Più clienti nello stesso magazzino.", "Inventari frequenti."])),
          ('coll', 'Come si collegano', 'Un esempio concreto.', P("Con <a href=\"/stokka-connection/\">Stokka Connection</a> il gestionale tiene articoli, prezzi e fatture; Stokka WMS tiene giacenze, ubicazioni e spedizioni. Passano articoli, giacenze, ordini di vendita, bozze di documento di trasporto e resi. Se ti serve solo il magazzino, Stokka funziona anche da solo e si collega ad altri gestionali con API e webhook.")),
          ('limiti', 'Cosa ricordare', 'Scelte da fare all\'inizio.', li(["Decidi chi possiede articoli, giacenze e lotti.", "Parti da un flusso (per esempio i ricevimenti) e poi estendi.", "Fai una prova con i tuoi dati prima di partire."]))],
  'faq': [("Il gestionale con magazzino integrato basta?", "Se ti serve solo la giacenza per articolo sì. Se vuoi ubicazioni, picking guidato e palmari conviene un WMS collegato."), ("TiTechERP ha il magazzino?", "Sì, il modulo magazzino è pronto; per la parte operativa si collega a Stokka WMS con Stokka Connection."), ("Posso usare Stokka con un altro gestionale?", "Sì. Stokka ha API e webhook e si collega ad altri sistemi; la fattibilità si valuta caso per caso.")],
  'rel': ['conn', 'excel', 'prod']},
 {'slug': 'gestionale-per-pmi-novara', 'title': 'Gestionale per PMI a Novara: cosa chiedere a chi te lo propone',
  'desc': "Cerchi un gestionale per la tua PMI a Novara o nel Piemonte orientale? Cosa valutare, perché conta chi lo segue e come funziona il nostro, sviluppato a Novara.",
  'kw': 'gestionale PMI Novara, gestionale Novara, software gestionale Novara, ERP Novara', 'min': 5,
  'lead': "Per una PMI il gestionale è anche una questione di vicinanza: chi risponde, quanto tempo ci mette, se può venire in azienda. Ecco cosa guardare, con il nostro caso a Novara.",
  'take': [('Chi lo segue conta.', 'Avvio e assistenza pesano quanto il software.'), ('Vicinanza non è un dettaglio.', 'Una visita in azienda cambia l\'avvio.'), ('Serve una prova.', 'Provalo con i tuoi dati, non con una demo generica.'), ('Parti da un flusso.', 'Il resto si aggiunge dopo.')],
  'sec': [('chiedere', 'Cosa chiedere a un fornitore', 'Sei domande.', li(["Chi sviluppa e chi dà assistenza: la stessa persona o un rivenditore?", "Quali parti italiane sono pronte (piano dei conti, fattura elettronica, ritenute)?", "Come si porta dentro Excel e come si prova a vuoto?", "Si collega al magazzino e ad altri programmi?", "Dove stanno i dati e chi fa i backup?", "Come si esce e si esportano i dati?"])),
          ('noi', 'Come lavoriamo a Novara', 'Il nostro caso.', P("TiTechERP lo sviluppiamo e lo seguiamo noi, a Novara: chi scrive il codice è chi risponde. Lo offriamo con canone mensile e 14 giorni di prova gratuita. Possiamo lavorare da remoto o in azienda, secondo le esigenze; le trasferte, se servono, si indicano in preventivo.", "Non ti mostriamo nomi di clienti per convincerti: chiedi una demo e guardalo tu stesso.")),
          ('stato', 'Cosa è pronto oggi', 'Senza giri di parole.', P("Contabilità, vendite, acquisti, magazzino e produzione sono il cuore del sistema; fattura elettronica e collegamento bancario sono ancora in prova e le parti fiscali più delicate vanno confermate col tuo commercialista. Trovi lo stato di ogni funzione nella pagina <a href=\"/funzioni/\">Funzioni</a>.")),
          ('avvio', 'Come si parte', 'Quattro passi.', li(["Una conversazione sui tuoi flussi.", "Prova di 14 giorni con i tuoi dati.", "Avvio per gradi, un flusso alla volta.", "Assistenza diretta."]))],
  'faq': [("Siete a Novara?", "Sì, TiTech Digital ha sede a Novara e segue direttamente i clienti, da remoto o in azienda."), ("Posso provarlo prima di decidere?", "Sì, con 14 giorni di prova gratuita."), ("Lavorate anche fuori Novara?", "Sì, lavoriamo anche da remoto; se serve venire in azienda, le trasferte si indicano in preventivo.")],
  'rel': ['semplice', 'costo', 'excel']},
 {'slug': 'come-scegliere-un-gestionale-per-pmi-checklist', 'title': 'Come scegliere un gestionale per PMI: la checklist in 10 domande',
  'desc': "Una checklist di 10 domande per scegliere un gestionale: flussi, parti italiane, integrazioni, dati, assistenza, costi e prova. Da usare con qualsiasi fornitore.",
  'kw': 'come scegliere un gestionale, scegliere gestionale PMI, checklist gestionale, miglior gestionale per piccole imprese', 'min': 7,
  'lead': "Non esiste «il migliore gestionale»: esiste quello che copre i tuoi flussi con un costo e un'assistenza sostenibili. Questa checklist serve a confrontare qualsiasi proposta, anche la nostra.",
  'take': [('Parti dai tuoi flussi.', 'Elenca cosa fai ogni giorno prima di guardare le funzioni.'), ('Chiedi lo stato reale.', 'Pronto, in prova o promesso?'), ('Prova con i tuoi dati.', 'Una demo generica non basta.'), ('Guarda il costo totale.', 'Non solo il canone.')],
  'sec': [('flussi', 'Flussi e funzioni', 'Domande 1-3.', li(["<strong>1.</strong> Quali sono i cinque flussi che fai ogni giorno? Il programma li copre senza che tu cambi il modo di lavorare?", "<strong>2.</strong> Quali funzioni sono pronte, quali in prova e quali solo annunciate?", "<strong>3.</strong> C'è una modalità semplice per chi non è esperto?"])),
          ('italia', 'Parti italiane e dati', 'Domande 4-6.', li(["<strong>4.</strong> Piano dei conti, fattura elettronica, ritenute, F24: cosa è già verificato col commercialista?", "<strong>5.</strong> Come porto dentro articoli, clienti e giacenze da Excel, e si può fare una prova a vuoto?", "<strong>6.</strong> Come esporto i miei dati se cambio fornitore?"])),
          ('colleg', 'Collegamenti e sicurezza', 'Domande 7-8.', li(["<strong>7.</strong> Si collega al magazzino, al negozio online, alla banca?", "<strong>8.</strong> Dove sono i dati, chi fa i backup e come si gestiscono gli accessi?"])),
          ('costi', 'Costi e assistenza', 'Domande 9-10.', li(["<strong>9.</strong> Cosa incide sul costo: utenti, moduli, integrazioni, avvio, assistenza? Vedi <a href=\"/blog/quanto-costa-un-erp-cosa-incide/\">cosa incide sul prezzo</a>.", "<strong>10.</strong> Chi mi segue dopo l'avvio e posso provarlo prima di impegnarmi?"])),
          ('noi', 'Come rispondiamo noi', 'Per TiTechERP.', P("Trovi lo stato di ogni funzione nella pagina <a href=\"/funzioni/\">Funzioni</a>. TiTechERP si offre con canone mensile e 14 giorni di prova gratuita, ed è sviluppato e seguito da noi a Novara."))],
  'faq': [("Qual è il migliore gestionale per una piccola impresa?", "Dipende dai flussi: quello che copre le tue attività quotidiane, con parti italiane verificate e assistenza vicina."), ("Quanto tempo serve per scegliere?", "Qualche settimana: una prova con i propri dati vale più di molte demo."), ("Conviene un gestionale in cloud?", "Spesso sì, per accessi e backup; chiedi dove sono i dati e come si esportano.")],
  'rel': ['erp', 'cloud', 'excel']},
]


def build(a):
    t = open(TPL, encoding='utf-8').read()
    url = '%s/blog/%s/' % (BASE, a['slug'])
    oldurl = '%s/blog/%s/' % (BASE, OLD)
    e = html.escape
    # head meta
    t = re.sub(r'<title>.*?</title>', '<title>%s</title>' % e(a['title']), t, count=1)
    t = re.sub(r'(<meta name="description" content=")[^"]*"', lambda m: m.group(1) + e(a['desc']) + '"', t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + e(a['title']) + '"', t, count=1)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*"', lambda m: m.group(1) + e(a['desc']) + '"', t, count=1)
    t = t.replace(oldurl, url)
    t = re.sub(r'(article:published_time" content=")[^"]*"', r'\g<1>%s"' % DATE, t)
    t = re.sub(r'(article:modified_time" content=")[^"]*"', r'\g<1>%s"' % DATE, t)
    t = re.sub(r'<link rel="alternate" hreflang="en"[^>]*>\n', '', t)
    t = t.replace('href="/en/blog/what-is-an-erp-guide-for-smes/"', 'href="/en/blog/"')
    # JSON-LD
    m = re.search(r'<script type="application/ld\+json">\n(.*?)\n</script>', t, re.S)
    d = json.loads(m.group(1))
    for n in d['@graph']:
        ty = n['@type']
        if ty == 'BreadcrumbList': n['itemListElement'][2]['name'] = a['title']; n['itemListElement'][2]['item'] = url
        elif ty == 'BlogPosting':
            n.update(headline=a['title'], description=a['desc'], keywords=a['kw'], datePublished=DATE, dateModified=DATE, articleSection='Guide')
        elif ty == 'WebPage': n.update(name=a['title'], description=a['desc'], datePublished=DATE, dateModified=DATE)
        elif ty == 'FAQPage':
            n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', an)}} for q, an in a['faq']]
    t = t[:m.start(1)] + json.dumps(d, ensure_ascii=False, indent=2) + t[m.end(1):]
    # body
    t = re.sub(r'(<li aria-current="page">).*?(</li>)', lambda m: m.group(1) + e(a['title']) + m.group(2), t, count=1)
    t = re.sub(r'(<h1 class="m-text-3 head__title">).*?(<span class="m-dot")', lambda m: m.group(1) + e(a['title']) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<p class="m-text-5 head__lead">).*?(</p>)', lambda m: m.group(1) + e(a['lead']) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<span class="byline__role">)[^<]*', r'\g<1>Novara · %d min di lettura' % a['min'], t)
    t = re.sub(r'(<time class="byline__date" datetime=")[^"]*(">)[^<]*', r'\g<1>%s\g<2>Aggiornato il %s' % (DATE, DATE_IT), t)
    tk = ''.join('        <li><strong>%s</strong> %s</li>\n' % (e(x), e(y)) for x, y in a['take'])
    t = re.sub(r'(<aside class="takeaways".*?<ul>\n).*?(      </ul>)', lambda m: m.group(1) + tk + m.group(2), t, count=1, flags=re.S)
    toc = ''.join('        <li><a href="#%s"><span class="toc__num">%02d</span><span>%s</span></a></li>\n' % (s[0], i + 1, e(s[1])) for i, s in enumerate(a['sec']))
    t = re.sub(r'(<nav class="toc" aria-label="In questa pagina">\n      <ol>\n).*?(      </ol>)', lambda m: m.group(1) + toc + m.group(2), t, count=1, flags=re.S)
    secs = ''.join('    <section class="sect" id="%s" aria-labelledby="%s-title">\n      <div class="sect__top"><h2 class="m-text-4" id="%s-title">%s</h2><p class="m-text">%s</p></div>\n      <div class="prose">\n        %s\n      </div>\n    </section>\n' % (s[0], s[0], s[0], e(s[1]), e(s[2]), s[3]) for s in a['sec'])
    i = t.index('    <section class="sect" id="cosa"'); j = t.index('    <section class="sect" id="faq"')
    t = t[:i] + secs + t[j:]
    faq = ''.join('        <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>\n' % (e(q), an) for q, an in a['faq'])
    t = re.sub(r'(<div class="faq">\n).*?(      </div>)', lambda m: m.group(1) + faq + m.group(2), t, count=1, flags=re.S)
    cards = ''.join('        <article class="card card--link"><h3 class="card__title"><a href="%s">%s</a></h3><p class="card__text">%s</p></article>\n' % (REL[k][0], e(REL[k][1]), e(REL[k][2])) for k in a['rel'])
    t = re.sub(r'(<div class="cards">\n).*?(      </div>)', lambda m: m.group(1) + cards + m.group(2), t, count=1, flags=re.S)
    out = os.path.join(ROOT, 'blog', a['slug']); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(t)
    print('wrote erp-site/blog/%s/' % a['slug'])


if __name__ == '__main__':
    for a in A: build(a)
