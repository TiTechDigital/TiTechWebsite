# -*- coding: utf-8 -*-
"""The free Excel templates of the article "margin per customer in Excel", Italian and English.

Same calculation as Semaforo, simplified: one row per order. Needs openpyxl; recalculate the files afterwards
(LibreOffice) so that previews show the values. The sample orders are invented and say so.
Run: python tools/build_margin_templates.py"""
import datetime
import os

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'download')
FIRST, ORDERS, CUSTOMERS = 5, 1000, 200
LAST, LASTC = FIRST + ORDERS - 1, FIRST + CUSTOMERS - 1
INK, BLUE, GREY = '101923', '0000FF', '5B6670'
HEAD, FILL, SOFT = PatternFill('solid', fgColor=INK), PatternFill('solid', fgColor='FFF7D6'), PatternFill('solid', fgColor='F1F3F2')
LINE = Border(bottom=Side(style='thin', color='D3D8D5'))
MONEY = '#,##0.00;[Red]-#,##0.00'

# customer index, day, value, cost, lines, delivery paid, real courier, days
SAMPLE = [(0, 1, 60, 48, 2, 0, None, 30), (0, 3, 55, 44, 2, 0, None, 30), (0, 6, 72, 57.6, 3, 0, None, 30), (0, 8, 48, 38.4, 1, 0, None, 30), (0, 10, 65, 52, 2, 0, None, 30),
          (1, 2, 300, 240, 5, 0, None, 30), (1, 16, 340, 272, 6, 0, 11.5, 30), (2, 5, 120, 96, 2, 6, None, 60), (2, 19, 95, 76, 3, 6, None, 60), (3, 12, 410, 377, 4, 0, 24, 90)]

T = {
    'it': dict(file='margine-per-cliente-modello.xlsx', sheets=('Istruzioni', 'Costi', 'Ordini', 'Clienti'), customer='Cliente di esempio %s',
               guide_title='Margine per cliente: quanto resta davvero', guide=[
                   '1. Foglio Costi: cambia i valori nelle celle gialle con i tuoi.',
                   '2. Foglio Ordini: cancella gli ordini di esempio (colonne da A a I) e incolla i tuoi, una riga per ordine. Usa «Incolla valori». Non toccare le colonne da J a N.',
                   "3. Foglio Clienti: nella colonna A metti l'elenco dei clienti, scritto come negli ordini (Dati, Rimuovi duplicati).",
                   '4. Ordina i clienti per la colonna «Resta», dal più basso. In rosso quelli che ti costano più di quanto rendono.',
                   'Gli importi sono in euro, senza IVA. Gli ordini e i clienti già scritti sono inventati.',
                   "Restano fuori affitto, uffici e tasse: il conto serve a decidere su ordini e clienti, non sostituisce il bilancio.",
                   'Capienza: %d ordini e %d clienti. Per averne di più copia l’ultima riga verso il basso.' % (ORDERS, CUSTOMERS)],
               more='Guida completa: https://www.titechdigital.it/blog/margine-per-cliente-excel-modello/', about='Modello gratuito di TiTech Digital, Novara',
               costs_title='I tuoi costi', costs_head=('Costo', 'Valore', 'Unità', 'Dove lo trovi'),
               costs=[("Un'ora di lavoro", 20, "euro l'ora", 'Costo aziendale annuo diviso ore lavorate. Valore di esempio.'), ('Tempo per ogni ordine', 8, 'minuti', 'Si misura su dieci ordini. Valore di esempio.'),
                      ('Tempo per ogni riga', 1.5, 'minuti', 'Come sopra. Valore di esempio.'), ('Corriere medio', 9, 'euro a ordine', 'Totale della fattura diviso spedizioni. Valore di esempio.'),
                      ('Costo del denaro', .08, "l'anno", 'Tasso del fido o dell’anticipo fatture. Valore di esempio.'), ('Giorni di pagamento medi', 30, 'giorni', 'Usati se nella riga non li scrivi. Valore di esempio.')],
               orders_title='Ordini', orders_note='Incolla i tuoi ordini nelle colonne da A a I. Le colonne da J a N si calcolano da sole.',
               orders_head=['Cliente', 'Data', 'N. ordine', 'Valore merce', 'Costo merce', 'Righe', 'Trasporto pagato dal cliente', 'Corriere vero (se lo sai)', 'Giorni di pagamento (se li sai)',
                            'Guadagno merce', 'Lavoro', 'Corriere', 'Attesa soldi', 'Resta'],
               cust_title='Clienti', cust_note="Scrivi i clienti nella colonna A, come negli ordini. L'ordine minimo è quello per non perdere, ai costi medi di quel cliente.",
               cust_head=['Cliente', 'Ordini', 'Vendite', 'Valore medio', 'Guadagno merce', 'Resta', 'Resta %', 'Ordine minimo'], none='non basta'),
    'en': dict(file='customer-margin-template.xlsx', sheets=('Instructions', 'Costs', 'Orders', 'Customers'), customer='Example customer %s',
               guide_title='Margin per customer: what is really left', guide=[
                   '1. Costs sheet: replace the values in the yellow cells with yours.',
                   '2. Orders sheet: delete the example orders (columns A to I) and paste yours, one row per order. Use "Paste values". Leave columns J to N alone.',
                   '3. Customers sheet: put the list of customers in column A, written as in the orders (Data, Remove duplicates).',
                   '4. Sort the customers by the "Left" column, lowest first. In red, the ones who cost more than they bring.',
                   'Amounts are in euros, without VAT. The orders and customers already written are invented.',
                   'Rent, offices and taxes are left out: the sums help you decide on orders and customers, they do not replace your accounts.',
                   'Room for %d orders and %d customers. For more, copy the last row downwards.' % (ORDERS, CUSTOMERS)],
               more='Full guide: https://www.titechdigital.it/en/blog/customer-profitability-excel-template/', about='Free template by TiTech Digital, Novara, Italy',
               costs_title='Your costs', costs_head=('Cost', 'Value', 'Unit', 'Where to find it'),
               costs=[('An hour of work', 20, 'euros an hour', 'Yearly company cost divided by hours worked. Example value.'), ('Time per order', 8, 'minutes', 'Measure it on ten orders. Example value.'),
                      ('Time per line', 1.5, 'minutes', 'As above. Example value.'), ('Average courier', 9, 'euros per order', 'Invoice total divided by shipments. Example value.'),
                      ('Cost of money', .08, 'a year', 'The rate of your overdraft or invoice advance. Example value.'), ('Average days to be paid', 30, 'days', 'Used when the row has none. Example value.')],
               orders_title='Orders', orders_note='Paste your orders into columns A to I. Columns J to N work themselves out.',
               orders_head=['Customer', 'Date', 'Order no.', 'Goods value', 'Goods cost', 'Lines', 'Delivery paid by the customer', 'Real courier (if known)', 'Days to be paid (if known)',
                            'Goods margin', 'Labour', 'Courier', 'Waiting', 'Left'],
               cust_title='Customers', cust_note="Write the customers in column A, as in the orders. The minimum order is the one that breaks even, at that customer's average costs.",
               cust_head=['Customer', 'Orders', 'Sales', 'Average value', 'Goods margin', 'Left', 'Left %', 'Minimum order'], none='not enough'),
}


def font(**k):
    return Font(name='Arial', **{'size': 10, 'color': INK, **k})


def title(ws, text, note):
    ws['A1'], ws['A2'] = text, note
    ws['A1'].font, ws['A2'].font = font(size=16, bold=True), font(color=GREY)
    ws.row_dimensions[1].height = 26
    ws.sheet_view.showGridLines = False


def header(ws, row, names, widths, computed=99):
    for i, (n, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row, i, n)
        c.font, c.fill = font(bold=True, color='FFFFFF'), HEAD if i < computed else PatternFill('solid', fgColor='315CDB')
        c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if i == 1 else 'center')
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 44


def build(t):
    wb = Workbook()
    guide, costs, orders, cust = wb.active, *(wb.create_sheet() for _ in range(3))
    for ws, name in zip((guide, costs, orders, cust), t['sheets']):
        ws.title = name
    K, O = t['sheets'][1], t['sheets'][2]

    title(guide, t['guide_title'], t['about'])
    guide.column_dimensions['A'].width = 105
    for i, line in enumerate(t['guide'] + [t['more']], 4):
        c = guide.cell(i, 1, line)
        c.font, c.alignment = font(size=11), Alignment(wrap_text=True, vertical='top')
        guide.row_dimensions[i].height = 32
    c.hyperlink, c.font = t['more'].split(': ', 1)[1], font(size=11, color='315CDB', underline='single')

    title(costs, t['costs_title'], None)
    header(costs, 3, t['costs_head'], (30, 12, 18, 70))
    costs.row_dimensions[3].height = 24
    for r, row in enumerate(t['costs'], 4):
        for i, v in enumerate(row, 1):
            c = costs.cell(r, i, v)
            c.font, c.border, c.alignment = font(), LINE, Alignment(horizontal='right' if i == 2 else 'left', indent=i > 2)
        costs.cell(r, 2).font, costs.cell(r, 2).fill = font(color=BLUE, bold=True), FILL
        costs.cell(r, 2).number_format = '0.0%' if row[1] == .08 else '#,##0.00' if row[2].startswith('euro') else '0.0'

    title(orders, t['orders_title'], t['orders_note'])
    header(orders, FIRST - 1, t['orders_head'], (26, 12, 12, 13, 13, 8, 16, 15, 16, 13, 11, 11, 11, 12), computed=10)
    for r in range(FIRST, LAST + 1):
        f = {10: 'D{r}-E{r}', 11: "({K}!$B$5+{K}!$B$6*F{r})/60*{K}!$B$4", 12: 'IF(H{r}="",{K}!$B$7,H{r})', 13: 'D{r}*{K}!$B$8*IF(I{r}="",{K}!$B$9,I{r})/365', 14: 'J{r}+G{r}-K{r}-L{r}-M{r}'}
        for col, text in f.items():
            c = orders.cell(r, col, '=IF(D{r}="","",{f})'.format(r=r, f=text.format(r=r, K=K)))
            c.font, c.number_format, c.fill = font(bold=col == 14), MONEY, SOFT
        for col in range(1, 10):
            c = orders.cell(r, col)
            c.font = font(color=BLUE)
            c.alignment = Alignment(horizontal='left' if col < 4 else 'right', indent=col == 3)
            c.number_format = {2: 'dd/mm/yyyy', 6: '0', 9: '0'}.get(col, '#,##0.00' if col > 3 else '@' if col == 3 else 'General')
    for i, (who, day, value, cost, lines, paid, courier, days) in enumerate(SAMPLE):
        for col, v in enumerate((t['customer'] % 'ABCD'[who], datetime.date(2026, 10, day), 'E%03d' % (i + 1), value, cost, lines, paid, courier, days), 1):
            orders.cell(FIRST + i, col).value = v
    orders.freeze_panes = orders.cell(FIRST, 2)

    title(cust, t['cust_title'], t['cust_note'])
    header(cust, FIRST - 1, t['cust_head'], (30, 10, 14, 14, 16, 14, 11, 16), computed=2)
    rng = lambda col: "%s!$%s$%d:$%s$%d" % (O, col, FIRST, col, LAST)
    total = lambda col, r: 'SUMIF(%s,$A%d,%s)' % (rng('A'), r, rng(col))
    for r in range(FIRST, LASTC + 1):
        # what an order costs on average, less the delivery paid, over the margin left once the wait is paid
        minimum = 'IF((E{r}-{m})<=0,"{none}",MAX(0,({k}+{l}-{g})/B{r}/((E{r}-{m})/C{r})))'.format(r=r, m=total('M', r), k=total('K', r), l=total('L', r), g=total('G', r), none=t['none'])
        f = {2: 'COUNTIF(%s,$A%d)' % (rng('A'), r), 3: total('D', r), 4: 'IF(B{r}=0,0,C{r}/B{r})'.format(r=r), 5: total('J', r), 6: total('N', r),
             7: 'IF(C{r}=0,0,F{r}/C{r})'.format(r=r), 8: 'IF(B{r}=0,0,{m})'.format(r=r, m=minimum)}
        cust.cell(r, 1).font = font(color=BLUE)
        for col, text in f.items():
            c = cust.cell(r, col, '=IF($A%d="","",%s)' % (r, text))
            c.font, c.fill, c.number_format = font(bold=col == 6), SOFT, {2: '0', 7: '0.0%;[Red]-0.0%', 8: '#,##0'}.get(col, MONEY)
            c.alignment = Alignment(horizontal='right')
    for i, letter in enumerate('ABCD'):
        cust.cell(FIRST + i, 1).value = t['customer'] % letter
    cust.freeze_panes = cust.cell(FIRST, 2)
    red = PatternFill('solid', bgColor='FBE3E1')
    orders.conditional_formatting.add('N%d:N%d' % (FIRST, LAST), CellIsRule(operator='lessThan', formula=['0'], fill=red))
    cust.conditional_formatting.add('F%d:F%d' % (FIRST, LASTC), CellIsRule(operator='lessThan', formula=['0'], fill=red))
    for ws in (orders, cust):
        ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 'landscape', 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_title_rows = '%d:%d' % (FIRST - 1, FIRST - 1)
    os.makedirs(OUT, exist_ok=True)
    wb.properties.creator, wb.properties.title = 'TiTech Digital', t['guide_title']
    wb.save(os.path.join(OUT, t['file']))
    print('wrote', t['file'])


if __name__ == '__main__':
    for lang in T:
        build(T[lang])
