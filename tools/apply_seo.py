# -*- coding: utf-8 -*-
"""SEO touches applied on top of the built pages: shorter <title>, shorter meta description, extra internal links
and the preview image of the TV pages.

The page builders write the long title in <title>, in the H1 and in the structured data. Google cuts a <title> at about
60-65 characters, so here only the <title> tag gets a short version; the H1 keeps the full one.
LINKS adds cards to "Continua a leggere" / "Keep reading" for articles that only the blog index linked to.

Idempotent: run it after any page builder.   python tools/apply_seo.py
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'

TITLES = {
    '/blog/app-create-con-ai-rischi-sicurezza/': "App create con l'AI: i rischi di sicurezza da controllare",
    '/en/blog/ai-built-apps-security-risks/': 'Apps built with AI: security risks to check before launch',
    '/blog/sito-web-architetto-geometra-novara/': 'Sito web per architetti e studi tecnici a Novara',
    '/blog/sito-web-architetto-geometra-milano/': 'Sito web per architetti e studi tecnici a Milano',
    '/blog/sito-web-architetto-geometra-como/': 'Sito web per architetti e studi tecnici a Como',
    '/blog/sito-web-architetto-geometra-vercelli/': 'Sito web per architetti e studi tecnici a Vercelli',
    '/blog/gestionale-magazzino-aziende-manifatturiere-novarese/': 'Gestionale di magazzino per aziende manifatturiere',
    '/en/blog/warehouse-management-system-manufacturers-novara/': 'Warehouse management system for manufacturers',
    '/blog/sito-web-autofficina-carrozzeria-novara/': 'Sito web per autofficine e carrozzerie a Novara',
    '/blog/sito-web-autofficina-carrozzeria-vercelli/': 'Sito web per autofficine e carrozzerie a Vercelli',
    '/blog/sito-web-autofficina-carrozzeria-milano/': 'Sito web per autofficine e carrozzerie a Milano',
    '/blog/sito-web-autofficina-carrozzeria-como/': 'Sito web per autofficine e carrozzerie a Como',
    '/blog/sito-web-fotografo-wedding-planner-vercelli/': 'Sito web per fotografi e wedding planner a Vercelli',
    '/blog/sito-web-fotografo-wedding-planner-novara/': 'Sito web per fotografi e wedding planner a Novara',
    '/blog/sito-web-fotografo-wedding-planner-como/': 'Sito web per fotografi e wedding planner a Como',
    '/blog/sito-web-fotografo-wedding-planner-milano/': 'Sito web per fotografi e wedding planner a Milano',
    '/blog/sito-web-parrucchiere-estetista-milano/': 'Sito web per parrucchieri ed estetiste a Milano',
    '/blog/sito-web-parrucchiere-estetista-novara/': 'Sito web per parrucchieri ed estetiste a Novara',
    '/blog/sito-web-idraulico-elettricista-como/': 'Sito web per idraulici ed elettricisti a Como',
    '/blog/sito-web-idraulico-elettricista-milano/': 'Sito web per idraulici ed elettricisti a Milano',
    '/blog/sito-web-azienda-artigiana-vercelli/': 'Sito web per aziende artigiane a Vercelli e provincia',
    '/blog/sito-web-azienda-artigiana-milano/': 'Sito web per aziende artigiane e studi di design a Milano',
    '/blog/software-magazzino-novara-sviluppatore-o-rivenditore/': 'Software di magazzino a Novara: sviluppatore o rivenditore?',
    '/blog/logistica-novara-magazzino-area-industriale/': "Logistica a Novara: organizzare il magazzino in azienda",
    '/en/blog/logistics-novara-warehouse-industrial-area/': 'Logistics in Novara: how to organize a company warehouse',
    '/blog/quanto-costa-un-wms-in-italia/': 'Quanto costa un WMS in Italia: cosa determina il prezzo',
    '/en/blog/how-much-does-a-wms-cost-in-italy/': 'How much does a WMS cost in Italy: what sets the price',
    '/blog/gestione-materiali-studio-dentistico-medico/': 'Gestione materiali per studio dentistico o medico',
    '/en/blog/dental-medical-practice-materials-management/': 'Materials management for dental and medical practices',
    '/en/blog/do-you-need-a-wms-if-you-have-an-erp/': 'Do you need a WMS if you already have an ERP?',
    '/en/blog/shop-stock-management-retail/': 'Stock management for shops and retail outlets',
    '/en/blog/order-delivery-note-invoice-erp-warehouse/': 'Order, delivery note, invoice: from ERP to warehouse',
    '/en/stokka/wms-new-logistics-novara/': 'WMS for a new logistics business in Novara | Stokka',
    '/stokka/wms-nuova-logistica-novara/': 'WMS per una nuova logistica a Novara | Stokka',
}

DESCRIPTIONS = {
    '/en/stokka/wms-new-logistics-novara/': 'Starting a logistics business in Novara? Stokka is the WMS built here: own warehouse or third-party (3PL), with clients, rates and storage billing.',
    '/stokka/wms-nuova-logistica-novara/': 'Stai avviando una logistica a Novara? Stokka è il WMS sviluppato qui: magazzino proprio o conto terzi, con clienti, tariffe e fatturazione inclusi.',
    '/stokka/prova-stokka-live/': 'Sei flussi di magazzino eseguiti davvero su Stokka WMS, con video: inventario ciclico, resi, stoccaggio, prelievo, spostamento e ricevimento.',
    '/en/stokka/try-stokka-live/': 'Six warehouse flows actually run on Stokka WMS, with video: cycle counting, returns, putaway, picking, moving and handheld receiving.',
    '/stokka/novita-stokka-wms/': "Cosa c'è di nuovo in Stokka WMS: palmare offline, un accesso per più aziende, assistente AI con conferma, tracking ed editor di etichette.",
    '/en/stokka/whats-new-in-stokka/': "What's new in Stokka WMS: offline handheld, one login for several companies, AI assistant with confirmation, tracking and label editor.",
    '/stokka/titecherp/': 'TiTechERP è il gestionale sviluppato a Novara, con demo online: contabilità, vendite, acquisti, magazzino, produzione e collegamento con Stokka.',
    '/en/stokka/titecherp/': 'TiTechERP is the ERP built in Novara, with an online demo: accounting, sales, purchasing, warehouse, manufacturing and a link with Stokka WMS.',
    '/stokka/titechhr/': 'TiTech HR è il software per il personale: anagrafica, ferie e permessi, note spese, selezione e calcolo del cedolino italiano. Su richiesta.',
    '/stokka/cosa-puo-fare-stokka/': 'Cosa può fare Stokka WMS: giacenze, ubicazioni, ricevimento, picking, spedizioni, lotti, resi, inventario, palmare offline, API e corrieri.',
    '/en/stokka/what-stokka-can-do/': 'What Stokka WMS can do: stock, locations, receiving, picking, shipping, lots, returns, inventory, offline handheld, API and carriers.',
    '/stokka/in-cosa-aiuta-stokka/': 'In cosa aiuta Stokka WMS: meno errori di picking, meno ricerche, giacenze affidabili e tracciabilità. Cosa cambia per chi lavora in magazzino.',
    '/blog/gestione-scorte-negozio-punto-vendita/': 'Come tenere in ordine le scorte di un negozio: retrobottega, scorte minime, riordini, inventario senza chiudere e merce tra più punti vendita.',
    '/blog/wms-per-ogni-settore/': 'Un software di magazzino non serve solo alla logistica: negozi, studi medici, ristoranti, officine e laboratori. Ecco come Stokka si adatta.',
    '/en/blog/wms-for-every-sector/': "Warehouse software isn't just for logistics: shops, medical practices, restaurants, workshops and labs have stock too. How Stokka adapts.",
    '/blog/magazzino-piccole-imprese-novara-provincia/': 'Come organizzare il magazzino di una piccola impresa a Novara e provincia: ordine, ubicazioni, codici e software. Guida per artigiani e distributori.',
    '/blog/magazzino-officina-impiantisti-furgoni/': 'Come gestire ricambi e materiale di officine, idraulici ed elettricisti: il furgone come magazzino, materiale per cantiere e scorte minime.',
    '/blog/taglio-cuneo-fiscale-2026-busta-paga/': 'Taglio del cuneo fiscale 2026 in busta paga: somma esente fino a 20.000 euro, detrazione fino a 40.000, conguaglio e cosa controllare.',
}

A, B, C = 'Collegare Stokka a Claude o ChatGPT', 'Intelligenza artificiale per aziende', 'TiJarvis, assistente vocale gratuito'
# source page: [(target, title, text)]
LINKS = {
    # towards the TV cluster
    '/blog/app-mobile-aziendale-quando-conviene/': [('/servizi/app-smart-tv/', 'App per Smart TV', 'La stessa idea, sullo schermo più grande.')],
    '/en/blog/business-mobile-app-when-worth-it/': [('/en/services/smart-tv-apps/', 'Smart TV apps', 'The same idea, on the largest screen.')],
    '/blog/applicazioni-web-personalizzate/': [('/blog/app-smart-tv-quale-piattaforma-scegliere/', 'App per Smart TV', 'Samsung e LG usano tecnologie web: da dove partire.')],
    '/en/blog/custom-web-applications/': [('/en/blog/smart-tv-app-which-platform/', 'Smart TV apps', 'Samsung and LG use web technology: where to start.')],
    '/blog/sito-web-palestra/': [('/blog/app-tv-aziende-hotel-palestre-negozi/', 'App TV per palestre e negozi', 'Corsi, orari e timer sugli schermi in sala.')],
    '/blog/sito-web-per-ristoranti/': [('/blog/app-tv-aziende-hotel-palestre-negozi/', 'App TV per locali e negozi', "Menu e listini che cambiano con l'ora.")],
    '/en/blog/website-for-restaurants/': [('/en/blog/tv-apps-for-business-hotels-gyms-shops/', 'TV apps for venues and shops', 'Menus and price boards that change with the time of day.')],
    '/blog/sito-web-hotel-ristoranti-lago-di-como/': [('/blog/app-tv-aziende-hotel-palestre-negozi/', 'App TV per hotel', 'Servizi e informazioni sulla TV della camera.')],
    # articles that only the blog index linked to
    '/blog/cose-mcp-in-parole-semplici/': [('/blog/collegare-stokka-a-claude-o-chatgpt/', A, 'MCP in pratica, passo per passo.')],
    '/blog/integrazione-wms-erp/': [('/blog/collegare-stokka-a-claude-o-chatgpt/', A, 'Un altro collegamento utile al magazzino.')],
    '/en/blog/what-is-mcp/': [('/en/blog/connect-stokka-to-claude-or-chatgpt/', 'Connect Stokka to Claude or ChatGPT', 'MCP in practice, step by step.')],
    '/en/blog/wms-erp-integration-guide/': [('/en/blog/connect-stokka-to-claude-or-chatgpt/', 'Connect Stokka to Claude or ChatGPT', 'Another useful link for the warehouse.')],
    '/blog/migliorare-posizionamento-google/': [('/blog/come-scegliere-agenzia-seo/', "Come scegliere un'agenzia SEO", 'Cosa chiedere e quali promesse evitare.')],
    '/blog/quanto-tempo-per-posizionarsi-su-google/': [('/blog/come-scegliere-agenzia-seo/', "Come scegliere un'agenzia SEO", 'Chi promette la prima posizione e perché diffidare.')],
    '/en/blog/improve-google-ranking/': [('/en/blog/how-to-choose-seo-agency/', 'How to choose an SEO agency', 'What to ask and which promises to avoid.')],
    '/en/blog/how-long-to-rank-on-google/': [('/en/blog/how-to-choose-seo-agency/', 'How to choose an SEO agency', 'Why to be wary of first-place promises.')],
    '/blog/quanto-costa-ecommerce-2026/': [('/blog/come-vendere-online/', 'Come vendere online', 'I passi da fare prima di aprire il negozio.')],
    '/blog/e-commerce-b2b-quando-conviene/': [('/blog/come-vendere-online/', 'Come vendere online', 'La guida di base, dal catalogo alla consegna.')],
    '/en/blog/ecommerce-cost-2026/': [('/en/blog/how-to-sell-online/', 'How to sell online', 'The steps to take before opening the shop.')],
    '/en/blog/b2b-ecommerce-when-it-pays-off/': [('/en/blog/how-to-sell-online/', 'How to sell online', 'The basic guide, from catalogue to delivery.')],
    '/blog/automazione-ai-pmi-5-processi/': [('/blog/intelligenza-artificiale-per-aziende/', B, 'Dove serve davvero e da dove iniziare.')],
    '/blog/chatbot-ai-per-aziende/': [('/blog/intelligenza-artificiale-per-aziende/', B, 'Oltre al chatbot: gli altri usi utili.')],
    '/blog/intelligenza-artificiale-per-aziende/': [('/tijarvis/', C, 'Comanda il computer con la voce, in italiano.')],
    '/en/blog/ai-automation-smes-5-processes/': [('/en/blog/artificial-intelligence-for-business/', 'Artificial intelligence for business', 'Where it really helps and where to start.')],
    '/en/blog/ai-chatbot-for-business/': [('/en/blog/artificial-intelligence-for-business/', 'Artificial intelligence for business', 'Beyond the chatbot: other useful uses.')],
    '/en/blog/artificial-intelligence-for-business/': [('/en/tijarvis/', 'TiJarvis, a free voice assistant', 'Control your computer with your voice.')],
    '/blog/inventario-ciclico-magazzino/': [('/blog/inventario-fine-anno-magazzino/', 'Inventario di fine anno', 'Come prepararlo e come contare a gennaio.')],
    '/blog/errori-magazzino-pmi-come-evitarli/': [('/blog/inventario-fine-anno-magazzino/', 'Inventario di fine anno', 'Trovare le differenze e spiegarle.')],
    '/en/blog/warehouse-cycle-counting-guide/': [('/en/blog/year-end-stock-count-warehouse/', 'Year-end stock count', 'How to prepare it, and how to count in January.')],
    '/en/blog/warehouse-errors-smes-how-to-avoid/': [('/en/blog/year-end-stock-count-warehouse/', 'Year-end stock count', 'Finding the differences and explaining them.')],
    '/blog/seo-locale-clienti-nella-tua-citta/': [('/blog/sito-web-attivita-locale-novara/', "Sito web per un'attività locale a Novara", 'Un caso concreto di SEO locale.')],
    '/blog/sito-web-per-piccole-imprese/': [('/blog/sito-web-attivita-locale-novara/', "Sito web per un'attività locale a Novara", 'Cosa serve a chi lavora in zona.'),
                                            ('/blog/sito-web-professionale-che-converte/', 'Un sito che trasforma visite in clienti', 'Gli elementi che fanno scrivere o telefonare.')],
    '/en/blog/local-seo-guide/': [('/en/blog/website-local-business-novara/', 'A website for a local business in Novara', 'A concrete case of local SEO.')],
    '/en/blog/website-for-small-businesses/': [('/en/blog/website-local-business-novara/', 'A website for a local business in Novara', 'What a business working in the area needs.'),
                                               ('/en/blog/professional-website-that-converts/', 'A website that turns visits into customers', 'What makes people write or call.')],
    '/blog/quanto-costa-sito-web-italia-2026/': [('/blog/sito-web-aziendale-prezzo-cosa-include/', 'Cosa include il prezzo di un sito', 'Come leggere il preventivo riga per riga.')],
    '/blog/come-scegliere-una-web-agency/': [('/blog/sito-web-aziendale-prezzo-cosa-include/', 'Cosa include il prezzo di un sito', 'Le voci da confrontare tra due offerte.')],
    '/en/blog/website-cost-italy-2026/': [('/en/blog/business-website-price-what-included/', 'What a website price includes', 'How to read the quote line by line.'),
                                          ('/en/blog/website-quote-milan-8-questions/', 'Website quotes in Milan: 8 questions', 'What to ask before signing.')],
    '/en/blog/how-to-choose-a-web-agency/': [('/en/blog/business-website-price-what-included/', 'What a website price includes', 'The items to compare between two offers.'),
                                             ('/en/blog/website-quote-milan-8-questions/', 'Website quotes in Milan: 8 questions', 'What to ask before signing.')],
    '/blog/sito-web-non-riceve-visite/': [('/blog/sito-web-professionale-che-converte/', 'Un sito che trasforma visite in clienti', 'Il passo dopo: farsi contattare.')],
    '/en/blog/website-not-getting-visits/': [('/en/blog/professional-website-that-converts/', 'A website that turns visits into customers', 'The next step: getting contacted.')],
    '/blog/software-buste-paga-cosa-fa-cosa-resta-al-consulente/': [('/blog/taglio-cuneo-fiscale-2026-busta-paga/', 'Taglio del cuneo fiscale 2026', 'Cosa cambia nel cedolino.')],
    '/blog/ferie-permessi-presenze-piccole-imprese/': [('/blog/taglio-cuneo-fiscale-2026-busta-paga/', 'Taglio del cuneo fiscale 2026', 'Cosa controllare in busta paga.')],
    '/en/blog/payroll-software-what-it-does-what-consultant-keeps/': [('/en/blog/italy-tax-wedge-cut-2026-payslip/', 'Italian tax wedge cut 2026', 'What changes on the payslip.')],
    '/en/blog/leave-absence-attendance-small-business/': [('/en/blog/italy-tax-wedge-cut-2026-payslip/', 'Italian tax wedge cut 2026', 'What to check on the payslip.')],
    '/blog/cos-e-un-wms-definizione-funzioni/': [('/stokka/prova-stokka-live/', 'Un WMS al lavoro, in video', 'Sei flussi di magazzino eseguiti davvero.')],
    '/en/blog/what-is-a-wms-definition-functions/': [('/en/stokka/try-stokka-live/', 'A WMS at work, on video', 'Six warehouse flows actually run.')],
    '/en/blog/small-business-warehouse-management-guide/': [('/en/blog/warehouse-software-small-business-how-to-choose/', 'How to choose warehouse software', 'What to look for and what to avoid.'),
                                                            ('/en/blog/small-business-warehouse-novara-province/', 'Small warehouses in the Novara area', 'The same guide, seen locally.')],
    '/en/blog/wms-for-every-sector/': [('/en/blog/workshop-installers-warehouse-vans/', 'Workshops and installers', 'Spare parts, job sites and vans.')],
    '/en/blog/shop-stock-management-retail/': [('/en/blog/restaurant-warehouse-pantry-expiry-dates/', 'Restaurants and catering', 'Pantry, cold rooms and expiry dates.')],
    '/en/blog/restaurant-warehouse-pantry-expiry-dates/': [('/en/blog/shop-stock-management-retail/', 'Shops and retail outlets', 'Back room, reorders and several stores.')],
    '/en/blog/warehouse-lot-traceability-guide/': [('/en/blog/dental-medical-practice-materials-management/', 'Dental and medical practices', 'Lots and expiry dates in a small store.')],
}

# The ?v= matters: a file asked for while a deploy is still spreading stays in the Cloudflare cache as "not found" for a year.
TV_PAGES = {
    'it': ['/servizi/app-smart-tv/', '/blog/app-smart-tv-quale-piattaforma-scegliere/', '/blog/quanto-costa-app-smart-tv/',
           '/blog/pubblicare-app-samsung-lg-google-tv/', '/blog/app-tv-aziende-hotel-palestre-negozi/'],
    'en': ['/en/services/smart-tv-apps/', '/en/blog/smart-tv-app-which-platform/', '/en/blog/smart-tv-app-cost/',
           '/en/blog/publish-app-samsung-lg-google-tv/', '/en/blog/tv-apps-for-business-hotels-gyms-shops/'],
}


def read(path):
    return open(os.path.join(ROOT, path.strip('/'), 'index.html'), encoding='utf-8').read()


def save(path, old, new):
    if new != old:
        open(os.path.join(ROOT, path.strip('/'), 'index.html'), 'w', encoding='utf-8', newline='\n').write(new)
    return new != old


def main():
    n = {'titles': 0, 'descriptions': 0, 'links': 0, 'images': 0}
    for path, title in TITLES.items():
        s = read(path)
        n['titles'] += save(path, s, re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % html.escape(title, quote=False), s, count=1, flags=re.S))
    for path, text in DESCRIPTIONS.items():
        s = read(path)
        n['descriptions'] += save(path, s, re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*(")',
                                                  lambda m: m.group(1) + html.escape(text) + m.group(2), s))
    for path, cards in LINKS.items():
        s = old = read(path)
        start = re.search(r'<section class="sect" id="(?:related|correlati)"', s)
        if not start:
            raise SystemExit('no related section in %s' % path)
        for url, title, text in cards:
            read(url)  # the target must exist
            end = s.index('</section>', start.start())
            if 'href="%s"' % url in s[start.start():end]:
                continue
            at = s.rindex('</article>', start.start(), end) + len('</article>')
            s = (s[:at] + '\n        <article class="card card--link">\n          <h3 class="card__title"><a href="%s">%s</a></h3>\n'
                 '          <p class="card__text">%s</p>\n        </article>' % (url, html.escape(title, quote=False), html.escape(text, quote=False)) + s[at:])
        n['links'] += save(path, old, s)
    for lang, pages in TV_PAGES.items():
        for path in pages:
            s = read(path)
            n['images'] += save(path, s, s.replace('/assets/img/og-card-%s-1200x630.png' % lang, '/assets/img/og-smart-tv-%s-1200x630.png?v=2' % lang))
    print('pages changed:', n)


if __name__ == '__main__':
    main()
