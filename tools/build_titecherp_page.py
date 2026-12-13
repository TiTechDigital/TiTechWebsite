"""TiTechERP product page on the main site: /stokka/titecherp/ (Italian). Facts come from erp-site/index.html (status table).
Run: python tools/build_titecherp_page.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stokka_page import build, checks, prose, section, table  # noqa: E402

ERP = 'https://erp.titechdigital.it/'
PAGE = {
    'slug': 'titecherp', 'software': True,
    'title': 'TiTechERP: il gestionale di TiTech Digital, online con demo',
    'description': "TiTechERP è il gestionale sviluppato a Novara, disponibile oggi con demo online: contabilità, vendite, acquisti, magazzino, produzione e collegamento con Stokka WMS. Con lo stato reale di ogni funzione.",
    'h1': 'TiTechERP: il gestionale di TiTech Digital', 'eyebrow': 'TiTechERP · Disponibile oggi',
    'lead': "TiTechERP è il nostro gestionale: è online su erp.titechdigital.it, con una demo da provare, e nasce già collegato a Stokka WMS. Qui sotto trovi cosa è pronto oggi e cosa no, scritto senza giri di parole.",
    'sections': [
        section('oggi', 'Disponibile oggi', checks([
            ("Online, con demo", 'Puoi provarlo su <a href="%s">erp.titechdigital.it</a> o chiederci una demo guidata.' % ERP),
            ("Contabilità, vendite, acquisti, magazzino", "Il cuore del gestionale, in uso e provato."),
            ("Produzione, lotti, seriali, qualità", "Distinte base, ordini di lavoro, tracciabilità."),
            ("Collegato a Stokka WMS", "Articoli, giacenze, ordini, bozze di DDT e resi, con Stokka Connection."),
            ("Modalità semplice e risposte in parole semplici", "Le azioni di ogni giorno in una schermata; cosa devo pagare, cosa mi devono, cosa è in ritardo."),
            ("Avvio e importazione da Excel", "Lista di controllo e prova a vuoto prima di scrivere dati veri."),
        ]), lead="Quello che funziona oggi."),
        section('stato', 'Lo stato reale delle altre funzioni', table("Le scriviamo come stanno.",
            ['Funzione', 'Stato'],
            [('Fattura elettronica e invio SdI', 'In prova: file FatturaPA 1.2.2 validato, invio provato solo in sandbox'),
             ('Collegamento bancario', 'In prova: movimenti in sola lettura, oggi con banca simulata'),
             ('Ritenute, cassa, F24, Intrastat', 'Da verificare: calcoli indicativi da confermare col commercialista'),
             ('Negozio online e gateway di pagamento', 'In sviluppo: scritti e testati, non ancora collaudati dal vivo')]),
            lead="Se ti servono queste funzioni, parliamone prima: ti diciamo cosa è pronto e cosa no."),
        section('chi', 'Per chi è', prose(
            "<p>Per aziende italiane che vogliono un gestionale con piano dei conti italiano e un magazzino collegato, e che accettano di partire da ciò che è già pronto. Se hai già un gestionale, Stokka WMS si collega anche ad altri sistemi con API e webhook: vedi <a href=\"/stokka/stokka-connection/\">Stokka Connection</a>.</p>"),
            lead="Una scelta chiara."),
    ],
    'faq': [
        ("TiTechERP è già disponibile?", 'Sì. È online su <a href="%s">erp.titechdigital.it</a> con una demo da provare. Alcune funzioni sono ancora in prova o in sviluppo: lo stato di ciascuna è scritto sulla pagina del prodotto.' % ERP),
        ("Emette fattura elettronica?", "Genera il file FatturaPA 1.2.2 validato; l'invio al Sistema di Interscambio è provato solo in ambiente sandbox. Prima di usarlo in produzione lo verifichiamo con te e con il tuo commercialista."),
        ("Serve per usare Stokka WMS?", "No. Stokka funziona da solo e si collega anche ad altri gestionali."),
        ("Quanto costa?", "Dipende da utenti e moduli. Ti rispondiamo per iscritto, senza impegno."),
    ],
    'related': [('/stokka/stokka-connection/', 'Stokka Connection', 'Il collegamento tra Stokka e TiTechERP.'),
                ('/stokka/', 'Stokka WMS', 'Il software di magazzino.'),
                ('/contatti/', 'Contatti', 'Prenota una demo.')],
}
if __name__ == '__main__':
    build(PAGE)
