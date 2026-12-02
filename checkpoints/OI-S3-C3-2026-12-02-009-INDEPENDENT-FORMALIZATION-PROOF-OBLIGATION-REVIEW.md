# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 9: INDEPENDENT FORMALIZATION AND PROOF-OBLIGATION REVIEW

**Дата:** 2026-12-02  
**Статус:** RESEARCH RESULTS ONLY  
**Обхват:** независим преглед на доказателствата за quotient структурата, strong amalgamation, generated amalgam classification, транзитивното затваряне, lattice operations, uniqueness и границите на finite computational validation.  
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени. Няма canonical promotion, architectural modification или automatic transfer.

---

## 0. Заключение от одита

Основните математически твърдения от AUDIT 4–8 са логически съвместими при изрично посочените предпоставки. Не е открит контрапример на основните теореми в разгледания proof scope.

Има обаче съществена зависимост, която трябва да се изписва явно във всяко доказателство за generated strong amalgam:

**Лемата за reflection на транзитивното затваряне зависи от факта, че всеки път, който преминава от A към B или обратно, сменя страната си само в C, и че embeddings отразяват R върху C.**

Абстрактното твърдение „TC(E) е най-малкото транзитивно разширение“ само по себе си НЕ доказва, че TC(R_A UNION R_B) запазва вътрешните релации на A и B. Това се доказва чрез отделна path-decomposition лема по-долу.

Други изводи:
- A1–A3 в класическа логика дефинират еквивалентност ~ чрез NOT(x # y).
- # е точно неравенство между ~-класовете.
- Допустимият quotient matching не слива два различни класа от една и съща страна.
- За фиксирано matching m, класификацията на generated amalgams чрез допустими транзитивни extensions T е коректна.
- Сечението на две транзитивни релации е транзитивно; join критерият от AUDIT 6 е коректен при включване на matching и reflection условията.
- Критериите за съществуване и uniqueness от AUDIT 7 са коректни при фиксирани m, P и N.
- Тестовете от AUDIT 8 проверяват closure subproblem, но не са exhaustive validation на целия quotient-matching механизъм.

Няма основание за canonical promotion. Всички резултати остават RESEARCH RESULTS ONLY.

---

## 1. Основна quotient лема: A1–A3

Работим в класическа логика със:

A1: NOT(x # x)

A2: x # y IFF y # x

A3: x # y -> (x # z OR z # y), за всеки z

Дефиниция:

x ~ y IFF NOT(x # y)

### Лема 1.1 — Рефлексивност на ~

От A1 следва NOT(x # x), следователно x ~ x.

### Лема 1.2 — Симетричност на ~

Ако x ~ y, тогава NOT(x # y). От A2 следва еквивалентността x # y IFF y # x. Следователно NOT(y # x), тоест y ~ x.

### Лема 1.3 — Транзитивност на ~

Нека x ~ y и y ~ z. Да допуснем, че NOT(x ~ z) не е вярно. По дефиниция това означава x # z.

От A3, приложена към x # z с междинен елемент y, следва:

x # y OR y # z

Но x ~ y означава NOT(x # y), а y ~ z означава NOT(y # z). Получава се противоречие.

Следователно x ~ z.

От Леми 1.1–1.3 следва, че ~ е еквивалентност.

### Лема 1.4 — # е добре дефинирана върху quotient класовете

Трябва да се покаже, че ако x ~ x' и y ~ y', тогава:

x # y IFF x' # y'

Първо приемаме x # y. Прилагаме A3 към x # y с междинен елемент x':

x # x' OR x' # y

Понеже x ~ x', първият дизюнкт е невъзможен. Следователно x' # y.

Симетрично, от x' # y и y ~ y' следва x' # y'.

Така:

x # y -> x' # y'

Обратната импликация следва по същия аргумент, разменяйки x с x' и y с y'.

Следователно # не зависи от представителите на класовете.

### Лема 1.5 — Точна quotient интерпретация

За всички x,y:

x # y IFF [x] != [y]

Дясната страна означава, че x и y не принадлежат на един и същ ~-клас. По дефиницията на ~ това е еквивалентно на NOT(NOT(x # y)), което в класическа логика е x # y.

### Оценка

Тази част е доказана. Използването на класическа логика е съществено, особено при прехода от NOT(NOT(P)) към P. Не се прави твърдение, че същото доказателство автоматично важи в интуиционистка или друга некласическа логика.

---

## 2. Quotient matching и силни embeddings

Нека embeddings A <- C -> B запазват и отразяват #.

Тъй като ~ е дефинирана чрез отрицанието на #, embeddings запазват и отразяват ~:

x ~_A y IFF f(x) ~_D f(y)

Следователно индуцираните карти върху quotient класовете са инективни.

### Лема 2.1 — Невъзможност за сливане на различни класове от една страна

Ако два елемента a1,a2 от A принадлежат на различни quotient класове в A, тогава техните образи не могат да принадлежат на един и същ quotient клас в strong amalgam D.

Причина: ако образите бяха ~-еквивалентни в D, reflection на # би дал NOT(a1 #_A a2), противоречие.

Същото важи за B.

### Лема 2.2 — Единствената свобода на quotient идентификацията

В generated carrier U = image(A) UNION image(B), общите quotient класове, които срещат C, вече са съгласувани от span-а. Private quotient клас от A не може да се слее с клас, който среща C, без да се слеят два различни класа на A. Същото важи за B.

Следователно допълнителните quotient идентификации могат да бъдат само между:
- private quotient клас от A;
- private quotient клас от B.

Никоя private A-класа не може да бъде идентифицирана с две различни private B-класи, защото това би сляло две различни B-класи. Симетрично за private B-класите.

Така идентификациите образуват partial matching.

### Лема 2.3 — Всяко partial matching дефинира допустима quotient partition

Нека m е partial matching между private quotient класовете на A и B. Събираме в един блок:
- класовете, които вече са идентифицирани през C;
- всяка двойка private класове, свързана от m;
- всички несдвоени класове остават отделни.

Понеже m е partial matching, два различни класа от A не попадат в един блок, както и два различни класа от B.

Дефинираме:

x #_m y IFF [x]_m != [y]_m

Тогава #_m е иррефлексивна и симетрична. За A3: ако [x]_m != [y]_m, за всеки z не може едновременно [x]_m=[z]_m и [z]_m=[y]_m. Следователно x #_m z OR z #_m y.

Ограниченията на #_m върху A и B са точно #_A и #_B.

### Оценка

Quotient matching параметризацията е коректна за generated carrier. Тя не е пълна класификация на произволни, негenerated amalgams с външни елементи. Тази граница остава задължителна.

---

## 3. Критичната path-decomposition лема за R-reflection

Нека:

S_0 = A UNION_C B

E = R_A UNION R_B

T_min = TC(E)

TC се дефинира чрез насочени пътища с дължина поне 1. Не се добавят автоматично диагонални двойки.

Предпоставки:
1. R_A и R_B са транзитивни.
2. Двете релации съвпадат върху C, както следва от съвместимостта на embeddings.
3. Embeddings отразяват R върху C.
4. Carrier-ите са идентифицирани само по общия подносител C.

### Лема 3.1 — Path decomposition

Всеки насочен път в E, чиито два края принадлежат на A, може да бъде заменен с насочен път или единична R_A-двойка в A със същите крайни точки.

**Доказателство.**

Разглеждаме краен път:

v0 -> v1 -> ... -> vn

където всяко ребро принадлежи на R_A или R_B, а v0,vn са в A.

Разделяме пътя на максимални последователни сегменти, чиито ребра принадлежат на една и съща страна.

Сегмент от A остава сегмент в A.

Всеки максимален сегмент от B, който е вътрешен за пътя, трябва да започва и завършва в C. Причината е, че смяната от A-ръб към B-ръб или обратно може да стане само във възел от A INTERSECTION B = C.

Нека такъв B-сегмент има краища c,d в C. По транзитивността на R_B:

R_B(c,d)

Ако сегментът има положителна дължина, това следва чрез многократно прилагане на T_R. Ако c=d, транзитивността на сегмента дава R_B(c,c).

Понеже embedding-ът C -> B отразява R:

R_B(c,d) -> R_C(c,d)

А embedding-ът C -> A запазва R_C:

R_C(c,d) -> R_A(c,d)

Следователно целият B-сегмент може да бъде заменен с една R_A-двойка между същите краища.

След замяната на всички B-сегменти получаваме път в R_A със същите крайни точки. По транзитивността на R_A следва R_A(v0,vn).

Същият аргумент, разменяйки A и B, важи за път с краища в B. □

### Теорема 3.2 — Reflection на R за T_min

TC(R_A UNION R_B) INTERSECTION (A x A) = R_A

и

TC(R_A UNION R_B) INTERSECTION (B x B) = R_B

**Доказателство.**

Включването R_A SUBSET TC(E) е непосредствено. За обратното включване вземаме (a,a') in TC(E), където a,a' са в A. Съществува краен E-път от a до a'. По Лема 3.1 следва R_A(a,a'). Следователно ограничението върху A е точно R_A.

Симетрично за B. □

### Защо тази лема е необходима

Само фактът, че TC(E) е транзитивно, не изключва появата на нови A-A или B-B двойки. Reflection се получава от специалната структура на span-а и от reflection върху C.

Ако embeddings запазваха R, но не го отразяваха, доказателството би се провалило точно при прехода:

R_B(c,d) -> R_C(c,d)

Това е реална proof obligation, а не формалност.

### Следствие 3.3 — C_R за T_min при quotient matching

Ако всяка входна R_A и R_B двойка има краища в един и същ quotient клас на съответната страна, а quotient matching запазва тези класове, тогава всяка E-ръбова двойка е вътре в един quotient блок.

Всеки път от E остава в същия quotient блок. Следователно всяка двойка в TC(E) също е вътре в един quotient блок.

Така:

T_min(x,y) -> NOT(x #_m y)

Следователно T_min удовлетворява C_R.

---

## 4. Generated amalgam classification

За фиксирано допустимо matching m нека #_m е дефинирана от quotient partition.

Generated amalgam върху S_0 се определя от релация T, която удовлетворява:

R_A UNION R_B SUBSET T

T е транзитивна

T(x,y) -> NOT(x #_m y)

T INTERSECTION (A x A) = R_A

T INTERSECTION (B x B) = R_B

### Теорема 4.1 — Пълнота на параметризацията (m,T)

Всяка generated strong amalgam определя точно една двойка (m,T), където m е quotient partial matching, а T е admissible R-extension.

Обратно, всяка такава двойка (m,T) дефинира generated strong amalgam.

**Доказателство.**

В посока от amalgam към (m,T): quotient classes в amalgam индуцират идентификациите между private класовете. По Леми 2.1–2.2 те са partial matching. Релацията R на amalgam е T и удовлетворява всички изброени условия по дефиницията на strong embeddings и C_R.

В обратната посока: m дефинира #_m, чиито ограничения върху A и B са точните оригинални apartness relations. T е транзитивна, съдържа оригиналните R-релации, не пресича различни quotient класове и няма нови вътрешни A-A или B-B двойки. Следователно включванията на A и B са embeddings, които запазват и отразяват двете релации. □

### Лема 4.2 — Най-малката R-extension

За фиксирано m без допълнителни положителни ограничения:

T_min = TC(R_A UNION R_B)

е най-малката admissible R-extension.

Доказателството има две отделни части:
- всяка транзитивна T, съдържаща R_A UNION R_B, съдържа TC(R_A UNION R_B);
- по Теорема 3.2 и Следствие 3.3 самото затваряне удовлетворява reflection и C_R.

Следователно то е не просто най-малко сред транзитивните разширения, а най-малко сред admissible R-extensions.

Уникалността на least extension е по включване. Тя не означава, че admissible extension е единствена.

---

## 5. Meet и join в параметричното множество

Нека допустимите данни са двойки (m,T), подредени чрез:

(m,T) <= (m',T') IFF m SUBSET m' AND T SUBSET T'

### Лема 5.1 — Сечението на транзитивни релации е транзитивно

Нека T1 и T2 са транзитивни. Ако x (T1 INTERSECTION T2) y и y (T1 INTERSECTION T2) z, тогава x T1 y, y T1 z и x T2 y, y T2 z.

От транзитивността следва x T1 z и x T2 z. Следователно x (T1 INTERSECTION T2) z.

Така сечението е транзитивно. Не се изисква рефлексивност.

### Теорема 5.2 — Meet

За две допустими двойки (m1,T1) и (m2,T2):

m_meet = m1 INTERSECTION m2

T_meet = T1 INTERSECTION T2

дава meet.

Проверки:
- сечението на две partial matchings е partial matching;
- T_meet е транзитивна по Лема 5.1;
- T_meet съдържа E, защото и двете T_i съдържат E;
- T_meet не пресича forbidden pairs за m_meet: всяка двойка в T_meet е в T1 и T2, а общо идентифицираните quotient блокове са точно тези, които се запазват от общото matching;
- вътрешните ограничения върху A и B се запазват, защото T_meet е подмножество и на двете допустими релации, но съдържа RA и RB.

Следователно meet съществува.

### Теорема 5.3 — Join, когато е допустим

Нека:

J_m = m1 UNION m2

J_T = TC(T1 UNION T2)

Join съществува точно когато:
1. J_m е partial matching;
2. J_T не нарушава reflection върху A и B.

Условието C_R се запазва автоматично: всяка двойка от T1 или T2 е вътре в блок на съответното matching; понеже J_m съдържа и двете matchings, тези краища остават в един блок на J_m. Транзитивното затваряне не може да напусне този блок.

Ако J_T добави нова вътрешна A-A или B-B двойка, никой upper bound не може да съществува: всеки upper bound трябва да съдържа T1 UNION T2 и да е транзитивен, следователно трябва да съдържа J_T. Забранената вътрешна двойка не може да бъде премахната чрез разширяване.

Ако двете условия са изпълнени, (J_m,J_T) е допустима и е най-малкият upper bound.

Следователно параметричното множество е meet-semilattice; не е непременно lattice.

---

## 6. Existence и uniqueness при ограничения P и N

За фиксирано matching m:

E = R_A UNION R_B

G = E UNION P

T0 = TC(G)

F = F_# UNION F_A UNION F_B UNION N

### Теорема 6.1 — Съществуване

Admissible extension съществува точно когато:

TC(E UNION P) INTERSECTION F = empty

**Проверка.** Всяка допустима транзитивна T съдържа TC(E UNION P). Ако closure пресича F, никоя такава T не може да е допустима. Ако не пресича F, самото closure е транзитивно и избягва всички забрани. Това е достатъчно.

### Теорема 6.2 — Положителните ограничения и quotient matching

За всяка (x,y) in P трябва да е изпълнено:

[x]_m = [y]_m

Това следва от P SUBSET T и C_R.

Важно уточнение: ако положителните ограничения принуждават quotient идентификации, те трябва първо да бъдат съвместими с partial matching. След това всеки кандидат matching се проверява с Теорема 6.1. Проверка само на отделните положителни двойки не е достатъчна, защото транзитивните комбинации могат да създадат reflection obstruction.

### Теорема 6.3 — Uniqueness на R-extension

При съществуваща T0, admissible extension е единствена точно когато няма p извън T0, за което:

TC(T0 UNION {p}) INTERSECTION F = empty

Доказателство:
- Ако такава p съществува, closure е строго по-голяма допустима extension.
- Ако има друга допустима T, избираме p in T \ T0. Транзитивността на T налага TC(T0 UNION {p}) SUBSET T. Понеже T избягва F, closure също избягва F. Следователно p е безопасна добавима двойка.

Това доказателство е коректно и не изисква да се проверяват само cross-side двойки. Трябва да се проверят всички p in (S_0 x S_0) \ T0.

### Теорема 6.4 — Uniqueness на generated amalgam

Generated amalgam е единствен точно когато:
1. има точно едно съвместимо quotient matching;
2. за това matching има точно една admissible R-extension.

Условието „едната страна няма private quotient classes“ гарантира единствено matching само в unconstrained случая. При наличие на P ограничения правилното общо условие е „точно едно съвместимо matching“.

---

## 7. Категорийна граница: TransRel срещу пълната signature

В категорията TransRel:
- обектите са множества с транзитивна бинарна релация;
- морфизмите запазват R;
- apartness # не е част от signature.

Тогава set pushout carrier за A <- C -> B, снабден с:

R_P = TC(R_A UNION R_B)

е категориален pushout.

Причина: съвместимите морфизми f_A и f_B индуцират единствена функция f върху set pushout. Ако x R_P y, има краен път от R_A и R_B ръбове. Образът на всеки ръб се запазва от f_A или f_B, а транзитивността в целевия обект дава f(x) R f(y). Единствеността следва от универсалното свойство на set pushout.

В пълната signature (S,#,R) това доказателство не е достатъчно. Индуцираната функция не е задължително да запазва # между елементи от различни страни. За да запази apartness, различните quotient класове от A и B трябва да останат разделени в target. Това е cross-separation условие.

Следователно:
- categorical pushout в TransRel е установен;
- unrestricted categorical pushout в пълната signature не е установен от тази конструкция;
- това не е противоречие, а зависимост от избраната категория и signature.

---

## 8. Проверка на finite computational evidence от AUDIT 8

Потвърдени резултати от предходния тестов запис:
- Exhaustive abstract validation за n=1 и n=2 с три статуса за всяка подредена двойка: neutral, required, forbidden.
- 1000 случайни конфигурации с три елемента за span A={0,1}, B={1,2}, C={1}.
- Във всички проверени случаи closure solver и brute-force oracle съвпадат.

Точната доказателствена тежест е ограничена:

### Какво е проверено
1. Абстрактният критерий за съществуване на транзитивно T, което съдържа required G и избягва forbidden F.
2. Коректността на closure construction спрямо brute-force oracle за всички абстрактни конфигурации с n<=2.
3. Съгласуването на двете реализации върху 1000 случайни тривиални quotient конфигурации с n=3.

### Какво НЕ е exhaustive проверено
1. Всички quotient partitions за n=3.
2. Всички partial matchings между private quotient classes.
3. Всички комбинации на #, R_A, R_B, P и N за общия amalgamation problem.
4. Всички случаи на външни елементи в произволни, негenerated amalgams.
5. Безкрайният случай.
6. Алгоритмична решимост за общи безкрайни структури.

Следователно AUDIT 8 е computational confirmation на closure subproblem в посочения обхват, а не пълна машинна проверка на цялата quotient-amalgamation теория.

Не се прави извод за universal proof от липсата на контрапример в крайните тестове.

---

## 9. Регистър на proof obligations

| ID | Задължение | Резултат |
|---|---|---|
| PO-01 | A1–A3 imply equivalence ~ | ДОКАЗАНО |
| PO-02 | # is well-defined inequality on quotient classes | ДОКАЗАНО |
| PO-03 | Strong embeddings induce injective quotient maps | ДОКАЗАНО |
| PO-04 | Quotient identifications form partial matching | ДОКАЗАНО за generated carrier |
| PO-05 | Every partial matching gives admissible quotient apartness | ДОКАЗАНО |
| PO-06 | TC(E) is least transitive extension | ДОКАЗАНО |
| PO-07 | TC(E) reflects R on A and B | ДОКАЗАНО чрез path decomposition |
| PO-08 | TC(E) satisfies C_R for fixed matching | ДОКАЗАНО при quotient compatibility |
| PO-09 | (m,T) classifies generated amalgams | ДОКАЗАНО |
| PO-10 | Intersection of admissible T relations is transitive | ДОКАЗАНО |
| PO-11 | Meet construction is valid | ДОКАЗАНО |
| PO-12 | Join criterion is necessary and sufficient | ДОКАЗАНО при двата посочени теста |
| PO-13 | Closure existence criterion with P,N | ДОКАЗАНО |
| PO-14 | Safe-addable-pair uniqueness criterion | ДОКАЗАНО |
| PO-15 | Generated amalgam uniqueness criterion | ДОКАЗАНО |
| PO-16 | TransRel categorical pushout | ДОКАЗАНО |
| PO-17 | Unrestricted pushout in full signature (S,#,R) | НЕ Е УСТАНОВЕНО |
| PO-18 | Exhaustive finite validation of full matching mechanism | НЕ Е ИЗВЪРШЕНО |
| PO-19 | General infinite-case algorithmic decidability | НЕ Е УСТАНОВЕНО |

---

## 10. Корекции и уточнения към бъдещи формулировки

Следните разграничения трябва да се запазят във всички следващи документи:

1. „Least transitive extension“ не е достатъчно само по себе си за „least admissible extension“. Необходима е проверка на C_R и reflection.
2. Reflection на TC(E) трябва да се обосновава чрез path decomposition и reflection върху C.
3. Параметризацията чрез partial matching е пълна за generated amalgams, не за произволни amalgams с външни елементи.
4. Uniqueness на R-extension не е uniqueness на quotient matching.
5. Единствено matching без ограничения може да се сведе до условието една от двете страни да няма private quotient classes. При ограничения се използва „точно едно съвместимо matching“.
6. Categorical pushout в TransRel не трябва да се пренася автоматично към signature (S,#,R).
7. Finite tests не доказват общи теореми и не са exhaustive за quotient matching.
8. R(x,x) остава допустимо, освен когато е изключено от конкретна вътрешна reflection забрана, apartness ограничение или изрично N.

---

## 11. Финален резултат

**Резултат на AUDIT 9: PASS WITH EXPLICIT SCOPE LIMITS.**

Не е открит логически дефект в основните теореми от AUDIT 4–7 при изрично посочените предпоставки.

Ключовата proof obligation за reflection на R при транзитивното затваряне е изписана и доказана чрез path decomposition.

Остават неустановени:
- unrestricted categorical pushout в пълната signature;
- exhaustive finite validation на целия quotient-matching механизъм;
- обща алгоритмична решимост в безкрайния случай;
- пълна параметрична класификация на произволни amalgams с външни елементи.

**Governance:** RESEARCH RESULTS ONLY. Няма canonical promotion. Няма промяна на Frozen Core, Volume V, Theorem Registry или F.5 administrative closure record 010. Няма automatic transfer.
