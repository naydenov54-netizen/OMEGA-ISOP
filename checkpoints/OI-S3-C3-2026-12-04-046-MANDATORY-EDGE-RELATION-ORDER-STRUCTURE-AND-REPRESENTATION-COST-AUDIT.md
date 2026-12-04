# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 46: MANDATORY-EDGE RELATION, ORDER STRUCTURE, AND REPRESENTATION COST

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обект:** pair-specific mandatory-edge sets in a fixed finite DAG; exact relation to single-edge deletion; order structure; representation size; monotonicity under one-edge updates.
**Зависимости:** AUDIT 42, AUDIT 43, AUDIT 45.
**Governance:** Frozen Core, Volume V, Theorem Registry, F.5 administrative closure record 010 и frontier recurrence остават непроменени.

---

## 0. Изследователски въпрос

AUDIT 45 доказва, че за единично deletion e=(u,v) загубата на достижимост на candidate pair (a,b) има точен SINGLE-EDGE CUT CERTIFICATE.

Следващият въпрос е дали всички такива deletion-зависимости могат да бъдат представени предварително чрез една pair-specific структура:

Mandatory_G(a,b) = множеството от ребрата, чието индивидуално изтриване премахва достижимостта между a и b.

Търсим:
1. точната връзка между Mandatory и R_e^-;
2. вътрешната подредба на Mandatory(a,b);
3. поведението при insertion/deletion;
4. размера на изричното съхраняване;
5. дали структурните факти доказват глобална компактна репрезентация.

**Предварителен резултат:** точната pair-edge relation и нейната линейна подредба са доказуеми. Изричното съхраняване може да има cubic incidence size дори при линеен DAG. Това опровергава евтиността на наивното pair-by-pair съхраняване, но не доказва невъзможност за компресирано представяне.

## 1. Модел и дефиниции

Нека:

G=(V,E)

е фиксиран краен DAG, n=|V|, m=|E|.

Reach_G е рефлексивната достижимост.

За e IN E:

G-e=(V,E\{e}).

За всяка ordered pair (a,b) дефинираме:

Mandatory_G(a,b) =
{e IN E :
 a Reach_G b
 AND
 NOT(a Reach_G-e b)}.

Ако a NOT Reach_G b, тогава:

Mandatory_G(a,b)=EMPTY.

При a=b рефлексивната достижимост се запазва след всяко edge deletion, така че:

Mandatory_G(a,a)=EMPTY.

За reachable pair (a,b), Mandatory_G(a,b) е множеството от всички ребра, които принадлежат на всеки насочен път от a до b.

Това следва от еквивалентността:

e IN Mandatory_G(a,b)
IFF
няма a-to-b path в G-e
IFF
всеки a-to-b path в G използва e.

Последната еквивалентност използва, че G-e се получава чрез премахване само на e.

## 2. Теорема 1: точна връзка с deletion loss

Нека e=(u,v) IN E и:

C_e(G)=Anc_G(u) × Desc_G(v)

R_e^-(G)=C_e(G) \ Reach_G-e.

Тогава:

R_e^-(G)
=
{(a,b) IN C_e(G) :
 e IN Mandatory_G(a,b)}.

### Доказателство

Вземаме произволна (a,b) IN C_e(G).

По дефиницията на candidate rectangle има път:

a ->* u -> v ->* b

в G. Следователно a Reach_G b.

По дефиницията на R_e^-:

(a,b) IN R_e^-
IFF
NOT(a Reach_G-e b).

Понеже a Reach_G b, последното е еквивалентно на:

e IN Mandatory_G(a,b).

Така равенството е доказано. □

### Следствие 1.1: exact edge-index view

За всяко e IN E можем да дефинираме:

MIndex_G(e) =
{(a,b) IN V×V : e IN Mandatory_G(a,b)}.

Тогава:

R_e^-(G)=C_e(G) INTERSECT MIndex_G(e).

Това е точна set identity.

Тя не доказва, че MIndex_G(e) може да бъде построен или извлечен евтино. Ако MIndex_G(e) се генерира чрез проверка на всички pairs, candidate scan проблемът може само да бъде преместен в preprocessing.

## 3. Теорема 2: mandatory edges са линейно подредени по всеки pair

Нека a Reach_G b.

За две различни ребра e,f IN Mandatory_G(a,b), дефинираме:

e PRECEDES_(a,b) f

ако e се среща преди f във всеки насочен път от a до b.

Тогава PRECEDES_(a,b) е строга линейна наредба върху Mandatory_G(a,b).

### Доказателство

**Сравнимост.**

Вземаме произволен a-to-b path P. Той съдържа e и f, защото и двете са mandatory. В P едното ребро се среща преди другото.

Трябва да покажем, че редът не може да се обърне в друг a-to-b path.

Нека e=(x,y), f=(p,q).

Да допуснем, че има път P1, в който e е преди f. Тогава съществува насочен сегмент от y до p, т.е. y Reach_G p.

Ако има друг път P2, в който f е преди e, тогава q Reach_G x.

Заедно с ребрата x->y и p->q получаваме насочен цикъл:

x -> y ->* p -> q ->* x.

Това противоречи на DAG условието.

Следователно редът е един и същ във всички a-to-b paths.

**Транзитивност.**

Ако e PRECEDES f и f PRECEDES g, всяка a-to-b path съдържа e преди f и f преди g. Следователно e PRECEDES g.

**Ирефлексивност.**

Ребро не може да се среща преди самото себе си в прост насочен път в DAG.

Следователно relation е строга линейна наредба върху Mandatory_G(a,b). □

### Следствие 2.1

За всяка reachable pair всички mandatory edges могат да се запишат в последователност:

Mandatory_G(a,b)=(e_1,e_2,...,e_r)

според реда, в който се срещат по всеки a-to-b path.

Тази последователност е математически определена от G,a,b. Не се твърди, че има единствена глобална encoding или единствен начин за съхраняване.

### Ограничение: mandatory edges не е задължително да са непрекъснат сегмент на избран path

Контрамодел:

a -> p
p -> q
p -> r -> q
q -> b

Нека e1=(a,p), e2=(q,b).

Всеки a-to-b path използва e1 и e2, но между тях има алтернативни пътища p->q и p->r->q.

Следователно:

Mandatory_G(a,b)={e1,e2}.

По избрания path a->p->q->b mandatory edges са първото и последното ребро, но междинното ребро (p,q) не е mandatory.

Затова общата структура не може без допълнителна информация да се кодира като един непрекъснат edge interval по избран path. Тя е подредена подмножина, не непременно interval.

## 4. Теорема 3: монотонност при единичен deletion за оцелели pairs

Нека e IN E и G'=G-e.

Ако a Reach_G' b, тогава:

Mandatory_G(a,b) \ {e}
SUBSET
Mandatory_G'(a,b).

### Доказателство

Вземаме f IN Mandatory_G(a,b), f!=e.

Всеки a-to-b path в G използва f.

Всеки a-to-b path в G' е също a-to-b path в G, понеже G' има подмножество от ребрата на G.

Следователно всеки a-to-b path в G' използва f.

Значи f IN Mandatory_G'(a,b). □

### Интерпретация

При deletion, ако pair оцелява:
- старите mandatory edges, различни от изтритото e, остават mandatory;
- могат да се появят нови mandatory edges, защото алтернативни пътища са премахнати;
- изтритото e вече не принадлежи на E(G') и не е член на новото mandatory множество.

Така deletion може да увеличи mandatory set за surviving pair, но не може да премахне старо оцеляло mandatory ребро.

Ако pair не оцелява, Mandatory_G'(a,b)=EMPTY по дефиницията за unreachable pair. За тази pair не се прилага включването от теоремата.

## 5. Теорема 4: монотонност при insertion

Нека e=(u,v) NOT IN E и G+=(V,E UNION {e}) остава DAG.

За всяка pair с a Reach_G b:

Mandatory_G+(a,b)
SUBSET
Mandatory_G(a,b).

### Доказателство

Всяко старо a-to-b path остава path в G+.

Ако ребро f не е mandatory в G, съществува стар a-to-b path, който не използва f.

Този path остава валиден в G+, следователно f не може да стане mandatory след insertion.

Значи всяко mandatory ребро в G+ за стара reachable pair е било mandatory и в G. □

### Следствие 4.1: новите reachable pairs

Ако a NOT Reach_G b, но a Reach_G+ b, тогава:

e IN Mandatory_G+(a,b).

Доказателство: всеки нов a-to-b path трябва да използва единственото добавено ребро e, защото без e пътят би съществувал в G. Следователно e е mandatory за новата pair. □

### Интерпретация

При insertion:
- за вече reachable pairs mandatory sets могат само да се свиват;
- новите reachable pairs задължително имат новото ребро e като mandatory;
- други ребра също могат да бъдат mandatory за новата pair.

Това е exact monotonicity result за едно insertion, което запазва DAG.

## 6. Теорема 5: explicit pair-edge incidence може да бъде cubic

Дефинираме размера на изричното pair-edge представяне:

I(G)=
SUM_{(a,b) IN V×V}
|Mandatory_G(a,b)|.

Тук всяка ordered pair се брои веднъж, а всяко mandatory ребро за нея е отделна incidence.

### Контрамодел: насочена верига

Нека:

V={v_1,...,v_n}

E={(v_i,v_(i+1)) : 1<=i<n}.

Това е DAG с:

|V|=n
|E|=n-1.

За всяка i<j:

Mandatory_G(v_i,v_j)
=
{(v_k,v_(k+1)) : i<=k<j}.

Следователно:

I(G)
=
SUM_{1<=i<j<=n}(j-i).

Преобразуваме:

I(G)
=
SUM_{d=1}^{n-1} d*(n-d)

=
n(n-1)(n+1)/6

=
(n^3-n)/6.

Значи:

I(G)=Theta(n^3)

при граф с n върха и n-1 ребра.

### Извод

Изричното съхраняване на всеки pair-edge mandatory incidence няма универсална O(n^2) или O(nm) гаранция. В най-прост DAG може да изисква Theta(n^3) incidences.

Това опровергава наивното предположение, че pair-specific mandatory lists винаги са евтини за материализиране.

### Важно ограничение на контрамодела

Верижният DAG има силна регулярност. Същата информация може да бъде кодирана чрез endpoints (i,j), без да се записва всяко ребро за всяка pair.

Следователно контрамоделът доказва голям размер на explicit incidence expansion, но НЕ доказва:
- долна граница Theta(n^3) за всяка encoding;
- невъзможност за компресия;
- необходимост от cubic memory за всяка структура;
- липса на по-добро глобално представяне.

## 7. Множествено споделяне и source labels

Нека X е множеството labels, а:

S_x SUBSET V

е source set за label x според AUDIT 42/43.

Source-projected loss при deletion e е:

K_e^- =
SUM_{x IN X}
|R_e^-(G) INTERSECT (S_x×S_x)|.

От Теорема 1:

K_e^- =
SUM_{x IN X}
|{(a,b) IN S_x×S_x :
 e IN Mandatory_G(a,b)}|.

Това е exact identity.

Тя запазва multiplicity по label x. Една vertex pair, принадлежаща на няколко S_x×S_x, се брои по веднъж за всеки съответен x.

### Следствие

Ако има exact edge-to-pair index за MIndex_G(e), source projection може да филтрира само incidences, чиито endpoints принадлежат на S_x.

Но това не решава автоматично discovery:
- MIndex_G(e) може да е голям;
- един pair може да има много labels;
- общият pair index може да има голямо preprocessing и memory;
- label projection може да е евтина само след като pair candidates вече са намерени.

Не е доказано, че discovery cost може да се ограничи от K_e^-.

## 8. Три различни размера, които не трябва да се смесват

За фиксирано deletion e дефинираме:

P_e = candidate source incidences от AUDIT 43.

K_e^- = exact lost source incidences.

J_e = броят на pair-edge incidences в глобалното mandatory relation, ако се materialize-ва изцяло:

J_e=I(G)=SUM_(a,b)|Mandatory_G(a,b)|.

Това са различни обекти:

- P_e е локален candidate product за едно ребро и labels.
- K_e^- е реалният source-projected output за това deletion.
- J_e е размерът на глобалната explicit relation за всички pairs и всички edges.

Не следва общо равенство или линейна зависимост между тях.

В частност:
- P_e може да е голям при K_e^-=0;
- J_e може да е cubic дори когато конкретен deletion output е малък;
- малък K_e^- не доказва, че намирането му е евтино.

## 9. Representation alternatives: какво е допустимо да се изследва

Следните варианти са допустими изследователски конструкции, не установени алгоритмични резултати.

### A. Explicit pair lists

За всяка pair пазим списък от mandatory edges.

Предимство: директен достъп до pair-specific set.

Недостатък: explicit incidence size I(G) може да е Theta(n^3).

### B. Edge-indexed pair lists

За всяко e пазим:

MIndex_G(e)={(a,b): e IN Mandatory_G(a,b)}.

Предимство: директно извличане на pairs, засегнати от deletion e, ако индексът вече е построен.

Недостатък: общият брой incidences отново е I(G). Промяната на индекса след update не е решена.

### C. Path-relative ordered subsets

За всяка reachable pair пазим witness path π_ab и подреден subset от позициите на mandatory edges в този path.

Предимство: използва Теорема 2 и не предполага, че mandatory edges са contiguous.

Недостатък: witness paths за всички pairs могат да имат голям общ размер; няма доказан bound за общото съхраняване или поддръжка.

### D. Shared cut certificates

AUDIT 45 показва, че за lost pair съществува X с:

a IN X
b NOT IN X
δ_G^+(X)={e}.

Един X може да сертифицира множество destinations за един source.

Предимство: възможно споделяне на отрицателни сертификати.

Недостатък: X може да е различно за различни sources; броят на нужните X и цената за discovery не са ограничени.

### E. Implicit structural encoding

Възможно е Mandatory да се извлича от по-компактна структура на G, без да се материализират всички incidences.

Това остава изследователска цел. Не е дадена конкретна обща encoding с доказани preprocessing, update, query, enumeration, memory и lifetime bounds.

## 10. Какво следва и какво не следва

### Доказано

1. Mandatory_G(a,b) е точно множеството от ребра, чието индивидуално deletion премахва достижимостта за reachable pair (a,b).
2. R_e^-(G)=C_e(G) INTERSECT MIndex_G(e).
3. Mandatory edges за една pair са линейно подредени в един и същ ред във всички a-to-b paths.
4. Mandatory edges не е задължително да образуват contiguous segment на избран path.
5. При deletion, за surviving pair, старите mandatory edges освен изтритото остават mandatory.
6. При insertion, за вече reachable pair, mandatory set може само да се свива.
7. Всяка нова reachable pair след единично insertion задължително има добавеното ребро като mandatory.
8. Explicit pair-edge incidence size е Theta(n^3) за насочена верига с n върха.
9. Source-projected deletion output K_e^- е точно броят на label incidences, чиито pairs съдържат e в Mandatory.

### Опровергано

Не са валидни без допълнителни предпоставки:

- „Едно pair-specific mandatory set винаги е contiguous path interval.“
- „Explicit mandatory lists имат универсален квадратичен общ размер.“
- „Малкият размер на deletion output гарантира малък глобален mandatory index.“
- „Точната edge-index identity сама по себе си дава output-sensitive discovery.“
- „Едно deletion може само да намалява mandatory sets на оцелелите pairs.“

### Нерешено

1. Съществува ли обща implicit encoding на Mandatory relation с доказано по-малък размер от explicit incidence expansion?
2. Може ли MIndex_G(e) да се генерира за конкретно e без candidate rectangle scan?
3. Може ли една shared representation да обслужва всички labels S_x без дублиране на pair data?
4. Какъв е точният preprocessing/update/query trade-off за всяка допустима encoding?
5. Може ли deletion да актуализира само засегнатите mandatory sets без скрито сканиране на всички reachable pairs?
6. Може ли insertion да обезсили само ограничен и discoverable набор от mandatory incidences?
7. Има ли точно определен подклас DAG-и, за който compact representation и output-sensitive enumeration могат да бъдат доказани?
8. Как се сравняват mandatory-edge representation и shared cut certificates от AUDIT 45 по total memory, update work и certificate lifetime?

## 11. Следваща математическа стъпка

Не трябва веднага да се приема, че Mandatory relation трябва да се materialize-ва.

Следва да се изследва дали за фиксирано e множеството:

MIndex_G(e)

може да бъде получено чрез обща cut/frontier структура, споделена между множество sources, без да се изброяват всички pairs в C_e(G).

Точният тест е:

- construction cost;
- exactness;
- enumeration cost;
- memory;
- update cost след deletion;
- repair cost след insertion;
- lifetime и invalidation rules.

Всеки резултат трябва да различава cost за построяване от cost за извеждане на вече индексиран output.

## 12. Заключение

AUDIT 46 доказва, че pair-specific mandatory edges са точният dual representation на единичната deletion loss relation от AUDIT 43/45.

За всяка reachable pair mandatory edges образуват последователно подредено множество по всеки път между endpoints. При updates има точна монотонност:
- deletion може да увеличи mandatory set за оцелелите pairs;
- insertion може да намали mandatory set за вече reachable pairs;
- новите pairs след insertion задължително съдържат inserted edge като mandatory.

Но explicit pair-edge storage може да има Theta(n^3) incidences дори за линеен DAG. Специалната регулярност на веригата допуска interval encoding, така че този факт не е долна граница за всички compressed representations.

**Резултатът не е доказателство за компактна глобална структура.** Той е доказателство за точната математическа relation, нейната вътрешна подредба и конкретен риск от експлицитно материализиране.

Следващата задача е да се намери или опровергае обща shared implicit representation за MIndex_G(e), с отделни доказани граници за preprocessing, enumeration, update и memory.

---

## 13. Governance

Статус: RESEARCH RESULTS ONLY.

AUDIT 43 не се презаписва.
AUDIT 44 не се презаписва.
AUDIT 45 не се презаписва.
Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
Frontier recurrence: unchanged.
No canonical promotion.
No architectural modification.

Frozen ≠ Closed.
НЕ ДОКАЗАНО ≠ НЕВЯРНО.
Не е намерена обща компактна encoding; това не доказва, че такава не съществува.

---
Край на AUDIT 46.
