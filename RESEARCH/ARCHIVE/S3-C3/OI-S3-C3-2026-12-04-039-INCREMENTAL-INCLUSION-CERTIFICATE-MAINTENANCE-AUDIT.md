# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 39: INCREMENTAL INCLUSION-CERTIFICATE MAINTENANCE

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** exact preservation and update of inclusion certificates under point additions and deletions of canonical persistent frontier sets; soundness; update and verification cost; countermodels; memory and lifetime.
**Зависимост:** AUDIT 36 (canonical persistent frontier identity), AUDIT 37 (persistent union complexity), AUDIT 38 (exact inclusion certificates).
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Въпрос и граница на модела

AUDIT 38 доказа точна процедура за:

A SUBSET B.

Тук разглеждаме дали вече доказаното включване може да се поддържа при промяна на двата множества, без пълно повторно SUBSET query.

Това е audit на update върху persistent set roots. Не променя frontier recurrence и не приема, че произволна промяна на condensation DAG или labels е add-only.

Наследената recurrence остава:

I_C = UNION {F_P : P IN Pred(C)}

New_C = {(x,C) : x IN A_C AND
         няма (x,S) IN I_C}

F_C = I_C UNION New_C.

Локалният член New_C е добавъчен за конкретната обработка на C. Сам по себе си този факт НЕ доказва, че произволна промяна на входния DAG, labels или predecessor relation поражда само additions. Затова резултатите по-долу важат за изрично зададени point-update batches върху представените множества.

## 1. Означения и точен update модел

Нека A,B SUBSET U са множества, представени с immutable canonical roots a,b от AUDIT 36.

Предполага се, че преди update имаме точен положителен certificate:

A SUBSET B.

Един update batch се задава чрез четири крайни множества от позиции:

- I_A: позиции, добавени към A;
- D_A: позиции, премахнати от A;
- I_B: позиции, добавени към B;
- D_B: позиции, премахнати от B.

За всеки от A и B приемаме net-normalized batch:

I_A intersect D_A = EMPTY
I_B intersect D_B = EMPTY.

Така:

A' = (A \ D_A) UNION I_A
B' = (B \ D_B) UNION I_B.

Всички четири delta sets са известни точно. Updates се прилагат към immutable roots чрез persistent point updates.

Нека h=ceil(log2 N), N=|U|>=1. Точна membership заявка в canonical segment tree струва O(h+1)=O(log(N+1)) node accesses.

## 2. Основна теорема: точен критерий за запазване на включването

При предпоставката A SUBSET B:

A' SUBSET B'

IFF

I_A SUBSET B'
AND
D_B intersect (A \ D_A) = EMPTY.

Еквивалентна форма:

I_A SUBSET B'
AND
D_B intersect A' = EMPTY.

### Доказателство

(=>) Ако A' SUBSET B', всяка новодобавена позиция от I_A принадлежи на A', следователно принадлежи на B'. Значи I_A SUBSET B'.

Също така, ако x IN D_B intersect A', тогава x IN A', но x NOT IN B', защото x е премахнат от B и не може едновременно да е добавен в B поради net-normalized batch. Това противоречи на A' SUBSET B'. Следователно D_B intersect A'=EMPTY.

(<=) Нека x IN A'. Има два случая.

1. x IN I_A. От I_A SUBSET B' следва x IN B'.
2. x NOT IN I_A. Тогава x IN A \ D_A. От старото A SUBSET B следва x IN B. Ако x NOT IN B', то понеже x не е новоизтрито от A, единствената причина да липсва от B' е x IN D_B. Тогава x IN D_B intersect (A \ D_A), което противоречи на условието.

Следователно всеки x IN A' принадлежи на B', тоест A' SUBSET B'. □

Теоремата е точна за произволни крайни delta sets в зададения update модел. Не изисква A или B да са sparse, disjoint или antichain.

## 3. Теорема: incremental certificate transformation

Нека Cert(A,B) е валиден positive inclusion certificate от AUDIT 38.

След update batch:

1. Построй новите canonical roots a' и b'.
2. За всяко x IN I_A провери membership x IN B'.
3. За всяко x IN D_B провери membership x NOT IN A'.
4. Ако всички проверки са успешни, издай Cert'(A',B').

Тогава Cert'(A',B') е sound:

Cert'(A',B') => A' SUBSET B'.

Всъщност при exact membership проверките и валидния стар certificate, успешният резултат е еквивалентен на A' SUBSET B' по Теорема 1.

### Доказателство

Стъпки 2 и 3 удостоверяват точно:

I_A SUBSET B'
и
D_B intersect A'=EMPTY.

Теорема 1 дава A' SUBSET B'. □

Това е трансформация на положителен сертификат при известен точен delta batch. Не е автоматично преобразуване на стар proof tree без проверки.

## 4. Цена на incremental maintenance

Нека:

p_A=|I_A|,
r_A=|D_A|,
p_B=|I_B|,
r_B=|D_B|.

### 4.1. Цена за построяване на новите roots

При persistent segment tree и point updates:

T_roots =
O((p_A+r_A+p_B+r_B)*(h+1)*T_intern),

където T_intern е цената за canonical node interning.

При deterministic balanced map с M_int interned nodes:

T_intern=O(log(M_int+1)).

Следователно:

T_roots =
O((p_A+r_A+p_B+r_B)
  * log(N+1)
  * log(M_int+1)).

Това е консервативна оценка за отделни point updates. Споделените пътища могат да намалят реалния брой нови nodes, но не приемаме такова намаление в общата граница.

### 4.2. Цена за проверка на delta obligations

Проверките са:
- p_A membership queries в B';
- r_B membership queries за отсъствие от A'.

Затова:

T_check =
O((p_A+r_B)*log(N+1)).

Броят на проверките не зависи от |A| или |B|, а от броя на потенциалните нарушения:
- нови елементи на лявото множество;
- премахнати елементи от дясното множество.

### 4.3. Обща цена

За описаната реализация:

T_incremental =
O((p_A+r_A+p_B+r_B)
  * log(N+1)*log(M_int+1)
  + (p_A+r_B)*log(N+1)).

Това е цена за update на roots и certificate. Не включва последващ union, който може да използва Cert'(A',B') за O(1) root-level reuse.

Ако roots вече са построени от друга процедура, допълнителната certificate-maintenance цена е само T_check.

## 5. ADD-ONLY случай

Нека D_A=D_B=EMPTY.

Тогава:

A'=A UNION I_A
B'=B UNION I_B.

От основната теорема:

A' SUBSET B'
IFF
I_A SUBSET B'.

Следствия:

### 5.1. Само B се увеличава

Ако I_A=EMPTY, тогава:

A SUBSET B UNION I_B.

Старият certificate се запазва без membership query. Новият root на B не може да наруши вече вярното включване.

Certificate transformation cost за самото отношение е O(1), при условие че старите root IDs и certificate reference остават достъпни.

### 5.2. Само A се увеличава

Ако I_B=EMPTY, трябва да се провери:

I_A SUBSET B.

Проверката струва:

O(|I_A|*log(N+1)).

Не е необходимо повторно да се сканира старото A.

### 5.3. A и B се увеличават едновременно

Трябва да се провери:

I_A SUBSET (B UNION I_B).

За всяко x IN I_A се прави membership query в новия B' root. Това автоматично отчита и новите позиции от I_B.

Цена:

O(|I_A|*log(N+1)).

Не е необходимо отделно да се проверяват позициите от I_B, защото additions само към дясното множество не могат да нарушат inclusion.

### Теорема 2: add-only certificate soundness

При старо A SUBSET B и add-only updates, ако всяка позиция от I_A присъства в B', тогава A' SUBSET B'.

Доказателството е непосредствен частен случай на Теорема 1. □

## 6. MIXED updates

При additions и deletions едновременно, старият certificate не е достатъчен.

Точните потенциални нарушения са само два вида:

1. позиция, новодобавена в A, която липсва в B';
2. позиция, премахната от B, която все още присъства в A'.

Следователно са достатъчни и необходими проверките:

FOR EACH x IN I_A: x IN B'
FOR EACH x IN D_B: x NOT IN A'.

Тук D_A и I_B могат да влияят върху резултата, но не създават други класове нарушения:
- D_A може само да премахне ляв елемент и следователно не нарушава inclusion;
- I_B може само да добави десен елемент и следователно не нарушава inclusion;
- D_B е опасно само за елементи, които остават в A';
- I_A е опасно само за елементи, които не са в B'.

Така mixed updates се обработват точно, без пълно повторно SUBSET query, когато delta sets са достъпни.

## 7. Контрамодели за пренасяне на стар certificate без проверки

### 7.1. ADD-only: добавяне само в A

Нека:

A={0}
B={0}

и старият certificate удостоверява A SUBSET B.

Добавяме:

I_A={1}
I_B=EMPTY.

Тогава:

A'={0,1}
B'={0}

и:

A' NOT SUBSET B'.

Следователно старият certificate не може автоматично да се пренесе при произволно добавяне към лявата страна.

### 7.2. MIXED: изтриване от B

Нека:

A={0,1}
B={0,1}

Премахваме:

D_B={1}
D_A=EMPTY
I_A=I_B=EMPTY.

Тогава:

A'={0,1}
B'={0}

и включването е невярно.

Следователно mixed update изисква проверка на премахнатите от B позиции срещу новото A'.

### 7.3. Защо проверка само на I_A е недостатъчна при mixed updates

Нека:

A=B={0,1}
D_B={1}
I_A=EMPTY.

Тогава всички проверки върху I_A минават вакуумно, но A'={0,1}, B'={0}, следователно inclusion е невярно.

Необходимо е и условието D_B intersect A'=EMPTY.

## 8. Certificate representation и verifier

Компактно incremental certificate може да съдържа:

- старите root IDs (id(A),id(B));
- новите root IDs (id(A'),id(B'));
- точните delta sets или техен immutable reference;
- positive membership obligations за всеки x IN I_A;
- negative membership obligations за всеки x IN D_B;
- препратка към стария Cert(A,B).

Verifier:
1. проверява, че старият certificate е валиден за старите root IDs;
2. проверява точните root IDs на новите roots;
3. проверява всяка membership/absence obligation по новите roots;
4. приема само ако всички obligations са изпълнени.

При директен достъп до segment-tree children verifier cost е:

O((p_A+r_B)*(h+1)).

Ако certificate пази само delta positions и root IDs, verifier повтаря membership path checks. Ако пази пълните root-to-leaf paths, certificate storage е O((p_A+r_B)*(h+1)) node references, но повторната проверка може да е O(p_A+r_B) сравнения след проверка на root binding и node identity.

Не се твърди, че съхраняването на paths е по-изгодно от повторното им извличане.

## 9. Lifetime и памет

Incremental certificate може да задържи:
- стария certificate;
- старите roots;
- новите roots;
- delta sets;
- membership proof paths.

Ако се пази цялата история на certificate transformations, броят на записите може да нарасне с броя на update batches, дори когато текущите roots са малки.

Нека:
- L е броят на задържаните certificate-chain records;
- K е общият брой съхранени delta obligations;
- P е броят на root-pair cache entries;
- M_tree е броят на live persistent nodes.

Тогава отделната памет за certificate metadata е:

O(L + K + P)

machine records, или O(K*(h+1)+L+P), ако се съхраняват всички explicit root-to-leaf proof paths.

Общото live memory accounting трябва да включва:

M_total =
M_tree
+ M_certificate
+ M_pair_cache
+ M_delta.

Certificate references могат да удължат живота на старите roots и техните child nodes. Следователно node reclamation не може да игнорира proof references.

Допустими reclaim политики:
- освобождаване на стар certificate chain след създаване и проверка на нов self-contained certificate;
- bounded cache retention;
- reference counting на roots, proof nodes и delta records;
- периодично преизчисляване на certificate, ако chain memory надхвърли избран budget.

Нито една от тези политики не е доказана като универсално оптимална.

## 10. Връзка със съществуващата frontier recurrence

В recurrence:

I_C = UNION {F_P : P IN Pred(C)}
New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}
F_C = I_C UNION New_C.

При фиксиран вече изчислен I_C, New_C е набор от point additions към I_C. Ако се разглежда само тази локална стъпка като update на множество:

A=I_C
B=някакъв superset certificate target,

то добавките New_C към лявата страна трябва да бъдат проверени спрямо B', освен ако структурата на recurrence или наличен сертификат доказва membership предварително.

Но recurrence не дава сама по себе си произволен certificate A SUBSET B за всеки frontier pair. Такъв certificate трябва да бъде установен отделно.

При промяна на predecessor roots, самият I_C може да се увеличи. При фиксирани universe и монотонно добавяне на predecessor frontier pairs това е add-only update. Ако се допуска промяна на DAG, labels или source identity, не е доказано, че frontier updates са само additions. Тогава трябва да се използва mixed-update моделът или да се докаже отделна структурна монотонност.

Това разграничение предотвратява неправомерното пренасяне на add-only theorem към променен OMEGA-ISOP input.

## 11. Доказано / опровергано / нерешено

### Доказано

1. При старо A SUBSET B, точният критерий за A' SUBSET B' е:
   I_A SUBSET B' и D_B intersect A'=EMPTY.
2. За add-only updates е достатъчно да се провери I_A SUBSET B'.
3. Добавяния само към B запазват inclusion без нова membership проверка.
4. Deletions само от A не могат да нарушат inclusion.
5. При mixed updates са достатъчни и необходими проверките на новите A позиции и изтритите B позиции.
6. Incremental certificate transformation е sound при exact membership obligations.
7. Проверочната цена е O((|I_A|+|D_B|)*log(N+1)).
8. Новите persistent roots имат отделна point-update/interner цена.
9. Immutable root IDs и proof references изискват lifetime accounting.
10. Резултатът важи за произволни крайни point-update batches в зададения фиксиран universe.

### Опровергано

1. Стар positive inclusion certificate не може автоматично да се пренася при произволни additions към A.
2. При mixed updates не е достатъчно да се проверяват само новите A позиции; deletions от B могат да нарушат inclusion.
3. Самият факт, че локалният New_C член на recurrence е добавъчен, не доказва, че произволни промени на целия OMEGA-ISOP input са add-only.

### Нерешено

1. Може ли membership obligations за много frontier roots да се споделят чрез общ proof DAG с по-нисък memory overhead?
2. Може ли exact certificate да се обновява за цял predecessor fan-in без отделни проверки за всяка delta позиция?
3. Има ли recurrence-specific invariant, който да докаже I_A SUBSET B' без pointwise membership queries за конкретен клас predecessor configurations?
4. Какъв е оптималният tradeoff между proof-chain retention и периодично recomputation?
5. Може ли да се докаже амортизирана граница, която зависи от общия брой нови frontier pairs, а не от броя update batches?
6. Не е доказана универсална цена под O((|I_A|+|D_B|)*log N) за произволни updates.

## 12. Заключение

AUDIT 39 доказва точен incremental maintenance criterion за вече удостоверено включване A SUBSET B.

Основната формула е:

A' SUBSET B'
IFF
I_A SUBSET B'
AND
D_B intersect A' = EMPTY.

Тя дава асиметрична update цена:

T_check = O((|I_A|+|D_B|)*log(N+1)).

При add-only updates проверяваме само новите елементи на A. Добавянията към B са безопасни. При mixed updates трябва допълнително да проверим дали някой елемент, премахнат от B, остава в A'.

Получихме exact certificate transformation без пълно повторно inclusion query, при условие че delta sets са налични и старият certificate е валиден. Това не е универсално ускорение: ако delta sets са големи, проверката може да е също голяма; ако update batch произтича от промяна на DAG или labels, add-only характерът трябва да бъде доказан, а не предположен.

## 13. Следващ отворен въпрос: AUDIT 40

Изследвай recurrence-specific inclusion certificates при predecessor fan-in:

I_C = UNION {F_P : P IN Pred(C)}
New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}
F_C = I_C UNION New_C.

Въпросът е дали структурата на frontier sets и source identities позволява exact inclusion между predecessor roots да се доказва или поддържа чрез shared structural evidence, така че да се намалят pairwise inclusion checks и persistent union work.

Задължително:
- фиксирай точния клас predecessor configurations;
- използвай само вече дефинираните frontier semantics;
- докажи всяко inclusion implication;
- дай контрамодел срещу прекалено силно правило;
- отчети построяване, проверка, update, memory и lifetime;
- сравни срещу AUDIT 37 largest-support-first fold и AUDIT 38 pairwise pruning;
- не променяй Frozen Core и recurrence.

## 14. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
No canonical promotion.
No architectural modification.

---
Край на AUDIT 39.
