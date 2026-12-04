# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 40: RECURRENCE-SPECIFIC INCLUSION CERTIFICATES UNDER PREDECESSOR FAN-IN

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** exact inclusion certificates, derived from condensation-DAG reachability and the already established global MinSrc frontier semantics; safe predecessor pruning; persistent multiway union; construction, verification, update, memory and lifetime costs.
**Зависимост:** AUDIT 29, AUDIT 30, AUDIT 31, AUDIT 36, AUDIT 37, AUDIT 38 и AUDIT 39.
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Въпрос и граница

AUDIT 37 установи support-sensitive bound за persistent union.
AUDIT 38 установи exact inclusion queries и pairwise pruning, но без гаранция, че построяването на сертификат е по-евтино от union.
AUDIT 39 установи incremental maintenance на вече съществуващ inclusion certificate при изрично зададени point updates.

Този audit проверява дали наследената frontier recurrence дава по-евтини inclusion certificates между predecessor roots, преди да се извърши union при fan-in.

Не въвеждаме нова frontier семантика. Използваме точно:

K_X=(C_X,F_X), краен condensation DAG;
Reach е рефлексивната достижимост в K_X;
A_C SUBSET X е вече дефинираният начален label;
Pred(C)={P : (P,C) IN F_X}.

От AUDIT 29 и AUDIT 31:

MinSrc(x) е множеството от минималните начални компоненти за x по реда на достижимостта.

F_C[x]={S IN MinSrc(x) : S Reach C}.

F_C={(x,S) : S IN MinSrc(x) AND S Reach C}.

Наследената recurrence е:

I_C = UNION {F_P : P IN Pred(C)}

New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}

F_C = I_C UNION New_C.

Въпросът е дали достижимостта между самите predecessor компоненти дава exact inclusion между техните frontier roots.

## 1. Основна теорема: DAG reachability е сертификат за frontier inclusion

За всякакви P,Q IN C_X:

P Reach Q  =>  F_P SUBSET F_Q.

### Доказателство

Нека (x,S) IN F_P.

От дефиницията на F_P следва:

S IN MinSrc(x)
AND
S Reach P.

От предпоставката P Reach Q и транзитивността на Reach следва:

S Reach Q.

Понеже S IN MinSrc(x) остава същото глобално условие, получаваме:

(x,S) IN F_Q.

Следователно:

F_P SUBSET F_Q. □

Това е exact inclusion implication. Не използва cardinality, hash fingerprint или вероятностна оценка. Не е необходимо да се извършва segment-tree inclusion traversal, ако имаме валиден DAG path certificate за P Reach Q.

Обратното твърдение не се приема:

F_P SUBSET F_Q DOES NOT IMPLY P Reach Q.

Различни компоненти могат да имат празни или съвпадащи frontier-и по причини, които не са DAG reachability между самите компоненти. Следователно DAG reachability е достатъчно условие за inclusion, но не е необходимо.

## 2. Точен клас predecessor configurations

Фиксираме един компонент C и неговото множество:

D_C = Pred(C).

Дефинираме частичния ред върху D_C:

P <=_C Q IFF P Reach Q.

Понеже K_X е DAG и Reach е рефлексивна достижимост, ограничението върху D_C е частичен ред.

Дефинираме множеството на максималните predecessor компоненти:

MaxPred(C) =
{P IN D_C :
няма Q IN D_C, Q!=P, с P Reach Q}.

Нека:

d_C = |Pred(C)|
r_C = |MaxPred(C)|.

Тогава 1 <= r_C <= d_C, ако D_C е непразно. При D_C=EMPTY полагаме r_C=0.

Максималните елементи тук са максимални САМО спрямо достижимостта, ограничена върху текущото множество Pred(C). Не твърдим, че са sink vertices в целия DAG.

## 3. Теорема: predecessor union може точно да се ограничи до MaxPred(C)

За всеки C:

UNION_{P IN Pred(C)} F_P
=
UNION_{Q IN MaxPred(C)} F_Q.

### Доказателство

Първо:

MaxPred(C) SUBSET Pred(C).

Следователно:

UNION_{Q IN MaxPred(C)} F_Q
SUBSET
UNION_{P IN Pred(C)} F_P.

За обратното включване вземаме произволен P IN Pred(C).

Ако P IN MaxPred(C), F_P вече е включено в дясната страна.

Ако P NOT IN MaxPred(C), съществува Q_1 IN Pred(C), Q_1!=P, с P Reach Q_1.

Ако Q_1 не е максимален, съществува Q_2 IN Pred(C), Q_2!=Q_1, с Q_1 Reach Q_2.

Продължаваме. Понеже Pred(C) е крайно множество и K_X е DAG, веригата не може да съдържа цикъл и трябва да завърши в някакъв Q IN MaxPred(C).

По транзитивност:

P Reach Q.

От Теорема 1:

F_P SUBSET F_Q.

Следователно всеки F_P е включен в поне едно F_Q за Q IN MaxPred(C). Значи:

UNION_{P IN Pred(C)} F_P
SUBSET
UNION_{Q IN MaxPred(C)} F_Q.

Двете включвания дават равенство. □

### Следствие за recurrence

Можем да изчислим:

I_C = UNION {F_Q : Q IN MaxPred(C)}

вместо union върху всички Pred(C).

След това локалната recurrence остава непроменена:

New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}

F_C = I_C UNION New_C.

Теоремата променя само избора на roots, подадени към union процедурата. Не променя frontier recurrence.

## 4. Общ сертификат за reachability cover

MaxPred(C) е каноничният минимален cover по включване, но за sound pruning не е необходимо винаги да намираме точно всички максимални елементи.

Дефинираме reachability cover certificate за C като двойка:

(R_C, phi_C),

където:

R_C SUBSET Pred(C)

и:

phi_C : Pred(C) -> R_C

така че за всеки P IN Pred(C):

P Reach phi_C(P).

За всяко P path witness трябва да удостоверява точно път от P до phi_C(P). При P=phi_C(P) се използва нулевият път.

### Теорема за soundness на cover pruning

Ако (R_C,phi_C) е валиден reachability cover certificate, тогава:

UNION_{P IN Pred(C)} F_P
=
UNION_{Q IN R_C} F_Q.

### Доказателство

Тъй като R_C SUBSET Pred(C), имаме:

UNION_{Q IN R_C} F_Q
SUBSET
UNION_{P IN Pred(C)} F_P.

За произволен P IN Pred(C), сертификатът дава:

P Reach phi_C(P).

От Теорема 1:

F_P SUBSET F_{phi_C(P)}.

Понеже phi_C(P) IN R_C, получаваме:

F_P SUBSET UNION_{Q IN R_C} F_Q.

Това важи за всеки P. Следователно обратното включване е доказано. □

MaxPred(C) винаги е валиден избор за R_C.

Освен това всеки валиден reachability cover R_C трябва да съдържа всички максимални елементи на Pred(C). Ако P е максимален и P Reach Q за Q IN R_C, максималността налага Q=P.

Следователно MaxPred(C) е единственият минимален по включване reachability cover и има минимален възможен брой елементи сред такива covers.

Това не означава, че е винаги най-евтиният за построяване.

## 5. Какво точно е доказано за support sizes

Нека S(T) е броят на непразните възли в canonical persistent segment tree на T от AUDIT 37.

От F_P SUBSET F_Q следва:

S(F_P) <= S(F_Q).

### Доказателство

Ако F_P SUBSET F_Q, всеки segment-tree интервал, който съдържа поне един елемент на F_P, съдържа и поне един елемент на F_Q.

Следователно множеството от непразни възли на F_P е подмножество на множеството от непразни възли на F_Q. Значи S(F_P)<=S(F_Q). □

Следствие: всеки максимален predecessor Q, който покрива P, има support поне колкото support на P.

Това е важно за largest-support-first fold от AUDIT 37.

## 6. Persistent union след structural pruning

Нека:

R_C=MaxPred(C)
r_C=|R_C|.

Премахваме празните roots и дублираните canonical root IDs. Ако няма root, I_C=EMPTY. Ако има един уникален root, I_C е този root без recursive union traversal.

В противен случай избираме:

Q_* IN R_C

с максимален support S(F_Q).

Изчисляваме sequential fold върху останалите roots, започвайки от F_{Q_*}.

От AUDIT 37:

V_C = O(1 + SUM_{Q IN R_C, Q!=Q_*} S(F_Q)).

При детерминистично balanced-map interning с M_int interned nodes:

T_union(C) =
O((r_C*log(r_C+1)
   + SUM_{Q IN R_C, Q!=Q_*} S(F_Q))
  * log(M_int+1)).

Това е оценка за конкретната largest-support-first реализация. Не е долна граница и не твърди оптимален schedule.

### Сравнение с fold без structural pruning

Нека P_* е predecessor root с максимален support сред всички P IN Pred(C).

Има максимален predecessor Q IN MaxPred(C), до който P_* достига. Следователно:

S(F_{P_*}) <= S(F_Q).

Така максималният support в MaxPred(C) е равен на максималния support сред всички predecessor roots.

Понеже MaxPred(C) SUBSET Pred(C), получаваме:

SUM_{Q IN MaxPred(C), Q!=Q_*} S(F_Q)
<=
SUM_{P IN Pred(C), P!=P_*} S(F_P).

Следователно support-based upper bound за reduced fold не е по-голяма от съответната граница за unreduced largest-support-first fold.

Това сравнение е за union traversal bound. То не включва цената за намиране на reachability cover.

## 7. Цена за построяване и проверка на structural certificates

Тук трябва да се отделят три различни задачи.

### 7.1. Проверка на даден path witness

Нека path witness за P Reach Q е:

P=V_0 -> V_1 -> ... -> V_l=Q.

Проверяваме:
- V_0=P;
- V_l=Q;
- всяко (V_{i-1},V_i) принадлежи на F_X;
- всички vertex IDs са валидни в текущия immutable DAG version.

При директен достъп до adjacency/edge index проверката струва:

O(l).

За reachability cover с обща дължина на свидетелствата:

L_C = SUM_{P IN Pred(C)} length(path_P),

проверката струва:

T_verify = O(L_C + d_C).

Членът d_C отчита binding-а на всеки predecessor към неговия witness. Нулевите пътища могат да се записват с O(1) metadata.

### 7.2. Построяване на cover чрез reachability search

Ако няма предварително налични path witnesses или exact reachability index, построяването трябва да търси пътища в DAG.

При отделен DFS/BFS от всеки P IN Pred(C), консервативната граница е:

T_build <= O(d_C*(c_X+e_X)).

Това е обща горна граница за наивно отделно търсене, не твърдение, че всяка реализация достига тази цена.

По-точно можем да отчетем:

Z_C = общ брой разгледани vertex/edge incidences от избраната reachability-search процедура.

Тогава:

T_build = O(Z_C + L_C).

Ако има вече построен exact reachability index с цена T_RQ за заявка и path extraction cost L_C, тогава:

T_build = O(d_C*T_RQ + L_C).

Не приемаме T_RQ=O(1). Построяването, паметта и update цената на такъв индекс са отделен разход и трябва да бъдат отчетени.

### 7.3. Maximality и минималност на cover

За sound pruning не е нужно verifier да доказва, че R_C е точно MaxPred(C). Достатъчно е:
- R_C SUBSET Pred(C);
- за всеки P има валиден path P Reach phi_C(P), където phi_C(P) IN R_C.

Тези условия доказват равенството на union-ите.

Ако се заявява, че R_C=MaxPred(C), трябва допълнително да се установи, че никой Q IN R_C не достига различен Q' IN R_C. Това са отрицателни reachability твърдения. Те могат да изискват отделни exact reachability certificates или пълен анализ на relation-а върху Pred(C).

Следователно AUDIT 40 не изисква доказване на максималност, когато целта е само sound union pruning.

## 8. Сравнение с AUDIT 38 pairwise inclusion pruning

AUDIT 38 сравнява произволни predecessor roots чрез exact persistent-tree inclusion queries.

За d_C roots:

Q_pairwise =
O(d_C*SUM_{P IN Pred(C)} S(F_P) + d_C^2).

Това е консервативна горна граница за всички подредени pair comparisons без reuse на pair-state cache.

AUDIT 40 използва различен тип доказателство:

P Reach Q в DAG
=> F_P SUBSET F_Q.

Така pairwise set inclusion query се заменя с path witness verification.

Но общата цена на AUDIT 40 е:

T_structural =
T_build_cover
+ T_verify_cover
+ T_union_reduced
+ T_local_update.

Structural pruning е доказуемо по-евтино от pairwise inclusion pruning само при конкретни условия, например когато:
- reachability cover вече е наличен;
- path witnesses са къси или евтини за проверка;
- r_C е значително по-малко от d_C;
- намалената union работа надвишава цената за построяване и поддържане на cover.

Не се твърди, че това е универсално.

### Ключова разлика

AUDIT 38 може да докаже F_P SUBSET F_Q дори когато P и Q не са сравними по DAG reachability.

AUDIT 40 използва само по-силно структурно условие, което има евтин proof format при наличен path witness.

Затова двата метода са допълващи се, а не взаимно заменяеми.

Възможен safe hybrid:
1. приложи безплатните/вече сертифицирани DAG path implications;
2. премахни roots, покрити от останалите;
3. върху остатъчните roots използвай exact inclusion certificates от AUDIT 38, ако construction cost е оправдана;
4. приложи largest-support-first fold от AUDIT 37 върху крайното остатъчно семейство.

Коректността след всяко премахване следва от доказано inclusion отношение. Този hybrid не е доказан като оптимален.

## 9. Контрамодел: общ predecessor не означава включване

Проверяваме прекалено силното правило:

"За P,Q IN Pred(C), понеже и двата достигат C, F_P SUBSET F_Q или F_Q SUBSET F_P."

То е невярно.

Вземаме condensation DAG с компоненти:

S_x, S_y, P, Q, C

и ребра:

S_x -> P
S_y -> Q
P -> C
Q -> C.

Няма други ребра.

Началните labels са:

A_{S_x}={x}
A_{S_y}={y}
A_P=A_Q=A_C=EMPTY.

Тогава:

MinSrc(x)={S_x}
MinSrc(y)={S_y}.

Получаваме:

F_P={(x,S_x)}
F_Q={(y,S_y)}.

Следователно:

F_P NOT SUBSET F_Q
F_Q NOT SUBSET F_P.

Но:

P IN Pred(C)
Q IN Pred(C).

Това е валиден condensation DAG и удовлетворява точната frontier semantics от AUDIT 29 и AUDIT 31.

Контрамоделът опровергава:
- общ наследник като достатъчно условие за inclusion;
- автоматично премахване на произволен predecessor root;
- твърдение, че всички frontier roots в един fan-in са nested.

Той не опровергава Теорема 1, защото няма P Reach Q или Q Reach P.

## 10. Контрамодел: inclusion не налага DAG reachability

Твърдението:

F_P SUBSET F_Q => P Reach Q

също не е валидно.

Нека P и Q са два несравними компонента с:

F_P=EMPTY
F_Q={(x,S)}.

Тогава:

F_P SUBSET F_Q,

но P NOT Reach Q.

Това е съвместимо с frontier semantics, ако няма минимален source за нито един label, достигащ P, а S достига Q.

Следователно path certificate е достатъчно, но не необходимо доказателство за frontier inclusion. Exact inclusion query от AUDIT 38 може да открие повече включвания, но има своя цена.

## 11. Локалният New_C update остава отделен

След structural pruning имаме точния:

I_C = UNION_{Q IN R_C} F_Q.

Локалният член е:

New_C = {(x,C) : x IN A_C AND няма (x,S) IN I_C}.

Не може да се премахне проверката на локалните labels само защото predecessor roots са намалени.

Нека t_C=|New_C| и h=ceil(log2 N), N=|X|*|C_X|.

При persistent point updates:

R_local(C) <= t_C*(h+1).

С exact presence query за всяко x IN A_C:

T_local_check = O(|A_C|*log(N+1)).

При deterministic interning, local update node creation има отделен interning множител O(log(M_int+1)).

Следователно structural predecessor pruning не променя локалната цена на New_C. То намалява само входното семейство за I_C.

## 12. Incremental maintenance при DAG updates

Path certificate е валиден за конкретен immutable DAG version и конкретни component identities.

Ако DAG се променя:
- добавяне на ребро може да създаде нов reachability path и ново включване;
- премахване на ребро може да унищожи стар path witness;
- промяна на component identity или condensation може да обезсили endpoint binding-а;
- промяна на labels A_C не променя самия path P Reach Q, но може да промени MinSrc и frontier sets, ако се преизчисляват спрямо новите labels.

Следователно path witness не може автоматично да се пренася към произволен нов DAG version.

За чисто immutable DAG version certificate record трябва да съдържа:
- DAG version/root identity;
- endpoint component IDs P,Q;
- точния edge path;
- path length;
- reference към frontier semantics version, при която implication се използва.

При добавяне на нови labels, ако MinSrc се променя, старото доказателство за P Reach Q остава доказателство за графовата достижимост, но импликацията към новите F_P,F_Q трябва да бъде приложена наново при условие, че frontier definitions използват същия DAG и новия общ MinSrc. Самата логическа теорема остава валидна за всяка така дефинирана MinSrc.

При edge deletions или component remapping path certificate се счита за невалиден, докато не бъде проверен наново.

Това е отделен update модел от AUDIT 39 point updates на set roots. Не смесваме двете.

## 13. Памет и lifetime

Нека:
- L_C е общата дължина на path witnesses за C;
- W_C е броят на запазените path certificate records;
- H_C е броят на retained DAG-version references;
- P_C е броят на retained predecessor/root bindings;
- M_tree е live persistent-tree node memory.

При explicit path storage:

M_path = O(L_C + W_C + H_C + P_C).

Общото accounting включва:

M_total =
M_tree
+ M_path
+ M_DAG_version
+ M_pair_cache
+ M_certificate_metadata.

Ако path certificates държат strong references към стар DAG version, той може да остане live след създаване на нов version.

Ако се пазят само edge IDs без strong references, verifier трябва да има достъп до точната immutable graph version, към която тези edge IDs принадлежат.

Възможни reclaim политики:
- освобождаване на cover след завършване на union, ако не се очаква повторна употреба;
- bounded retention на често използвани path certificates;
- reference counting на DAG versions и certificate records;
- повторно построяване на path certificate при cache miss;
- invalidation на certificates при edge deletion или component identity change.

Нито една политика не е доказана като универсално оптимална.

## 14. Доказано / опровергано / нерешено

### Доказано

1. При фиксирана frontier semantics P Reach Q в condensation DAG имплицира F_P SUBSET F_Q.
2. Импликацията следва директно от транзитивността на Reach и дефиницията F_C={(x,S):S IN MinSrc(x), S Reach C}.
3. За всеки C union на всички predecessor frontiers е равен на union само на MaxPred(C) frontiers.
4. Всеки predecessor P достига поне един максимален predecessor Q в крайното частично наредено множество Pred(C).
5. Всеки reachability cover certificate (R_C,phi_C) с P Reach phi_C(P) е sound за union pruning.
6. MaxPred(C) е минималният по включване reachability cover и съдържа всички максимални predecessor елементи.
7. F_P SUBSET F_Q имплицира S(F_P)<=S(F_Q).
8. Reduced largest-support-first union има support upper bound, която не е по-голяма от unreduced bound от AUDIT 37.
9. Path witness може да бъде проверен за O(length) edge checks при директен достъп до immutable DAG version.
10. Structural path certificates могат да заменят exact persistent-tree inclusion query за конкретните двойки, за които P Reach Q е удостоверено.
11. Local New_C construction остава отделна операция и не се премахва от recurrence.

### Опровергано

1. Общият наследник C не доказва inclusion между произволни P,Q IN Pred(C).
2. Inclusion F_P SUBSET F_Q не налага P Reach Q.
3. Наличието на структурно възможно pruning не доказва, че построяването на cover е евтино.
4. Не е валидно да се пренася path certificate през произволен DAG update без проверка.
5. Не е доказано, че MaxPred(C) е най-евтиният за намиране cover при всеки граф.

### Нерешено

1. Може ли reachability cover да се поддържа инкрементално при конкретен клас DAG edge insertions?
2. Може ли да се използва вече наличен condensation-DAG index за построяване на cover с обща цена под pairwise inclusion pruning?
3. Какъв е най-добрият общ tradeoff между reachability path discovery, reduced union и certificate retention?
4. Може ли shared path DAG да намали memory overhead при много fan-in компоненти?
5. Има ли графови класове, при които r_C е гарантирано значително по-малко от d_C?
6. Може ли hybrid structural/path pruning плюс exact set inclusion pruning да има доказана конкурентна граница спрямо най-доброто от двата метода?
7. Не е доказано универсално малък r_C.
8. Не е доказано универсално ускорение спрямо AUDIT 37 или AUDIT 38.
9. Не е доказана универсална sublinear цена за построяване на reachability cover.
10. Не е доказана долна граница за всички възможни реализации на frontier recurrence.

## 15. Заключение

AUDIT 40 установява recurrence-specific exact inclusion certificate:

P Reach Q => F_P SUBSET F_Q.

Това позволява при predecessor fan-in да се използва:

I_C = UNION_{Q IN MaxPred(C)} F_Q

вместо union върху всички P IN Pred(C).

За общ reachability cover certificate е достатъчно всеки predecessor P да има path witness към някакъв retained root Q.

Така се получава структурно pruning, което:
- е точно;
- не променя frontier recurrence;
- не изисква persistent-tree inclusion query за сертифицираните двойки;
- не увеличава largest-support-first union upper bound;
- запазва локалната New_C стъпка.

Но построяването на cover може да струва скъпо. Ако няма готови path witnesses или reachability index, търсенето на пътища трябва да бъде отчетено. При pairwise incomparable predecessors r_C=d_C и structural pruning не намалява броя на roots.

Следователно резултатът е exact структурна оптимизация с условна алгоритмична полза, а не универсално ускорение.

## 16. Следващ отворен въпрос: AUDIT 41

Изследвай incremental reachability-cover maintenance при DAG updates, ограничени до вече дефиниран condensation DAG и frontier semantics.

Задължително:
- фиксирай точния клас edge insertions/deletions;
- отдели валидността на DAG path witnesses от валидността на frontier roots;
- докажи кои cover certificates могат да се запазят;
- дай countermodels за неправомерно пренасяне;
- отчети построяване, update, verification, memory и lifetime;
- сравни срещу recomputation на MaxPred(C), AUDIT 38 pairwise inclusion и AUDIT 37 largest-support-first fold;
- не променяй Frozen Core или frontier recurrence.

## 17. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
No canonical promotion.
No architectural modification.

---
Край на AUDIT 40.
