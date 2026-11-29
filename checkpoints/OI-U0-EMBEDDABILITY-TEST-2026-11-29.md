# OMEGA-ISOP — U0-EMBEDDABILITY TEST

**Record ID:** OI-U0-EMBEDDABILITY-TEST-2026-11-29  
**Date:** 2026-11-29  
**Workstream:** P2.3 / U0 compatibility / strong versus ordinary amalgamation  
**Status:** RESEARCH AUDIT; CONDITIONAL MATHEMATICAL CRITERIA ESTABLISHED  
**Canonical status:** No Frozen Core change; no theorem registration  
**Branch:** research/p23-u0-compatibility-status-2026-11-29

---

## 1. Цел и защитен обхват

Целта е да се провери дали абстрактният обект P от quotient-based конструкцията P2.3 може:

1. да се вложи като apartness-подструктура в същия фиксиран носител U0;
2. да се вложи в изрично разрешен друг носител U0';
3. да реализира конкретен вече зададен span A <- C -> B, чиито компонентни embeddings са фиксирани;
4. да бъде заменен от друг amalgam, включително ordinary или алтернативен strong amalgam, ако точно обектът P2.3 не се реализира.

Не се въвеждат нови аксиоми. Не се променят дефиниции, аксиоми или статути на Frozen Core, Volume II, Volume III или Volume V. Резултатът е изследователски критерий, не нова теорема в регистъра.

## 2. Изходна структура

Използва се източниково възстановената Boolean apartness структура:

~~~text
A0 = (U0, #0)
x ~0 y IFF NOT(x #0 y)
DS = U0 / ~0
pi0 : U0 -> DS
~~~

При A1-A3 и класическа Boolean логика, ~0 е еквивалентност. В тази реализация:

~~~text
x #0 y IFF pi0(x) != pi0(y)
~~~

За P2.3:

~~~text
QA = SA / ~A
QB = SB / ~B
QC = SC / ~C

Q = pushout(QA <- QC -> QB)
SP = pushout(SA <- SC -> SB)

piP : SP -> Q
x #P y IFF piP(x) != piP(y)
~~~

P2.3 дава абстрактен силен amalgam в чистия apartness клас при посочените предпоставки. Това само по себе си не твърди, че P е подструктура на същия U0.

## 3. Критерий A: абстрактният P може ли да се вложи някъде в U0?

За всеки q in Q дефинираме quotient fiber:

~~~text
P_q = { x in SP | piP(x) = q }
~~~

За всеки d in DS:

~~~text
U_d = { u in U0 | pi0(u) = d }
~~~

### Proposition A — точен критерий за абсолютна вложимост

Съществува embedding h:P -> A0, който запазва и отразява apartness, тогава и само тогава, когато съществува инективно отображение:

~~~text
phi : Q -> DS
~~~

такова, че за всяко q in Q има инекция:

~~~text
h_q : P_q -> U_phi(q)
~~~

Еквивалентно, трябва да могат да се изберат различни quotient-класове в DS за различните q от Q, като всеки избран клас в U0 има достатъчно елементи за съответния fiber P_q.

При крайни класове това означава:

~~~text
|P_q| <= |U_phi(q)|, за всяко q in Q
~~~

и броят на нужните различни q-класове не може да надвишава |DS|.

За безкрайни множества се използва обичайното сравнение на мощности, не числена апроксимация.

### Доказателство

(=>) Нека h е embedding. Понеже h запазва и отразява apartness:

~~~text
x #P y IFF h(x) #0 h(y)
~~~

Следователно:

~~~text
piP(x) = piP(y) IFF pi0(h(x)) = pi0(h(y))
~~~

Значи h индуцира добре дефинирано отображение phi:Q->DS. То е инективно, защото различни P quotient-класове са apartness-различими и reflection не позволява образите им да попаднат в един U0 quotient-клас. Ограничението на h върху всеки fiber P_q е инекция към U_phi(q).

(<=) Нека съществуват такава инекция phi и инекции h_q. Обединяваме h_q по отделните, взаимно несъвпадащи fibers P_q. Получава се инекция h:SP->U0. За x,y in SP:

~~~text
x #P y
IFF piP(x) != piP(y)
IFF phi(piP(x)) != phi(piP(y))
IFF pi0(h(x)) != pi0(h(y))
IFF h(x) #0 h(y)
~~~

Следователно h е embedding, който запазва и отразява apartness. QED.

**Важно:** Самото условие |SP| <= |U0| е необходимо, но не е достатъчно. Разпределението на елементите по ~-класове също трябва да съвпада с наличните класове в U0.

## 4. Критерий B: реализация на конкретен фиксиран span в същия U0

Това е по-силната и по-релевантна проверка за съвместимост с вече зададени конфигурации.

Нека са дадени embeddings:

~~~text
uA : A -> A0
uB : B -> A0
uA o f = uB o g
~~~

където f:C->A и g:C->B са embeddings на span-а. Съвпадението върху C позволява да се дефинира единствено отображение върху carrier pushout-а:

~~~text
uP : SP -> U0
~~~

със зададени ограничения uP|A=uA и uP|B=uB.

### Proposition B — точен критерий за extension на фиксирания span

P2.3 се реализира като embedding в същия U0, който продължава точно uA и uB, тогава и само тогава са изпълнени едновременно:

**B1. Точна carrier-инекция / strong intersection**

~~~text
uA(A) INTERSECTION uB(B) = uC(C)
~~~

където uC е общото отображение върху C.

**B2. Инекция на quotient pushout-а**

Индуцираното отображение:

~~~text
phi : Q -> DS
~~~

трябва да е добре дефинирано и инективно.

Добре дефинираността следва от съгласуваността на компонентните quotient embeddings върху QC. Инективността е допълнителното условие, което изключва сливане в U0 на два различни quotient-класа, които P2.3 държи различни.

### Доказателство

B1 е еквивалентно на инективността на единственото отображение uP върху pushout-а на carrier-множествата. Ако B1 се провали, два елемента от различни компоненти, които P2.3 не идентифицира, получават един и същ образ.

При B1, uP е инекция. Понеже компонентните embeddings запазват и отразяват apartness, те индуцират съгласувани отображения QA->DS и QB->DS. По универсалното свойство на quotient pushout-а те дават phi:Q->DS. Ако phi не е инективно, различни P quotient-класове се изпращат в един U0 quotient-клас и apartness reflection се нарушава. Ако phi е инективно, за всяка двойка x,y в SP еквивалентността от Proposition A е изпълнена. Следователно uP е apartness embedding. QED.

**Следствие:** За фиксиран span не е достатъчно P да е абстрактно вложим някъде в U0. Трябва да се вложи чрез точно онова отображение, което продължава дадените uA и uB.

## 5. Контрапример B: carrier размерът е достатъчен, но P2.3 не се влага

Нека:

~~~text
U0 = {a,b,c}
~0-класове: {a,b}, {c}
x #0 y IFF x и y са в различни ~0-класове
~~~

Това е допустима A1-A3 Boolean apartness структура.

Дефинираме:

~~~text
A = {a,c}
B = {b,c}
C = {c}
~~~

Компонентните структури са индуцирани от U0. Span embeddings са включванията.

Carrier-ите удовлетворяват:

~~~text
A INTERSECTION B = C
|SP| = |A| + |B| - |C| = 3 = |U0|
~~~

Но quotient-ите са:

~~~text
QA = {[a],[c]}
QB = {[b],[c]}
QC = {[c]}
Q  = {[a],[b],[c]}
DS = {{a,b},{c}}
~~~

P2.3 изисква три различни quotient-класа. U0 има само два. Следователно няма инективно phi:Q->DS и P2.3 не се влага в същия U0.

Това е контрапример на твърдението, че равенството на carrier-мощностите е достатъчно за U0-реализуемост.

**Критично ограничение на извода:** Този пример показва, че конкретният quotient-pushout P2.3 не се реализира в U0. Той НЕ доказва, че в U0 не съществува друг strong amalgam.

Всъщност в този пример има алтернативен amalgam върху carrier {a,b,c}, в който a~b и c е отделен клас. Той продължава двете компонентни embeddings и запазва exact carrier intersection C. Следователно неуспехът на конкретния P2.3 обект не е доказателство за общ провал на strong amalgamation.

## 6. Контрапример C: ordinary amalgam в U0, но не и strong amalgam в U0

Нека U0 има два елемента:

~~~text
U0 = {c,d}
c #0 d
~~~

Нека A и B са абстрактни двуелементни apartness конфигурации:

~~~text
A = {cA,a}
B = {cB,b}
C = {c}
~~~

и embeddings в U0 са:

~~~text
uA(cA)=c, uA(a)=d
uB(cB)=c, uB(b)=d
~~~

Те съвпадат върху C и всеки поотделно е инективен apartness embedding.

Strong amalgam върху carrier pushout-а би изисквал три различни елемента:

~~~text
|SP| = 2 + 2 - 1 = 3 > |U0| = 2
~~~

Затова такъв strong amalgam не може да се вложи в този U0.

Но ordinary amalgam съществува: и двете компонентни embeddings се реализират в U0, като a и b получават един и същ образ d. Образите на A и B се пресичат в повече от C, но ограниченията на всяка компонента остават embeddings.

**Извод:** Във фиксиран ambient U0 може да има ordinary amalgam без strong amalgam. Следователно резултатите трябва да се отчитат отделно.

## 7. Три различни значения на „P се влага в U0“

Те не трябва да се смесват:

1. **Absolute embeddability:** Съществува някакво embedding h:P->U0. Проверява се с Proposition A.
2. **Span-relative extension:** Съществува embedding P->U0, който продължава точно вече зададените uA и uB. Проверява се с Proposition B.
3. **Existence of another amalgam in U0:** Може да има друг strong или ordinary amalgam в U0, дори когато конкретният P2.3 обект не се влага. Това е отделна задача за съществуване, не следствие от Proposition A/B.

Също така:

- „P2.3 не се влага в U0“ не означава „няма strong amalgam в U0“.
- „Няма strong amalgam в U0“ не означава „няма ordinary amalgam в U0“.
- „P се влага в някакъв U0'“ не означава „P продължава първоначалния span в U0'“.

Последната разлика е важна: ако U0' е истинско разширение, което трябва да запази старите embeddings uA и uB, то вече съществуващите quotient-сливания между образите им не могат просто да бъдат отменени. Ако U0' е нова реализация без фиксирани стари embeddings, това е различен проблем.

## 8. Алгоритъм за крайни структури

За крайни U0 и краен span тестът може да се изпълнява точно:

~~~text
INPUT:
  U0, #0
  A, B, C
  f:C->A, g:C->B
  uA:A->U0, uB:B->U0

STEP 1:
  Verify A1-A3 for U0 and component structures.
  Verify uA and uB are injective and preserve/reflect #.
  Verify uA o f = uB o g.

STEP 2:
  Construct ~A, ~B, ~C and quotient sets QA, QB, QC.

STEP 3:
  Construct quotient pushout Q = QA UNION_QC QB.
  Construct carrier pushout SP = A UNION_C B.

STEP 4:
  Define #P by:
    x #P y IFF piP(x) != piP(y)

STEP 5 — ABSOLUTE TEST:
  Search for injective phi:Q->DS.
  For each q in Q, check whether:
    |P_q| <= |U_phi(q)|
  If such phi exists, P embeds absolutely into U0.

STEP 6 — FIXED-SPAN TEST:
  Check:
    uA(A) INTERSECTION uB(B) = uC(C)
  Construct induced phi:Q->DS.
  Check whether phi is injective.
  Both conditions are necessary and sufficient for P2.3 to extend the fixed span into U0.

STEP 7 — ORDINARY / STRONG SEPARATION:
  Independently search for compatible embeddings of A and B into U0:
    - ordinary: component maps injective, agree on C;
    - strong: additionally, image(A) INTERSECTION image(B) = image(C).
  Do not infer either result from failure of the canonical P2.3 embedding.

OUTPUT:
  P2.3_ABSOLUTE_IN_U0 = YES / NO
  P2.3_EXTENDS_FIXED_SPAN_IN_U0 = YES / NO
  SOME_STRONG_AMALGAM_IN_U0 = YES / NO / NOT_TESTED
  SOME_ORDINARY_AMALGAM_IN_U0 = YES / NO / NOT_TESTED
  U0_EXTENSION_STATUS = AUTHORIZED / NOT_AUTHORIZED / UNRESOLVED
~~~

За общи безкрайни структури крайният алгоритъм не е достатъчен; нужни са кардинални и структурни аргументи.

## 9. U0' — разширение или нова реализация?

Преди тест с U0' трябва да се избере една от две различни семантики:

**A. Extension semantics**

~~~text
U0 subseteq U0'
#0' restricted to U0 x U0 = #0
~~~

Старите embeddings uA и uB трябва да се запазят. Тогава критерият B се прилага към U0', но quotient-класовете на старите елементи не могат да се пренареждат.

**B. Re-realization semantics**

U0' е нов carrier, в който P се реализира, без изискване старите uA и uB да се запазят като конкретни embeddings.

Тогава се прилага абсолютният критерий A към U0'.

В наличните проверени източници не е намерено общо правило, което автоматично разрешава или забранява extension semantics за U0. Затова не се приема, че U0 може да се разширява произволно.

## 10. Резултати и статус

**ESTABLISHED MATHEMATICAL CRITERIA**
- Точен критерий за абсолютна вложимост на P в U0 чрез инективно отображение на quotient-класовете и достатъчна мощност на fibers.
- Точен критерий за продължаване на фиксиран span: exact carrier intersection плюс инективност на индуцирания quotient map.
- Разграничение между неуспех на конкретния P2.3 обект и неуспех на всички strong amalgams.
- Краен пример за ordinary amalgam без strong amalgam в един и същ фиксиран U0.

**NOT ESTABLISHED**
- Че произволен P2.3 обект се влага в текущия U0.
- Че U0 може по общо правило да бъде разширяван до U0'.
- Че P2.3 е единствен или каноничен amalgam в категорията на всички apartness структури.
- Че неуспехът на P2.3 в U0 означава Class III obstruction.
- Че резултатът решава допълнителните S3-C3 relation/apartness coupling constraints.

**CURRENT VERDICT**

~~~text
ABSTRACT P2.3 STRONG APARTNESS AMALGAM: CONDITIONAL
P2.3 ABSOLUTE EMBEDDABILITY INTO FIXED U0: NOT UNIVERSAL
P2.3 EXTENSION OF A FIXED U0-SPAN: EXACT CRITERION ESTABLISHED
ORDINARY VS STRONG AMALGAMABILITY: MUST BE TESTED SEPARATELY
U0 -> U0' EXTENSION AUTHORIZATION: NOT ESTABLISHED
S3-C3 GLOBAL COMPATIBILITY: OPEN
FROZEN CORE: UNCHANGED
NEW AXIOMS: NONE
THEOREM REGISTRY: UNCHANGED
~~~

## 11. Следваща логически оправдана стъпка

Да се приложи Proposition B към конкретните S3-C3 spans, след като бъдат възстановени техните точни embeddings и quotient-класове. За всеки span да се отчете отделно:

1. дали canonical P2.3 се влага;
2. дали съществува друг strong amalgam;
3. дали съществува само ordinary amalgam;
4. дали има изрично разрешена семантика за U0'.

Без точните span данни не се обявява универсален резултат.

**END OF RESEARCH AUDIT**
