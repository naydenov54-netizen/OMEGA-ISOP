# OMEGA-ISOP — P2.3 / U0: ПЪЛНА КЛАСИФИКАЦИЯ НА ORDINARY И STRONG AMALGAMS

Record ID: OI-U0-ORDINARY-STRONG-AMALGAMS-CLASSIFICATION-2026-12-02
Дата: 2026-12-02
Workstream: P2.3 / U0-realizability
Статус: PROVED UNDER EXPLICIT PURE-APARTNESS ASSUMPTIONS
Тип: отделен временен математически research record
Предходен запис: OI-U0-ALL-STRONG-AMALGAMS-CRITERION-2026-12-02
Branch: research/p23-u0-all-strong-amalgams-2026-12-02
Frozen Core: UNCHANGED
Canonical status: NOT PROMOTED

## 0. Цел

Този запис допълва класификацията на всички fixed-carrier strong amalgams с класификация на всички ordinary amalgams в чистия Boolean apartness клас A1-A3.

Основният резултат:

Всяка ordinary amalgam се описва от две независими нива:

1. частично съчетаване M между quotient-класове на A и B, което определя кои equivalence classes се сливат;
2. частично съчетаване на елементи вътре във всеки така получен quotient-клас, което определя кои точки от A и B се идентифицират като един и същ елемент.

Strong amalgamation е специалният случай, в който второто съчетаване е празно.

Това дава точен критерий за ordinary и strong amalgamation във фиксиран U0 и обяснява формално защо ordinary amalgamation може да съществува, когато strong amalgamation е невъзможна.

## 1. Предпоставки и означения

Нека A=(S_A,#_A), B=(S_B,#_B), C=(S_C,#_C) удовлетворяват:

A1: NOT(x # x)
A2: x # y IFF y # x
A3: x # y -> (x # z OR z # y)

При класическа Boolean логика:

x ~_X y IFF NOT(x #_X y).

Тогава ~_X е еквивалентност.

Нека f:C->A и g:C->B са инективни embeddings, запазващи и отразяващи apartness.

Поставяме:

Q_X = S_X / ~_X.

Индуцираните карти:

f_bar:Q_C->Q_A
g_bar:Q_C->Q_B

са инективни.

Частните quotient-класове са:

Priv_A = Q_A \ f_bar(Q_C)
Priv_B = Q_B \ g_bar(Q_C).

Работим до изоморфизъм над фиксирания span. За всяка amalgam можем да ограничим носителя до обединението на образите на A и B, защото подписът съдържа само apartness и индуцираната подструктура върху това обединение продължава да удовлетворява A1-A3.

## 2. Теорема: класификация на всички ordinary amalgams

Нека P е произволна ordinary amalgam на A и B над C в класа A1-A3.

Тогава P се определя точно от:

A. частично съчетаване M между Priv_A и Priv_B;

B. за всеки quotient-блок, определен от M, частично биективно съчетаване μ между елементите от A-страната и B-страната извън вече общите елементи от C.

### 2.1 Quotient-level matching M

Във всяка A1-A3 структура ~ е еквивалентност.

Понеже embeddings запазват и отразяват apartness, ограничението на ~_P върху A е точно ~_A, а върху B е точно ~_B.

Следователно един ~_P-клас не може да съдържа два различни quotient-класа от A, нито два различни quotient-класа от B.

Общите quotient-класове от Q_C вече са съчетани чрез span-а. Всяка допълнителна идентификация на quotient-класове може да бъде само между един частен клас от A и един частен клас от B.

Тези допълнителни идентификации образуват частично съчетаване:

M subseteq Priv_A x Priv_B.

Това доказва необходимостта на M.

### 2.2 Element-level matching μ

Фиксираме един quotient-блок r.

Нека A_r и B_r са съответните класове от компонентите, които образуват r.

Ако r е общ клас, идващ от q_C, нека:

C_r = f(q_C) = g(q_C).

Елементите на C_r вече са идентифицирани от span-а. Допълнителните възможни идентификации са само между:

A_r \ C_r
и
B_r \ C_r.

Ако r е частен matched block от M, допълнителните идентификации са между целия A_r и целия B_r.

Понеже embeddings са инективни, всеки елемент може да бъде идентифициран с най-много един елемент от другата страна. Следователно допълнителните идентификации образуват частична биекция:

μ_r: L_r ⇀ R_r.

Не може да има идентификация между различни quotient-блокове, защото тогава те биха станали един и същ ~_P-клас.

### 2.3 Обратна конструкция

Нека са зададени:

- частично съчетаване M между частните quotient-класове;
- за всеки блок r, частична биекция μ_r между съответните елементни части.

Започваме от carrier pushout S_A COPRODUCT_(S_C) S_B и факторизираме само по двойките елементи, определени от μ_r.

Полученият носител не идентифицира два различни елемента от една и съща компонента, защото всяко μ_r е частична биекция.

Дефинираме equivalence classes чрез quotient-блоковете, определени от M, и поставяме:

x #_P y IFF x и y принадлежат към различни quotient-блокове.

Тъй като #_P е допълнение на еквивалентност, P удовлетворява A1-A3.

Ограниченията върху A и B са точно първоначалните отношения, защото M не слива два класа от една компонента.

Следователно получаваме ordinary amalgam.

Конструкцията е обратна на описанието от 2.1-2.2. Параметрите M и μ се възстановяват от amalgam-а, така че класификацията е точна до изоморфизъм над span-а.

QED.

## 3. Следствие: Strong amalgamation е точно μ = empty

Образите на A и B се пресичат извън общия образ на C точно в елементите, идентифицирани чрез някое μ_r.

Следователно:

P е strong
IFF
μ_r = empty за всеки quotient-блок r.

Важно:

M може да е непразно, докато amalgam-ът остава strong.

Причината е, че M слива quotient-класове, но не идентифицира самите carrier елементи. Strong amalgamation ограничава пресичането на носещите образи, а не броя на елементите, които са ~-еквивалентни.

Това разграничение е съществено.

## 4. Точни размери на quotient fibers

За общ quotient-клас q_C с образи q_A и q_B:

- общите елементи от C се идентифицират предварително;
- допълнителните A- и B-елементи са съответно q_A\f(q_C) и q_B\g(q_C).

При силна амалгама размерът на блока е:

n_strong(q_C) = |q_A| + |q_B| - |q_C|

за крайни множества.

При ordinary amalgam, ако μ идентифицира t допълнителни двойки:

n_ordinary(q_C) = |q_A| + |q_B| - |q_C| - t.

Минималният възможен размер се получава при максимално съчетаване на двете допълнителни части:

n_min(q_C) = max(|q_A|, |q_B|).

За matched private quotient-класове q_A,q_B:

n_strong(q_A,q_B) = |q_A| + |q_B|

n_min(q_A,q_B) = max(|q_A|, |q_B|).

За unmatched private клас размерът е съответно |q_A| или |q_B|.

Тези формули са за крайни множества. За безкрайни множества точният обект е частичната биекция μ; не се използва формално изваждане на безкрайни кардиналности.

## 5. U0-реализуемост: ordinary amalgam

Нека:

A0=(U0,#0)
DS0=U0/~0

и за всеки d in DS0:

U_d={u in U0 : [u]_~0=d}.

За фиксиран ordinary amalgam P, embedding P->A0 съществува тогава и само тогава, когато:

1. quotient-блоковете на P могат да се изпратят инективно в различни класове d от DS0;
2. всеки carrier fiber на P се влага инективно в съответния U_d.

За крайни структури нека размерите на fibers са сортирани:

n_1 >= ... >= n_m

а ambient class capacities са:

c_1 >= ... >= c_r.

Тогава embedding съществува точно когато:

m <= r

и:

n_i <= c_i за всяко i=1,...,m.

### Теорема: съществуване на някаква ordinary amalgam в U0

Съществува ordinary amalgam на A и B над C, която се влага в U0, тогава и само тогава, когато съществува quotient-level matching M, за който минималните block sizes:

- max(|q_A|,|q_B|) за всеки matched pair;
- max(|q_A|,|q_B|) за всеки common quotient block;
- |q| за всеки unmatched private class;

могат да бъдат инективно разпределени между ambient ~0-класовете с достатъчен капацитет.

За крайни структури това е еквивалентно на сортирания критерий n_i<=c_i.

Доказателство:

Всяка ordinary amalgam има някакво μ, така че размерът на всеки fiber е поне съответния минимум. Следователно capacity criterion е необходим.

Ако минималните размери се побират, избираме максимална частична биекция μ_r във всеки блок. Получената ordinary amalgam има точно минималните fiber sizes и се влага в U0 чрез избраните ambient класове. Следователно условието е достатъчно.

QED.

## 6. Сравнение между ordinary и strong U0 критерии

За фиксирано quotient matching M:

ORDINARY:
Използва минималните fiber sizes, защото допуска идентифициране на елементи от двете компоненти.

STRONG:
Използва максималните fiber sizes на carrier pushout-а, защото не допуска допълнително идентифициране на елементи.

Следователно:

Strong amalgam in U0 => Ordinary amalgam in U0.

Обратната импликация е невярна.

### Контрамодел

Нека:

U0={c,d}
с два различни ~0-класа {c} и {d}.

Нека:

A={c_A,a}
B={c_B,b}
C={c}

като във всяка компонента c е apart от частната точка.

Ordinary amalgam се реализира в U0 чрез:

c_A->c, a->d
c_B->c, b->d.

Тук a и b се идентифицират в общата амалгама. Embeddings на A и B остават инективни и запазват/отразяват apartness.

Но strong amalgam изисква три различни carrier елемента:

|A|+|B|-|C|=2+2-1=3,

докато |U0|=2.

Следователно:

ORDINARY AMALGAM IN U0: EXISTS.
STRONG AMALGAM IN U0: DOES NOT EXIST.

Това е точен контрапример срещу отъждествяването на двата вида съществуване.

## 7. Фиксирани embeddings срещу свободен избор на embeddings

Ако вече са фиксирани embeddings:

u_A:A->U0
u_B:B->U0
u_A o f = u_B o g,

тогава обединението на образите е ordinary amalgam в U0.

Тя е strong точно когато:

u_A(A) INTERSECTION u_B(B) = u_C(C).

Това е различно от задачата да се търсят някакви embeddings на A и B в U0. При свободен избор се използват quotient matching и capacity критерият от този запис.

## 8. Релационно разширение за точния клас от Records 026-027

За:

K={A1-A3,T_R,C_R,I_R}

предходният резултат 027 доказва, че quotient-level matching M е допустимо само между класове с еднакъв R-activity flag.

Следователно класификацията в този запис се пренася към тази точно зададена релационна подтеория, като се добави условието:

flag_A(q_A)=flag_B(q_B)

за всяка matched двойка.

Element-level partial bijections μ_r остават допустими, защото R е пълният квадрат или празното отношение върху всеки ~-клас. Идентифицирането на отделни елементи в един и същ merged quotient block не променя activity flag.

Това разширение е валидно само за K={A1-A3,T_R,C_R,I_R}. Не се пренася към C_R* или към нереконструирания пълен S3-C3 клас.

## 9. Доказателствен статус

PROVEN UNDER EXPLICIT PURE-APARTNESS ASSUMPTIONS:

1. Всички ordinary amalgams върху обединението на component images се класифицират чрез quotient-level partial matching M и element-level partial bijections μ.
2. Strong amalgamation е точно специалният случай μ=empty.
3. За всяка фиксирана ordinary amalgam е доказан точен U0 embeddability criterion.
4. За крайни структури е доказан сортираният capacity criterion.
5. Даден е необходим и достатъчен критерий за съществуване на някаква ordinary amalgam в U0 чрез минималните fiber sizes.
6. Доказано е, че ordinary amalgamation може да съществува в U0 без strong amalgamation.

CONDITIONAL RELATIONAL EXTENSION:

Класификацията се пренася към {A1-A3,T_R,C_R,I_R} с matching само между равни R-activity flags.

NOT ESTABLISHED:

- Пълна ordinary/strong класификация за каноничния S3-C3 клас.
- Реализация на релационния клас в ambient U0 с R, защото такъв ambient relational realization не е зададен в Volume II.
- Разширяване U0->U0'.
- Категориален pushout.
- Канонична регистрация.

## 10. Governance

FROZEN CORE: UNCHANGED.
VOLUME II: UNCHANGED.
VOLUME III: UNCHANGED.
VOLUME V MASTER: UNCHANGED.
APPENDIX G: UNCHANGED.
RECORDS 025-028: UNCHANGED.
RECORD 072: UNCHANGED.
THEOREM REGISTRY: UNCHANGED.
NEW AXIOMS: NONE.
CANONICAL PROMOTION: NOT PERFORMED.

END OF RECORD
