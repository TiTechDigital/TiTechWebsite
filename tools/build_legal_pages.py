"""Privacy notice and terms for the TiTechERP service (IT + EN), built on the privacy page template.
Facts only from the repository and the AWS setup: hosting in the EU (Stockholm), read-only bank access through Enable Banking,
optional e-invoice sending through OpenAPI Invoice. A first draft for review by a lawyer: not legal advice.
Run: python tools/build_legal_pages.py"""
import html, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
B = 'https://www.titechdigital.it'
E = html.escape
DATE_IT, DATE_EN = 'dicembre 2026', 'December 2026'


def sec(i, h, body): return '<section class="sect" aria-labelledby="%s-title">\n  <div class="sect__top">\n    <h2 class="m-text-4" id="%s-title">%s</h2>\n  </div>\n  <div class="prose">\n%s\n  </div>\n</section>\n' % (i, i, E(h), body)
def ul(items): return '<ul>' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'
def pp(*t): return ''.join('<p>%s</p>' % x for x in t)

PRIV_EN = dict(path='/en/privacy-titecherp/', tpl='en/privacy/index.html', other='/privacy-titecherp/', lang='en',
 title='TiTechERP privacy notice | TiTech Digital', crumb='TiTechERP privacy notice', eyebrow='Notice · updated %s' % DATE_EN,
 desc='How TiTechERP handles personal and bank data: read-only bank access through Enable Banking, hosting in the EU, who we share data with, how long we keep it and your rights.',
 lead='This notice explains how TiTechERP, the accounting and ERP service of TiTech Digital, handles personal data and bank data. The website itself is covered by the general privacy policy.',
 sections=[
 ('who', 'Who is who', pp('TiTechERP is provided by <strong>TiTech Digital</strong> (VAT number 02829190038, Novara, Italy). The company that uses TiTechERP (the customer) is the <strong>controller</strong> of the data it enters. TiTech Digital acts as the <strong>processor</strong> on the customer\'s behalf, under a data processing agreement (Article 28 GDPR) signed with each customer.', 'Contact for data protection matters: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.')),
 ('data', 'Which data', ul(['<strong>Account data</strong>: names and email addresses of the users of the customer.', '<strong>Accounting data</strong>: customers, suppliers, invoices, payments and similar records that the customer enters.', '<strong>Bank data, only if the customer connects a bank account</strong>: account identifiers (such as the IBAN), booked transactions (date, amount, description, counterparty) and the status of the bank consent. We do not collect bank login credentials: the account holder signs in on the bank\'s own page.', '<strong>Technical data</strong>: access logs (IP address, time, requested page) used to keep the service secure.'])+pp('We do not ask for special categories of data (such as health data) and we do not use the data for advertising or profiling.')),
 ('bank', 'How the bank connection works', ul(['The connection is <strong>read-only</strong> (account information). TiTechERP never starts a payment and never moves money.', 'The connection goes through <strong>Enable Banking</strong>, a provider of account information services (open banking). The account holder approves access at their own bank, for the accounts they choose, and can withdraw it at any time at the bank.', 'Bank consents expire (usually between 90 and 180 days depending on the bank). The application reminds the customer to renew it; without renewal the import stops.', 'Imported transactions are used for one purpose: matching bank movements with invoices and payments in the customer\'s accounting (bank reconciliation).'])),
 ('where', 'Where data is stored and who processes it', ul(['<strong>Amazon Web Services</strong>: hosting and backups, in a data centre in the European Union (Stockholm, Sweden).', '<strong>Enable Banking</strong>: bank connection (only if the customer connects a bank).', '<strong>OpenAPI Invoice</strong>: delivery of electronic invoices to the Italian Sistema di Interscambio (only if the customer turns it on).'])+pp('We do not sell data and we do not share it with other recipients, except where the law requires it. Where each provider stores data is set out in the agreement with the customer.')),
 ('keep', 'How long we keep data', pp('Data stays for as long as the customer uses the service. Accounting records are kept as long as the customer needs them to meet legal obligations (in Italy, generally ten years). When the contract ends the customer can export its data; after that, data and backups are deleted within a reasonable time that is set in the agreement, except where the law requires us to keep them.')),
 ('security', 'Security', ul(['Connections are encrypted (HTTPS).', 'Access is limited to authorised users, with roles and permissions inside the application.', 'The key used to talk to the bank provider is stored on the server, outside the source code, and is not shown to users.', 'Backups of the data are kept in the EU.'])),
 ('rights', 'Your rights', pp('You can ask the controller (the customer) for access, correction, deletion, limitation, portability and object to processing (Articles 15 to 22 GDPR). If you are a user or a contact of a customer, write to that company; we help it answer. You can also write to <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>, and you can complain to the Italian data protection authority (<a href="https://www.garanteprivacy.it" rel="noopener">garanteprivacy.it</a>) or to the authority of your country.')),
 ('changes', 'Changes', pp('If services or recipients change we update this page and the date above. For general website data see the <a href="/en/privacy/">website privacy policy</a>.'))])

TERMS_EN = dict(path='/en/terms-titecherp/', tpl='en/privacy/index.html', other='/termini-titecherp/', lang='en',
 title='TiTechERP terms of use | TiTech Digital', crumb='TiTechERP terms of use', eyebrow='Terms · updated %s' % DATE_EN,
 desc='Terms of use of TiTechERP, the accounting and ERP service of TiTech Digital: what the service includes, the free plan, fees, the read-only bank connection, data and termination.',
 lead='These terms describe how the TiTechERP service works and what each side is responsible for. The signed contract, if any, prevails over this page.',
 sections=[
 ('service', 'The service', pp('TiTechERP is an online accounting and ERP service provided by <strong>TiTech Digital</strong> (VAT number 02829190038, Novara, Italy). It includes hosting, backups and updates. A free plan (one user, on the modules that are ready) and a paid plan exist; prices are in the current price list.', 'Some functions are marked <em>in testing</em> or <em>in development</em> on the <a href="https://erp.titechdigital.it/en/features/">features page</a>. Use them only as described there and have the results checked by your accountant before relying on them.')),
 ('customer', 'What the customer is responsible for', ul(['Entering correct data and checking accounting and tax results with a qualified accountant. TiTechERP is not tax or legal advice.', 'Keeping its access credentials safe and assigning roles to its users.', 'Using the service lawfully and not trying to harm it or other customers.', 'Having the right to connect any bank account it connects, and renewing the bank consent when it expires.'])),
 ('bank', 'Bank connection', pp('The bank connection is read-only and uses a third-party provider. TiTech Digital does not control banks or the provider: connections can fail or be interrupted by the bank. See the <a href="/en/privacy-titecherp/">privacy notice</a>.')),
 ('fees', 'Fees and billing', ul(['Monthly fees are billed in advance, or yearly in advance with the discount in the price list. Prices are shown without VAT.', 'The price of a signed contract stays fixed for 12 months; after that, changes need 60 days\' written notice.', 'Setup and training are billed as quoted.'])),
 ('availability', 'Availability and support', pp('We aim to keep the service available and to announce planned maintenance in advance, but we do not guarantee uninterrupted operation. Support is by email in office hours, usually with a reply within one working day. The free plan has no support commitment.')),
 ('liability', 'Liability', pp('TiTech Digital is liable according to the law and the signed contract. Nothing in these terms limits liability that cannot be limited by law. To the extent the law allows, we are not liable for indirect losses or for decisions taken on data the customer entered or on functions marked as in testing.')),
 ('end', 'Ending the contract and your data', ul(['The customer can cancel with 30 days\' notice, without penalty.', 'On exit, the customer can export its data in open formats, free of charge.', 'We can suspend an account for serious misuse or for non-payment after notice; inactive free accounts can be closed after 12 months.'])),
 ('law', 'Law and contact', pp('Italian law applies, without affecting the rights consumers have under the law of their country. Questions: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.'))])

PRIV_IT = dict(path='/privacy-titecherp/', tpl='privacy/index.html', other='/en/privacy-titecherp/', lang='it',
 title='Informativa privacy TiTechERP | TiTech Digital', crumb='Informativa privacy TiTechERP', eyebrow='Informativa · aggiornata a %s' % DATE_IT,
 desc='Come TiTechERP tratta i dati personali e i dati bancari: accesso in sola lettura tramite Enable Banking, hosting nell\'UE, a chi li comunichiamo, per quanto tempo li conserviamo e i tuoi diritti.',
 lead='Questa informativa spiega come TiTechERP, il servizio di contabilità e gestionale di TiTech Digital, tratta i dati personali e i dati bancari. Il sito web è coperto dall\'informativa privacy generale.',
 sections=[
 ('who', 'Chi è chi', pp('TiTechERP è offerto da <strong>TiTech Digital</strong> (partita IVA 02829190038, Novara). L\'azienda che usa TiTechERP (il cliente) è <strong>titolare del trattamento</strong> dei dati che inserisce. TiTech Digital agisce come <strong>responsabile del trattamento</strong> per suo conto, con un accordo ai sensi dell\'art. 28 GDPR firmato con ogni cliente.', 'Contatto per la protezione dei dati: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.')),
 ('data', 'Quali dati', ul(['<strong>Dati dell\'account</strong>: nomi e indirizzi email degli utenti del cliente.', '<strong>Dati contabili</strong>: clienti, fornitori, fatture, pagamenti e simili, inseriti dal cliente.', '<strong>Dati bancari, solo se il cliente collega un conto</strong>: identificativi del conto (come l\'IBAN), movimenti contabilizzati (data, importo, descrizione, controparte) e stato del consenso bancario. Non raccogliamo le credenziali di accesso alla banca: il titolare del conto accede sulla pagina della propria banca.', '<strong>Dati tecnici</strong>: registri di accesso (indirizzo IP, ora, pagina richiesta) usati per la sicurezza del servizio.'])+pp('Non chiediamo categorie particolari di dati (come quelli sanitari) e non usiamo i dati per pubblicità o profilazione.')),
 ('bank', 'Come funziona il collegamento con la banca', ul(['Il collegamento è in <strong>sola lettura</strong> (informazioni sul conto). TiTechERP non avvia mai un pagamento e non sposta mai denaro.', 'Passa da <strong>Enable Banking</strong>, un fornitore di servizi di informazione sui conti (open banking). Il titolare del conto approva l\'accesso presso la propria banca, per i conti che sceglie, e può revocarlo in qualsiasi momento in banca.', 'I consensi bancari scadono (di solito tra 90 e 180 giorni, secondo la banca). L\'applicazione ricorda al cliente di rinnovarlo; senza rinnovo l\'importazione si ferma.', 'I movimenti importati servono a una sola cosa: abbinare i movimenti di banca a fatture e pagamenti della contabilità del cliente (riconciliazione bancaria).'])),
 ('where', 'Dove sono i dati e chi li tratta', ul(['<strong>Amazon Web Services</strong>: hosting e backup, in un data center nell\'Unione europea (Stoccolma, Svezia).', '<strong>Enable Banking</strong>: collegamento con la banca (solo se il cliente collega un conto).', '<strong>OpenAPI Invoice</strong>: invio delle fatture elettroniche al Sistema di Interscambio (solo se il cliente lo attiva).'])+pp('Non vendiamo i dati e non li comunichiamo ad altri destinatari, salvo obblighi di legge. Dove ciascun fornitore conserva i dati è indicato nell\'accordo con il cliente.')),
 ('keep', 'Per quanto tempo', pp('I dati restano finché il cliente usa il servizio. Le scritture contabili si conservano per il tempo che serve al cliente per gli obblighi di legge (in Italia, in genere dieci anni). Alla fine del contratto il cliente può esportare i dati; poi dati e copie di sicurezza vengono cancellati in un tempo ragionevole definito nell\'accordo, salvo obblighi di legge.')),
 ('security', 'Sicurezza', ul(['Connessioni cifrate (HTTPS).', 'Accesso limitato agli utenti autorizzati, con ruoli e permessi nell\'applicazione.', 'La chiave per parlare con il fornitore bancario sta sul server, fuori dal codice, e non è mostrata agli utenti.', 'Le copie di sicurezza dei dati restano nell\'UE.'])),
 ('rights', 'I tuoi diritti', pp('Puoi chiedere al titolare (il cliente) accesso, rettifica, cancellazione, limitazione, portabilità e opporti al trattamento (artt. 15–22 GDPR). Se sei un utente o un contatto di un cliente, scrivi a quell\'azienda: la aiutiamo a rispondere. Puoi anche scrivere a <a href="mailto:info@titechdigital.it">info@titechdigital.it</a> e presentare reclamo al Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it" rel="noopener">garanteprivacy.it</a>) o all\'autorità del tuo paese.')),
 ('changes', 'Modifiche', pp('Se cambiano servizi o destinatari aggiorniamo questa pagina e la data. Per i dati del sito web vedi l\'<a href="/privacy/">informativa privacy del sito</a>.'))])

TERMS_IT = dict(path='/termini-titecherp/', tpl='privacy/index.html', other='/en/terms-titecherp/', lang='it',
 title='Condizioni d\'uso di TiTechERP | TiTech Digital', crumb='Condizioni d\'uso TiTechERP', eyebrow='Condizioni · aggiornate a %s' % DATE_IT,
 desc='Condizioni d\'uso di TiTechERP, il servizio di contabilità e gestionale di TiTech Digital: cosa include, piano gratuito, canoni, collegamento bancario in sola lettura, dati e disdetta.',
 lead='Queste condizioni descrivono come funziona il servizio TiTechERP e di cosa risponde ciascuna parte. Se c\'è un contratto firmato, prevale su questa pagina.',
 sections=[
 ('service', 'Il servizio', pp('TiTechERP è un servizio online di contabilità e gestionale offerto da <strong>TiTech Digital</strong> (partita IVA 02829190038, Novara). Include hosting, copie di sicurezza e aggiornamenti. Esistono un piano gratuito (un utente, sui moduli pronti) e un piano a pagamento; i prezzi sono nel listino in vigore.', 'Alcune funzioni sono segnate <em>in prova</em> o <em>in sviluppo</em> nella <a href="https://erp.titechdigital.it/funzioni/">pagina Funzioni</a>. Usale solo come descritto lì e fai controllare i risultati dal tuo commercialista prima di farci affidamento.')),
 ('customer', 'Di cosa risponde il cliente', ul(['Inserire dati corretti e far controllare i risultati contabili e fiscali da un professionista abilitato. TiTechERP non è consulenza fiscale o legale.', 'Custodire le proprie credenziali e assegnare i ruoli ai propri utenti.', 'Usare il servizio in modo lecito e non cercare di danneggiarlo o di danneggiare altri clienti.', 'Avere il diritto di collegare i conti bancari che collega, e rinnovare il consenso bancario quando scade.'])),
 ('bank', 'Collegamento bancario', pp('Il collegamento è in sola lettura e usa un fornitore terzo. TiTech Digital non controlla le banche né il fornitore: i collegamenti possono fallire o essere interrotti dalla banca. Vedi l\'<a href="/privacy-titecherp/">informativa privacy</a>.')),
 ('fees', 'Canoni e fatturazione', ul(['I canoni mensili si fatturano in anticipo, oppure annuali in anticipo con lo sconto del listino. I prezzi sono IVA esclusa.', 'Il prezzo di un contratto firmato resta fisso per 12 mesi; dopo, le variazioni richiedono 60 giorni di preavviso scritto.', 'Avvio e formazione si fatturano come da preventivo.'])),
 ('availability', 'Disponibilità e assistenza', pp('Puntiamo a tenere il servizio disponibile e ad annunciare per tempo le manutenzioni programmate, ma non garantiamo un funzionamento ininterrotto. L\'assistenza è via email in orario d\'ufficio, di norma con risposta entro un giorno lavorativo. Il piano gratuito non ha impegni di assistenza.')),
 ('liability', 'Responsabilità', pp('TiTech Digital risponde secondo la legge e il contratto firmato. Nulla in queste condizioni limita responsabilità che per legge non si possono limitare. Nei limiti consentiti dalla legge, non rispondiamo di danni indiretti né di decisioni prese su dati inseriti dal cliente o su funzioni segnate in prova.')),
 ('end', 'Fine del contratto e dati', ul(['Il cliente può disdire con 30 giorni di preavviso, senza penali.', 'All\'uscita il cliente può esportare i dati in formati aperti, gratis.', 'Possiamo sospendere un account per uso gravemente scorretto o per mancato pagamento dopo avviso; gli account gratuiti inattivi da 12 mesi possono essere chiusi.'])),
 ('law', 'Legge e contatti', pp('Si applica la legge italiana, fatti salvi i diritti che i consumatori hanno secondo la legge del loro paese. Domande: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.'))])
PAGES = [PRIV_EN, TERMS_EN, PRIV_IT, TERMS_IT]


def build(pg):
    s = open(os.path.join(ROOT, pg['tpl']), encoding='utf-8').read()
    it = pg['lang'] == 'it'
    own = pg['path']; oth = pg['other']
    it_path, en_path = (own, oth) if it else (oth, own)
    old_it, old_en = '/privacy/', '/en/privacy/'
    # URLs in head
    s = s.replace(B + old_en, B + en_path).replace(B + old_it, B + it_path)
    s = s.replace('class="nav__lang" href="%s"' % (old_en if it else old_it), 'class="nav__lang" href="%s"' % oth)
    s = s.replace('class="menu__lang" href="%s"' % (old_en if it else old_it), 'class="menu__lang" href="%s"' % oth)
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % E(pg['title']), s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*"', lambda m: m.group(1) + E(pg['desc']) + '"', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + E(pg['title']) + '"', s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*"', lambda m: m.group(1) + E(pg['desc']) + '"', s, count=1)
    s = s.replace('"name": "Privacy policy"', '"name": %s' % json.dumps(pg['crumb'], ensure_ascii=False))
    s = re.sub(r'(<li aria-current="page">)Privacy policy(</li>)', lambda m: m.group(1) + E(pg['crumb']) + m.group(2), s, count=1)
    i = s.index('<div class="head">'); j = s.rindex('</section>', 0, s.index('</main>')) + len('</section>')
    head = '<div class="head">\n  <p class="m-eyebrow">%s</p>\n  <h1 class="m-text-3 head__title">%s<span class="m-dot" aria-hidden="true"></span></h1>\n  <p class="m-text-5 head__lead">%s</p>\n</div>\n\n' % (E(pg['eyebrow']), E(pg['crumb']), E(pg['lead']))
    body = ''.join(sec(a, b, c) + '\n' for a, b, c in pg['sections'])
    s = s[:i] + head + body.rstrip('\n') + s[j:]
    out = os.path.join(ROOT, pg['path'].strip('/'))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
    print('wrote', pg['path'])


if __name__ == '__main__':
    for pg in PAGES: build(pg)
