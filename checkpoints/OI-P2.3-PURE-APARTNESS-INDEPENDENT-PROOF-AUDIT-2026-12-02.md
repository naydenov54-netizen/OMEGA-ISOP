# OMEGA-ISOP — P2.3: НЕЗАВИСИМ МАТЕМАТИЧЕСКИ ОДИТ

Record ID: OI-P2.3-PURE-APARTNESS-INDEPENDENT-PROOF-AUDIT-2026-12-02
Дата: 2026-12-02
Обхват: Volume II, apartness foundations; Volume V, Appendix G, section G.3
Branch: research/p23-pure-apartness-independent-audit-2026-12-02
Статус: PROVED UNDER EXPLICIT PURE-APARTNESS ASSUMPTIONS
Canonical status: NOT PROMOTED
Frozen Core: UNCHANGED
Theorem registry: UNCHANGED

## 1. Точен въпрос

Даден е span от embeddings, запазващи и отразяващи apartness:

A <- C -> B.

Въпросът е дали в класа на структурите, удовлетворяващи A1-A3, съществува strong amalgam P, така че embeddings на A и B в P да съвпадат върху C и пресечението на образите им да е точно образът на C.

Този запис проверява само чистата apartness структура. Не се разглеждат допълнителни релации, операции, динамики или S3-C3 coupling ограничения.

## 2. Предпоставки и квантори

Работим в класическа Boolean логика.

За всяка структура X=(S_X,#_X) се приемат:

A1: NOT(x #_X x).
A2: x #_X y IFF y #_X x.
A3: x #_X y -> (x #_X z OR z #_X y), за всяко z in S_X.

Дефинираме:

x ~_X y IFF NOT(x #_X y).

Embeddings f:C->A и g:C->B са инективни и удовлетворяват:

x #_C y IFF f(x) #_A f(y),
x #_C y IFF g(x) #_B g(y).

Твърдението е за всеки такъв span в този точно зададен клас.

## 3. Лема 1 — ~ е еквивалентност

Рефлексивност:
От A1 следва NOT(x # x), следователно x~x.

Симетричност:
Ако x~y, тогава NOT(x#y). От A2, x#y IFF y#x, следователно NOT(y#x), т.е. y~x.

Транзитивност:
Нека x~y и y~z. Да допуснем x#z.
От A3, приложено към x#z и междинен елемент y, следва x#y OR y#z.
Това противоречи на x~y и y~z.
Следователно NOT(x#z), т.е. x~z.

Значи ~ е еквивалентност.

## 4. Лема 2 — quotient embeddings са инективни

От запазването и отразяването на apartness:

x~_C y
IFF NOT(x#_C y)
IFF NOT(f(x)#_A f(y))
IFF f(x)~_A f(y).

Следователно индуцираната карта:

f_bar: Q_C -> Q_A

е добре дефинирана и инективна, където Q_X=S_X/~_X.

По същия начин g_bar:Q_C->Q_B е инективна.

## 5. Конструкция на amalgam

Образуваме pushout на множества:

Q = Q_A UNION_(Q_C) Q_B

чрез инективните карти f_bar и g_bar.

Отделно образуваме pushout на носителите:

S_P = S_A UNION_(S_C) S_B.

Поради инективността на f,g, компонентните карти в S_P са инективни и:

image(A) INTERSECTION image(B) = image(C).

Нека q_A:S_A->Q_A и q_B:S_B->Q_B са quotient картите. По универсалното свойство на pushout-а на множества се получава добре дефинирана карта:

pi_P:S_P->Q

която върху компонентите съвпада със съответните quotient карти, последвани от каноничните карти към Q.

Дефинираме:

x #_P y IFF pi_P(x) != pi_P(y).

## 6. Лема 3 — P удовлетворява A1-A3

A1:
За всяко x, pi_P(x)=pi_P(x), следователно NOT(x#_P x).

A2:
pi_P(x)!=pi_P(y) IFF pi_P(y)!=pi_P(x), следователно #_P е симетрична.

A3:
Нека x#_P y, т.е. pi_P(x)!=pi_P(y).
За произволно z:
- ако pi_P(x)!=pi_P(z), тогава x#_P z;
- ако pi_P(x)=pi_P(z), от pi_P(x)!=pi_P(y) следва pi_P(z)!=pi_P(y), т.е. z#_P y.

Следователно x#_P z OR z#_P y за всяко z.

Значи P удовлетворява A1-A3.

## 7. Лема 4 — embeddings запазват и отразяват apartness

Pushout-ът на множества по инективни карти влага всяка компонента инективно в Q.

За x,y in A:

pi_P(x)=pi_P(y)
IFF q_A(x)=q_A(y)
IFF x~_A y
IFF NOT(x#_A y).

Следователно:

x#_A y IFF pi_P(x)!=pi_P(y)
IFF x#_P y.

Същото доказателство важи за B.

Следователно компонентните embeddings в P запазват и отразяват apartness.

## 8. Теорема P2.3 — силно сливане за чистия apartness клас

За всеки span A <- C -> B, чиито embeddings са инективни и запазват и отразяват apartness, при A1-A3 и класическа Boolean логика, конструкцията от раздел 5 дава структура P, която:

1. удовлетворява A1-A3;
2. съдържа инективни embeddings на A и B;
3. съгласува embeddings върху C;
4. запазва и отразява apartness върху всяка компонента;
5. има пресечение на образите image(A) INTERSECTION image(B)=image(C).

Следователно strong amalgam съществува за всеки span в този точно зададен чист apartness клас.

Доказателството е конструктивно и не използва уникалност на amalgam-а.

## 9. Граници на резултата

Доказателството НЕ установява:

- категориален pushout в произволна категория на apartness структури;
- amalgamation за разширения с произволни релации или операции;
- съвместимост с допълнителни relation-apartness coupling ограничения;
- пълната S3-C3 класификация;
- универсалност извън посочения Boolean A1-A3 клас.

Тук pushout се използва като pushout на множества за конструиране на носителите и quotient множества. Не се заявява универсално категориално свойство в по-богата категория.

## 10. Доказателствен статус и управление

PROVEN:
Strong amalgam съществува за всеки span в описания чист apartness клас при посочените предпоставки.

NOT PROVEN:
Разширение към пълния S3-C3 релационен клас.

UNRESOLVED:
Точният първичен S3-C3 relational signature, всички coupling ограничения и формалната decomposition/indecomposability дефиниция.

FROZEN CORE: UNCHANGED.
VOLUME II MASTER: UNCHANGED.
VOLUME III MASTER: UNCHANGED.
VOLUME IV MASTER: UNCHANGED.
VOLUME V MASTER: UNCHANGED.
NEW AXIOMS: NONE.
THEOREM REGISTRY: UNCHANGED.
CANONICAL PROMOTION: NOT PERFORMED.

END OF CHECKPOINT.
