# OMEGA-ISOP — QUOTIENT RELATION AMALGAM: НЕЗАВИСИМ ОДИТ

Record ID: OI-S3-C3-QUOTIENT-RELATION-INDEPENDENT-PROOF-AUDIT-2026-12-02
Дата: 2026-12-02
Workstream: S3-C3 / P2.4 quotient relational amalgamation
Base record: OI-S3-C3-2026-12-02-003
Branch: research/s3c3-quotient-relation-independent-audit-2026-12-02
Статус: PROVED UNDER EXPLICIT ABSTRACT ASSUMPTIONS
Canonical status: NOT PROMOTED
Frozen Core: UNCHANGED
Theorem registry: UNCHANGED

## 1. Точен обхват

Проверява се само следната абстрактна структура:
- класическа Boolean логика;
- apartness A1-A3;
- x~y IFF NOT(x#y);
- един бинарен релационен символ R;
- координатна ~-инвариантност на R;
- транзитивност на quotient-релациите;
- индуцираност на общата quotient-подструктура.

Това не е възстановяване на каноничния S3-C3 подпис. T_R, I_R, C_R и C_R* се разглеждат като изрично зададени математически условия, не като потвърдени Frozen Core ограничения.

## 2. Формална постановка

Нека A, B, C са apartness структури и:

A <- C -> B

е span от инективни embeddings, запазващи и отразяващи apartness.

Нека:

Q_X = S_X / ~_X.

Индуцираните карти на quotient-множествата са инективни. След идентификация на общото копие:

Q_A INTERSECTION Q_B = Q_C.

Нека R е бинарна релация във всяка компонента и е координатно ~-инвариантна:

I_R:
x~x' AND y~y' -> (R(x,y) IFF R(x',y')).

Следователно R се спуска до релация R_QX върху Q_X.

Предполага се, че Q_C е induced за R_QA и R_QB:

R_QA restricted to Q_C x Q_C = R_QC,
R_QB restricted to Q_C x Q_C = R_QC.

Приема се още, че R_QA и R_QB са транзитивни.

Образуваме:

Q = Q_A UNION_(Q_C) Q_B
E = R_QA UNION R_QB.

TC(E) означава нерефлексивно транзитивно затваряне чрез непразни крайни пътища, т.е. пътища с дължина поне 1.

Дефинираме върху carrier pushout P:

R_P(x,y) IFF pi_P(x) TC(E) pi_P(y).

Apartness е:

x #_P y IFF pi_P(x) != pi_P(y).

## 3. Лема A — транзитивното затваряне не добавя вътрешни двойки

Твърдение:

TC(E) restricted to Q_A x Q_A = R_QA,
TC(E) restricted to Q_B x Q_B = R_QB.

Доказателство:

Вземаме q,r in Q_A и път:

q=v0 -> v1 -> ... -> vn=r

в E.

Ако пътят напусне Q_A и се върне, всяка максимална B-side excursion има начална и крайна точка u,v в:

Q_A INTERSECTION Q_B = Q_C.

Всички ребра на тази excursion принадлежат на R_QB. По транзитивността на R_QB следва u R_QB v. Понеже Q_C е induced в Q_B, получаваме u R_QC v. Понеже Q_C е induced и в Q_A, получаваме u R_QA v.

Заместваме excursion-а с това A-side ребро. Понеже пътят е краен, повтаряме замяната крайно много пъти и получаваме път изцяло в Q_A.

От транзитивността на R_QA следва q R_QA r.

Така:

TC(E) restricted to Q_A x Q_A subseteq R_QA.

Обратното включване следва от R_QA subseteq E subseteq TC(E).

Симетрично се доказва равенството за Q_B.

Следователно Lemma A е доказана.

Забележка: доказателството не изисква иррефлексивност. То изисква транзитивност и inducedness на общата quotient-подструктура.

## 4. Следствие — релационните embeddings са induced

От I_R релацията R върху всеки компонент е pullback на quotient-релацията.

От Lemma A quotient-релацията TC(E) има точно първоначалното ограничение върху Q_A и Q_B.

Следователно:

R_P restricted to A x A = R_A,
R_P restricted to B x B = R_B.

Така компонентните embeddings запазват и отразяват R, не само apartness.

Комбинацията с quotient-based apartness amalgam дава strong amalgam за подписа (apartness, R), при всички предпоставки от раздел 2.

Ordinary amalgamation следва непосредствено от strong amalgamation.

## 5. Лема B — C_R* се запазва при транзитивно затваряне

Добавяме:

T_R:
R(x,y) AND R(y,z) -> R(x,z).

C_R*:
R(x,y) -> x#y.

Поради I_R, C_R* се спуска до quotient условието:

q R_Q r -> q != r.

Следователно R_QA и R_QB са иррефлексивни. С T_R те са транзитивни.

Твърдение: E=R_QA UNION R_QB е ациклична.

Доказателство:

Да допуснем краен насочен цикъл в E.

Ако цикълът лежи изцяло в Q_A или изцяло в Q_B, транзитивността би дала loop q R_QX q, в противоречие с иррефлексивността.

Иначе цикълът сменя страните. Всяка смяна става във възел от Q_C. Разделяме цикъла на максимални едностранни сегменти между последователни Q_C възли.

Всеки сегмент е положителен по дължина и лежи в една компонентна релация. По транзитивност началният му възел е в релация с крайния. По inducedness това ребро принадлежи на R_QC.

Следователно получаваме краен насочен затворен walk в R_QC. Ако някой сегмент започва и завършва в един и същ възел, вече имаме loop. В противен случай затвореният walk съдържа насочен цикъл. Понеже R_QC е транзитивна, съществуването на такъв цикъл води до loop q R_QC q.

Това противоречи на иррефлексивността на R_QC.

Следователно E е ациклична.

Транзитивното затваряне на ациклична релация остава иррефлексивно. Значи:

q TC(E) r -> q != r.

По дефиницията на #_P:

R_P(x,y) -> x#_P y.

Следователно C_R* се запазва.

## 6. Лема C — C_R се запазва

Добавяме вместо това:

C_R:
R(x,y) -> NOT(x#y).

Тъй като NOT(x#y) означава x~y, quotient условието е:

q R_Q r -> q=r.

Следователно всяко E ребро е loop. Нерефлексивното транзитивно затваряне, дефинирано чрез непразни пътища, съдържа само loops.

Затова R_P(x,y) предполага pi_P(x)=pi_P(y), т.е. NOT(x#_P y).

Следователно C_R се запазва.

Ако C_R и C_R* се налагат едновременно, всяка R двойка трябва едновременно да е quotient-равна и quotient-различна. Следователно R е празна. Това следствие е валидно само при едновременно налагане на двете противоположни условия.

## 7. Доказателствена класификация

PROVEN UNDER EXPLICIT ABSTRACT ASSUMPTIONS:

1. Lemma A: транзитивното затваряне не добавя вътрешни релационни двойки, при транзитивност и inducedness.
2. Компонентните embeddings са induced за R.
3. Получава се strong amalgam за абстрактния подпис (apartness, R).
4. При T_R + I_R + C_R* се запазва положителното apartness coupling; доказателството покрива и alternating finite paths.
5. При T_R + I_R + C_R се запазва отрицателното apartness coupling.

NOT ESTABLISHED:

1. Че тези условия са точният каноничен S3-C3 подпис.
2. Че T_R, I_R, C_R или C_R* са Frozen Core ограничения.
3. Пълната S3-C3 класификация.
4. U0-realizability на релационната амалгама, тъй като не е зададена ambient релация R върху U0.
5. Decomposition/indecomposability criterion.
6. Structural connectedness criterion.
7. Class I/II/III за действителния S3-C3 клас.

## 8. Source gap — остава отворен

Наличният M3.2 Handoff Section 22.1-22.6:
- задава абстрактната apartness основа и P2.3;
- допуска общи чисти релационни разширения без apartness coupling;
- изрично оставя constraint framework недоопределена;
- не задава пълния S3-C3 relational signature;
- не задава авторитетен списък на coupling constraints;
- не задава decomposition/indecomposability семантика.

Има и несъответствие между името на извлечения Library файл (v2.1) и вътрешния му version header (v2.3). Този одит не нормализира това несъответствие и не приема оперативния handoff за първичен научен източник.

Следователно математическите резултати в този запис остават условни спрямо изрично описания абстрактен клас.

## 9. Governance

FROZEN CORE: UNCHANGED.
VOLUME II / III / IV / V MASTERS: UNCHANGED.
NEW AXIOMS: NONE.
THEOREM REGISTRY: UNCHANGED.
RL / CE / CE-V STATUS: UNCHANGED.
CANONICAL PROMOTION: NOT PERFORMED.
S3-C3 CANONICAL SIGNATURE: OPEN.
DECOMPOSITION SEMANTICS: OPEN.
CLASS III OBSTRUCTION: NOT ESTABLISHED.

END OF INDEPENDENT AUDIT.
