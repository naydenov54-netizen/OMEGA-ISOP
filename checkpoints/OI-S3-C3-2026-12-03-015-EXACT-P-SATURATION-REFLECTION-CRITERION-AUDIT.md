# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 15: EXACT P-SATURATION CLOSURE WITHOUT GLOBAL TRANSITIVITY

**Дата:** 2026-12-03  
**Статус:** RESEARCH RESULTS ONLY  
**Обхват:** точна декомпозиция на TC(E UNION P) чрез E и P# без предположение, че P# е транзитивна; критерий за запазване на reflection върху A и B.  
**Зависимост:** AUDIT 11, AUDIT 13 и AUDIT 14.  
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Работни ограничения

Този одит:
1. използва само вътрешните обекти и конструкции на OMEGA-ISOP;
2. не поставя uniqueness като цел;
3. не обобщава извън изрично посочения домейн;
4. не променя Frozen Core;
5. отделя точните еквивалентности от допълнителните достатъчни условия.

Статутът е RESEARCH RESULTS ONLY.

## 1. Хипотези и означения

Работим при хипотезите от AUDIT 11 и AUDIT 13:

- S0 = A UNION B;
- A INTERSECTION B = C;
- R_A и R_B са транзитивни;
- R_A INTERSECTION (C x C) = R_C = R_B INTERSECTION (C x C);
- E = image(R_A) UNION image(R_B);
- P SUBSET S0 x S0 е множество положителни ограничения.

TC(X) означава транзитивно затваряне чрез пътища с положителна дължина.

E* означава рефлексивно-транзитивно затваряне на E. То включва нулеви и положителни E-пътища.

От AUDIT 11:

TC(E) INTERSECTION (A x A) = R_A

TC(E) INTERSECTION (B x B) = R_B.

Дефинираме P-сатурацията:

P# = E* o P o E*.

Тоест:

(x,y) IN P# IFF съществуват u,v IN S0:
x E* u, (u,v) IN P и v E* y.

## 2. Основна лема: точно затваряне без транзитивност на P#

### Лема 1

За произволни E и P върху S0 е изпълнено:

TC(E UNION P) = TC(E) UNION TC(P#).

Не се изисква P# да е транзитивна.

### Доказателство

Първо доказваме включването:

TC(E) UNION TC(P#) SUBSET TC(E UNION P).

Имаме E SUBSET E UNION P, следователно:

TC(E) SUBSET TC(E UNION P).

Всяка двойка от P# има свидетелстващ път, който съдържа поне един P-ръб, а останалите ръбове са от E или са нулеви E-сегменти. Следователно:

P# SUBSET TC(E UNION P).

Понеже TC(E UNION P) е транзитивна:

TC(P#) SUBSET TC(E UNION P).

Така получаваме първото включване.

За обратното включване разглеждаме произволен положителен път в E UNION P.

Ако пътят не съдържа P-ръб, той е E-път и крайната двойка принадлежи на TC(E).

Ако пътят съдържа поне един P-ръб, разделяме го при последователните P-ръбове. Всеки отделен блок има формата:

E* o P o E*,

следователно съответната двойка принадлежи на P#.

Целият път е композиция на една или повече P#-двойки. Следователно крайната двойка принадлежи на TC(P#).

Така:

TC(E UNION P) SUBSET TC(E) UNION TC(P#).

Двете включвания дават равенството. □

## 3. Точен критерий за reflection върху A

### Теорема 1

При хипотезите от раздел 1:

TC(E UNION P) INTERSECTION (A x A) = R_A

точно когато:

TC(P#) INTERSECTION (A x A) SUBSET R_A.

### Доказателство

От Лема 1:

TC(E UNION P) = TC(E) UNION TC(P#).

Сечението с A x A дава:

TC(E UNION P) INTERSECTION (A x A)
=
[TC(E) INTERSECTION (A x A)]
UNION
[TC(P#) INTERSECTION (A x A)].

От AUDIT 11:

TC(E) INTERSECTION (A x A) = R_A.

Следователно:

TC(E UNION P) INTERSECTION (A x A)
=
R_A UNION [TC(P#) INTERSECTION (A x A)].

Равенството с R_A е изпълнено точно когато:

TC(P#) INTERSECTION (A x A) SUBSET R_A.

□

## 4. Точен критерий за reflection върху B

Аналогично:

TC(E UNION P) INTERSECTION (B x B) = R_B

точно когато:

TC(P#) INTERSECTION (B x B) SUBSET R_B.

Следователно reflection върху двете страни се запазва точно когато едновременно:

TC(P#) INTERSECTION (A x A) SUBSET R_A

TC(P#) INTERSECTION (B x B) SUBSET R_B.

Този резултат не изисква глобална транзитивност на P#.

## 5. Контрамодел: P# може да не е транзитивна, а reflection да се запази

Нека:

A = {a,b}
B = {x}
C = empty

R_A = {(a,b)}
R_B = empty

E = {(a,b)}

P = {(a,x),(x,b)}

Нека quotient matching е съвместимо с една обща quotient-класа за a,b,x, така че C_R да не се нарушава.

Тогава:

E* съдържа (a,a), (b,b), (x,x) и (a,b).

P# = E* o P o E* = {(a,x),(x,b)}.

Следователно P# не е транзитивна, защото:

(a,x) IN P#
(x,b) IN P#

но:

(a,b) NOT IN P#.

Въпреки това:

TC(P#) = {(a,x),(x,b),(a,b)}.

Сечението с A x A е:

TC(P#) INTERSECTION (A x A) = {(a,b)} = R_A.

Сечението с B x B е празно и равно на R_B.

Следователно reflection се запазва върху A и B, въпреки че P# не е транзитивна.

Този пример опровергава необходимостта от глобалната транзитивност на P# като условие за запазване на reflection.

## 6. Последица за AUDIT 14

Условието от AUDIT 14:

P# е транзитивна

е достатъчно, но не е необходимо за запазване на reflection.

По-точният критерий е:

TC(P#) INTERSECTION (A x A) SUBSET R_A

и

TC(P#) INTERSECTION (B x B) SUBSET R_B.

Това е точна еквивалентност при хипотезите на AUDIT 11, а не само достатъчно условие.

## 7. Краен алгоритмичен тест

За краен S0:

1. Изчисли E*.
2. Изчисли P# = E* o P o E*.
3. Изчисли TC(P#) чрез положителни пътища.
4. Провери:
   TC(P#) INTERSECTION (A x A) SUBSET R_A.
5. Провери:
   TC(P#) INTERSECTION (B x B) SUBSET R_B.

Ако и двете проверки са изпълнени, reflection се запазва върху A и B.

Ако някоя проверка се провали, съответната двойка заедно със свидетелстващия P#-път дава obstruction. Всеки P#-ръб има крайно разлагане E* o P o E*, така че obstruction може да се преобразува в краен път в E UNION P.

За n=|S0|:
- E* може да се изчисли с Floyd-Warshall за O(n^3) време и O(n^2) памет;
- P# може да се изчисли чрез булева композиция;
- TC(P#) може да се изчисли с Floyd-Warshall за O(n^3) време и O(n^2) памет.

Това е алгоритъм за крайни входове. Не се прави твърдение за алгоритмична решимост при произволни безкрайни структури.

## 8. Статус на резултатите

### Доказано в този одит

1. За произволни E и P:
   TC(E UNION P) = TC(E) UNION TC(P#).
2. Не е необходима транзитивност на P# за това равенство.
3. При хипотезите на AUDIT 11 reflection върху A е еквивалентно на:
   TC(P#) INTERSECTION (A x A) SUBSET R_A.
4. Reflection върху B е еквивалентно на:
   TC(P#) INTERSECTION (B x B) SUBSET R_B.
5. Глобалната транзитивност на P# не е необходима за запазване на reflection; даден е контрамодел.

### Не е доказано

1. Съществуване на по-евтин локален тест, който във всички крайни случаи да е еквивалентен на изчисляването на TC(P#).
2. Оптималност на алгоритмичната сложност.
3. Алгоритмична решимост за произволни безкрайни структури.
4. Разширяване на резултата към домейни извън посочените хипотези.

## 9. Следващ конкретен въпрос

Да се изследва дали TC(P#), ограничено до A x A и B x B, може да се изчислява чрез по-малка междинна релация върху quotient-класовете или върху граничните точки на A и B, без да се губи точността на reflection критерия.

Това е въпрос за редукция на крайния тест, а не за uniqueness или разширяване на Frozen Core.

## 10. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.  
Volume V: unchanged.  
Theorem Registry: unchanged.  
F.5 administrative closure record 010: unchanged.  
No canonical promotion.  
No architectural modification.

---
Край на AUDIT 15.
