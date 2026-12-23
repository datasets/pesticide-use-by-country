# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
from collections import Counter
L=lambda n:list(csv.DictReader(open('data/'+n))); Y=range(1990,2025); T='total_tonnes'; N=lambda s:float(s) if s else None
C=L('countries.csv'); c={(r['country'],int(r['year'])):r for r in C}; R={(r['region'],int(r['year'])):r for r in L('regions.csv')}
US,CN,NL='United States of America','China, mainland','Netherlands (Kingdom of the)'
for p in ('Brazil',US,CN,'Indonesia','Argentina','Viet Nam','Canada','Russian Federation','France',NL,'India','Germany','Paraguay','Spain'): print(p,[(y,float(c[p,y][T]),N(c[p,y]['kg_per_hectare']),c[p,y]['status']) for y in (1990,2010,2011,2013,2022,2023,2024) if (p,y) in c])
b=lambda y:float(c['Brazil',y][T]); print('Brazil 2023/1990 x',round(b(2023)/b(1990),1),'; peak',max((b(y),y) for y in Y),'; over US 2023 x',round(b(2023)/float(c[US,2023][T]),2),'; per hectare 2023, Brazil/US',round(float(c['Brazil',2023]['kg_per_hectare'])/float(c[US,2023]['kg_per_hectare']),2))
one=[r for r in C if r['type']=='country']; print('biggest user by year',[(y,max((float(r[T]),r['country']) for r in one if r['year']==str(y) and r[T])[1]) for y in Y])
print('top 10 in 2023',[(r['country'],float(r[T]),r['kg_per_hectare'],r['status']) for r in sorted((r for r in one if r['year']=='2023' and r[T]),key=lambda r:-float(r[T]))[:11]])
print('US highest, lowest',max((float(c[US,y][T]),y) for y in Y),min((float(c[US,y][T]),y) for y in Y),'; Brazil herbicides, insecticides, fungicides % 2023',[round(100*float(c['Brazil',2023][k])/b(2023)) for k in ('herbicides_tonnes','insecticides_tonnes','fungicides_tonnes')])
print('US by type 2018, 2019',[[c[US,y][k] for k in ('herbicides_tonnes','insecticides_tonnes')] for y in (2018,2019)],'herbicides %',round(100*(float(c[US,2019]['herbicides_tonnes'])/float(c[US,2018]['herbicides_tonnes'])-1)),'; world herbicides rise',float(R['World',2019]['herbicides_tonnes'])-float(R['World',2018]['herbicides_tonnes']),'of which US',float(c[US,2019]['herbicides_tonnes'])-float(c[US,2018]['herbicides_tonnes']))
print('Brazil above Netherlands per hectare',[y for y in Y if float(c['Brazil',y]['kg_per_hectare'])>float(c[NL,y]['kg_per_hectare'])],'; China herbicide share by year',sorted({round(100*float(c[CN,y]['herbicides_tonnes'])/float(c[CN,y][T]),1) for y in Y}))
print('2024 notes',Counter((r['status'],r['note']) for r in one if r['year']=='2024' and r[T]))
print('US herbicides % 2023',round(100*float(c[US,2023]['herbicides_tonnes'])/float(c[US,2023][T])),'; Argentina',round(100*float(c['Argentina',2023]['herbicides_tonnes'])/float(c['Argentina',2023][T])))
print('China peak',max((float(c[CN,y][T]),y) for y in Y),'; 2013-2023 %',round(100*(float(c[CN,2023][T])/float(c[CN,2013][T])-1)),'; falls',[y for y in Y if y>1990 and float(c[CN,y][T])<float(c[CN,y-1][T])])
for y in (1990,2013,2023,2024):
    w=R['World',y]; print('World',y,w[T],w['kg_per_hectare'],{k:(w[k],round(100*float(w[k])/float(w[T]),1)) for k in ('herbicides_tonnes','insecticides_tonnes','fungicides_tonnes','other_tonnes')})
print('world 2024/1990 x',{k:round(float(R['World',2024][k])/float(R['World',1990][k]),2) for k in (T,'herbicides_tonnes','insecticides_tonnes','fungicides_tonnes','other_tonnes')})
print('kg per hectare 1990, 2023',{p:(R[p,1990]['kg_per_hectare'],R[p,2023]['kg_per_hectare']) for p in ('Africa','Americas','Asia','Europe')})
print('regions with no 2023 total:',sorted({p for p,y in R}-{p for p,y in R if y==2023}))
g={y:round(float(R['World',y][T])-sum(float(r[T] or 0) for r in C if r['year']==str(y))) for y in (2017,2018,2023,2024)}; print('world total less all countries',g,'% 2024',round(100*g[2024]/float(R['World',2024][T]),1),'; Australia last',max((y,c['Australia',y][T]) for y in Y if ('Australia',y) in c))
r24=[r for r in one if r['year']=='2024' and r[T]]; sm=[r for r in r24 if r['same_as_year_before']=='yes']
print('2024:',len(r24),'countries',Counter(r['status'] for r in r24),'; same as 2023:',len(sm),'with',round(100*sum(float(r[T]) for r in sm)/float(R['World',2024][T])),'% of world use')
print('India years at 40094',[y for y in Y if float(c['India',y][T])==40094][::14],'; official in 2023',Counter(r['status'] for r in one if r['year']=='2023'),'; countries',len({r['country'] for r in one}))
print('Spain 2010, 2011',c['Spain',2010][T],c['Spain',2011][T],'; Paraguay 2023, 2024',c['Paraguay',2023][T],c['Paraguay',2024][T],'; no US figure for',[y for y in Y if not c[US,y][T]])
E
```

Printed on 23 December 2026:

```
Brazil [(1990, 51120.0, 0.91, 'official'), (2010, 360735.0, 5.85, 'official'), (2011, 408787.0, 6.6, 'estimated'), (2013, 472977.0, 7.57, 'estimated'), (2022, 800652.0, 12.63, 'official'), (2023, 755489.0, 11.89, 'official'), (2024, 755489.0, 11.85, 'estimated')]
United States of America [(1990, 400522.0, 2.13, 'official'), (2010, 374818.0, 2.34, 'imputed'), (2011, 391299.0, 2.46, 'imputed'), (2013, 418674.0, 2.65, 'external'), (2022, 427232.0, 2.76, 'official'), (2023, 429501.0, 2.78, 'official'), (2024, 429501.0, 2.78, 'estimated')]
China, mainland [(1990, 144460.0, 1.1, 'official'), (2010, 331881.0, 2.47, 'official'), (2011, 337318.0, 2.52, 'official'), (2013, 341225.0, 2.58, 'official'), (2022, 224716.0, 1.76, 'official'), (2023, 217997.0, 1.7, 'official'), (2024, 242000.0, 1.88, 'official')]
Indonesia [(1990, 113121.0, 3.54, 'estimated'), (2010, 313639.0, 8.07, 'estimated'), (2011, 206062.0, 5.17, 'estimated'), (2013, 314990.0, 7.81, 'estimated'), (2022, 294670.0, 6.71, 'estimated'), (2023, 294935.0, 6.75, 'estimated'), (2024, 295413.0, 6.74, 'estimated')]
Argentina [(1990, 26156.0, 0.95, 'imputed'), (2010, 235739.0, 6.04, 'estimated'), (2011, 220610.0, 5.56, 'estimated'), (2013, 212007.0, 5.24, 'imputed'), (2022, 262507.0, 5.44, 'official'), (2023, 262507.0, 5.44, 'estimated'), (2024, 262507.0, 5.36, 'estimated')]
Viet Nam [(1990, 20912.0, 3.28, 'imputed'), (2010, 57105.0, 5.64, 'estimated'), (2011, 68309.0, 6.75, 'estimated'), (2013, 83390.0, 8.17, 'estimated'), (2022, 161908.0, 13.87, 'estimated'), (2023, 161908.0, 13.9, 'estimated'), (2024, 161908.0, 13.9, 'estimated')]
Canada [(1990, 29568.0, 0.71, 'official'), (2010, 61050.0, 1.61, 'official'), (2011, 62107.0, 1.66, 'official'), (2013, 81660.0, 2.15, 'official'), (2022, 95645.0, 2.48, 'official'), (2023, 102005.0, 2.66, 'official'), (2024, 102005.0, 2.67, 'estimated')]
Russian Federation [(2010, 44305.0, 0.36, 'imputed'), (2011, 45716.0, 0.37, 'imputed'), (2013, 48538.0, 0.39, 'imputed'), (2022, 97018.0, 0.79, 'estimated'), (2023, 97018.0, 0.78, 'estimated'), (2024, 97018.0, 0.78, 'estimated')]
France [(1990, 97701.0, 5.14, 'official'), (2010, 61903.0, 3.21, 'official'), (2011, 61262.0, 3.18, 'external'), (2013, 66757.0, 3.46, 'external'), (2022, 67828.0, 3.77, 'official'), (2023, 64683.0, 3.6, 'official'), (2024, 69831.0, 3.9, 'estimated')]
Netherlands (Kingdom of the) [(1990, 9729.0, 10.17, 'official'), (2010, 9586.0, 9.05, 'official'), (2011, 10914.0, 10.47, 'external'), (2013, 10686.0, 9.94, 'external'), (2022, 8732.0, 8.38, 'official'), (2023, 7263.0, 6.95, 'official'), (2024, 7793.0, 7.51, 'estimated')]
India [(1990, 75000.0, 0.44, 'official'), (2010, 40094.0, 0.24, 'official'), (2011, 40094.0, 0.24, 'imputed'), (2013, 40094.0, 0.24, 'imputed'), (2022, 40094.0, 0.24, 'estimated'), (2023, 40094.0, 0.24, 'estimated'), (2024, 40094.0, 0.24, 'estimated')]
Germany [(1990, 31289.0, 2.52, 'official'), (2010, 40832.0, 3.39, 'official'), (2011, 43856.0, 3.63, 'external'), (2013, 43525.0, 3.6, 'external'), (2022, 48169.0, 4.06, 'official'), (2023, 40494.0, 3.41, 'official'), (2024, 45174.0, 3.81, 'estimated')]
Paraguay [(1990, 3380.0, 1.53, 'imputed'), (2010, 21113.0, 5.34, 'imputed'), (2011, 22283.0, 5.55, 'imputed'), (2013, 24667.0, 5.97, 'official'), (2022, 16804.0, 3.62, 'estimated'), (2023, 18476.0, 3.98, 'estimated'), (2024, 95596.0, 20.59, 'official')]
Spain [(1990, 39562.0, 1.96, 'official'), (2010, 39043.0, 2.27, 'official'), (2011, 73112.0, 4.3, 'external'), (2013, 71448.0, 4.17, 'external'), (2022, 56353.0, 3.36, 'official'), (2023, 52907.0, 3.19, 'official'), (2024, 59858.0, 3.63, 'estimated')]
Brazil 2023/1990 x 14.8 ; peak (800652.0, 2022) ; over US 2023 x 1.76 ; per hectare 2023, Brazil/US 4.28
biggest user by year [(1990, 'United States of America'), (1991, 'United States of America'), (1992, 'United States of America'), (1993, 'United States of America'), (1994, 'United States of America'), (1995, 'United States of America'), (1996, 'United States of America'), (1997, 'United States of America'), (1998, 'United States of America'), (1999, 'United States of America'), (2000, 'United States of America'), (2001, 'United States of America'), (2002, 'United States of America'), (2003, 'United States of America'), (2004, 'United States of America'), (2005, 'United States of America'), (2006, 'United States of America'), (2007, 'United States of America'), (2008, 'United States of America'), (2009, 'United States of America'), (2010, 'United States of America'), (2011, 'Brazil'), (2012, 'Brazil'), (2013, 'Brazil'), (2014, 'Brazil'), (2015, 'Brazil'), (2016, 'Brazil'), (2017, 'Brazil'), (2018, 'Brazil'), (2019, 'Brazil'), (2020, 'Brazil'), (2021, 'Brazil'), (2022, 'Brazil'), (2023, 'Brazil'), (2024, 'Brazil')]
top 10 in 2023 [('Brazil', 755489.0, '11.89', 'official'), ('United States of America', 429501.0, '2.78', 'official'), ('Indonesia', 294935.0, '6.75', 'estimated'), ('Argentina', 262507.0, '5.44', 'estimated'), ('China, mainland', 217997.0, '1.7', 'official'), ('Viet Nam', 161908.0, '13.9', 'estimated'), ('Canada', 102005.0, '2.66', 'official'), ('Russian Federation', 97018.0, '0.78', 'estimated'), ('France', 64683.0, '3.6', 'official'), ('Türkiye', 57576.0, '2.4', 'official'), ('Spain', 52907.0, '3.19', 'official')]
US highest, lowest (457385.0, 2018) (358338.0, 2009) ; Brazil herbicides, insecticides, fungicides % 2023 [57, 19, 22]
US by type 2018, 2019 [['286947', '73772'], ['382485', '7796']] herbicides % 33 ; world herbicides rise 178090.0 of which US 95538.0
Brazil above Netherlands per hectare [2019, 2020, 2021, 2022, 2023, 2024] ; China herbicide share by year [41.5]
2024 notes Counter({('estimated', ''): 77, ('estimated', 'Estimated using net trade'): 72, ('estimated', 'Taken from Eurostat sales database'): 32, ('official', ''): 22, ('estimated', 'Estimated using FAO conversion factors'): 2, ('estimated', 'Estimated using pesticides per value of agricultural production'): 2, ('official', 'Taken from Eurostat sales database'): 1})
US herbicides % 2023 86 ; Argentina 95
China peak (341225.0, 2013) ; 2013-2023 % -36 ; falls [2000, 2001, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]
World 1990 1807464 1.23 {'herbicides_tonnes': ('694940', 38.4), 'insecticides_tonnes': ('480888', 26.6), 'fungicides_tonnes': ('453173', 25.1), 'other_tonnes': ('178463', 9.9)}
World 2013 3267624 2.14 {'herbicides_tonnes': ('1590259', 48.7), 'insecticides_tonnes': ('781040', 23.9), 'fungicides_tonnes': ('683128', 20.9), 'other_tonnes': ('213195', 6.5)}
World 2023 3725946 2.38 {'herbicides_tonnes': ('1947515', 52.3), 'insecticides_tonnes': ('776309', 20.8), 'fungicides_tonnes': ('826060', 22.2), 'other_tonnes': ('176061', 4.7)}
World 2024 3918094 2.49 {'herbicides_tonnes': ('2033987', 51.9), 'insecticides_tonnes': ('803163', 20.5), 'fungicides_tonnes': ('890758', 22.7), 'other_tonnes': ('190186', 4.9)}
world 2024/1990 x {'total_tonnes': 2.17, 'herbicides_tonnes': 2.93, 'insecticides_tonnes': 1.67, 'fungicides_tonnes': 1.97, 'other_tonnes': 1.07}
kg per hectare 1990, 2023 {'Africa': ('0.36', '0.81'), 'Americas': ('1.61', '4.76'), 'Asia': ('1.18', '1.86'), 'Europe': ('1.37', '1.55')}
regions with no 2023 total: ['Australia and New Zealand', 'Oceania']
world total less all countries {2017: 869, 2018: 93088, 2023: 197572, 2024: 233937} % 2024 6.0 ; Australia last (2017, '59634')
2024: 208 countries Counter({'estimated': 185, 'official': 23}) ; same as 2023: 92 with 54 % of world use
India years at 40094 [2010, 2024] ; official in 2023 Counter({'estimated': 149, 'official': 59, 'missing': 1}) ; countries 210
Spain 2010, 2011 39043 73112 ; Paraguay 2023, 2024 18476 95596 ; no US figure for []
```

Not from the data:
- From FAO's country notes of July 2026, https://files-faostat.fao.org/production/RP/RP_e_Country_Notes.pdf : Brazil's figures are sales for farming; Argentina's are imports; US figures for 2019 to 2023 were calculated by FAO from application rates for soybeans, corn, rice, potatoes, wheat, vegetables, barley, oats, peanuts and fruit; Spain switched from use to sales in 2011; Australia's series stops at 2017 because new data "suggest that total pesticide use that may be 3 to 4 times larger". They also say that FAO cut its China figures by 85% in its 2022 update, and scaled earlier years from China's National Bureau of Statistics.
- China 2024: 242,000 tonnes, "maintaining a downward trend for an eighth consecutive year", https://en.people.cn/n3/2025/0719/c90000-20342415.html . That FAO changed source for 2024 is our reading, not something FAO says.
- Australia as the main part of the unallocated tonnes is also our reading. FAO's 2025 brief had Australia at 182,000 tonnes for 2023 (quoted in https://www.gov.br/agricultura/pt-br/assuntos/relacoes-internacionais/adidos-agricolas/italia-fao/FAODADOSDAFAOSOBREOUSOEOCOMRCIODEPESTICIDAS.pdf ); FAO also stopped publishing totals for Oceania and for Australia and New Zealand after 2017.
- India: 67,221 tonnes in 2024-25, Directorate of Plant Protection, Quarantine and Storage, as reported by Down To Earth. The directorate's own site refuses scripts.
- Brazil: "about 30% of Brazil's cropland is subject to some form of double cropping", ICCT report, January 2022. That double-cropped land counts once: World Bank note on FAO's arable land, https://api.worldbank.org/v2/indicator/AG.LND.ARBL.ZS?format=json .
- China's agriculture ministry: 248,000 tonnes in 2021, 16.8% less than in 2015, https://www.ndrc.gov.cn/fggz/jjmy/zyspqk/202212/t20221227_1344041_ext.html . FAO has 233,877 for 2021 and 336,563 for 2015, a fall of 31%.
- FAO's country notes also say that figures for Belgium, Ireland and Switzerland include non-agricultural or private use, and give the 85% cut to China's figures as part of the 2022 update.
