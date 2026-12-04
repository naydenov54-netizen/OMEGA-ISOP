# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 42: INCREMENTAL MinSrc MAINTENANCE UNDER DAG EDGE UPDATES

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** exact incremental maintenance на MinSrc и frontier relations при единични edge insertions/deletions в фиксиран condensation DAG; source-dominance counters, точни промени в reachability, контрамодели и output-sensitive complexity.
**Зависимост:** AUDIT 29, AUDIT 30, AUDIT 31, AUDIT 39 и AUDIT 41.
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Въпрос

AUDIT 29 дефинира:

S_x = {S IN V : x IN A_S}

MinSrc_G(x) =
{S IN S_x :
няма T IN S_x, T!=S, с T Reach_G S}.

AUDIT 30 доказва точна топологична recurrence за MinSrc, но запазва source-mask propagation cost.

AUDIT 31 дава sparse frontier propagation, зависеща от реалния frontier traffic, но е формулиран за фиксиран DAG.

AUDIT 41 установява, че малка edge промяна не гарантира малка промяна на frontier roots.

Този audit изследва по-точно самата MinSrc промяна при edge updates.

Основната хипотеза за проверка е дали можем да поддържаме MinSrc чрез промени в отношенията между началните компоненти, вместо да преизчисляваме всички source masks.

Не приемаме предварително:
- че една edge промяна засяга само малък брой source pairs;
- че MinSrc update е локален по брой върхове;
- че dynamic reachability query е O(1);
- че output-sensitive update е непременно по-евтин от пълното преизчисляване.

## 1. Модел и означения

Нека:

G=(V,E)

е краен DAG с фиксиран vertex set V.

Labels A_C SUBSET X са фиксирани.

За всеки x IN X:

S_x={S IN V : x IN A_S}.

Reach_G е рефлексивната достижимост.

Дефинираме source-dominance relation:

T <_x^G S
IFF
T IN S_x AND S IN S_x AND T!=S AND T Reach_G S.

Дефинираме броя на source dominators:

dom_G(x,S) =
|{T IN S_x : T!=S AND T Reach_G S}|.

Тогава:

S IN MinSrc_G(x) IFF S IN S_x AND dom_G(x,S)=0.

Това е непосредствено от дефиницията на MinSrc. dom брои всички начални компоненти за x, които достигат S, а не само минималните такива.

Нека:

L_A = SUM_{S IN V} |A_S| = SUM_{x IN X} |S_x|.

Обозначаваме:

Anc_G(u)={a IN V : a Reach_G u}
Desc_G(v)={b IN V : v Reach_G b}.

Тези множества включват съответно u и v поради рефлексивността на Reach.

## 2. Точна reachability промяна при единично добавяне на ребро

Нека добавим ново ребро:

e=(u,v) NOT IN E

и приемем, че:

G+=(V,E UNION {e})

е DAG.

Дефинираме:

R_e^+ =
{(a,b) IN V×V :
a IN Anc_G(u),
b IN Desc_G(v),
NOT (a Reach_G b)}.

### Теорема 1: точна формула за новата достижимост

Reach_G+ = Reach_G UNION R_e^+.

### Доказателство

Всяка стара достижимост остава валидна, защото не изтриваме ребра.

Нека a Reach_G+ b, но не a Reach_G b. Всеки нов път от a до b трябва да използва новото ребро e=(u,v). Понеже G+ е DAG, един насочен път не може да използва e повече от веднъж. Следователно преди e има стар път a Reach_G u, а след e има стар път v Reach_G b. Значи a IN Anc_G(u), b IN Desc_G(v), и (a,b) NOT IN Reach_G.

Обратно, ако a IN Anc_G(u) и b IN Desc_G(v), стар път a->...->u, новото ребро u->v и стар път v->...->b образуват път от a до b в G+. Ако (a,b) не е било достижимо в G, това е нова reachability двойка.

Следователно формулата е точна. □

Тази формула е за едно добавено ребро. При batch insertion може да се приложи последователно към междинните DAG версии.

## 3. Теорема 2: MinSrc след insertion е редукция на старото MinSrc

Нека:

M_x=MinSrc_G(x)
M_x+=MinSrc_G+(x).

Тогава:

M_x+ =
{S IN M_x :
няма T IN M_x\{S} с T Reach_G+ S}.

Тоест новото MinSrc се получава чрез премахване на онези стари минимални източници, които са станали достижими от друг стар минимален източник.

### Доказателство

Първо, ако S NOT IN M_x, то по дефиниция съществува T IN S_x, T!=S, с T Reach_G S. Старата достижимост се запазва в G+, следователно S остава неминимален. Значи:

M_x+ SUBSET M_x.

Вземаме S IN M_x.

Ако съществува T IN M_x\{S} с T Reach_G+ S, тогава T IN S_x и S е неминимален в G+.

Обратно, нека S IN M_x стане неминимален в G+. Тогава съществува U IN S_x, U!=S, с U Reach_G+ S.

Ако U IN M_x, имаме търсения стар минимален доминатор.

Ако U NOT IN M_x, понеже G е краен DAG, съществува T IN M_x с T Reach_G U. По транзитивност в G+:

T Reach_G+ S.

Трябва T!=S. Ако T=S, тогава S Reach_G U и U Reach_G+ S. Понеже S Reach_G U е стара достижимост, в G+ това би образувало цикъл между различните S и U, в противоречие с ацикличността на G+.

Следователно съществува T IN M_x\{S}, което достига S в G+.

Така критерият е доказан. □

### Следствие

При insert-only:

MinSrc_G+(x) SUBSET MinSrc_G(x).

Нови минимални source IDs не могат да се появят. Възможно е само старите минимални елементи да бъдат премахнати от антиверигата.

## 4. Контрамодел: едно insertion може да свие MinSrc от Θ(n) до 1

Вземаме DAG с върхове:

S, U, V, T_1,...,T_m.

Старите ребра:

S->U
V->T_i за всяко i=1,...,m.

Няма път между S и V или между S и T_i.

Labels за един x:

A_S={x}
A_T_i={x} за всяко i.
Останалите labels са празни.

В стария DAG:

MinSrc_G(x)={S,T_1,...,T_m}.

Добавяме едно ребро:

U->V.

Новият граф остава DAG. Сега:

S Reach_G+ T_i за всяко i.

Следователно:

MinSrc_G+(x)={S}.

Едно edge insertion премахва m минимални source IDs.

Това опровергава универсално твърдение, че малък брой insertions гарантира малка промяна в размера на MinSrc.

## 5. Точна промяна на source-dominance counters при insertion

От Теорема 1 новите source-dominance двойки са точно:

R_e^+ intersect (S_x×S_x)

за всеки x, като диагоналът е автоматично изключен, защото G+ остава DAG и R_e^+ съдържа само нови достижимости между различни върхове.

Следователно:

dom_G+(x,S)
=
dom_G(x,S)
+
|{T IN S_x : (T,S) IN R_e^+}|.

Това дава директен инкрементален update на dom counters, ако всички нови source-pair relations могат да бъдат изброени.

MinSrc се актуализира чрез проверка кои counters са станали положителни.

Не е необходимо да се сравняват повторно всички source pairs, ако exact changed-pair list вече е наличен.

Но намирането на R_e^+ intersect (S_x×S_x) е отделна задача. Теорема 1 описва множеството точно, без да доказва, че то може да се изброи за O(1) или за време, пропорционално само на броя на edge updates.

## 6. Точна reachability промяна при единично изтриване на ребро

Нека:

e=(u,v) IN E

и:

G-=(V,E\{e}).

Дефинираме:

R_e^- =
{(a,b) IN V×V :
a IN Anc_G(u),
b IN Desc_G(v),
a Reach_G b,
NOT (a Reach_G- b)}.

### Теорема 3: точна формула за загубената достижимост

Reach_G- = Reach_G \ R_e^-.

### Доказателство

Reach_G- SUBSET Reach_G е очевидно, защото се изтрива ребро.

Ако a Reach_G b в G, но не в G-, всеки стар път от a до b е бил разрушен. Всеки такъв път трябва да е използвал e. Следователно a Reach_G u и v Reach_G b, така че a IN Anc_G(u) и b IN Desc_G(v).

По дефиниция двойката принадлежи на R_e^-.

Обратно, всяка двойка от R_e^- е била достижима в G и вече не е достижима в G-. Следователно тя е точно загубена reachability двойка.

□

Важно: условието NOT(a Reach_G- b) отчита всички алтернативни пътища. Самото наличие на стар witness, който използва e, не е достатъчно, за да се заключи, че достижимостта е загубена.

## 7. Теорема 4: старите минимални източници остават минимални при deletion

Нека:

M_x=MinSrc_G(x)
M_x-=MinSrc_G-(x).

Тогава:

M_x SUBSET M_x-.

### Доказателство

Нека S IN M_x.

Ако S NOT IN M_x-, тогава съществува T IN S_x, T!=S, с T Reach_G- S.

Понеже Reach_G- SUBSET Reach_G, имаме T Reach_G S, което противоречи на S IN M_x.

Следователно S остава минимален. □

### Точна формула за новото MinSrc

M_x- =
M_x UNION
{S IN S_x\M_x :
няма T IN S_x\{S} с T Reach_G- S}.

Това е директно от дефиницията и Теорема 4.

Всеки нов минимален source S IN M_x-\M_x е бил неминимален в G, но всички негови source dominators са загубили достижимостта си към S.

Понеже всяка загубена reachability двойка принадлежи на R_e^-:

ако S IN M_x-\M_x, тогава S IN Desc_G(v).

Доказателство: S е бил неминимален, следователно имало е T IN S_x, T!=S, с T Reach_G S. В G- такъв T вече не достига S. Значи (T,S) IN R_e^-, което по дефиниция налага S IN Desc_G(v). □

Това дава кандидатно множество за новите минимални източници:

NewMin_x SUBSET S_x INTERSECT Desc_G(v).

Но не всеки label в това множество става минимален. Всички негови оставащи dominators трябва да бъдат изключени.

## 8. Контрамодел: едно deletion може да създаде Θ(n) нови минимални източници

Вземаме DAG с върхове:

S,U,V,T_1,...,T_m.

Старите ребра:

S->U
U->V
V->T_i за всяко i.

Labels:

A_S={x}
A_T_i={x} за всяко i.
Останалите labels са празни.

Преди deletion:

MinSrc_G(x)={S},

защото S достига всички T_i.

Изтриваме едно ребро:

U->V.

В новия DAG S вече не достига V или T_i. Върховете T_i са pairwise несравними и никой друг начален компонент за x не ги достига.

Следователно:

MinSrc_G-(x)={S,T_1,...,T_m}.

Едно edge deletion създава m нови минимални source IDs.

Това опровергава универсално твърдение, че малък брой deletions гарантира малък MinSrc output delta.

## 9. Директна поддръжка чрез source-dominance counters

За всяка двойка (x,S), S IN S_x, поддържаме:

dom(x,S)=брой T IN S_x\{S}, за които T Reach S.

Тогава:

MinSrc(x)={S IN S_x : dom(x,S)=0}.

При единично insertion:
- изброяваме новите reachability pairs (T,S), чиито краища са в S_x;
- увеличаваме dom(x,S) за всяка такава двойка;
- S отпада от MinSrc(x), ако counter стане положителен.

При единично deletion:
- изброяваме загубените reachability pairs (T,S), чиито краища са в S_x;
- намаляваме dom(x,S);
- S става нов минимален source точно когато counter стане 0.

Точността следва от това, че dom е дефиниран като броя на всички source dominators, а reachability relation update е точно R_e^+ или R_e^-.

### Важна техническа уговорка

Тази процедура е инкрементална само след като changed source-pair relations са известни.

При deletion е необходимо да се установи дали дадена достижимост е загубена въпреки възможните алтернативни пътища. Това е dynamic reachability/replacement-path задача.

Не може да се намали dom само защото един запазен path witness е използвал изтритото ребро.

## 10. Изброяване на changed source pairs и цена

За insertion дефинираме:

K_e^+ =
SUM_{x IN X}
|R_e^+ INTERSECT (S_x×S_x)|.

За deletion:

K_e^- =
SUM_{x IN X}
|R_e^- INTERSECT (S_x×S_x)|.

Това са броевете на променените source-dominance incidences, включително multiplicity по x.

Ако changed pair lists са вече налични, update на dom counters и MinSrc output може да се извърши за:

O(K_e^+ + K_e^-) 

за съответния update, плюс цената за записване на изходните промени.

Но това не е обща end-to-end complexity оценка, защото не включва откриването на changed pairs.

Нека Z_e^+ и Z_e^- са реалната работа на избрания dynamic reachability механизъм за:
- намиране на новите достижимостни двойки, релевантни за source sets;
- намиране на загубените двойки след deletion и отхвърляне на двойките с алтернативен път.

Тогава една output-sensitive счетоводна граница е:

T_MinSrc_update =
O(Z_e + K_e + ΔL_Min),

където:
- Z_e е съответният reachability-change discovery work;
- K_e е K_e^+ или K_e^-;
- ΔL_Min е броят на добавените/премахнатите MinSrc incidences, ако се записват изрично.

Тази формула е accounting decomposition, а не доказателство за конкретна граница на Z_e.

Не приемаме Z_e=O(1), Z_e=O(K_e) или Z_e=O(|I|+|D|).

## 11. Frontier update след MinSrc update

По AUDIT 31:

F_C^G = {(x,S) : S IN MinSrc_G(x) AND S Reach_G C}.

Следователно frontier update има два независими източника на промяна:

1. MinSrc membership промяна;
2. reachability промяна между source S и component C.

### 11.1. При insertion

Нека M_x+=MinSrc_G+(x).

Имаме M_x+ SUBSET M_x и Reach_G SUBSET Reach_G+.

Точните добавени frontier pairs са:

F_C^G+ \ F_C^G
=
{(x,S) :
S IN M_x+,
S NOT Reach_G C,
S Reach_G+ C}.

Точните премахнати frontier pairs са:

F_C^G \ F_C^G+
=
{(x,S) :
S IN M_x\M_x+,
S Reach_G C}.

Първият клас съдържа retained minima, които вече достигат нови компоненти. Вторият съдържа всички frontier incidences на източници, които са престанали да бъдат минимални.

### 11.2. При deletion

Нека M_x-=MinSrc_G-(x).

Имаме M_x SUBSET M_x- и Reach_G- SUBSET Reach_G.

Точните добавени frontier pairs са:

F_C^G- \ F_C^G
=
{(x,S) :
S IN M_x-\M_x,
S Reach_G- C}.

Точните премахнати frontier pairs са:

F_C^G \ F_C^G-
=
{(x,S) :
S IN M_x,
S Reach_G C,
NOT (S Reach_G- C)}.

Първият клас идва от новите минимални източници. Вторият идва от загубена достижимост на старите минимални източници.

Тези равенства следват директно от дефиницията на F_C и доказаните монотонности на MinSrc и Reach при съответния update.

### 11.3. Последица

Дори ако ΔL_Min е малко, frontier delta може да е голямо, защото един source ID може да достига много компоненти.

И обратно, reachability delta може да е голямо, но frontier delta да е по-малко, ако променените source-component двойки не принадлежат на MinSrc.

Затова MinSrc update cost и frontier update cost трябва да се отчитат отделно.

## 12. Памет и lifetime

Възможни са два основни режима.

### 12.1. Само counters и dynamic reachability index

Пази се:
- dom(x,S) за всяко source incidence (x,S);
- точните source labels S_x или incidence index;
- dynamic reachability structure;
- текущите MinSrc outputs;
- version IDs за DAG snapshots.

Паметта за counters е:

O(L_A).

Но dynamic reachability index може да има допълнителна памет, която зависи от избраната структура. Не е зададена универсална граница тук.

### 12.2. Изрично съхраняване на source-dominance pairs

Ако пазим всички отношения T Reach S за T,S IN S_x, паметта е:

O(SUM_x |S_x|^2)

в worst case.

Това може да направи updates по-лесни, защото pair relation status и reverse incidence са налични, но може да е квадратично спрямо source incidence.

Не твърдим, че това представяне е винаги изгодно.

### 12.3. Frontier storage

Ако се пазят всички F_C като explicit pair lists, паметта е:

O(SUM_C f_C),

както в AUDIT 31.

При persistent representation трябва да се пазят:
- root IDs;
- immutable node references;
- DAG version references;
- MinSrc semantic version;
- certificates за inclusion/reachability, които още се използват.

Стар root не трябва да се интерпретира като root на новата DAG версия без доказано равенство на съдържанието.

## 13. Сравнение с AUDIT 30, 31 и 41

### AUDIT 30: dense source masks

AUDIT 30 поддържа:

M[C]=A_C UNION UNION_{P IN Pred(C)} M[P]

с плътна цена:

O(q*(e_X+c_X) + L_A).

Това е безопасна пълна topological reconstruction.

AUDIT 42 не я заменя универсално. Той изолира relation changes между source incidences и дава точни формули за MinSrc update.

### AUDIT 31: sparse antichain-frontier propagation

AUDIT 31 строи F_C чрез разпространение на глобалните минимални source IDs с цена, зависеща от H и f_C.

При DAG update, ако exact frontier deltas са налични, може да се приложи persistent/sparse update. Но AUDIT 42 не доказва, че тези deltas могат винаги да бъдат открити евтино.

### AUDIT 41: reachability-cover maintenance

AUDIT 41 отделя path validity, cover validity и frontier-root validity.

AUDIT 42 добавя по-дълбоко разделяне:
- reachability relation changes;
- source-dominance counter changes;
- MinSrc changes;
- frontier pair changes.

Следователно cover repair не е заместител на MinSrc maintenance.

## 14. Безопасен incremental алгоритъм при наличен exact changed-pair stream

Ако dynamic reachability механизъм предоставя точния stream от нови/загубени reachability pairs, можем да поддържаме MinSrc така:

1. За всяка source pair (T,S) и всяко x с T,S IN S_x поддържай dom(x,S).
2. При нова relation T Reach S увеличи dom(x,S).
3. Ако dom премине от 0 към положително, премахни S от MinSrc(x).
4. При загубена relation T Reach S намали dom(x,S).
5. Ако dom премине от положително към 0, добави S в MinSrc(x).
6. Запиши точните MinSrc deltas.
7. За frontier roots актуализирай отделно source membership и source-to-component reachability pairs.
8. Провери persistent inclusion certificates чрез AUDIT 39 само след като точните root deltas са известни.

### Коректност

След всяка промяна dom(x,S) остава точно броят на текущите source dominators на S, защото всяка добавена relation увеличава броя веднъж, а всяка изгубена relation го намалява веднъж.

Следователно dom(x,S)=0 точно за текущите минимални source IDs.

Това доказва коректността на counter maintenance при условие, че changed-pair stream е точен, без дубликати и без пропуснати relation changes.

Това е условна процедура. Самото изграждане на exact changed-pair stream остава основният нерешен компонент.

## 15. Доказано / опровергано / нерешено

### Доказано

1. При единично insertion e=(u,v), новите reachability pairs са точно Anc_G(u)×Desc_G(v), изключвайки старите достижимости.
2. При единично insertion MinSrc_G+(x) е подмножество на MinSrc_G(x).
3. При insertion новите минимални източници се получават чрез премахване на старите minima, които са станали достижими от други стари minima.
4. Едно insertion може да свие MinSrc от Θ(n) до 1.
5. При единично deletion загубените reachability pairs са точно старите достижимости между Anc_G(u) и Desc_G(v), които нямат алтернативен път в G-e.
6. При deletion MinSrc_G(x) е подмножество на MinSrc_G-(x).
7. Всеки нов минимален source след deletion принадлежи на S_x INTERSECT Desc_G(v).
8. Едно deletion може да създаде Θ(n) нови minima.
9. Source-dominance counters дават точна формула за MinSrc, ако changed reachability pairs са известни.
10. Дадени са точни delta формули за frontier pairs при insertion и deletion.
11. MinSrc delta и frontier delta са различни обекти и трябва да се отчитат отделно.
12. При наличен exact changed-pair stream counter maintenance е коректно.

### Опровергано

Не следват твърденията:

- "Едно edge insertion променя само O(1) MinSrc entries."
- "Едно edge deletion променя само O(1) MinSrc entries."
- "При insertion могат да се появят нови минимални source IDs извън стария MinSrc."
- "При deletion старите minima могат да престанат да бъдат минимални."
- "Изтрит path witness доказва загубена reachability."
- "Малкият брой edge updates гарантира малък frontier delta."
- "Counters сами по себе си решават dynamic reachability discovery."
- "AUDIT 42 доказва универсално incremental ускорение."

### Нерешено

1. Exact dynamic reachability структура за DAG edge insertions/deletions с доказани update, query, reporting и memory bounds.
2. Output-sensitive enumeration на R_e^+ и R_e^- без сканиране на цялата Anc(u)×Desc(v) област.
3. Инкрементална поддръжка на source-pair dominator counters без квадратична памет.
4. Ефективно изброяване на labels x, за които едновременно T,S IN S_x.
5. Frontier delta discovery с цена, ограничена от реалния frontier delta, а не от целия граф.
6. Amortized bound за смесени updates, който включва reachability discovery, MinSrc counters, frontier updates, persistent union и memory reclamation.
7. Класове DAG-и, при които dynamic MinSrc update е доказано по-евтин от пълното преизчисляване по AUDIT 30 или 31.

## 16. Заключение

AUDIT 42 доказва точната асиметрия:

INSERTION:
- Reach се разширява.
- MinSrc може само да се свива.
- Нови minima не се появяват.
- Едно ребро може да премахне Θ(n) minima.

DELETION:
- Reach се свива.
- Старите minima остават minima.
- Нови minima могат да се появят.
- Едно ребро може да добави Θ(n) minima.

Source-dominance counters дават точен incremental state:

dom(x,S)=|{T IN S_x\{S}: T Reach S}|.

MinSrc(x) е точно множеството от source incidences с counter 0.

Това позволява коректно обновяване при exact changed-reachability-pair stream. Но откриването на този stream, особено при deletions с алтернативни пътища, остава отделната dynamic reachability задача.

Следователно AUDIT 42 не доказва универсално incremental ускорение. Той дава точни update identities, output-sensitive accounting и контрамодели срещу локалност по броя на edge updates. Пълната topological reconstruction от AUDIT 30 и sparse frontier reconstruction от AUDIT 31 остават безопасни fallback процедури.

---

## 17. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
Frontier recurrence: unchanged.
No canonical promotion.
No architectural modification.

Frozen ≠ Closed. Ако бъде открито противоречие, контрамодел или необходимо ограничение на приложимия домейн, засегнатите твърдения трябва да бъдат преразгледани и коригирани по проследим ред. Настоящият audit не установява необходимост от промяна на Frozen Core.

---
Край на AUDIT 42.
