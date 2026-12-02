# OMEGA-ISOP — U0 ORDINARY / STRONG AMALGAMATION: НЕЗАВИСИМ ОДИТ

Record ID: OI-U0-ORDINARY-STRONG-INDEPENDENT-AUDIT-2026-12-02
Дата: 2026-12-02
Workstream: P2.3 / U0-realizability
Base research record:
- OI-U0-ALL-STRONG-AMALGAMS-CRITERION-2026-12-02
- OI-U0-ORDINARY-STRONG-AMALGAMS-CLASSIFICATION-2026-12-02
Branch: research/u0-ordinary-strong-independent-audit-2026-12-02
Статус: INDEPENDENT PROOF AUDIT — PURE APARTNESS SCOPE
Canonical status: NOT PROMOTED
Frozen Core: UNCHANGED
Theorem registry: UNCHANGED

## 1. Цел и точен домейн

Проверява се класификацията на ordinary и strong amalgams за структури X=(S_X,#_X), удовлетворяващи:

A1: NOT(x #_X x)
A2: x #_X y IFF y #_X x
A3: x #_X y -> (x #_X z OR z #_X y), за всяко z.

Логиката е класическа Boolean логика.
Дефиниция:

x ~_X y IFF NOT(x #_X y).

Embeddings са инективни и запазват и отразяват apartness.

Резултатите по-долу са само за подписа с apartness. Не се пренасят автоматично към допълнителни релации, операции, динамики или S3-C3 coupling ограничения.

## 2. Проверка на quotient структурата

От A1-A3 следва, че ~ е еквивалентност:
- рефлексивност от A1;
- симетричност от A2;
- транзитивност чрез A3 и класическо доказателство чрез противоречие.

Ако e:X->Y е embedding, тогава:

x~_X y IFF e(x)~_Y e(y).

Следователно индуцираната карта между quotient-множествата е добре дефинирана и инективна.

Тази стъпка е валидна за всеки embedding, който запазва И отразява apartness. Само preservation не е достатъчно.

## 3. Независима проверка на параметризацията M и μ

Нека е фиксиран span:

A <- C -> B.

Разглеждаме amalgam P и ограничаваме carrier-а му до обединението на образите на A и B. Това ограничение остава структура от същия чист apartness клас и пак е amalgam. Следователно допълнителни елементи извън обединението не са нужни за класификацията.

### 3.1 Quotient-level matching M

Понеже embeddings от A и B в P запазват и отразяват apartness, един ~_P-клас не може да съдържа два различни ~_A-класа или два различни ~_B-класа.

Класовете, идващи от C, вече са съгласувани от span-а. Допълнително сливане на quotient-класове може да се извърши само между:
- един частен quotient-клас от A;
- един частен quotient-клас от B.

Всеки частен клас може да участва най-много в едно такова сливане. Следователно допълнителните quotient идентификации са точно частично съчетаване:

M subseteq Priv_A x Priv_B.

Това доказва необходимостта на M.

Обратно, всяко такова M определя quotient partition, без да слива два различни quotient-класа от една компонента.

### 3.2 Element-level matching μ

Във всеки вече определен quotient-блок:
- общите елементи от C са идентифицирани предварително;
- останалите допълнителни идентификации могат да бъдат само между A-страна и B-страна;
- инективността на embeddings забранява идентификация на два различни елемента от една и съща компонента.

Затова допълнителните идентификации са точно частична биекция μ между A-елементите и B-елементите в съответния блок, като елементите от C се изключват.

Обратната конструкция, която факторизира носещото множество само по двойките от μ и задава apartness като различие на quotient-блокове, запазва A1-A3 и запазва/отразява компонентните apartness отношения.

Следователно параметризацията чрез (M, μ) е необходима и достатъчна, до изоморфизъм над фиксирания span.

## 4. Strong amalgamation е точно μ = empty

Strong amalgamation изисква:

image(A) INTERSECTION image(B) = image(C).

M идентифицира quotient-класове, но не идентифицира carrier елементи. Следователно M може да е непразно и amalgam-ът пак да е strong.

Само μ създава допълнителни общи carrier елементи извън C.

Следователно:

P is strong IFF μ_r is empty for every quotient block r.

Тази формулировка е коректна в чистия apartness подпис.

## 5. Проверка на минималните fiber sizes

За общ quotient-блок q_C:

- общите C елементи се броят веднъж;
- A- и B-частите извън C могат да бъдат съчетани частично.

За крайни класове максималната допустима идентификация има размер min(|A_r\C_r|, |B_r\C_r|). Полученият минимален carrier fiber е:

n_min(q_C) = max(|A_r|, |B_r|).

За matched private quotient-класове:

n_min(q_A,q_B) = max(|q_A|, |q_B|).

За unmatched private клас размерът остава |q|.

За strong amalgam няма допълнителни element identifications, така че:

n_strong(q_C) = |q_A| + |q_B| - |q_C|

и за matched private classes:

n_strong(q_A,q_B) = |q_A| + |q_B|.

Тези крайни формули са правилни. За безкрайни множества трябва да се използва самата частична биекция μ и кардиналността на фактор-множеството; не се използва невалидно кардинално изваждане.

## 6. Проверка на U0 embeddability

Нека ambient структурата е U0=(U0,#0), с quotient:

DS0 = U0 / ~0.

За всеки d in DS0 дефинираме ambient fiber:

U_d = {u in U0 : [u]_~0 = d}.

За фиксирана amalgam P, apartness embedding h:P->U0 съществува тогава и само тогава, когато:
1. различните quotient-класове на P се изпращат в различни класове на DS0;
2. всеки carrier fiber на P се изпраща инективно в съответния ambient fiber U_d.

Необходимост:
Ако два различни quotient-класа на P се изпратят в един ambient quotient-клас, apartness между техни представители няма да бъде отразена. В рамките на един quotient-клас h трябва да е инективно.

Достатъчност:
Избираме инективно съпоставяне на quotient-класовете към ambient quotient-класове и инекция на всеки fiber в избрания ambient fiber. Обединението на тези инекции е инективно и запазва/отразява apartness.

Следователно критерият е необходим и достатъчен.

## 7. Краен capacity критерий

За крайни структури нека carrier fiber sizes са сортирани:

n_1 >= n_2 >= ... >= n_m

и ambient capacities:

c_1 >= c_2 >= ... >= c_r.

Инективно разпределение на fibers към различни ambient quotient-класове съществува точно когато:

m <= r
и
n_i <= c_i за всяко i=1,...,m.

Необходимост:
Ако n_k>c_k, поне k source fibers имат размер поне n_k, но най-много k-1 ambient fibers имат капацитет поне n_k. Инективно разпределение е невъзможно.

Достатъчност:
Съпоставяме i-тия по големина source fiber с i-тия по големина ambient fiber и използваме n_i<=c_i за вътрешна инекция.

Това доказва крайния сортиран критерий. За безкрайни множества се използва общият критерий с изрични инекции; крайният сортиран аргумент не се обобщава автоматично.

## 8. Съществуване на някаква ordinary или strong amalgam в U0

За ordinary amalgam, при фиксирано M, минималните fiber sizes се постигат чрез максимални частични биекции μ във всеки блок. Следователно:
- ако минималните fibers могат да се разпределят в U0, ordinary amalgam съществува в U0;
- ако не могат, никоя друга μ няма да намали необходимия капацитет допълнително.

За strong amalgam се използват по-големите strong fiber sizes и се търси допустимо M.

Това показва защо ordinary amalgamation в U0 може да съществува, без strong amalgamation да съществува.

Импликацията:

Strong amalgam in U0 => Ordinary amalgam in U0

е валидна.

Обратната импликация е невярна.

## 9. Контрамодел за обратната импликация

Нека U0 има два singleton quotient-класа:

U0={c,d}, c#0d.

Нека:

A={c_A,a}, B={c_B,b}, C={c},

като c_A и a са apart, както и c_B и b.

Ordinary amalgam може да идентифицира a и b и да се реализира чрез:
c_A->c, a->d;
c_B->c, b->d.

Embeddings на A и B са инективни и запазват/отразяват apartness.

Strong amalgam изисква три различни carrier елемента, защото:

|A|+|B|-|C| = 2+2-1 = 3,

а |U0|=2.

Следователно ordinary amalgam в U0 съществува, но strong amalgam в същия U0 не съществува.

Това е контрамодел за обратната импликация, а не за съществуването на абстрактна strong amalgam извън U0.

## 10. Ограничения и отделни въпроси

Този одит НЕ доказва:
- amalgamation за допълнителни релации или операции;
- релационна съвместимост с S3-C3;
- разширяване U0->U0';
- универсално правило за admissibility извън посочения pure apartness клас;
- категориален pushout в по-богата категория;
- канонична регистрация на резултатите.

Ако embeddings в U0 са предварително фиксирани, проверката е отделна: обединението на техните образи дава ordinary amalgam, а тя е strong точно когато пресечението е образът на C. Критериите с M и μ се отнасят до свободен избор на embeddings/amalgam над абстрактния span.

## 11. Финален доказателствен статус

PROVEN UNDER EXPLICIT PURE-APARTNESS ASSUMPTIONS:
1. Параметризацията на amalgams чрез quotient matching M и element matching μ.
2. Strong iff μ is empty.
3. Точният fiber criterion за embedding на фиксирана amalgam в U0.
4. Крайният сортиран capacity criterion.
5. Съществуването на ordinary amalgam в U0 чрез минималните fibers и допустим M.
6. Възможността ordinary amalgam да съществува в U0 без strong amalgam.

NOT ESTABLISHED:
1. Пълна класификация за каноничния S3-C3 релационен клас.
2. Релационно разширение към пълния подпис на OMEGA-ISOP.
3. Разрешение за U0 extension.
4. Каноничен theorem-registry статус.

FROZEN CORE: UNCHANGED.
VOLUME II: UNCHANGED.
VOLUME III: UNCHANGED.
VOLUME IV: UNCHANGED.
VOLUME V MASTER: UNCHANGED.
APPENDIX G: UNCHANGED.
NEW AXIOMS: NONE.
THEOREM REGISTRY: UNCHANGED.
CANONICAL PROMOTION: NOT PERFORMED.

END OF INDEPENDENT AUDIT.
