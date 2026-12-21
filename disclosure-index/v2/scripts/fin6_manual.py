M={}
def add(bank,d):
    for y,v in d.items(): M[(bank,str(y))]=v
add('zenith',{2014:(8,48000000),2015:(9,60100000),2016:(3,16000000),2017:(0,0),2018:(3,10000000),2019:(4,21000000),2020:(1,11400000),2021:(1,4000000),2022:(0,0),2023:(4,21000000),2024:(10,15427669153),2025:(8,1951597661)})
M_=lambda v:int(round(v*1e6))
add('uba',{2009:(0,0),2010:(0,0),2011:(1,6000000),2012:(3,6650000),2013:(4,43700000),2014:(1,290000),2015:(8,2969000000),2016:(6,87640000),2018:(4,30000000),2019:(4,69000000),2020:(4,636000000),2021:(5,376500000),2022:(0,0),2023:(0,0),2024:(4,150000000),2025:(3,172000000)})
add('uba',{2017:(8,75000000)})
add('gtco',{2009:(0,0),2010:(0,0),2011:(0,0),2012:(4,45575000),2013:(0,0),2014:(3,24000000),2015:(3,6050000),2016:(4,62050000),2017:(9,18075000),2018:(4,24000000)})
add('gtco',{2019:(5,84000000),2020:(3,273000000),2021:(6,802250000),2022:(8,4192974510),2023:(7,59942327),2024:(10,1652293000),2025:(2,42961332)})
add('access',{2010:(1,94000000),2011:(0,0),2012:(4,7000000),2013:(8,19300000),2014:(6,184000000),2015:(9,408930000),2016:(6,49475000)})
add('access',{2017:(7,78000000),2018:(6,20000000),2019:(5,22410000),2020:(7,464230000),2021:(6,87900000)})
add('access',{2022:(4,604000000),2023:(9,81600000),2024:(9,1205100000),2025:(11,1818000000)})
add('first',{2012:(1,2100000),2013:(0,0),2014:(0,0),2015:(None,None),2016:(17,102278000),2017:(8,16867000),2018:(11,28650000),2019:(11,62120000)})
NOTES={('first','2012'):'Company-level note only (N2.1m SEC penalty, 1 penalty).',('first','2013'):'Statement covers the Company only ("No penalty was paid by the Company"); group scope not stated; recorded 0.',('first','2014'):'Statement covers the Company only; group scope not stated; recorded 0.',('first','2015'):'Company note says no penalty; the Group report says FBN subsidiaries (First Bank, FBN Capital) were fined but gives no amounts; penalty fields left blank.',('first','2016'):'Group-wide list across Holdings, First Bank, FBN Merchant Bank and FBN Capital; includes non-CBN (SEC, NSE) penalties.',('first','2017'):'Group-wide list incl. CAC and non-CBN penalties.',('first','2018'):'Group-wide list incl. SEC, NSE, FRC penalties.',('first','2019'):'Group-wide list (2-column OCR layout re-assembled by hand).'}
add('first',{2020:(9,224900000),2021:(19,617700000)})
NOTES.update({('first','2020'):'Group-wide list incl. FRC penalties.',('first','2021'):'Group-wide list incl. NGX and SEC penalties.'})
add('first',{2022:(5,25980000),2023:(5,22300000),2024:(7,42000000),2025:(5,345700000)})
NOTES.update({('first','2022'):'Group-wide list: First Bank, FBN Holdings (NGX, SEC), FBNQuest Merchant Bank (FMDQ).',('first','2023'):'Group list of CBN penalties (First Bank, FBNQuest Merchant Bank).',('first','2024'):'Bank CBN penalties (6, N33.9m) plus the HoldCo NGX penalty (N8.1m) on the next page.',('first','2025'):'Bank CBN penalties (4, N344m) plus the HoldCo NGX penalty (N1.7m).'})
add('fidelity',{2014:(3,6000000),2018:None} if False else {2014:(3,6000000),2020:(5,446900000),2022:(3,100714000),2023:(4,42961000),2024:(4,71284000),2025:(9,345700000)})
add('fidelity',{2011:(0,0),2013:(4,81561000),2015:(8,44500000),2016:(10,175325000),2017:(12,75972000)})
add('fidelity',{2018:(3,13099000),2019:(4,8000000),2021:(5,85336000)})
add('fidelity',{2009:(1,2000000)})
NOTES.update({('fidelity','2018'):'Only the 2018 column (CBN N2m, FRCN N10m, CAC N1.099m) counted; the table printed OCR total 13,009 vs component sum 13,099.',('fidelity','2019'):'2019 table: 4 penalties of N2m each (the next table is the 2018 comparative).',('fidelity','2021'):'2021 schedule (the 2020 comparative sits alongside).'})
add('stanbic',{2009:(5,10000000),2015:(8,20275000),2016:(10,56300000)})
NOTES.update({('stanbic','2009'):'Bank-level list of 5 CBN fines of N2m each.',('stanbic','2015'):'Group note (CBN + NSE); 8 listed penalties.',('stanbic','2016'):'Group note (CBN + SEC); 10 listed penalties; amount is the stated total N56.3m (listed items sum to N56.025m).'})
add('stanbic',{2017:(None,41000000),2018:(10,1901952847)})
NOTES.update({('stanbic','2017'):'Group note (CBN, SEC, NSE, PenCom); amount is the N41m total given as the 2017 comparative in the FY2018 note; item count not reliably recoverable from the two-column OCR, left blank.',('stanbic','2018'):'Group note (CBN, NOTAP); 10 listed items incl. N1,885,852,847 MTN CCI penalty; amount = sum of items (stated total N1.9bn).'})
add('stanbic',{2019:(None,102000000),2020:(None,277000000),2021:(None,435000000),2022:(None,159000000),2023:(None,125020000),2024:(None,593000000),2025:(None,119000000)})
for y in range(2019,2026): NOTES[('stanbic',str(y))]='Group note (CBN, SEC, PenCom, NAICOM, NGX, CAC etc.); amount is the total stated in the note; item count not reliably recoverable from the multi-column OCR, left blank.'
add('fcmb',{2013:(2,6110000),2014:(3,6000000),2015:(13,180060000),2016:(23,88760000),2017:(11,28260000),2018:(12,36870000),2019:(13,183360000),2020:(11,183370000),2021:(10,723310000),2022:(3,70300000),2023:(8,145100000),2024:(10,136650000),2025:(7,490190000)})
for y in range(2013,2026): NOTES[('fcmb',str(y))]='Group note: banking subsidiary plus other group entities; count = sum of the "number of times" column (each occurrence counted), amount = the total stated in the note (or summed from the table).'
NOTES[('fcmb','2015')]='Group note; count parsed from the table (13 occurrences) but parsed amounts (N177.1m) differ from the N180.06m given as the 2015 comparative in FY2016; approximate.'
NOTES[('fcmb','2024')]='Count approximate (10 rows; OCR garbled the last rows); amount is the stated total.'
add('union',{2009:(0,0),2010:(0,0),2020:(1,10000000),2021:(4,207000000),2022:(2,20000000)})
add('union',{2011:(2,None),2012:(2,None),2015:(8,46280000),2016:(10,27720000)})
NOTES[('union','2011')]='Two contraventions listed; amounts garbled in OCR (approx N2.16m and N4.50m) so amount left blank.'
NOTES[('union','2012')]='Two contraventions listed; penalty amounts unreadable in OCR so amount left blank.'
NOTES[('union','2009')]='Auditor statement only: no contravention brought to their attention.'
add('union',{2017:(5,12040000),2018:(6,12000000),2019:(7,124250000)})
add('union',{2013:(None,None),2014:(None,9000000)})
NOTES[('union','2013')]='Contravention list present (note 49) but OCR unreadable; count and amount left blank.'
NOTES[('union','2014')]='Contravention list present (note 47) but OCR unreadable; amount N9m taken from the 2014 comparative in the FY2015 note; count left blank.'
add('sterling',{2009:(4,8000000),2010:(1,2000000),2011:(0,0),2012:(4,6025000),2013:(5,52974000),2023:(2,28750000)})
add('sterling',{2015:(5,13000000),2016:(3,8025000),2017:(3,8030000)})
add('sterling',{2014:(2,51500000),2018:(10,15330000),2019:(2,4000000),2020:(2,34000000),2021:(0,0)})
NOTES[('sterling','2019')]='FY2019 table is a two-column (2019/2018) layout garbled by OCR; 2019 values (2 items, N4.0m) are taken from the 2019 comparative column in the FY2020 note; approximate.'
NOTES[('sterling','2020')]='Two-column (2020/2019) layout; 2020 column = N34.0m (e-Form M N30m + prior-clearance N4m).'
NOTES[('sterling','2017')]='Count is the number of circular rows (3; row (i)-(iii) sub-breaches counted as one); amount is the stated total.'
add('sterling',{2022:(9,218000000),2024:(4,377000000)})
add('diamond',{2010:(0,0),2011:(0,0),2013:(4,7995489),2014:(4,8000000),2016:(6,31000000),2017:(8,30025000)})
add('diamond',{2012:(2,2764829),2015:(11,76000000),2018:(13,274830567)})
add('sterling',{2025:(0,0),2022:(9,218000000)})
