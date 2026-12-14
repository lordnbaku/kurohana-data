
import json, csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
recs=json.load(open('/workspace/kurohana-data/records.json'))
base='/workspace/thesis-papers/data/'
# original No mapping and 2024 thesis values
bd2=list(csv.DictReader(open(base+'sheets/Bank_Data2__Table_1.csv')))
bd2_cols=list(bd2[0].keys())
nomap={}; thesis2024={}
for r in bd2:
    nm=r['Bank Name'].strip()
    if r['Year'].startswith('2024'): nomap[nm]=r['No']; thesis2024[nm]=r
panel=list(csv.DictReader(open(base+'panel.csv')))
banks=["Zenith Bank Plc","Guaranty Trust Bank","Access Bank Plc","United Bank for Africa","First Bank of Nigeria","Fidelity Bank Plc","Stanbic IBTC Bank","First City Monument Bank","Union Bank of Nigeria","Sterling Bank"]
periods=[("2024",2024,"FY2024 (audited)"),("2025",2025,"FY2025 (audited unless noted)"),("2026 (9M interim)",2026,"9M 2026 interim, 30 Sep 2026, unaudited")]
def get(b,y,v):
    for r in recs:
        if r['bank']==b and r['year']==y and r['variable']==v and r['value'] is not None: return r
    return None
varmap={'NPLR':'NPLR','NPLV':'NPLV','TLV':'TLV','MC':'MC','SP':'SP','SOUT':'SOUT','TCAR':'TCAR','T1C':'T1C','PENT':'PENT','GDPPC':'GDPPC','LnGDPPC':'LnGDPPC'}
constructed=['CGDI','DI','TRISK','PIND','CSAT','DADOP','OPEFF','BPSCORE','COMID','REGSCORE','AMSCORE','RIKMSC','OPSCORE']
wb=Workbook()
hdr=Font(bold=True,color='FFFFFF'); fill=PatternFill('solid',fgColor='1F3864')
stfill={'verified twice':'C6EFCE','single source':'FFF2CC','interim':'DDEBF7','missing':'F8CBAD'}
def style(ws,widths=None):
    for c in ws[1]: c.font=hdr; c.fill=fill; c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'
    for i,col in enumerate(ws.columns,1):
        ws.column_dimensions[get_column_letter(i)].width=(widths or {}).get(i,14)
# Data sheet (Bank_Data2 layout + extras)
ws=wb.active; ws.title='Data'
extra=['Period','CIR','OPEFF_CIR (100x(1-CIR))','Cells verified twice','Cells single source','Cells interim','Entity basis note']
ws.append(bd2_cols+extra)
for b in banks:
    for y,yn,plabel in periods:
        row=[]
        for c in bd2_cols:
            if c=='No': row.append(int(float(nomap[b])) if nomap.get(b) else None); continue
            if c=='Bank Name': row.append(b); continue
            if c=='Year': row.append(yn); continue
            if c in varmap:
                r=get(b,y,varmap[c]); row.append(r['value'] if r else None); continue
            row.append(None)
        cir=get(b,y,'CIR'); op=get(b,y,'OPEFF_CIR')
        rs=[r for r in recs if r['bank']==b and r['year']==y and r['variable']!='OPEFF_CIR' and r['value'] is not None]
        ent={'Access Bank Plc':'Access Holdings Plc group (listed holdco)','Guaranty Trust Bank':'GTCO Plc group','First Bank of Nigeria':'First HoldCo Plc group (FBN Holdings in 2024)','Stanbic IBTC Bank':'Stanbic IBTC Holdings group','First City Monument Bank':'FCMB Group (NPL 9M26 & CAR: bank subsidiary)','Sterling Bank':'Sterling Financial Holdings group','Union Bank of Nigeria':'Delisted; merged into Titan Trust Bank Sep 2025 - no data'}.get(b,'Listed bank, group figures')
        row+= [plabel, cir['value'] if cir else None, op['value'] if op else None, sum(r['status']=='verified twice' for r in rs), sum(r['status']=='single source' for r in rs), sum(r['status']=='interim' for r in rs), ent]
        ws.append(row)
style(ws,{2:24,len(bd2_cols)+1:30,len(bd2_cols)+7:40})
# Data_panel (panel.csv layout)
wp=wb.create_sheet('Data_panel')
pcols=list(panel[0].keys())
wp.append(pcols+['period','OPEFF_CIR (not comparable to OPEFF)','CIR'])
for b in banks:
    for y,yn,plabel in periods:
        row=[]
        for c in pcols:
            if c=='bank': row.append(b)
            elif c=='year': row.append(yn)
            elif c=='LnGDPPC': r=get(b,y,'LnGDPPC'); row.append(r['value'] if r else None)
            elif c in ('NPLR','TCAR','MC'): r=get(b,y,c); row.append(r['value'] if r else None)
            else: row.append(None)
        op=get(b,y,'OPEFF_CIR'); cir=get(b,y,'CIR')
        wp.append(row+[plabel, op['value'] if op else None, cir['value'] if cir else None])
style(wp,{1:24})
# Sources
wsrc=wb.create_sheet('Sources')
scols=['bank','year','variable','value','unit','verification status','figure as printed','document','source URL','page/table','note']
wsrc.append(scols)
order={b:i for i,b in enumerate(banks)}
for r in sorted(recs,key=lambda r:(order.get(r['bank'],99),r['year'],r['variable'])):
    wsrc.append([r['bank'],r['year'],r['variable'],r['value'],r['unit'],r['status'],r['printed'],r['document'],r['url'],r['page'],r['note']])
    c=wsrc.cell(row=wsrc.max_row,column=6); c.fill=PatternFill('solid',fgColor=stfill.get(r['status'],'FFFFFF'))
style(wsrc,{1:22,2:16,7:50,8:45,9:50,10:18,11:70})
# Thesis 2024 vs sourced
wc=wb.create_sheet('Check_2024_vs_thesis')
wc.append(['bank','variable','thesis panel 2024 value','sourced 2024 value','difference','status of sourced value','source document','page'])
cmp={'NPLR':'NPLR','NPLV':'NPLV','TLV':'TLV','MC':'MC','SP':'SP','SOUT':'SOUT','TCAR':'TCAR','T1C':'T1C','PENT':'PENT','GDPPC':'GDPPC','LnGDPPC':'LnGDPPC'}
for b in banks:
    t=thesis2024.get(b) or thesis2024.get(b+' ')
    if not t:
        for k in thesis2024:
            if k.strip()==b: t=thesis2024[k]
    for col,v in cmp.items():
        r=get(b,'2024',v); tv=t.get(col) if t else None
        try: tvf=float(tv)
        except: tvf=None
        wc.append([b,v,tvf, r['value'] if r else None, (round(r['value']-tvf,4) if (r and tvf is not None) else None), r['status'] if r else 'missing', r['document'] if r else '', r['page'] if r else ''])
style(wc,{1:24,7:45})
# Combined
wcb=wb.create_sheet('Combined_panel')
wcb.append(pcols+['row_source','period'])
for p in panel: wcb.append([p[c] if c in ('bank',) else (float(p[c]) if p[c] not in ('',None) else None) for c in pcols]+['thesis panel.csv','FY'])
for b in banks:
    for y,yn,plabel in periods[1:]:
        row=[]
        for c in pcols:
            if c=='bank': row.append(b)
            elif c=='year': row.append(yn)
            elif c=='LnGDPPC': r=get(b,y,'LnGDPPC'); row.append(r['value'] if r else None)
            elif c in ('NPLR','TCAR','MC'): r=get(b,y,c); row.append(r['value'] if r else None)
            else: row.append(None)
        wcb.append(row+['sourced 2024-2026 workbook (see Sources)',plabel])
style(wcb,{1:24,len(pcols)+1:36,len(pcols)+2:34})
# Notes
wn=wb.create_sheet('Notes',1)
notes=open('/workspace/kurohana-data/notes.txt').read().split('\n')
wn.append(['Notes'])
for line in notes: wn.append([line])
wn.column_dimensions['A'].width=160
for row in wn.iter_rows(min_row=2):
    row[0].alignment=Alignment(wrap_text=True,vertical='top')
wn['A1'].font=hdr; wn['A1'].fill=fill
wb.save('/workspace/kurohana-data/bank_panel_2024_2026.xlsx')
print('saved')
