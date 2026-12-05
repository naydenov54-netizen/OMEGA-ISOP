# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 45: EDGE-AVOIDING PATH AND SINGLE-EDGE CUT CERTIFICATES FOR DELETION

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обект:** exact detection of reachability loss after deletion of one edge in a fixed condensation DAG.
**Зависимости:** AUDIT 40, AUDIT 41, AUDIT 42, AUDIT 43, AUDIT 44.
**Цел:** да се провери дали алтернативните пътища и сертификатите за задължително ребро могат да заменят пълното сканиране на candidate rectangle.
**Governance:** Frozen Core, Volume V, Theorem Registry, F.5 administrative closure record 010 и frontier recurrence остават непроменени.

---

## 0. Въпрос и предварителен резултат

Нека G=(V,E) е краен DAG, e=(u,v) IN E и G_e=G-e.

AUDIT 43 дефинира:

C_e(G)=Anc_G(u) × Desc_G(v)

R_e^-(G)=C_e(G) \ Reach_G_e.

Търсим точни сертификати, чрез които за candidate pair (a,b) да установим дали:
- a Reach_G_e b остава вярно;
- или a NOT Reach_G_e b, т.е. отношението е загубено.

Получават се два точни сертификатни типа:

1. PATH CERTIFICATE: конкретен път от a до b в G_e. Той доказва запазена достижимост.
2. SINGLE-EDGE CUT CERTIFICATE: множество X с a IN X, b NOT IN X и δ_G^+(X)={e}. То доказва, че всеки стар път от a до b е използвал e и след deletion няма път.

Доказва се soundness и completeness на тези сертификати за всяка pair в candidate rectangle.

Това затваря сертификатната логика за единично deletion. Не затваря discovery проблема: намирането на сертификат за всяка необходима pair без обхождане на candidate rectangle остава нерешено.

## 1. Модел и означения

G=(V,E) е фиксиран краен DAG.
e=(u,v) IN E.
G_e=(V,E\{e}) е DAG със същия vertex set.

Reach_H е рефлексивната достижимост в DAG H.

Anc_G(u)={a IN V : a Reach_G u}.
Desc_G(v)={b IN V : v Reach_G b}.

C_e(G)=Anc_G(u) × Desc_G(v).

За всяка (a,b) IN C_e(G) има стар път от a до b, който използва e:

a ->* u -> v ->* b.

Следователно всяка candidate pair е достижима в G. След deletion тя е или запазена, или загубена.

За X SUBSET V дефинираме изходящата граница:

δ_H^+(X)={(p,q) IN E(H) : p IN X AND q NOT IN X}.

Това е множество от ребра, не множество от върхове.

## 2. Сертификат за запазена достижимост

За (a,b) IN C_e(G) PATH CERTIFICATE е крайна последователност:

π=(a=z_0,z_1,...,z_k=b)

такава, че:

(z_{i-1},z_i) IN E\{e}
за всяко i=1,...,k.

При a=b е допустим нулев път, макар че за DAG candidate rectangle при посоченото deletion условие диагонална pair не възниква.

### Теорема 1: soundness на PATH CERTIFICATE

Ако съществува валиден PATH CERTIFICATE π за (a,b), тогава:

a Reach_G_e b.

Доказателство: всички последователни ребра на π принадлежат на G_e. Следователно π е път в G_e. □

Проверката на сертификата изисква проверка на endpoints и на всяко ребро в последователността. При точен edge-membership индекс това е O(|π|) проверки; цената на индекса се отчита отделно.

## 3. Сертификат за загубена достижимост

За (a,b) IN C_e(G) SINGLE-EDGE CUT CERTIFICATE е множество X SUBSET V, за което:

a IN X
b NOT IN X
δ_G^+(X)={e}.

Тъй като e=(u,v), последното условие означава:
- u IN X;
- v NOT IN X;
- няма друго ребро в G от X към V\X.

### Теорема 2: soundness на SINGLE-EDGE CUT CERTIFICATE

Ако X удовлетворява горните условия, тогава:

a NOT Reach_G_e b.

Доказателство:

Да допуснем, че в G_e съществува път от a до b.

Понеже a IN X и b NOT IN X, този път трябва да напусне X. Следователно той трябва да използва ребро от δ_G_e^+(X).

Но:

δ_G^+(X)={e}
и e NOT IN E(G_e).

Значи:

δ_G_e^+(X)=EMPTY.

Противоречие. Следователно в G_e няма път от a до b. □

Сертификатът доказва повече от невалидност на един стар witness: той доказва, че всички пътища от a до b са прекъснати от e.

## 4. Теорема 3: completeness на двата сертификатни типа

За всяка (a,b) IN C_e(G) точно едно от следните е вярно:

A. Съществува PATH CERTIFICATE в G_e.

B. Съществува SINGLE-EDGE CUT CERTIFICATE X с δ_G^+(X)={e}.

### Доказателство

Разглеждаме двата случая.

**Случай A: a Reach_G_e b.**

По дефиниция на достижимост съществува краен път π от a до b в G_e. Този път е PATH CERTIFICATE.

**Случай B: a NOT Reach_G_e b.**

Дефинираме:

X=Reach_G_e(a)={z IN V : a Reach_G_e z}.

Тогава:
- a IN X по рефлексивност;
- b NOT IN X по допускането;
- няма ребро (p,q) IN E(G_e) с p IN X и q NOT IN X, защото такова ребро би направило q достижим от a и следователно q IN X.

Значи:

δ_G_e^+(X)=EMPTY.

От друга страна, (a,b) IN C_e(G), така че в стария G има път:

a ->* u -> v ->* b.

Този път започва в X и завършва извън X. Следователно пресича δ_G^+(X), т.е. тази граница не е празна.

Но G и G_e се различават само по реброто e. Понеже δ_G_e^+(X)=EMPTY, единственото възможно ребро в δ_G^+(X) е e. Следователно:

δ_G^+(X)={e}.

Така X е SINGLE-EDGE CUT CERTIFICATE. □

### Следствие

За всяка candidate pair точният статус е сертифицируем чрез един от двата типа:

- PATH CERTIFICATE iff pair survives;
- SINGLE-EDGE CUT CERTIFICATE iff pair is lost.

Това е сертификатна дихотомия за единично edge deletion в определения DAG домейн.

## 5. Връзка с алтернативните пътища

За всяка (a,b) IN C_e(G) старият път през e е известен.

След deletion:

a Reach_G_e b

iff

съществува път от a до b, който не използва e.

Това е точно PATH CERTIFICATE.

Не е достатъчно:
- старият избран witness да е невалиден;
- едно или повече ребра от него да са изтрити;
- да не е намерен алтернативен път в ограничено търсене.

Загубата се установява само чрез:
- exact negative reachability result;
- или SINGLE-EDGE CUT CERTIFICATE, което дава проверима причина за отрицателния резултат.

## 6. Локално изключване чрез предварително избрани path witnesses

Нека за всяка достижима pair (a,b) в G е избран един конкретен witness path π_ab.

Дефинираме:

W_e={ (a,b) IN C_e(G) : e IN π_ab }.

### Лема 1

R_e^-(G) SUBSET W_e.

Доказателство: ако (a,b) е загубена след deletion, всеки стар път от a до b трябва да използва e. В частност избраният witness π_ab използва e. Следователно (a,b) IN W_e. □

### Последствие

За pair извън W_e избраният witness оцелява и pair със сигурност остава достижима.

Следователно индекс, който изброява W_e по edge ID, може да избегне проверката на candidate pairs, чиито избрани witnesses не използват изтритото ребро.

### Ограничение

Не е доказано:

|W_e|=O(|R_e^-|+1).

W_e може да съдържа много pairs с алтернативни пътища, ако избраните им witnesses използват e.

Следователно witness index е sound filter, но сам по себе си не е exact changed-pair enumerator и не дава output-sensitive bound.

За да се използва, трябва да се отчетат:
- броят на pair witnesses;
- общата дължина на witness paths;
- индексът edge -> witness pairs;
- memory и lifetime;
- цената за обновяване на witnesses след deletion.

## 7. Сертификатна компресия чрез общ cut

Един SINGLE-EDGE CUT CERTIFICATE X за source a доказва загубата за всяка destination b, за която:

b NOT IN X

и (a,b) IN C_e(G).

Следователно един и същ X може да сертифицира множество загубени pairs, вместо да се пази отделен отрицателен сертификат за всяка pair.

За фиксиран a и e:

Lost_e(a)={b IN Desc_G(v) : a NOT Reach_G_e b}.

При X=Reach_G_e(a):

Lost_e(a)=Desc_G(v)\X.

Това равенство е точно.

То показва възможна компресия на output/certificate representation: един reachable-set cut може да описва всички загубени destinations за един source.

Но построяването на X чрез обхождане на G_e може да струва O(|V|+|E|) за всеки source a. Следователно компресията на сертификата не доказва евтино discovery.

Също така различни sources могат да имат различни X множества. Не е доказано, че броят на различните нужни cuts е ограничен от K_e или от броя на изтритите ребра.

## 8. Source-projected загуби

За всяко label x нека S_x е дефинираното в AUDIT 43 множество.

Candidate source incidences са:

P_e=SUM_x |S_x INTERSECT Anc_G(u)| * |S_x INTERSECT Desc_G(v)|.

Загубените source incidences са:

K_e^-=SUM_x |R_e^-(G) INTERSECT (S_x×S_x)|.

PATH CERTIFICATE за (a,b) изключва загуба за тази pair за всички labels x, за които a,b IN S_x.

SINGLE-EDGE CUT CERTIFICATE за (a,b) доказва загуба за същите label incidences.

Ако една vertex pair принадлежи на няколко S_x×S_x, сертификатът за pair може да бъде споделен, но K_e^- продължава да брои всяка label incidence отделно. Не се заменя incidence multiplicity с броя на distinct vertex pairs.

Няма доказателство, че броят на distinct pair certificates е равен на K_e^-.

## 9. Контрамодел: избраният witness index може да е голям при нулева загуба

Нека има p източника a_i и q destinations b_j, с DAG ребра:

a_i -> u
u -> v
v -> b_j

и алтернативен път за всяка двойка:

a_i -> w
w -> b_j.

Изтриваме e=(u,v).

Всички p*q pairs (a_i,b_j) остават достижими през w.

Ако избраните witness paths π_(a_i,b_j) са пътищата през u->v, тогава:

|W_e|=p*q
|R_e^-|=0.

Това е допустим DAG контрамодел за твърдение, че избраният witness index непременно е output-sensitive.

Ако вместо това witnesses бъдат избрани през w, W_e за тези pairs е нула. Следователно размерът на W_e зависи от избора на witnesses; не се получава invariant bound само от DAG и deletion.

Това не доказва, че няма по-добър глобален избор или допълнителен сертификатен индекс.

## 10. Complexity и граници на резултата

Доказаното е сертификатна коректност, не алгоритмична сложност за discovery.

Възможни цени за конкретни операции:

1. Проверка на path certificate: O(|π|) edge-membership проверки при наличен точен edge index.
2. Проверка на cut certificate: изисква проверка на a IN X, b NOT IN X и че всяко ребро от G с начало в X и край извън X е точно e. При пряко сканиране цената е O(|δ_G^+(X)|) само ако изходящата граница е вече достъпна; без такъв индекс трябва да се отчетат сканираните adjacency entries, до O(m).
3. Построяване на X=Reach_G_e(a) чрез DFS/BFS: O(n+m) за един source.
4. Изброяване на W_e: зависи от размера на edge-to-witness incidence list и не е доказано ограничено от output.
5. Exact source counter update при наличен K_e^- stream: O(K_e^-) по AUDIT 42; discovery не е включено.

Не е доказано:
- O(K_e^-+1) discovery;
- O(|R_e^-|+1) discovery;
- универсално sublinear-in-|C_e| време;
- ограничена memory цена за всички pair-specific certificates;
- евтина поддръжка на сертификатите при последователни deletions и insertions.

## 11. Доказано / опровергано / нерешено

### Доказано

1. Всяка pair от C_e(G) е достижима в стария G.
2. PATH CERTIFICATE в G-e е sound сертификат за запазена достижимост.
3. SINGLE-EDGE CUT CERTIFICATE X с δ_G^+(X)={e}, a IN X, b NOT IN X е sound сертификат за загубена достижимост.
4. За всяка pair от C_e(G) точно един от двата типа сертификати съществува.
5. Загубена pair задължително принадлежи на W_e за всяко предварително избрано семейство от един witness path на pair.
6. W_e може да е строго по-голямо от loss output.
7. Един cut X за source a може да сертифицира множество lost destinations.
8. Точната сертификатна дихотомия не променя frontier recurrence и не променя Frozen Core.

### Опровергано

Не е валидно без допълнителни предпоставки:

- „Невалиден избран witness означава загубена достижимост.“
- „Един witness per pair дава output-sensitive deletion enumeration.“
- „Размерът на witness index W_e е ограничен от броя на загубените pairs.“
- „Компресираният cut certificate автоматично има евтина цена за построяване.“

### Нерешено

1. Може ли за даден deletion e да се генерира exact stream от path/cut certificates без сканиране на целия C_e(G)?
2. Може ли общ cut representation да сертифицира едновременно много source-destination pairs с update cost под candidate-product scan?
3. Може ли да се поддържа exact relation между edge IDs и pair-specific mandatory-edge certificates с доказани preprocessing, update, query, memory и lifetime bounds?
4. Може ли source projection по S_x да се приложи преди certificate discovery така, че discovery да зависи от K_e^-, а не от P_e?
5. Може ли последователност от deletions да използва вече валидните path/cut certificates без пълно преизчисляване?
6. Как се възстановяват сертификатите при insertion, който създава нови алтернативни пътища или обезсилва стар single-edge cut?
7. Съществува ли нетривиален, точно определен клас DAG-и, за който certificate discovery има доказана цена, зависеща от output size?

## 12. Заключение

AUDIT 45 затваря един тесен математически въпрос:

За единично deletion e=(u,v) във фиксиран DAG, всяка pair от candidate rectangle има точен сертификатен статус:
- запазена достижимост се удостоверява с път в G-e;
- загубена достижимост се удостоверява с множество X, чиято изходяща граница в G е точно {e}.

Това дава sound и complete сертификатна система за разграничаване на алтернативен път от реална загуба на достижимост.

Но не дава автоматично по-бърз алгоритъм. Сертификатът за загуба може да изисква построяване на цялото reachable set за source, а witness index може да е голям при нулев output.

Следващият математически въпрос не е дали сертификатите съществуват. Това е доказано. Въпросът е дали техният discovery и maintenance могат да бъдат индексирани така, че да не изискват проверка на целия candidate rectangle, при изрично отчетени preprocessing, update, query, memory и lifetime costs.

---

## 13. Governance

Статус: RESEARCH RESULTS ONLY.

AUDIT 43 не се презаписва.
AUDIT 44 не се презаписва.
Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
Frontier recurrence: unchanged.
No canonical promotion.
No architectural modification.

Frozen ≠ Closed.
Математическата коректност има предимство пред всяка предходна формулировка. При открита грешка тя се коригира с точна проследимост.

---
Край на AUDIT 45.
