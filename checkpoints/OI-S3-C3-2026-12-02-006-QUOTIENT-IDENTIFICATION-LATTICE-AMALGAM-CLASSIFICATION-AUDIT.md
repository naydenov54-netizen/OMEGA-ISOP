# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 6: QUOTIENT-IDENTIFICATION LATTICE AND AMALGAM CLASSIFICATION

**Дата:** 2026-12-02  
**Статус:** RESEARCH RESULTS ONLY  
**Обхват:** класификация на strong amalgams за фиксиран span A <- C -> B; quotient identifications; допустими R-разширения; preorder и lattice свойства; условия за uniqueness.  
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени. Няма canonical promotion, architectural modification или automatic transfer.

---

## 0. Замразена аксиоматична основа

Работим в класическа логика със структури M=(S,#,R), където:

A1: NOT(x # x)

A2: x # y IFF y # x

A3: x # y -> (x # z OR z # y), за всеки z

Дефинираме:

x ~ y IFF NOT(x # y)

Има две ограничения върху R:

C_R: R(x,y) -> NOT(x # y)

T_R: R(x,y) AND R(y,z) -> R(x,z)

Следователно ~ е еквивалентност, # е неравенство между ~-класовете, а R е транзитивна релация, съдържаща се във вътрешността на отделните ~-класове. R не е задължително рефлексивна, симетрична или антисиметрична.

Морфизмите, използвани за strong embeddings, са инективни и запазват и отразяват както #, така и R.

Нека имаме span от embeddings:

A <- C -> B

След идентифициране на общото копие на C приемаме, че A и B са множества с A INTERSECTION B = C. Това е стандартното set-theoretic представяне на span-а и не променя математическото съдържание.

Strong amalgam D означава embeddings A -> D и B -> D, съгласувани върху C, с точно пресичане на образите, равно на общия образ на C.

---

## 1. Основен структурен факт: quotient класовете

Понеже # е неравенство между ~-класове, всеки обект има quotient set:

Q_X = X / ~

Embedding f:X -> D индуцира инективно отображение:

Q(f): Q_X -> Q_D

Причината е, че embedding запазва и отразява #. Два различни quotient класа в X не могат да се слеят в D, а елементи от един и същ quotient клас в X остават в един и същ quotient клас в D.

В общия strong amalgam D следователно са невъзможни следните идентификации:

1. Два различни quotient класа от A не могат да се слеят.
2. Два различни quotient класа от B не могат да се слеят.
3. Quotient клас от A, който идва от C, не може да се слее с private quotient class от B.
4. Quotient клас от B, който идва от C, не може да се слее с private quotient class от A.

За всеки c-class от Q_C образите от A и B задължително попадат в един и същ quotient class на D.

Единствените допълнителни идентификации между quotient класове, идващи от A и B, са между private quotient classes:

Q_A^priv = Q_A \ image(Q_C)

Q_B^priv = Q_B \ image(Q_C)

Тези cross-identifications образуват частично съпоставяне.

### Теорема 1 — Единствено индуцирано частично съпоставяне

Всеки strong amalgam D индуцира точно едно частично съпоставяне:

m_D: Q_A^priv ⇀ Q_B^priv

като q_A е съпоставен с q_B точно когато образите им в Q_D са един и същ quotient class.

**Доказателство.**

Инективността на Q(A -> D) и Q(B -> D) забранява две различни A-класове да попаднат в един D-клас и аналогично за B. Затова всеки private A-клас може да се съпостави с най-много един private B-клас и обратно. Класовете, идващи от C, не могат да участват в такива съпоставяния, защото това би сляло два различни класа от A или от B. Следователно съпоставянето е частично и еднозначно определено от D. □

**Важно ограничение:** m_D класифицира cross-identifications на quotient класовете, но не класифицира самия strong amalgam. То не описва R-разширенията, външните елементи на D или допълнителните quotient класове, които не идват от A или B.

---

## 2. Generated strong amalgams

Наричаме strong amalgam D generated, ако неговият носител е точно обединението на образите на A и B:

S_D = image(A) UNION image(B)

Това е естественият клас, в който може да се даде пълна класификация чрез данни върху фиксирания set-pushout carrier.

Нека:

S_0 = A UNION_C B

Q_0 = Q_A UNION_(Q_C) Q_B

За всяко частично съпоставяне m между Q_A^priv и Q_B^priv дефинираме quotient partition P_m върху Q_0, като слива точно съпоставените private класове и запазва всички останали идентификации, наложени от C.

Тогава quotient класовете на generated amalgam са точно блоковете на P_m.

### Теорема 2 — Класификация на допустимите apartness-релации в generated случая

Всяко частично съпоставяне m определя точно една apartness-релация #_m върху S_0:

x #_m y IFF [x]_(P_m) != [y]_(P_m)

Тази релация удовлетворява A1-A3 и embeddings на A и B запазват и отразяват #.

Обратно, всяка apartness-релация на generated strong amalgam индуцира точно едно m и съвпада с #_m.

**Следствие:** частичните съпоставяния класифицират точно quotient-identification частта на generated strong amalgams.

Това твърдение не е пълна класификация на структурите (S_0,#,R), защото R все още може да има различни допустими cross-side разширения.

---

## 3. Допустими R-разширения за фиксирано quotient matching

Нека m е фиксирано частично съпоставяне, а #_m е съответната apartness-релация върху S_0.

Поставяме:

E = R_A UNION R_B

Една релация T върху S_0 е admissible R-extension за m точно когато са изпълнени:

(R1) E SUBSET T

(R2) T е транзитивна.

(R3) T(x,y) -> NOT(x #_m y).

(R4) T INTERSECTION (A x A) = R_A.

(R5) T INTERSECTION (B x B) = R_B.

Условията R4 и R5 изразяват reflection на R от embeddings. Само включването E SUBSET T не е достатъчно: транзитивното затваряне на cross-side релации може да принуди нови вътрешни A-A или B-B двойки, които не присъстват в оригиналните релации.

### Лема 3 — Съществуване на least R-extension

За всяко частично съпоставяне m релацията

R_min = TC(E)

е admissible R-extension.

**Доказателство за транзитивност и C_R.**

TC(E) е транзитивна по дефиниция. Всяко E-ребро е вътре в quotient клас на A или B. Съответните quotient класове се изпращат в един блок на P_m. Следователно всеки краен E-път остава в един P_m-блок и TC(E) удовлетворява C_R.

**Доказателство за reflection върху A.**

Нека x,y са в A и има E-път от x до y. Всеки максимален сегмент от пътя, който използва B-ръбове, трябва да започва и завършва в A INTERSECTION B = C, защото единствените общи носещи елементи са елементите на C. Такъв B-сегмент е R_B-път между два елемента c1,c2 от C. От транзитивността на R_B следва R_B(c1,c2). Понеже embedding-ите са съгласувани върху C и отразяват R, получаваме R_C(c1,c2), следователно R_A(c1,c2). Заменяме B-сегмента с този A-ръб. След всички замени получаваме A-път от x до y, така че R_A(x,y) следва от транзитивността на R_A.

Следователно TC(E) INTERSECTION (A x A) = R_A. Симетрично се доказва reflection върху B. □

### Теорема 4 — Leastness и параметризация на R-разширенията

R_min = TC(E) е най-малката admissible R-extension спрямо включването.

Всяка admissible R-extension T е транзитивна и съдържа E, следователно съдържа TC(E). Обратно, множеството на всички admissible T, дефинирано чрез R1-R5, описва точно всички възможни R-релации за фиксираното matching m.

Така generated strong amalgam се определя напълно от двойка:

(m,T)

където m е частично съпоставяне, а T е admissible R-extension за m.

---

## 4. Кога R-разширението е единствено?

При фиксирано m всяка допустима T съдържа R_min.

Нека p=(x,y) е cross-side подредена двойка, където:

x принадлежa на A \ C

y принадлежa на B \ C

или обратно, и x,y са в един и същ quotient блок на P_m.

Ако p вече е в R_min, тя не дава нова свобода. Ако не е, разглеждаме:

T_p = TC(R_min UNION {p})

### Теорема 5 — Критерий за uniqueness на R-extension

За фиксирано m admissible R-extension е единствена точно когато за всяка cross-side подредена двойка p извън R_min, T_p нарушава поне едно от условията R4 или R5.

Еквивалентно: няма cross-side двойка p, която може да бъде добавена към R_min, без транзитивното затваряне да създаде забранена нова A-A или B-B R-двойка.

**Доказателство.**

Ако съществува p, за която T_p удовлетворява R1-R5, тогава T_p е admissible и е строго по-голяма от R_min, така че extension-ът не е единствен.

Обратно, ако има admissible T, различна от R_min, избираме p от T \ R_min. Понеже T е транзитивна, T_p е подмножество на T. Следователно T_p също удовлетворява транзитивност, C_R и reflection върху A и B. Значи съществува безопасна добавима cross-side двойка. □

Това е точен критерий, а не само достатъчно условие.

---

## 5. Counterexample: matching-ът не определя R

Нека C={c}.

A={c,a}, B={c,b}.

Нека всички елементи във всяка от структурите са в един и същ ~-клас, така че # е празна. Нека R_A и R_B са празни.

Тогава quotient matching е фиксирано и единствено: private quotient classes няма, а класът на c е общ.

Върху S_0={c,a,b} са допустими например:

T_0 = empty relation

T_1 = {(a,b)}

И двете релации са транзитивни, удовлетворяват C_R и се ограничават до празните R_A и R_B. Следователно embeddings са induced.

Те дават два различни generated strong amalgams със същото quotient matching и същата apartness-релация.

**Извод:** partial matching не класифицира R-структурата. Необходим е отделен параметър T.

---

## 6. Външни елементи и произволни strong amalgams

За произволен strong amalgam D не е задължително:

S_D = image(A) UNION image(B)

Нека U е обединението на образите на A и B в D. Индуцираната подструктура D|U също е strong amalgam, защото embeddings на A и B са induced. Следователно всеки произволен strong amalgam съдържа generated strong amalgam като induced substructure.

Класификацията на произволен D изисква допълнителни данни:

1. Множество X от външни елементи, тоест елементи на D извън U.
2. Разпределение на X между вече съществуващите quotient блокове на generated core и нови quotient блокове, които не съдържат елемент от U.
3. Транзитивна R-релация върху всеки разширен quotient блок, която продължава core R и не създава нови R-пари вътре в A или B.
4. Произволни допустими транзитивни R-релации върху изцяло новите quotient блокове.

Външен елемент може да попадне в quotient клас, който вече съдържа елементи от A или B. Може и да образува изцяло нов quotient клас. Той не може да слее два вече различни quotient класа от A или B, защото това би нарушило reflection на #.

### Теорема 6 — Разлагане на произволен strong amalgam

Всеки strong amalgam D се получава като extension на своя generated core D|U чрез добавяне на външни елементи и разширяване на quotient блоковете и R-релациите при запазване на inducedness на A и B.

Индуцираното partial matching е уникално, но не е достатъчно за класифициране на D.

Това уточнява обхвата на резултата от AUDIT 5: твърдението за partial matching е вярно като описание на cross-identifications на quotient класовете във всеки strong amalgam, но пълна параметризация чрез matching е валидна само за quotient частта на generated amalgams.

---

## 7. Preorder върху generated amalgams

Фиксираме carrier S_0 и span A <- C -> B.

За generated amalgams дефинираме информационен preorder:

(m,T) <= (m',T') IFF (m SUBSET m') AND (T SUBSET T').

Интерпретация:

- m SUBSET m' означава, че m' извършва поне всички quotient identifications на m.
- T SUBSET T' означава, че T' съдържа поне всички R-пари на T.

Това е частичен ред върху конкретните данни (m,T). Посоката на включване при m съответства на по-грубо quotient partition и по-малка apartness-релация #.

### Теорема 7 — Съществуване на meet

Всяка двойка generated amalgams има meet:

(m1,T1) MEET (m2,T2) = (m1 INTERSECTION m2, T1 INTERSECTION T2)

**Причина.**

Сечението на две partial matchings е partial matching. Сечението на две транзитивни релации е транзитивно. И двете T-релации съдържат E, следователно и сечението им съдържа E. Всяка двойка в T1 INTERSECTION T2 е вътре в един quotient блок и при двете matchings, следователно остава вътре в общото по-фино quotient partition, определено от m1 INTERSECTION m2. Reflection върху A и B се запазва.

### Теорема 8 — Условие за join

Два generated amalgams имат join точно когато:

(J1) m1 UNION m2 е partial matching;

(J2) TC(T1 UNION T2) удовлетворява reflection условията R4 и R5.

Когато тези условия са изпълнени:

(m1,T1) JOIN (m2,T2) =
(m1 UNION m2, TC(T1 UNION T2)).

Ако J1 е нарушено, няма partial matching, съдържащ и двете идентификации. Ако J2 е нарушено, всяка транзитивна горна граница би съдържала забранена A-A или B-B двойка. Следователно join не съществува.

### Counterexample 1 — Несъвместими matchings

Нека Q_A^priv={a1}, Q_B^priv={b1,b2}.

m1={(a1,b1)}

m2={(a1,b2)}

Няма partial matching, който да съдържа и m1, и m2. Следователно няма обща горна граница.

### Counterexample 2 — R-транзитивността унищожава join

Нека A има два елемента a1,a2 в един quotient клас и R_A е празна. Нека B има елемент b в съответстващ quotient клас и R_B е празна. Фиксираме matching-а, който слива двата quotient класа.

Нека:

T1={(a1,b)}

T2={(b,a2)}

И двете релации са транзитивни и admissible поотделно. Всяка транзитивна горна граница трябва да съдържа:

R(a1,a2)

Но тази двойка не принадлежи на R_A и нарушава reflection върху A. Следователно няма обща горна граница и няма join.

**Заключение:** preorder-ът е meet-semilattice, но в общия случай не е lattice.

---

## 8. Условия за uniqueness на generated strong amalgamation

Разделяме uniqueness на два независими проблема.

### 8.1. Единственост на quotient matching-а

Има само едно възможно partial matching точно когато:

Q_A^priv = empty

или

Q_B^priv = empty.

Ако и двете множества са непразни, съществуват поне две различни matchings: празното matching и matching с една избрана cross-pair. Те дават различни apartness-релации.

### 8.2. Единственост на R-extension-а

За всяко matching m трябва да е изпълнен критерият от Теорема 5: да няма безопасна cross-side двойка p, чието добавяне и транзитивно затваряне запазват reflection върху A и B.

### Теорема 9 — Необходимо и достатъчно условие за uniqueness в generated класа

Generated strong amalgam е единствен до изоморфизъм над A и B точно когато едновременно:

(U1) Q_A^priv = empty или Q_B^priv = empty;

(U2) за единственото възможно matching m, R_min=TC(R_A UNION R_B) няма безопасна добавима cross-side двойка според Теорема 5.

Тъй като generated carrier е фиксиран като A UNION_C B и изоморфизмът е над A и B, той фиксира всеки елемент на carrier-а. Следователно различни matching-и или различни R-релации дават нееквивалентни amalgams над A и B.

### 8.3. Uniqueness за всички strong amalgams

Без ограничение до generated amalgams uniqueness по принцип е невъзможна в този клас: към generated core може да се добави нов елемент в нов quotient class, с празна R-релация върху него. Получава се по-голям strong amalgam, който не е изоморфен над A и B на generated core.

Следователно Теорема 9 е критерий само за generated strong amalgamation, не за всички възможни extensions.

---

## 9. Разграничение между три конструкции

Трите конструкции не трябва да се отъждествяват.

### A. Free quotient amalgamation

Използва празното matching:

m = empty

Тоест не се идентифицират private quotient classes от A и B. Apartness-релацията е най-финото quotient съединяване, което запазва общото C.

### B. Least-R amalgamation

За избрано matching m използва:

R_min = TC(R_A UNION R_B)

Това е най-малката допустима R-релация за фиксирания carrier и matching.

### C. Categorical pushout в TransRel

В категорията на множества с транзитивна бинарна релация и relation-preserving maps, set-pushout със:

R_0 = TC(R_A UNION R_B)

има универсалното свойство на pushout.

Това категориално твърдение се отнася до R-релацията. То не класифицира quotient matchings и не доказва pushout в категорията на пълните структури (S,#,R) с embedding-и, които запазват и отразяват двете релации.

Free quotient amalgamation и least-R amalgamation са независими параметри: първото избира quotient matching, второто избира минималното R-разширение при вече фиксиран matching.

---

## 10. Финална класификация

| Въпрос | Резултат |
|---|---|
| Всеки strong amalgam индуцира ли точно едно partial matching? | Да. |
| Partial matching класифицира ли целия произволен strong amalgam? | Не. |
| Partial matching класифицира ли quotient-identification частта на generated amalgam? | Да. |
| Достатъчно ли е matching за пълна generated структура? | Не, нужен е и admissible R-extension T. |
| Има ли least R-extension за всяко matching? | Да, TC(R_A UNION R_B). |
| Има ли произволни по-големи R-extensions? | Да, когато съществуват безопасни cross-side добавяния. |
| Има ли meet за две generated amalgams в дефинирания ред? | Да. |
| Има ли join винаги? | Не. |
| Естественият preorder lattice ли е? | Не, общо взето е meet-semilattice. |
| Кога generated strong amalgam е уникален? | Точно при U1 и U2. |
| Уникален ли е произволният strong amalgam без generated restriction? | Не, външни елементи дават extensions. |

---

## 11. Корекция и прецизиране на обхвата спрямо AUDIT 5

AUDIT 5 правилно установи, че cross-identifications между private quotient classes са частични съпоставяния и че всяко такова matching дава допустима apartness-конструкция върху generated carrier-а.

AUDIT 6 добавя необходимото разграничение:

1. Matching-ът е пълна класификация само на quotient-identification компонента.
2. За generated strong amalgam е необходим втори параметър: admissible transitive R-extension T.
3. За произволен strong amalgam са необходими и външни carrier/quotient-block данни.
4. Семейството на generated amalgams има естествен meet, но не винаги join.
5. Uniqueness трябва да се формулира отделно за generated и unrestricted strong amalgams.

Това е уточнение на обхвата, а не промяна на аксиоматичната архитектура.

---

## 12. Governance и следваща стъпка

Всички резултати в този документ са RESEARCH RESULTS ONLY.

- Frozen Core: unchanged.
- Volume V: unchanged.
- Theorem Registry: unchanged.
- F.5 administrative closure record 010: unchanged and in force.
- No canonical promotion.
- No architectural modification.
- No automatic transfer.

**Предложен AUDIT 7:** AMALGAM EXISTENCE, COMPATIBILITY AND UNIQUENESS CRITERIA.

Фокус:
1. Да се изведат проверими критерии за съществуване на admissible R-extension при допълнителни предварително зададени cross-R constraints.
2. Да се анализират локалните и глобалните препятствия, породени от транзитивното затваряне.
3. Да се формулира алгоритъм за проверка на крайни span-ове.
4. Да се отделят decidability резултатите за крайни структури от общия безкраен случай.

**Край на AUDIT 6.**
