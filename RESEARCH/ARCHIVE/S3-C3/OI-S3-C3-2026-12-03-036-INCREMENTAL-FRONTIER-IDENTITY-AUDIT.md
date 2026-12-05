# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 36: INCREMENTAL FRONTIER IDENTITY DETECTION

**Дата:** 2026-12-03
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** точни условия за повторно използване на persistent frontier objects; граници на pointer-identity тестовете; канонично детерминистично представяне за точно разпознаване на равенство; разходи за union, интерниране и lifetime.
**Зависимост:** AUDIT 31, AUDIT 34 и AUDIT 35.
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Въпрос и критерий

AUDIT 35 дефинира:

C ≡_F D IFF F_C=F_D.

Целта е различни DAG компоненти да могат да сочат към един immutable frontier object, когато техните логически frontier множества са равни.

Този audit изследва три отделни възможности:

1. Структурно доказано повторно използване без сравнение на съдържание.
2. Инкрементално разпознаване чрез идентичност на вече канонизирани обекти.
3. Точно общо разпознаване на равни множества чрез канонично persistent представяне.

Не приемаме, че pointer identity е достатъчна за откриване на всички случаи на равенство. Не приемаме и че hash equality сама по себе си е точен сертификат, освен ако няма последваща проверка или collision-free canonicalization.

## 1. Наследена recurrence и означения

Нека K_X=(C_X,F_X) е крайният condensation DAG, обработван в топологичен ред.

За всеки компонент C:
- Pred(C) е множеството от непосредствените предшественици;
- A_C SUBSET X е локалният label;
- F_C е frontier множеството от AUDIT 31;
- f_C=|F_C|.

Recurrence:

I_C = UNION {F_P : P IN Pred(C)}

New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}

F_C = I_C UNION New_C.

Еквивалентно, за всеки x:

F_C[x] = UNION_{P IN Pred(C)} F_P[x]
         UNION ({C}, ако x IN A_C и всички F_P[x] са празни).

Тази recurrence и точността ѝ са наследени от AUDIT 31. Текущият audit не променя дефиницията на frontier.

За целия audit:
- N=|U|=|X|*|C_X|, където U=X×C_X е universe на възможните двойки;
- ptr(C) е persistent object reference, който представя точно F_C;
- pointer identity означава равенство на object IDs, а не равенство на съдържание по предположение.

## 2. Теорема 1: точно повторно използване при един празен predecessor

Ако:

Pred(C)={P}
и
A_C=EMPTY,

тогава:

F_C=F_P.

Следователно е коректно да се зададе:

ptr(C)=ptr(P).

### Доказателство

От recurrence:

I_C=F_P.

Понеже A_C е празно, New_C=EMPTY.

Следователно:

F_C=I_C UNION New_C
   =F_P UNION EMPTY
   =F_P.

Значи двата компонента могат да използват един и същ immutable object без копиране или сравнение на frontier съдържанието. Остава O(1) reference assignment и съответният lifetime bookkeeping. □

Това е безусловно точно в наследения модел. Не зависи от hashing, вероятностни допускания или пълно сканиране.

## 3. Теорема 2: повторно използване при еднакви predecessor objects

Нека A_C=EMPTY и Pred(C) не е празно. Ако:

ptr(P_1)=ptr(P_2)=...=ptr(P_d)

за всички P_i IN Pred(C), тогава:

F_C=F_{P_1}

и е коректно:

ptr(C)=ptr(P_1).

### Доказателство

Всеки predecessor object представя едно и също точно множество F_P. Следователно union-ът на тези множества е самото множество:

UNION_i F_{P_i}=F_{P_1}.

Понеже A_C=EMPTY, New_C=EMPTY. От recurrence следва F_C=F_{P_1}. □

Проверката на d predecessor IDs струва O(d_C), ако IDs са достъпни директно. След проверката не се обхожда frontier payload-ът.

Частен случай е d_C=1 от Теорема 1.

## 4. Разширение: локалните labels не винаги пречат на reuse

Условието A_C=EMPTY е достатъчно, но не е необходимо.

Ако всички двойки от New_C вече принадлежат на I_C, тогава:

F_C=I_C.

По дефиниция на New_C обаче всяка добавена двойка (x,C) се добавя само когато няма предшественическа двойка със същия x. При DAG recurrence source ID C е нов и не може вече да присъства в predecessor frontier. Следователно New_C е непразно точно когато има x IN A_C, за което всички predecessor F_P[x] са празни.

Значи в този конкретен recurrence:

New_C=EMPTY
IFF
за всеки x IN A_C съществува P IN Pred(C) с F_P[x] != EMPTY.

Ако това условие се установи чрез точен presence index, локалните labels не променят frontier-а и може да се reuse-не union object.

Важно: наличието на един и същ predecessor pointer само по себе си не е достатъчно, ако New_C е непразно. Добавянето на нови двойки променя frontier-а.

За Pred(C)=EMPTY recurrence дава I_C=EMPTY и New_C={(x,C):x IN A_C}; reuse не се прилага, освен ако A_C=EMPTY и frontier-ът е празен.

## 5. Лема: pointer equality е достатъчен сертификат, но не е необходим

Ако object representation е коректен, тогава:

ptr(C)=ptr(D) => F_C=F_D.

Обратното не следва:

F_C=F_D DOES NOT IMPLY ptr(C)=ptr(D)

освен ако representation invariant гарантира каноничност.

### Контрамодел за недостатъчност на pointer identity

Нека два различни predecessor компонента P и Q имат frontier-и:

F_P={a,b}
F_Q={a}

и да имат различни object IDs.

Нека C има предшественици P и Q и A_C=EMPTY.

Тогава:

F_C=F_P UNION F_Q
   ={a,b} UNION {a}
   ={a,b}
   =F_P.

Следователно F_C=F_P, въпреки че decomposition-ът включва два различни predecessor object IDs.

Ако C механично създаде нов object за union-а, неговият pointer може да е различен от ptr(P), въпреки равенството на съдържанието.

Това показва, че проверката дали всички predecessor pointers са еднакви открива само достатъчен специален случай. Тя не открива всички равни frontier states.

Също така, ако обектите не са канонизирани, различни pointers могат да представят и напълно равни множества, построени по различен начин.

## 6. Канонично точно представяне чрез persistent segment tree

Може да се построи точно канонично представяне върху фиксирания universe:

U=X×C_X, |U|=N.

Фиксираме еднозначен ред на всички N възможни двойки. Представяме F_C като битов вектор с N позиции.

Използваме persistent binary segment tree:
- всеки лист представя 0 или 1;
- всеки вътрешен възел има точно определено ниво и два child IDs;
- празните поддървета имат предварително фиксирани canonical IDs;
- всеки възел се интернира по точния ключ (level,left_child_id,right_child_id);
- интернирането използва детерминистична map, която сравнява целия ключ, а не само hash стойност.

Canonicalization invariant:

Две поддървета с еднакъв интервал и еднакво битово съдържание имат един и същ node ID.

Обратно, един и същ node ID има едно и също съдържание, защото node ID се създава само за точния tuple key.

Следователно за корените:

root(C)=root(D) IFF F_C=F_D.

Това е точно, детерминистично разпознаване на равенство чрез O(1) сравнение на root IDs след canonicalization.

### Доказателство на каноничността

Индукция по височината на дървото.

База: листовете имат точно два canonical IDs, един за 0 и един за 1. Равенството на ID е еквивалентно на равенство на битовото съдържание.

Стъпка: нека твърдението важи за децата. За фиксиран интервал вътрешният node ID се определя от точния tuple (level,left ID,right ID). Ако съдържанията са равни, по индукционната хипотеза съответните child IDs са равни, следователно tuple-ите са равни и interning връща един ID. Ако IDs са равни, tuple-ите са идентични, следователно child съдържанията и цялото поддърво са равни.

Така твърдението важи за всяка височина. □

## 7. Цена и граници на canonicalization

Точният root equality test е O(1), но това не означава, че построяването на canonical root е O(1).

При всяка операция:

F_C = UNION {F_P} UNION New_C

трябва да се изчисли persistent union на predecessor дърветата и да се приложат новите локални битове.

Нека V_C е броят на segment-tree node pairs, посетени от union операцията за C, а R_C е броят на новосъздадените и интернирани възли.

Тогава общата цена трябва да отчита поне:

T_CAN = SUM_C O(V_C + R_C * T_intern)

където:
- при детерминистична balanced map, T_intern=O(log M) за M интернирани възли;
- при hash table с точна проверка на tuple collision resolution, очакваната цена може да е по-ниска при подходящи допускания, но това е отделен expected-time модел;
- самият hash digest не е точен сертификат за равенство, ако collisions не се разрешават чрез сравнение на точните структурни ключове.

Груба безопасна горна граница за един union е O(N) посетени възли в най-лошия случай, плюс interning разхода. За много predecessor-и сумарният разход зависи от реда и организацията на union операциите; не твърдим, че той е O(f_C), O(log N) или O(1).

Persistent segment tree осигурява структурно споделяне на неизменени поддървета. То не прави произволното обединение на две множества безплатно.

## 8. Три нива на алгоритмично гарантиране

### Ниво A: структурно reuse без canonicalization

При:
- един predecessor и празен local label; или
- всички predecessor pointers са еднакви и local label не добавя нови двойки,

може да се reuse-не съществуващ object с точна O(1) payload работа след O(d_C) проверка на predecessor IDs и евентуален presence check.

Това е най-силният безусловен локален резултат от текущия audit.

### Ниво B: canonical object interning

Ако всички frontier objects са canonicalized, равенството на root IDs е точен O(1) тест.

Но за да получим root ID за C, трябва първо да извършим union и local update. Canonicalization решава equality detection след построяването на представянето; не доказва, че построяването е евтино.

### Ниво C: noncanonical hashing или fingerprints

Fingerprint може да се използва за бърз кандидатен филтър, но:
- равни fingerprints не доказват равенство при възможни collisions;
- различни fingerprints могат да доказват неравенство само ако hash функцията и encoding гарантират това;
- randomized hashing дава вероятностна, а не безусловно точна гаранция.

За exact OMEGA-ISOP audit резултатите не трябва да представят probabilistic equality като доказано равенство.

## 9. Lifetime и памет

Споделянето намалява дублирането на payload, но въвежда отделен lifetime проблем.

Необходимо е да се различават:
1. logical frontier state на компонент;
2. физически canonical/persistent nodes;
3. component-to-root references;
4. временни union nodes;
5. крайният MinSrc output, ако трябва да остане наличен.

При reference counting или друга точна схема за достижимост:
- възел може да бъде освободен, когато няма живи корени и няма жив родителски възел, който го използва;
- възел, споделян от много корени, остава жив до освобождаването на последната препратка;
- временните възли от неуспешен или вече ненужен union трябва да бъдат reclaim-нати;
- interning таблицата не трябва да държи силна препратка към всички възли завинаги, ако целта е реално освобождаване на памет.

Последната точка е съществена: глобален interning dictionary със силни references може да предотврати освобождаването на иначе мъртви структури. Weak interning, reference counting или epoch-based reclamation са възможни инженерни решения, но техните overhead-и и concurrency условия не се оценяват тук.

Не е доказано, че canonical persistent tree минимизира peak live memory спрямо всички други представяния или schedule-и.

## 10. Доказано / опровергано / нерешено

### Доказано

1. Ако Pred(C)={P} и A_C=EMPTY, тогава F_C=F_P и ptr(C)=ptr(P) е точно.
2. Ако A_C=EMPTY и всички predecessor pointers са еднакви, тогава F_C е същото множество и може да reuse-не този object.
3. Pointer equality е достатъчен сертификат за равенство при коректни immutable objects.
4. Pointer equality не е необходим тест за равенство без canonicalization.
5. Различни predecessor frontier sets могат да имат union, равен на един от тях; следователно identity-only rule пропуска валидни reuse случаи.
6. Фиксиран universe и детерминистично hash-consed persistent segment tree дават exact canonical roots, за които root ID equality е еквивалентно на set equality.
7. Canonical root equality е O(1) след построяване на roots, но построяването и interning имат отделна цена.
8. Persistent sharing изисква lifetime accounting; глобална силна interning таблица може да задържа мъртви възли.

### Не е доказано

1. Универсално O(1) разпознаване на F_C=F_D без canonical construction или проверка на съдържанието.
2. O(1) цена за произволен persistent union.
3. O(f_C), O(log N) или друга обща тясна граница за canonical union.
4. Конкурентност спрямо оптимална offline DAG-aware sharing policy.
5. Минимална peak memory при произволен schedule, recomputation и shared lifetime.
6. Универсално ускорение спрямо AUDIT 33 или AUDIT 34.
7. Subquadratic общо време или lower bound за всички алгоритми.
8. Че deterministic canonicalization е практически по-бърза от materialized sparse/dense варианти.

## 11. Заключение

AUDIT 36 установява точна, но ограничена основа за incremental frontier identity.

Без canonicalization има сигурни reuse случаи, които следват директно от recurrence:
- един predecessor с празен local label;
- няколко predecessor-а, чиито pointers вече са идентични, при липса на нови local pairs.

Тези случаи позволяват да се пренесе същият immutable object без преглед на frontier payload-а.

Само pointer identity обаче не открива всички равни множества. Union на различни predecessor sets може да е равен на един от тях, а различни noncanonical objects могат да съдържат едно и също множество.

Детерминистично hash-consed persistent segment tree дава точна канонична идентичност: равни frontier множества имат един root ID. Това решава equality detection след canonical construction, но не премахва цената на union, interning и lifetime management.

Следователно резултатът е:

**Exact reuse е доказан за структурно очевидните случаи. Exact general equality testing е възможен чрез canonical representation, но общата цена за построяването му остава отворена.**

Това е алгоритмичен резултат в рамките на AUDIT 31 frontier recurrence. Не е промяна на Frozen Core и не е доказателство за универсална конкурентност.

## 12. Следващ отворен въпрос

Следващият audit трябва да анализира persistent union cost:

Може ли recurrence

F_C = UNION_{P IN Pred(C)} F_P UNION New_C

да се реализира с canonical persistent structure, чиято обща цена се ограничава чрез реалния брой нови/променени структурни възли, а не чрез пълния universe N на всяка стъпка?

Трябва да се разграничат:
- disjoint union;
- nested/subset union;
- силно припокриващи се множества;
- много predecessor-и с еднакви canonical roots;
- fan-out и lifetime;
- deterministic interning срещу randomized hashing;
- peak memory при reclaim и recomputation.

Не трябва да се заявява подобрена обща сложност, преди да се докаже bound за броя посетени и създадени възли.

## 13. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
No canonical promotion.
No architectural modification.

---
Край на AUDIT 36.
