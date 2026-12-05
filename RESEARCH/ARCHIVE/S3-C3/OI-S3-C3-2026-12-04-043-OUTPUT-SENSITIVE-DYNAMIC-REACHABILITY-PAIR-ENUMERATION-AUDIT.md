# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 43: OUTPUT-SENSITIVE DYNAMIC REACHABILITY PAIR ENUMERATION

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** точно изброяване на reachability pair changes при единични edge insertions/deletions в фиксиран DAG; разделяне на candidate generation, changed-pair discovery, source projection и counter update; контрамодели за candidate-product scanning.
**Зависимост:** AUDIT 30, AUDIT 31, AUDIT 39, AUDIT 41 и AUDIT 42.
**Governance:** Frozen Core, Volume V, Theorem Registry, F.5 administrative closure record 010 и frontier recurrence остават непроменени.

---

## 0. Въпрос

AUDIT 42 установи точните множества на променените reachability pairs при единично edge insertion/deletion и показа, че MinSrc counters могат да се актуализират, ако exact changed-pair stream е наличен.

Остава основният алгоритмичен въпрос:

Може ли да се изброят точно само действително променените reachability pairs с доказана цена, зависеща от output size, без скрито сканиране на Anc(u)×Desc(v)?

Тук разграничаваме четири задачи:

1. Candidate generation: намиране на Anc(u) и Desc(v).
2. Candidate-pair enumeration: генериране на Cartesian product.
3. Change filtering: отделяне на новите или загубените reachability pairs от кандидатите.
4. Source projection: оставяне само на pair incidences, чиито краища принадлежат на общ source label set S_x.

Това са различни операции и имат различни размери.

Не приемаме предварително:
- че candidate product е пропорционален на changed output;
- че deletion на witness означава загуба на reachability;
- че dynamic reachability query е O(1);
- че exact output enumeration има универсална цена O(output);
- че малък source-projected output означава малък пълен reachability output.

Не доказваме обща долна граница за всички възможни динамични структури. Всяка долна граница по-долу е ограничена до изрично посочения модел.

## 1. Модел и означения

Нека G=(V,E) е краен DAG с фиксиран vertex set V. Нека n=|V|, m=|E|. Labels A_S и множеството X са фиксирани по време на update.

Reach_G е рефлексивната достижимост.

За x IN X:

S_x={S IN V : x IN A_S}.

L_A=SUM_{x IN X}|S_x|.

За ребро e=(u,v) дефинираме:

Anc_G(u)={a IN V : a Reach_G u}
Desc_G(v)={b IN V : v Reach_G b}.

Рефлексивността означава u IN Anc_G(u) и v IN Desc_G(v).

Candidate rectangle:

C_e(G)=Anc_G(u) × Desc_G(v).

Candidate source incidences:

P_e(G)=
SUM_{x IN X}
|S_x INTERSECT Anc_G(u)|
*
|S_x INTERSECT Desc_G(v)|.

P_e брои candidate ordered pairs с multiplicity по label x. Той не брои само реално променените отношения.

За insertion:

R_e^+(G)=
C_e(G) \ Reach_G.

За deletion:

R_e^-(G)=
C_e(G) \ Reach_{G-e}.

При deletion всяка двойка в C_e(G) е достижима в G, защото може да се конкатенира стар път a->...->u, реброто u->v и стар път v->...->b.

Source-projected outputs:

K_e^+ =
SUM_x |R_e^+(G) INTERSECT (S_x×S_x)|

K_e^- =
SUM_x |R_e^-(G) INTERSECT (S_x×S_x)|.

Това са exact source-dominance incidence changes от AUDIT 42, с multiplicity по x.

Нека:

O_e^+=|R_e^+(G)|
O_e^-=|R_e^-(G)|.

O_e е размерът на пълния reachability output, а K_e е source-projected output. Винаги K_e^± <= O_e^±*|X| не е необходима полезна граница; по-точно K брои label incidences, докато O брои vertex pairs. Един vertex pair може да принадлежи на много S_x×S_x.

Понеже G и актуализираният граф са DAG-и, candidate pairs не съдържат диагонални двойки. Ако a=b в Anc_G(u) INTERSECT Desc_G(v), тогава a Reach u, новото/старото u->v и v Reach a образуват насочен цикъл.

## 2. Точни множества за единичен update

### 2.1. Insertion

Нека e=(u,v) NOT IN E и G+=(V,E UNION {e}) остава DAG.

Тогава:

Reach_G+ = Reach_G UNION R_e^+(G)

където:

R_e^+(G)=
{(a,b):
a IN Anc_G(u),
b IN Desc_G(v),
NOT(a Reach_G b)}.

Доказателството е от AUDIT 42: всеки нов път трябва да използва новото ребро точно веднъж; частта преди него и частта след него са стари пътища.

### 2.2. Deletion

Нека e=(u,v) IN E и G-=(V,E\{e}).

Тогава:

Reach_G- = Reach_G \ R_e^-(G)

където:

R_e^-(G)=
{(a,b):
a IN Anc_G(u),
b IN Desc_G(v),
NOT(a Reach_G- b)}.

Всяка стара достижимост, която е загубена, е използвала e във всеки свой стар път и следователно има endpoints в candidate rectangle. Но не всяка candidate pair се губи: възможно е да има алтернативен път в G-.

Това е критичната асиметрия:
- insertion filtering пита дали pair вече е била достижима в G;
- deletion filtering пита дали pair остава достижима в G-.

Формулите са exact identities, не алгоритми за бързо изброяване.

## 3. Теорема: candidate enumeration дава безопасен baseline, но не output-sensitive bound

Нека T_RQ е worst-case цената на exact reachability query за избраната структура върху съответната DAG версия.

Следните baseline процедури са коректни:

**Insertion**
1. Изчисли Anc_G(u) чрез reverse DFS/BFS.
2. Изчисли Desc_G(v) чрез forward DFS/BFS.
3. За всяка двойка (a,b) в Cartesian product провери a Reach_G b.
4. Изведи само двойките, за които отговорът е FALSE.

**Deletion**
1. Изчисли Anc_G(u) и Desc_G(v) в стария G.
2. За всяка двойка (a,b) в Cartesian product провери a Reach_G- b.
3. Изведи само двойките, за които отговорът е FALSE.

Без предварително reachability index, първите две обхождания струват O(n+m) общо. При отделна заявка за всяка candidate pair получаваме консервативна оценка:

T_baseline =
O(n+m + |Anc_G(u)|*|Desc_G(v)|*T_RQ).

Ако reachability query се реализира с отделен DFS/BFS, T_RQ=O(n+m), което дава:

O(n+m + |Anc_G(u)|*|Desc_G(v)|*(n+m)).

Това е валидна горна граница за конкретния baseline. Не е твърдение за оптималния алгоритъм.

### Source-projected baseline

За MinSrc counters не е необходимо да се извеждат всички O_e pairs, ако се търсят само source-relevant incidences.

За всяко x генерираме:

(S_x INTERSECT Anc_G(u))
×
(S_x INTERSECT Desc_G(v)).

Броят на генерираните incidences е точно P_e(G).

След exact reachability filtering получаваме K_e^+ при insertion или K_e^- при deletion.

Ако source incidences са индексирани по x и membership в Anc/Desc sets е O(1) очаквано или O(log n) детерминистично, candidate generation и filtering могат да бъдат отчетени като:

T_source =
O(L_A + P_e*T_RQ + K_e).

Тази оценка е условна спрямо посочените incidence и membership структури. Тя не включва construction/update/memory на reachability index. Тя също не доказва P_e=O(K_e).

При вече наличен exact changed-source-pair stream counter update от AUDIT 42 остава O(K_e), плюс записването на променените MinSrc incidences.

## 4. Контрамодел A: candidate product може да е квадратичен при нулев output

Нека има върхове:

a_1,...,a_p, u, v, b_1,...,b_q, w.

Старите ребра:

a_i -> u за всяко i;
v -> b_j за всяко j;
a_i -> w за всяко i;
w -> b_j за всяко j.

Няма други необходими ребра.

Добавяме e=(u,v). Графът остава DAG.

Имаме:

Anc_G(u)={a_1,...,a_p,u}
Desc_G(v)={v,b_1,...,b_q}.

За всяка i,j старата достижимост a_i Reach_G b_j вече е вярна чрез:

a_i -> w -> b_j.

Следователно новото ребро не създава нито една от тези p*q двойки. За целия candidate rectangle може да има само малък брой нови двойки, породени от u и v, но p*q source-cross pairs са стари.

Ако labels са:

A_{a_i}={x}
A_{b_j}={x}

за всички i,j, тогава:

P_e(G) >= p*q

докато source-projected changed output за тези cross pairs е нула.

Ако разглеждаме само cross pairs, получаваме:

candidate count = p*q
changed count = 0.

Същата конструкция работи при deletion на u->v: алтернативният път през w запазва всяка a_i Reach b_j двойка, така че candidate pairs са p*q, но загубеният output за тях е нула.

Това опровергава за candidate-product алгоритмите граница от вида:

T = O(K_e + 1)

или

T = O(O_e + 1)

без допълнителна структура/предпоставка, защото кандидатите могат да са квадратично много при нулев relevant output.

Това не е долна граница за всеки алгоритъм с предварително изграден индекс.

## 5. Контрамодел B: пълният reachability output може да е голям, а source output да е константен

Нека има върхове:

a_1,...,a_p, u, v, b_1,...,b_q.

Старите ребра:

a_i -> u за всяко i;
v -> b_j за всяко j.

Няма стари пътища от a_i до b_j.

Labels за един x:

A_{a_1}={x}
A_{b_1}={x}

а всички други A_C са празни.

Добавяме e=(u,v).

Тогава се появяват p*q нови reachability pairs:

(a_i,b_j).

Следователно:

O_e^+ >= p*q.

Но само една двойка има и двата края в S_x:

(a_1,b_1).

Следователно:

K_e^+=1.

Така пълното изброяване на reachability changes може да струва Ω(p*q) само заради изхода, докато MinSrc counter update има само един source-relevant incidence.

Същият пример, разгледан в обратна посока като deletion на u->v, дава:

O_e^- = p*q
K_e^- = 1.

Следствие: не трябва да се изисква пълно R_e^± enumeration, ако downstream задачата се нуждае само от source-projected relation changes. Source projection е отделна оптимизация, но не премахва проблема P_e/K_e от Контрамодел A.

## 6. Контрамодел C: deletion изисква различаване на алтернативните пътища

Използваме конструкцията от Контрамодел A:

a_i -> u -> v -> b_j

и паралелно:

a_i -> w -> b_j.

Изтриваме u->v.

Старите пътища през u->v са невалидни, но всеки pair (a_i,b_j) остава достижим чрез w.

Следователно:

R_e^-=EMPTY
за тези p*q candidate pairs.

Алгоритъм, който маркира pair като загубена само защото избран стар witness използва e, е некоректен.

Този контрамодел не доказва, че deletion enumeration задължително трябва да сканира p*q кандидати при всяка възможна preprocessing структура. Той доказва, че:
- witness invalidation не е равнозначно на reachability loss;
- candidate rectangle сам по себе си не идентифицира output;
- exact replacement-path / alternate-path status трябва да бъде установен.

## 7. Source projection и incidence accounting

За всяко x дефинираме:

A_x^e = S_x INTERSECT Anc_G(u)
B_x^e = S_x INTERSECT Desc_G(v).

Тогава:

P_e =
SUM_x |A_x^e|*|B_x^e|.

Това е точният брой candidate source incidences, преди filtering.

При insertion:

K_e^+ =
SUM_x
|{(a,b) IN A_x^e×B_x^e : NOT(a Reach_G b)}|.

При deletion:

K_e^- =
SUM_x
|{(a,b) IN A_x^e×B_x^e : NOT(a Reach_G- b)}|.

Следователно:

0 <= K_e^± <= P_e.

Не следва обратна граница P_e=O(K_e+1). Контрамодел A дава P_e=Θ(p*q), K_e=0 за избраните cross incidences.

### Label multiplicity

Една vertex pair (a,b) може да принадлежи на S_x×S_x за много x. Пълният reachability output я брои веднъж, source incidence output я брои по веднъж за всяко общо x.

Следователно K_e не може да бъде подменено с броя на distinct vertex pairs, без да се загуби информация за counter updates.

### Counter update

При точен stream от source-projected changes:
- insertion: dom(x,b) се увеличава за всяка нова relation (a,b), с a,b IN S_x;
- deletion: dom(x,b) се намалява за всяка загубена relation (a,b), с a,b IN S_x.

Това е точно AUDIT 42. Цената на самия counter update е O(K_e), ако incidences се подават без дубликати. Тя не включва discovery.

## 8. Output lower bound: какво е доказуемо без допълнителни допускания

Ако алгоритъмът трябва да материализира изрично всяка променена vertex pair, времето за записване е:

Ω(O_e).

Ако трябва да материализира всяка source-labeled incidence (x,a,b), времето за записване е:

Ω(K_e).

Това са тривиални output-size lower bounds за explicit reporting.

Не следва обаче:

T_discovery = Ω(O_e)
или
T_discovery = Ω(K_e)

за всеки динамичен алгоритъм. Предварително изчислена структура може да кодира информацията така, че заявката да избегне сканиране на всички кандидати. Цената на тази структура трябва да бъде отчетена отделно: preprocessing, update time, query time, memory и lifetime.

Също така не доказваме универсална невъзможност за output-sensitive enumeration. Контрамоделите опровергават само наивното отъждествяване на candidate size с output size и конкретните product-scan граници.

## 9. Сравнение на процедурите

### 9.1. Full candidate scan

Работа:

O(n+m + |Anc(u)|*|Desc(v)|*T_RQ).

Предимство: прост, exact, общ fallback при наличен exact query.

Недостатък: може да е много по-скъп от output, включително при output 0.

### 9.2. Source-projected candidate scan

Работа:

O(L_A + P_e*T_RQ + K_e)

при индексирани source incidences и подходящи membership структури.

Предимство: не обработва нерелевантните vertex pairs.

Недостатък: P_e може да е много по-голям от K_e; изисква exact reachability filtering.

### 9.3. Precomputed transitive closure / pair index

Може да намали T_RQ, но:
- construction cost трябва да се отчете;
- memory може да е Θ(n^2) за explicit closure;
- dynamic update на индекса трябва да бъде включен;
- deletion все още трябва да различава алтернативните пътища.

Не твърдим, че това е най-добрата структура.

### 9.4. AUDIT 30/31 fallback

При липса на доказан incremental discovery алгоритъм:
- AUDIT 30 остава exact topological MinSrc reconstruction с плътна цена O(q*(e_X+c_X)+L_A^SCC(X));
- AUDIT 31 остава exact sparse frontier reconstruction с цена, зависеща от реалния frontier traffic.

Тези процедури преизчисляват съответните състояния от текущия DAG. Те не са output-sensitive single-edge update алгоритми, но са безопасни fallback-и с вече установени граници.

## 10. Условни структурни случаи

Output-sensitive bound може да се получи само при допълнителна структура или oracle гаранция. Следните са достатъчни счетоводни случаи, но не са доказани като универсални:

1. Ако exact changed-pair reporting oracle предоставя R_e^± за O(T_oracle+O_e) време, пълният update е O(T_oracle+O_e).
2. Ако source-projected reporting oracle предоставя само релевантните incidences за O(T_source+K_e), MinSrc counter update е O(T_source+K_e).
3. Ако P_e=O(K_e+1) за конкретен клас DAG/labels, source candidate scan с O(1) reachability query има O(L_A+K_e) оценка.
4. Ако Anc(u) и Desc(v) имат ограничен размер или техният source intersection има ограничен product, candidate scan може да е ефективен независимо от общия размер на DAG.
5. Ако за конкретна deletion структура всеки candidate pair има директен exact alternate-path certificate/query с доказана цена T_alt, тогава filtering cost е O(P_e*T_alt). Трябва отделно да се отчете construction/update на тези сертификати.

Това са условни bounds. Нито една от предпоставките не следва само от факта, че G е DAG.

## 11. Памет, индекси и lifetime

Възможни структури:

- adjacency и reverse adjacency: O(n+m);
- Anc/Desc temporary marks: O(n);
- source incidence index: O(L_A);
- explicit candidate list: до O(P_e);
- explicit changed source-pair stream: O(K_e);
- explicit transitive closure: до O(n^2);
- dynamic reachability index: зависи от конкретната структура и не получава универсална оценка тук;
- historical DAG versions и deletion certificates: lifetime зависи от version retention.

Ако се използва candidate streaming, не е необходимо да се пази целият P_e списък. Може да се генерира по x и по един source endpoint, като работната памет остане O(n+L_A) или по-малка според индексите. Това намалява временната памет, но не намалява броя на candidate checks.

При versioned DAG:
- reachability query за insertion трябва да се отнася към G;
- reachability query за deletion трябва да се отнася към G-;
- certificate за alternate path трябва да е валиден спрямо точната версия;
- стар witness не се пренася към нова версия без проверка;
- edge deletion не трябва да мутира исторически snapshot, към който сочат старите доказателства.

Memory accounting трябва да включва индекса, proof records, version references и reclamation delay, а не само текущите adjacency списъци.

## 12. Доказано / опровергано / нерешено

### Доказано

1. При insertion точният changed reachability set е candidate rectangle minus старата Reach relation.
2. При deletion точният lost reachability set е candidate rectangle minus новата Reach relation.
3. Candidate generation и changed-pair filtering са отделни задачи.
4. Full candidate scan е exact и има консервативната граница O(n+m+|Anc(u)|*|Desc(v)|*T_RQ).
5. Source-projected candidate count е точно P_e=SUM_x |S_x∩Anc(u)|*|S_x∩Desc(v)|.
6. Source-projected changed output K_e е подмножество на candidate incidences и K_e<=P_e.
7. Има DAG контрамодел с P_e=Θ(p*q), но K_e=0.
8. Има DAG контрамодел с O_e=Θ(p*q), но K_e=1.
9. Deletion на конкретен witness не доказва загубена reachability, защото може да съществува alternate path.
10. Explicit reporting има Ω(O_e) или Ω(K_e) output-write cost според това какъв output се изисква.
11. Тези output lower bounds не доказват универсална долна граница за discovery при предварително изчислена структура.
12. AUDIT 30 и AUDIT 31 остават безопасни reconstruction fallback-и, не incremental output-sensitive решения.

### Опровергано

Не следват твърденията:

- "Candidate product е пропорционален на changed output."
- "Нулев changed output означава, че няма нужда от работа без допълнителен индекс."
- "Пълният reachability delta трябва да бъде изведен, за да се актуализират MinSrc counters."
- "Малък K_e гарантира малък P_e."
- "Изтриването на ребро от един witness доказва загуба на pair reachability."
- "Reachability query е O(1) само защото графът е DAG."
- "Output-size lower bound доказва същата долна граница за discovery."
- "AUDIT 43 доказва универсална невъзможност за output-sensitive dynamic reachability."

### Нерешено

1. Exact dynamic DAG reachability index с доказани preprocessing, update, query, reporting и memory bounds.
2. Output-sensitive enumeration на R_e^+ без сканиране на целия Anc×Desc rectangle.
3. Output-sensitive enumeration на R_e^- с exact alternate-path handling.
4. Source-projected enumeration, при която discovery work е ограничена от K_e, а не от P_e, за ясно дефиниран клас DAG-и.
5. Индексиране на label intersections S_x∩Anc(u) и S_x∩Desc(v) с доказана update цена.
6. Амортизирана оценка за sequence от mixed insertions/deletions.
7. Конкретен клас condensation DAG-и, при който динамичното изброяване е доказано по-евтино от AUDIT 30/31 reconstruction.
8. Съвместна цена на reachability discovery, MinSrc counter update, frontier delta, persistent union и memory reclamation.

## 13. Заключение

AUDIT 43 разделя точната формула за reachability changes от алгоритъма за тяхното откриване.

За insertion:

R_e^+ = (Anc_G(u)×Desc_G(v)) \ Reach_G.

За deletion:

R_e^- = (Anc_G(u)×Desc_G(v)) \ Reach_G-.

Тези формули са exact. Но candidate rectangle може да е голям при нулев changed output, а пълният reachability output може да е голям, докато source-projected output е константен.

Затова трябва да се избира правилният reporting target:
- пълни reachability pairs само ако downstream процедурата действително ги изисква;
- source-projected pairs за MinSrc counters;
- отделно frontier incidences за frontier update.

При наличен exact changed-source-pair stream counter maintenance е O(K_e). Основният нерешен компонент е discovery на този stream, особено при deletion и алтернативни пътища.

Не е доказан универсален output-sensitive алгоритъм. Не е доказана и универсална невъзможност за такъв алгоритъм. Доказано е, че простото сканиране на candidate product няма bound спрямо output size без допълнителни предпоставки или индекс.

---

## 14. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
Frontier recurrence: unchanged.
No canonical promotion.
No architectural modification.

Frozen ≠ Closed. Ако валидно доказателство или контрамодел наложи корекция, засегнатото твърдение трябва да бъде преразгледано по проследим ред. Настоящият audit не установява необходимост от промяна на Frozen Core.

---
Край на AUDIT 43.
