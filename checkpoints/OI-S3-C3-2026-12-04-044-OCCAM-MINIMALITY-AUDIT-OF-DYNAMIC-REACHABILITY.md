# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 44: OCCAM / MINIMALITY AUDIT OF DYNAMIC REACHABILITY ENUMERATION

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обект:** AUDIT 43, OUTPUT-SENSITIVE DYNAMIC REACHABILITY PAIR ENUMERATION.
**Проверени зависимости:** AUDIT 41 и AUDIT 42.
**Цел:** да се отделят математически необходимите дефиниции и проверки от дублираните, условните и излишно скъпите части.
**Governance:** няма промяна на Frozen Core, Volume V, Theorem Registry, F.5 record 010 или frontier recurrence.

---

## 0. Резюме

Окамовият критерий тук не означава „най-краткият текст“. Означава най-малкия набор от обекти и проверки, който запазва exactness на резултата.

Основният резултат на AUDIT 43 издържа проверката:

- insertion delta е candidate rectangle minus старата Reach relation;
- deletion delta е candidate rectangle minus новата Reach relation;
- source-projected candidate count P_e и changed incidence count K_e са различни величини;
- P_e може да е голям при K_e=0;
- O_e може да е голям при K_e=1;
- deletion изисква exact alternate-path determination.

Не е намерена логическа грешка в тези основни твърдения.

Намерени са обаче:
1. повторения, които могат да се съкратят;
2. една неясна формулировка за candidate и output counts;
3. една излишна добавка в source-scan complexity;
4. условни „oracle“ случаи, които са счетоводни предположения, а не алгоритмични резултати.

AUDIT 43 не се променя. Настоящият checkpoint документира минималната коректна формулировка и редакционните корекции за бъдеща употреба.

## 1. Минимален математически модел

Достатъчно е да фиксираме:

- G=(V,E) е DAG;
- vertex set V и labels S_x са фиксирани по време на един edge update;
- Reach_G е рефлексивна достижимост;
- e=(u,v);
- update graph остава DAG.

Нека:

Anc(u)={a : a Reach_G u}
Desc(v)={b : v Reach_G b}

C_e=Anc(u)×Desc(v).

За insertion e NOT IN E:

R_e^+=C_e \ Reach_G.

За deletion e IN E и G-=G-e:

R_e^-=C_e \ Reach_G-.

Тези две формули са достатъчни за exact set characterization. Не е необходим отделен path-witness model, за да бъдат доказани. Witnesses се появяват само когато се проектира конкретна deletion algorithm.

За source projection:

S_x={S : x IN A_S}

P_e=SUM_x |S_x INTERSECT Anc(u)| * |S_x INTERSECT Desc(v)|.

K_e^+=SUM_x |R_e^+ INTERSECT (S_x×S_x)|.
K_e^-=SUM_x |R_e^- INTERSECT (S_x×S_x)|.

O_e^+=|R_e^+|.
O_e^-=|R_e^-|.

Необходимите отношения:

0 <= K_e^+ <= P_e.
0 <= K_e^- <= P_e.

Не следва P_e=O(K_e+1).

Това е минималният набор от величини, който запазва разграничението между:
- всички reachability changes O_e;
- source-relevant candidate incidences P_e;
- действително променените source incidences K_e.

## 2. Проверка на exact identities

### 2.1. Insertion

Ако (a,b) става достижима след добавяне на e=(u,v), всеки нов път трябва да използва e. Понеже графът след update е DAG, пътят не може да използва e повторно.

Следователно има стар път a Reach_G u и стар път v Reach_G b.

Обратно, ако a Reach_G u и v Reach_G b, добавянето на e създава конкатениран път a ->* u -> v ->* b.

Следователно:

Reach_G+ = Reach_G UNION (C_e \ Reach_G).

### 2.2. Deletion

Ако (a,b) е достижима в G, но не и в G-e, всеки стар път от a до b е използвал e. Следователно a Reach_G u и v Reach_G b, т.е. (a,b) IN C_e.

Обратно, всяка двойка в C_e е била достижима в G чрез e. Ако не е достижима в G-e, тя е точно загубена relation.

Следователно:

Reach_G- = Reach_G \ (C_e \ Reach_G-).

Тези доказателства са кратки и достатъчни. Повторното им обяснение в няколко раздела на AUDIT 43 може да бъде премахнато при бъдещо консолидиране.

## 3. Опростена complexity accounting

Нека:

A=|Anc(u)|
D=|Desc(v)|
T_RQ = цена на exact reachability query върху правилната graph version.

Full candidate scan:

T_full=O(n+m+A*D*T_RQ).

Тук O(n+m) покрива Anc/Desc traversals. Product scan покрива candidate enumeration и exact filtering, ако T_RQ>=1.

Source-projected scan, при:
- source incidence index с общ размер O(L_A);
- membership на source vertices в Anc/Desc sets чрез marks или еквивалентна структура;
- exact reachability query с цена T_RQ;

има:

T_source=O(L_A+P_e*T_RQ).

Добавката +K_e в AUDIT 43 не е нужна в тази горна граница, ако T_RQ>=1: изходните incidences са подмножество на проверените P_e кандидати и output writing вече е погълнато от P_e*T_RQ.

Това е само simplification на accounting. Не премахва необходимостта от exact checks.

### Version cost

При deletion query трябва да бъде оценявана спрямо G-e, не спрямо G.

Ако T_RQ идва от dynamic reachability index, общата цена трябва отделно да включи:
- update на индекса за G-e;
- евентуално preprocessing/rebuild;
- memory и lifetime на старата и новата версия.

Ако няма такъв индекс, може да се използва DFS/BFS за всяка candidate pair, с T_RQ=O(n+m). Това е скъпо, но exact и не крие непосочен oracle.

## 4. Контрамодели: точна интерпретация

### 4.1. Голям P_e при нулев source output

В конструкцията A от AUDIT 43:

- p върха a_i достигат u;
- v достига q върха b_j;
- всеки a_i достига всеки b_j по алтернативен стар път през w;
- labels поставят всички a_i и b_j в едно и също S_x;
- добавя се u->v.

За cross pairs:

candidate source incidences = p*q.
changed source incidences = 0.

Пълният reachability output обаче не е нула: новите relations включват a_i->v, u->b_j и u->v. При описаната минимална конструкция броят им е p+q+1.

Следователно точният извод е:

P_e=Θ(p*q), K_e=0, O_e=p+q+1.

Това е по-силно и по-точно от формулировката „нулев output“, ако под output се разбира пълният reachability delta. Нулев е source-projected output, не пълният output.

Същият аргумент работи за deletion на u->v: cross pairs остават достижими през w, така че K_e=0 за тях, докато candidate product остава Θ(p*q).

### 4.2. Голям O_e при K_e=1

В конструкцията B:

- a_i->u;
- v->b_j;
- няма стари cross paths;
- само a_1 и b_1 носят общия label x;
- добавя се u->v.

Новите pairs са всички двойки от {a_1,...,a_p,u} към {v,b_1,...,b_q}.

Следователно:

O_e^+=(p+1)*(q+1).

Само (a_1,b_1) е source-relevant:

K_e^+=1.

При обратния deletion:

O_e^-=(p+1)*(q+1).
K_e^-=1.

Следователно пълното reachability output не трябва да се материализира, когато downstream consumer изисква само source counter changes.

## 5. Какво е необходимо и какво може да се премахне

### Необходимо

1. Разделянето между R_e, P_e, K_e и O_e.
2. Query към старата graph version за insertion.
3. Query към новата graph version за deletion.
4. Exact alternate-path determination при deletion.
5. Отчитане на preprocessing/update/memory на reachability index.
6. Label multiplicity в K_e, защото една vertex pair може да принадлежи на повече от един S_x×S_x.

### Може да се съкрати

1. Повторните обяснения, че witness deletion не е reachability deletion. Достатъчен е един контрамодел и едно ясно правило.
2. Повторните предупреждения, че output lower bound не е discovery lower bound. Достатъчен е един отделен раздел.
3. Отделното +K_e в source scan complexity, при T_RQ>=1.
4. Повтарящите се определения на candidate rectangle и source projection в различни раздели.
5. Условните oracle примери, ако не се използват като конкретни алгоритми.

### Да остане изрично

Не бива да се изтрива разликата между O_e и K_e само заради краткост. Това е централната идея на AUDIT 43.

Не бива да се изтрива P_e. Без него се губи измерителят на работата при source-projected candidate scan.

Не бива да се премахва deletion query върху G-e. Това би направило критерия неточен.

## 6. Проверка на условните твърдения

Следните формулировки в AUDIT 43 са счетоводни условия, не самостоятелни алгоритмични резултати:

- „Ако oracle дава output за O(T_oracle+output), общата цена е ...“
- „Ако P_e=O(K_e+1), source scan става ...“
- „Ако alternate-path query има цена T_alt, filtering е ...“

Първото е почти дефиниция на oracle contract. Второто и третото са валидни условни следствия, но не доказват, че съответните структури съществуват или могат да се поддържат ефективно.

Окамова редакция:
- не ги представяме като постижения;
- държим ги само като ясно маркирани sufficient assumptions;
- не ги включваме в списъка „доказано“ като нови алгоритми.

## 7. Минимален алгоритмичен baseline

Без да въвеждаме нова динамична структура, минималният exact baseline е:

**Insertion**
1. Намери Anc_G(u).
2. Намери Desc_G(v).
3. За всяко source label x генерирай само:
   (S_x INTERSECT Anc_G(u)) × (S_x INTERSECT Desc_G(v)).
4. За всеки candidate (a,b) провери NOT(a Reach_G b).
5. Подай само положителните changes към dom counters.

**Deletion**
1. Намери Anc_G(u) и Desc_G(v) в стария G.
2. За всяко source label x генерирай същия source candidate product.
3. Провери NOT(a Reach_G-e b), използвайки exact query за новия DAG.
4. Подай само потвърдените lost relations към dom counters.

Този baseline не е output-sensitive спрямо K_e, защото може да провери P_e кандидати при K_e=0. Но е exact и не претендира за нещо повече.

## 8. Финална присъда

### Запазено като математически валидно

- exact insertion identity;
- exact deletion identity;
- P_e и K_e разграничението;
- контрамоделите за P_e>>K_e и O_e>>K_e;
- alternate-path caveat;
- explicit output lower bounds;
- липсата на универсален output-sensitive алгоритъм в доказаните резултати.

### Коригирано като формулировка

- При Контрамодел A пълният output не е нула; source-projected output е нула. Пълният output е p+q+1 за описаната минимална конструкция.
- При Контрамодел B точният пълен output е (p+1)*(q+1), а source output е 1.
- Source-scan bound се записва по-кратко като O(L_A+P_e*T_RQ), при заявените индексни предпоставки и T_RQ>=1.
- Deletion index update/rebuild cost трябва да се показва отделно от query cost.

### Нерешено

Остава същият основен проблем:

Може ли да се намери exact source-projected changed-pair stream с discovery cost, зависеща от K_e, а не от P_e, за нетривиален и точно описан клас DAG-и?

Този audit не решава dynamic reachability. Той намалява доказателствения и алгоритмичния товар до необходимите компоненти.

## 9. Governance

Статус: RESEARCH RESULTS ONLY.

AUDIT 43 не се презаписва.
Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
Frontier recurrence: unchanged.
No canonical promotion.
No architectural modification.

Frozen ≠ Closed. Ако бъде открита математическа грешка, тя се коригира независимо от frozen статуса, с точна проследимост.

---
Край на AUDIT 44.
