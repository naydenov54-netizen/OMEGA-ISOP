# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 33: HYBRID FRONTIER WITH A TWO-BASELINE COMPETITIVE BOUND

**Дата:** 2026-12-03
**Статус:** RESEARCH RESULTS ONLY
**Обхват:** online topological hybrid sparse/dense frontier; точност; праг по frontier cardinality; amortized conversion accounting; конкурентна горна граница спрямо all-sparse и all-dense baseline.
**Зависимост:** AUDIT 27, AUDIT 29, AUDIT 30, AUDIT 31 и AUDIT 32.
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени.

---

## 0. Въпрос и точен критерий

AUDIT 32 установи точността на двете представяния и монотонността на frontier cardinality, но не даде конкурентна граница за online избора.

Този audit доказва конкурентна горна граница спрямо две конкретни offline baseline стратегии:

(A) all-sparse: всеки F_C се съхранява като сортиран списък от двойки (x,S), а merge се извършва с k-way heap merge;

(B) all-dense: всеки F_C се съхранява като bitset върху U=X×C_X, а merge се извършва чрез word-wise OR.

Не се сравняваме с произволна offline хибридна политика, с оптимален алгоритъм сред всички възможни представяния или с долна граница за всички алгоритми.

## 1. Модел и означения

Нека:
- X е крайно множество, k=|X|;
- K_X=(C_X,F_X) е крайният condensation DAG;
- c=|C_X|;
- w е броят битове в машинната дума;
- U=X×C_X;
- Q=ceil(k*c/w);
- A_C SUBSET X;
- Pred(C) е множеството от предшественици на C;
- d_C=|Pred(C)|;
- F_C={(x,S): S IN MinSrc(x) AND S Reach C}, както в AUDIT 31;
- f_C=|F_C|;
- h_C=SUM_{P IN Pred(C)} f_P;
- L_C=|A_C|;
- L_A=SUM_C L_C.

За d_C=0 приемаме log2(d_C+1)=0.

Dense representation е Q-word bitset върху фиксираното universe U. Заедно с него се пази presence mask върху X, с q=ceil(k/w) думи, за да се установява дали за дадено x вече има входна двойка. Понеже c>=1, q<=Q. Presence mask се отчита в O(Q) за dense state и merge.

Всяко състояние, независимо от физическото представяне, означава точно F_C от AUDIT 31.

## 2. Структурна лема: монотонност

За всяко ребро C->D:

F_C[x] SUBSET F_D[x]
и
f_C<=f_D.

Доказателството е същото като в AUDIT 32: ако S IN MinSrc(x) достига C, то по реброто C->D достига и D.

Следствие: ако F_P е dense по правилото f_P>=Q, всеки наследник D на P има f_D>=Q и също трябва да бъде dense.

Следователно не възниква dense-to-sparse conversion по ребро.

## 3. Двете offline baseline граници

### 3.1. All-sparse baseline

AUDIT 31 дава за компонент C:

B_S(C)=O(h_C*log2(d_C+1) + L_C + f_C).

Общата граница е:

B_S = SUM_C [h_C*log2(d_C+1) + L_C + f_C].

Това е baseline за сортирани sparse списъци и heap merge.

### 3.2. All-dense baseline

За всеки C:
- инициализация на Q-word destination bitset: O(Q);
- OR на d_C predecessor bitsets: O(Q*d_C);
- presence-mask accounting: O(Q);
- локални labels: O(L_C).

Следователно:

B_D(C)=O(Q*(d_C+1) + L_C).

Общата граница е:

B_D = SUM_C [Q*(d_C+1) + L_C]
    = O(Q*(c+|F_X|) + L_A).

Това е конкретният all-dense baseline за pair-universe U. Не се смесва с k-bit source-presence маската от AUDIT 27.

## 4. Online хибриден алгоритъм

Обработваме C в топологичен ред.

Инвариант на представянето:

- sparse, ако f_C<Q;
- dense, ако f_C>=Q.

Входните predecessor states вече са материализирани в едно от двете представяния.

### Случай I: поне един dense предшественик

Ако има P IN Pred(C), което е dense, то f_P>=Q. По монотонността f_C>=f_P>=Q. Следователно C задължително е dense.

Построяваме destination bitset:
1. инициализираме Q думи;
2. OR-ваме всеки dense predecessor за O(Q);
3. за всеки sparse predecessor задаваме неговите f_P битове за O(f_P);
4. обединяваме presence masks;
5. обработваме A_C и добавяме (x,C), когато presence[x] е false.

Точността следва от това, че OR и set-bit insertion реализират множественото обединение I_C, а локалното добавяне е точно правилото от AUDIT 31.

### Случай II: всички предшественици са sparse

Изчисляваме:
h_C=SUM_{P IN Pred(C)} f_P.

Има два начина за merge.

**Вариант S: sparse merge**

Използваме heap merge от AUDIT 31. След получаване на f_C:
- ако f_C<Q, запазваме sparse;
- ако f_C>=Q, преобразуваме sparse към dense.

Цената на conversion е O(Q+f_C). При f_C>=Q тя е O(f_C), следователно е погълната от sparse output accounting.

Горната граница остава:

O(h_C*log2(d_C+1) + L_C + f_C).

**Вариант D: dense scratch merge**

1. Инициализираме Q-word dense buffer.
2. Вмъкваме всички sparse predecessor pairs чрез set-bit insertion, общо O(h_C).
3. Обновяваме presence mask.
4. Обработваме A_C.
5. Броят f_C се поддържа инкрементално при първото задаване на всеки бит, без допълнително пълно сканиране.
6. Ако f_C>=Q, запазваме dense buffer.
7. Ако f_C<Q, преобразуваме към sparse чрез сканиране на Q думи и изброяване на f_C set bits.

Общата горна граница за този вариант е:

O(h_C + 2Q + L_C + f_C).

Избираме Variant D, когато:

h_C + 2Q <= h_C*log2(d_C+1).

В противен случай избираме Variant S.

Това решение използва само вече наличните predecessor states, d_C, h_C и Q. Не използва информация за бъдещите наследници. Следователно е online спрямо топологичната обработка при условие, че DAG и неговите непосредствени predecessor списъци са налични.

## 5. Теорема: конкурентна граница спрямо двата baseline-а

Нека T_H е общата word-RAM цена на описания хибриден алгоритъм.

Тогава:

T_H = O(min(B_S, B_D)).

Константата в O е независима от конкретния DAG, k, c и w в рамките на посочения word-RAM модел.

### Доказателство

Доказваме за всеки компонент C, че цената на хибридната обработка е едновременно:

O(B_S(C))
и
O(B_D(C)).

После сумираме по C.

### Случай I: има dense predecessor

Нека r_C е броят на dense предшествениците.

За всеки dense predecessor P:
f_P>=Q.

Следователно:
r_C*Q <= SUM_{P dense} f_P <= h_C.

Sparse predecessor contributions струват h_sparse, а dense OR операциите струват r_C*Q. С инициализацията получаваме:

T_H(C)=O(Q + r_C*Q + h_sparse + L_C).

За sparse baseline:
- Q<=f_P<=h_C за поне един dense predecessor;
- r_C*Q<=h_C;
- h_sparse<=h_C;
- log2(d_C+1)>=1.

Следователно:

T_H(C)=O(h_C + L_C)
      =O(h_C*log2(d_C+1)+L_C+f_C)
      =O(B_S(C)).

За dense baseline:
- r_C<=d_C;
- h_sparse < (d_C-r_C)*Q, защото всеки sparse predecessor има f_P<Q.

Следователно:

T_H(C)=O(Q*(d_C+1)+L_C)
      =O(B_D(C)).

### Случай II: всички предшественици са sparse и е избран Variant D

По условието за избор:

h_C+2Q <= h_C*log2(d_C+1).

Цената е:

T_H(C)=O(h_C+2Q+L_C+f_C).

Следователно непосредствено:

T_H(C)=O(B_S(C)).

За dense baseline, всеки predecessor е sparse, следователно:

h_C < d_C*Q.

Освен това:

f_C <= h_C+L_C,

защото frontier union не може да има повече елементи от сумата на входните pair occurrences плюс най-много L_C локални двойки.

Значи:

T_H(C)=O(h_C+2Q+L_C+f_C)
      =O(Q*(d_C+1)+L_C)
      =O(B_D(C)).

### Случай III: всички предшественици са sparse и е избран Variant S

Условието за Variant D не е изпълнено:

h_C+2Q > h_C*log2(d_C+1).

Следователно:

h_C*log2(d_C+1) < h_C+2Q.

Sparse merge цената е:

O(h_C*log2(d_C+1)+L_C+f_C).

Ако f_C>=Q, conversion към dense струва O(Q+f_C)=O(f_C), защото Q<=f_C. Това не променя asymptotic sparse baseline границата.

Следователно:

T_H(C)=O(B_S(C)).

За dense baseline отново h_C<d_C*Q и f_C<=h_C+L_C. От условието за избор:

h_C*log2(d_C+1)<h_C+2Q.

Следователно sparse merge плюс евентуалното conversion струва:

T_H(C)=O(Q*(d_C+1)+L_C)
      =O(B_D(C)).

### Сумиране

За всяко C имаме:

T_H(C)=O(min(B_S(C),B_D(C))).

След сумиране:

T_H = O(SUM_C min(B_S(C),B_D(C))).

И понеже:

SUM_C min(a_C,b_C) <= min(SUM_C a_C, SUM_C b_C),

получаваме:

T_H=O(min(B_S,B_D)).

Това доказва теоремата. □

## 6. Памет

За всеки компонент C се пази:
- sparse representation с f_C pair records, ако f_C<Q;
- dense representation с Q думи, ако f_C>=Q.

Следователно общата frontier storage граница е:

O(SUM_C min(f_C,Q))

machine-word-equivalent units, с отделно отчитане на реалния размер на pair record и presence mask.

Presence mask за dense state струва q<=Q думи и е погълната от O(Q).

Крайният MinSrc output се записва при локалното добавяне на (x,C), общо най-много L_A двойки. Той се отчита отделно.

При live-frontier освобождаване могат да се освобождават predecessor states след последния им наследник. Worst-case пиковата памет зависи от ширината на живия frontier и output размера.

## 7. Какво точно е доказано

### Доказано

1. Хибридният алгоритъм запазва точно recurrence от AUDIT 31.
2. Dense state не може да има sparse наследник по frontier-size threshold.
3. Conversion sparse-to-dense се извършва само когато f_C>=Q и струва O(Q+f_C)=O(f_C).
4. Dense predecessor merge може да се извършва с OR и sparse insertion.
5. Online изборът използва само текущия компонент и вече обработените предшественици.
6. Доказана е обща конкурентна горна граница:
   T_H=O(min(B_S,B_D)).
7. Гаранцията е спрямо точно дефинираните all-sparse heap-merge и all-dense pair-bitset baseline-и.
8. Frozen Core и останалите governance обекти не се променят.

### Не е доказано

1. Конкурентност спрямо най-добрата произволна offline хибридна политика.
2. Конкурентност спрямо оптималното представяне за всеки компонент поотделно.
3. Оптималност на избрания праг f_C=Q.
4. Универсално subquadratic време.
5. Долна граница за всички възможни алгоритми.
6. Практическо превъзходство върху реални входове без емпирични измервания.
7. По-ниска памет от всяка възможна реализация.

## 8. Ограничения на твърдението

Конкурентната гаранция е асимптотична и се отнася до посочените две baseline стратегии в конкретния word-RAM модел.

Тя не означава:
- че хибридният алгоритъм винаги е по-бърз в реално изпълнение;
- че константите са еднакви;
- че cache, allocation, memory bandwidth и representation overhead са без значение;
- че Q-word pair bitset е по-добър от други възможни dense кодировки;
- че алгоритъмът е оптимален сред всички възможни реализации.

Особено важно: Q=ceil(k*c/w) е цената на dense кодиране на source-ID frontier pair universe X×C_X. Тя не може да се замени с q=ceil(k/w) без допълнително доказателство за по-компактно кодиране, което запазва source IDs.

## 9. Заключение

AUDIT 33 разрешава конкретната задача от AUDIT 32.

Получен е online hybrid sparse/dense frontier алгоритъм с доказана граница:

T_H=O(min(B_S,B_D)),

където:

B_S=SUM_C [h_C*log2(d_C+1)+L_C+f_C]

и

B_D=SUM_C [Q*(d_C+1)+L_C].

Доказателството използва:
- монотонността f_C<=f_D по ребро;
- еднопосочно sparse-to-dense превключване;
- conversion cost O(Q+f_C);
- локално сравнение между sparse merge и dense scratch merge;
- charge на dense OR work към predecessor frontier cardinality.

Това е реална конкурентна гаранция спрямо двете дефинирани offline baseline стратегии. Не е универсална оптималност и не е доказателство за subquadratic time.

## 10. Следващ отворен въпрос за AUDIT 34

Може ли да се разшири конкурентната гаранция от двата фиксирани baseline-а към offline хибридна политика, която избира sparse или dense независимо за всеки компонент, като отчита:
- разхода за съхранение;
- conversion по ребрата;
- fan-in и fan-out;
- общия жив frontier memory;
- възможността един predecessor да подава състояние към наследници с различни представяния?

Алтернативно, да се търси контрамодел срещу локалния праг и да се уточни дали глобалният optimum изисква graph-wide optimization.

## 11. Governance

Статус: RESEARCH RESULTS ONLY.

Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
No canonical promotion.
No architectural modification.

---
Край на AUDIT 33.
