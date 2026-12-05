# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 38: EXACT INCLUSION CERTIFICATES AND MULTIWAY PERSISTENT UNION

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** exact subset certificates за canonical persistent segment-tree roots; soundness; construction, verification, storage and lifetime costs; multiway union pruning by inclusion.
**Зависимост:** AUDIT 36 (canonical persistent frontier identity) и AUDIT 37 (persistent union complexity).
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Изследователски въпрос

За два frontier sets A,B SUBSET U и техните canonical persistent roots a,b искаме да решим точно:

A SUBSET B?

Ако е вярно, следва:

A UNION B = B,

така че union може да върне b без да създава нов резултатен root.

Това обаче не е автоматично алгоритмично ускорение. Трябва да се отчете цената за построяване на сертификата, проверката му, повторното използване и паметта му.

AUDIT 37 вече показа, че за recursive canonical union е възможно R(A,B)=0 при Omega(N) traversal. Настоящият audit проверява дали exact inclusion certificate може да избегне тази работа при повторно използване или при предварително известна структурна информация.

Не се прави предположение за uniqueness или универсалност.

## 1. Наследен модел и notation

Запазваме фиксирания universe U=X×C_X, |U|=N, и canonical persistent segment tree от AUDIT 36.

Нека:

- EMPTY е canonical празният root;
- id(T) е точният canonical root ID на множество T;
- S(T) е броят на непразните възли в canonical дървото на T;
- h=ceil(log2 N), при N>=1;
- всяка позиция извън U е нула;
- roots и възлите са immutable;
- вътрешен node ID се интернира по точния tuple (level,left_ID,right_ID).

Няма допускане, че hash fingerprint без проверка е математически точен. Всички равенства на IDs означават равенство на canonical nodes според инварианта на AUDIT 36.

## 2. Дефиниция: exact inclusion query

Дефинираме процедура:

SUBSET(a,b)

която връща TRUE точно когато множеството, представено от a, е подмножество на множеството, представено от b.

Рекурсивните правила са:

1. Ако a=EMPTY, върни TRUE.
2. Ако a=b, върни TRUE.
3. Ако a е непразен, а b=EMPTY, върни FALSE.
4. Ако интервалът е лист и a е непразен, b е непразен, върни TRUE.
5. Иначе провери SUBSET(a.left,b.left) и SUBSET(a.right,b.right).
6. Върни TRUE само ако и двете проверки са TRUE.

За FALSE може да се прекрати при първия намерен лист x, където a(x)=1 и b(x)=0. Този x е witness за A NOT SUBSET B.

Дефинираме Q(a,b) като броя на посетените pair states (node_a,node_b) в едно query без вече наличен cache hit. Terminal states се броят.

## 3. Теорема 1: soundness и completeness на exact inclusion query

За всякакви canonical roots a,b, представляващи A,B SUBSET U:

SUBSET(a,b)=TRUE IFF A SUBSET B.

### Доказателство

Индукция по височината на съответния segment-tree интервал.

Базови случаи:

- Ако a=EMPTY, A няма елементи в интервала и следователно A_interval SUBSET B_interval за всяко B.
- Ако a=b, canonical identity от AUDIT 36 дава равни множества в интервала, следователно включване.
- Ако a е непразен, а b=EMPTY, съществува поне един елемент в A_interval, който не е в B_interval, следователно включване е невярно.
- На лист, когато и двата възела са непразни, битовете са 1 и 1, така че включването е вярно.

За вътрешен интервал, A_interval SUBSET B_interval е еквивалентно на едновременното включване в левия и десния неприпокриващи се подинтервали. По индукционната хипотеза двете рекурсивни проверки са точни. Следователно техният conjunction е точен за целия интервал.

Така процедурата е sound и complete. □

## 4. Теорема 2: структурна цена на един inclusion query

За всякакви A,B SUBSET U:

Q(A,B) <= 1 + S(A).

По-точно, след root call броят на рекурсивните pair states не надхвърля броя на непразните възли в дървото на A.

### Доказателство

Рекурсията се разширява само когато a е непразен, a!=b и b също не е EMPTY.

Всеки разширен pair state съответства на конкретен непразен възел на A. Всеки възел/интервал в дървото на A има точно един родител, следователно може да бъде достигнат най-много веднъж в това query.

Ако a=b или b=EMPTY, рекурсията спира и не посещава децата. Следователно броят на разширените и terminal pair states е ограничен от 1+S(A). □

При f_A=|A|:

S(A) <= min(2M-1, f_A*(h+1)),

където M=2^h.

Следователно:

Q(A,B) = O(1 + min(N, f_A*log(N+1))).

Това е worst-case структурна горна граница за конкретната recursive query, не долна граница за всички методи.

## 5. Exact certificate formats

Разграничаваме два сертификата.

### 5.1. Positive inclusion certificate

За TRUE сертификатът е proof DAG/tree от локални obligations:

(node_a,node_b,interval).

Всеки obligation е удостоверен по един от следните начини:

- a=EMPTY;
- a=b;
- листът има (1,1);
- вътрешният node има два положителни child obligations.

Положителният сертификат трябва да покрие всички непразни части на A, които не са елиминирани чрез точна node identity.

Независим verifier може да провери сертификата чрез точни node IDs и child links. При съхранени node IDs и директен достъп до децата проверката е O(K), където K е броят на proof obligations. В най-лошия случай K=O(S(A)).

### 5.2. Negative inclusion certificate

За FALSE е достатъчен witness leaf x с:

A(x)=1
B(x)=0.

За проверка се следват двата root-to-leaf пътя до x и се проверяват точните leaf bits.

Проверка на witness струва O(h+1)=O(log(N+1)) node accesses при директен достъп до децата.

Negative witness не е доказателство за всички различия; той доказва само, че inclusion е невярно.

## 6. Теорема 3: валидност на certificate при persistent reuse

Нека roots a,b са immutable canonical roots и сертификатът удостоверява A SUBSET B.

Тогава сертификатът остава валиден при произволно създаване на нови persistent roots, стига проверяваните root IDs да останат точно a и b и старите възли да останат достъпни.

### Доказателство

Сертификатът е твърдение за точните множества, кодирани от a и b. Immutable node structure означава, че съдържанието и child links на тези IDs не се променят. Създаването на други persistent roots не променя A или B. Следователно истинността на A SUBSET B остава непроменена. □

Това е lifetime стабилност за неизменени root IDs. Не е валидно да се пренася сертификат към нов root само защото новият root е получен чрез update от стария.

За нов root ID трябва:
- нов exact query; или
- отделно доказателство за наследяване/трансформиране на сертификата.

Такова общо incremental certificate-update theorem не се заявява тук.

## 7. Теорема 4: multiway union чрез inclusion pruning

Нека има крайно семейство от roots T_1,...,T_d.

Изчисляваме точната relation SUBSET(T_i,T_j) за сравняваните двойки.

Премахваме root T_i, ако съществува j!=i, за което:

T_i SUBSET T_j.

След премахването union на останалите roots е равен на union на всички първоначални roots.

### Доказателство

Ако T_i SUBSET T_j, тогава:

T_i UNION T_j = T_j.

Следователно премахването на T_i не променя union на цялото семейство. Прилагаме това равенство последователно за всеки премахнат root. Крайният union е непроменен. □

Това доказва коректността на pruning, но не доказва, че pruning е по-евтино от директен multiway union.

### Pairwise comparison cost

При проверка на всички подредени двойки i!=j, без reuse на pair-state cache:

Q_total <= O(d * SUM_i S(T_i) + d^2).

Границата следва от Q(T_i,T_j)<=1+S(T_i) за всяка от най-много d-1 проверки с фиксиран ляв root T_i.

Това е консервативна горна граница. Точната цена зависи от ранното прекратяване, еднаквите roots и кешираните pair states.

След pruning може да останат множество несравними по inclusion roots. Няма гаранция, че остава един root или че останалият брой е малък.

## 8. Кога certificate действително спестява union работа

Нека C(A,B) е цената за построяване на положителен inclusion certificate, а U(A,B) е цената на директния recursive union.

Ако сертификатът вече съществува и е валиден за точните root IDs, union може да върне superset root чрез O(1) root-level decision, без да изпълнява recursive union traversal.

Ако сертификатът още не съществува, общата цена е:

C(A,B) + O(1).

Това е полезно спрямо директния union само когато:

C(A,B) + O(1) < U(A,B),

или когато сертификатът се използва повторно достатъчно много пъти, така че construction cost се амортизира.

AUDIT 37 дава допустим nested case, където A SUBSET B, резултатът на union е B, но recursive union може да посети Omega(N) възли. Exact inclusion query за този nested case може също да посети Theta(S(A))=Theta(N) възли при конкретната структура.

Следователно certificate не гарантира еднократно ускорение. Основното му потенциално предимство е повторното използване на вече построено доказателство.

## 9. Memoization по exact root-pair IDs

Може да се кешира резултатът на query по насочен ключ:

(id(A),id(B)).

Насочен е, защото A SUBSET B не е еквивалентно на B SUBSET A.

Cache entry може да съдържа:
- TRUE плюс positive proof reference;
- FALSE плюс negative witness;
- точните root IDs, към които се отнася.

При immutable roots кеширан резултат не става невалиден поради updates на други roots.

Ако P е броят на различните root-pair keys, реално заявени през даден период, броят на top-level query computations е най-много P. Вътрешните pair-state memoization може допълнително да споделя работа, но това изисква отделен exact cache и отделно memory accounting.

Не следва, че P е малък. Не следва и че pair cache намалява общата работа, ако всяка заявка е нова.

## 10. Памет и lifetime accounting

Нека:
- K+ е броят на съхранените positive proof obligations;
- K- е броят на съхранените negative witnesses;
- P_cache е броят на top-level root-pair entries.

Тогава certificate storage е:

O(K+ + K- + P_cache)

machine references/records, без да се брои основният persistent tree.

В най-лошия случай положителните proof obligations за една двойка могат да бъдат O(S(A)). Ако се съхраняват сертификати за много root pairs, общата памет може да нарасне до сумата на размерите им.

Ако certificates държат strong references към старите roots и възли, те могат да удължат lifetime на persistent nodes. Следователно memory accounting трябва да включва:

M_total = M_tree_live + M_certificate + M_pair_cache.

Не се твърди, че certificate storage е bounded само чрез броя на текущите roots.

Възможни политики за reclaim:
1. ограничен LRU/cache lifetime;
2. reference counting на roots и certificate entries;
3. epoch-based eviction;
4. съхраняване само на компактни root-pair резултати, когато proof re-verification е допустимо.

Тези политики са implementation alternatives, не част от Frozen Core и не са доказани като оптимални.

## 11. Контрамодели за недостатъчни summaries

### 11.1. Cardinality не доказва inclusion

Нека:

A={0,2,4}
B={0,3,4}.

Тогава:

|A|=|B|=3,

но:

A NOT SUBSET B.

Следователно равен cardinality не доказва inclusion.

### 11.2. Cardinality plus minimum and maximum не доказва inclusion

За същите множества:

min(A)=min(B)=0
max(A)=max(B)=4
|A|=|B|=3,

но inclusion е невярно.

Така summary (cardinality,min,max) е недостатъчен.

### 11.3. Coarse block occupancy не доказва inclusion

Нека два елемента са в един и същ coarse block. Summary, който пази само дали block-ът е празен или непразен, не различава:

A={0}
B={1}

когато 0 и 1 са в същия block.

Тогава coarse occupancy summaries са равни, но A NOT SUBSET B.

За произволна фиксирана coarse partition може да се изберат различни позиции в един block, които дават еднакъв summary и различен inclusion резултат.

### 11.4. Fingerprint без exact verification не е доказателство

Равенство на finite hash/fingerprint стойности само по себе си не доказва равенство на множества, освен ако в самия математически модел няма доказана injectivity на fingerprint mapping.

Такава injectivity не е предпоставка на настоящия audit.

Следователно fingerprint може да служи като filter, но не като exact certificate без последваща точна проверка или отделно доказателство за injectivity.

## 12. Доказано / опровергано / нерешено

### Доказано

1. Recursive SUBSET query е sound и complete за canonical persistent roots.
2. Q(A,B)<=1+S(A).
3. Positive certificate може да бъде представен като proof DAG/tree от exact node-pair obligations.
4. Negative certificate се свежда до witness x с A(x)=1 и B(x)=0.
5. Immutable exact root IDs правят вече доказан inclusion relation стабилен през несвързани persistent updates.
6. Премахването на T_i при доказано T_i SUBSET T_j запазва multiway union.
7. Pairwise inclusion pruning е коректно, но worst-case comparison cost е O(d*SUM_i S(T_i)+d^2) без reuse.
8. Cardinality, min/max и coarse block occupancy summaries сами по себе си не доказват inclusion.
9. Fingerprint equality без injectivity или exact verification не е математическо доказателство за inclusion.
10. Certificate може да спести повторен union traversal, когато е вече наличен и съвпада с точните root IDs.

### Опровергано

Не следва твърдението:

"Наличието на exact inclusion certificate гарантира по-ниска обща цена за първата union операция."

Certificate construction може да струва Theta(S(A)), а union също може да има същия порядък. Еднократно ускорение не е гарантирано.

Не следва и твърдението:

"Pairwise inclusion pruning винаги намалява броя на оставащите roots до малък брой."

Множество roots могат да бъдат pairwise incomparable.

### Нерешено

1. Може ли positive certificate да се update-ва инкрементално при специфични local persistent updates с цена, ограничена от броя на променените пътища?
2. Кои точно update операции позволяват sound certificate transformation?
3. Може ли multiway union да използва shared proof DAG, който е асимптотично по-малък от отделните pair certificates?
4. Има ли класове DAG/frontier inputs, в които pairwise pruning дава доказано по-ниска обща цена от largest-support-first fold?
5. Може ли да се ограничи P_cache или K+ чрез свойства на вече определения OMEGA-ISOP домейн?
6. Какъв е точният amortized tradeoff между certificate retention, pair-cache hits и persistent node reclamation?
7. Няма доказана универсална sublinear-in-N цена за първоначално inclusion query.
8. Няма доказана универсална полза от inclusion pruning спрямо директен union.

## 13. Заключение

AUDIT 38 затваря точността на inclusion test за canonical persistent roots и дава точни структурни граници за конкретната recursive процедура.

Основните формули са:

Q(A,B) <= 1 + S(A)

и, за pairwise pruning на d roots:

Q_total <= O(d*SUM_i S(T_i) + d^2).

Exact inclusion certificate е математически sound. При immutable roots той остава валиден за същите root IDs. Ако вече е наличен, може да замени повторен union traversal с root-level reuse.

Но построяването на сертификата не е безплатно. За първа проверка може да струва Theta(S(A)); следователно не е доказано общо ускорение. Multiway pruning е коректно, но може да изисква квадратичен брой root comparisons и да остави всички roots, когато те са pairwise incomparable.

Следователно AUDIT 38 установява exact correctness и bounded structural cost, но не затваря общия amortized complexity на persistent union.

## 14. Следващ отворен въпрос: AUDIT 39

Изследвай incremental inclusion-certificate maintenance само за update класове, които произтичат от съществуващата recurrence:

I_C = UNION {F_P : P IN Pred(C)}
New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}
F_C = I_C UNION New_C.

Въпросът е дали certificate за A SUBSET B може да се трансформира след persistent point additions, без пълно повторно query.

Задължително:
- дефинирай допустим update клас;
- докажи soundness на трансформацията;
- дай точна update cost;
- провери add-only и mixed cases поотделно;
- изгради контрамодел, ако локалната информация е недостатъчна;
- отчети certificate memory и node lifetime;
- не променяй recurrence или Frozen Core.

## 15. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
No canonical promotion.
No architectural modification.

---
Край на AUDIT 38.
