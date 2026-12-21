# (bank, fy) -> primary document (pages/<name>.json). None = no usable document.
P={}
def add(b,y,d): P[(b,y)]=d
add('diamond',2009,'af_ng-diamon-2009-ar-00')
for y in (2012,): add('wema',y,'wema_2013_n0')
for y,n in {2015:'wema_2015_c0',2016:'wema_2016_c0',2017:'wema_2017_c0',2018:'wema_2018_n0',2019:'wema_2019_n0',2020:'wema_2020_c0',2021:'wema_2021_c0',2022:'wema_2022_c0',2023:'wema_2023_c1',2024:'wema_2024_c0',2025:'wema_2025_c0'}.items(): add('wema',y,n)
add('wema',2013,'wema_2013_n1'); add('wema',2014,'wema_2014_n0')
for y in range(2009,2024): add('unity',y,'af_ng-unityb-%d-ar-00'%y)
for y in range(2016,2026): add('jaiz',y,'af_ng-jaizbank-%d-ar-00'%y)
add('skye',2009,'af_ng-skyeba-2009-ar-00'); add('skye',2010,'af_ng-skyeba-2010-ar-00'); add('skye',2011,'af_ng-skyeba-2011-ar-00')
add('skye',2012,'af_ng-skyeba-2012-ar-00'); add('skye',2013,'af_ng-skyeba-2013-ab-00'); add('skye',2014,'af_ng-skyeba-2014-ar-00'); add('skye',2015,'af_ng-skyeba-2015-ar-00')
for y in (2009,2010,2011): add('ecobankng',y,'af_ng-eti-%d-ar-00'%y)
add('oceanic',2009,'wb_oceanic_2009_accounts'); add('oceanic',2010,'wb_oceanic_2010_accounts')
add('bankphb',2009,'wb_bankphb_abridged_2009')
