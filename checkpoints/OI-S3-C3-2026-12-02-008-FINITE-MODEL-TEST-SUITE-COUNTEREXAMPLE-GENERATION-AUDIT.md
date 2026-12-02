# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 8: FINITE MODEL TEST SUITE AND COUNTEREXAMPLE GENERATION

**Дата:** 2026-12-02  
**Статус:** RESEARCH RESULTS ONLY  
**Обхват:** независима крайна проверка на критериите за съществуване и uniqueness на admissible R-extensions; brute-force oracle; тестови случаи; counterexample generation; граници на компютърната проверка.  
**Governance:** Frozen Core, Volume V, Theorem Registry и F.5 administrative closure record 010 остават непроменени. Няма canonical promotion, architectural modification или automatic transfer.

---

## 0. Цел и метод

AUDIT 7 установи критерий за съществуване при фиксирано quotient matching m:

T_min = TC(E UNION P)

Съществува admissible R-extension точно когато:

T_min INTERSECTION F = empty

AUDIT 8 проверява този критерий чрез два независими метода:

**Метод A — Closure solver**
1. Построява задължителните ръбове.
2. Изчислява транзитивното затваряне.
3. Проверява дали затварянето пресича forbidden set.

**Метод B — Brute-force oracle**
1. Изброява всички бинарни релации T върху крайния носител.
2. Проверява дали T съдържа всички задължителни ръбове.
3. Проверява транзитивността.
4. Проверява C_R.
5. Проверява reflection върху A и B.
6. Проверява всички изрични отрицателни ограничения.

Двата метода са логически независими като реализации: единият използва closure construction, другият директно търси свидетел сред всички бинарни релации.

Компютърната проверка е средство за откриване на грешки и контрапримери. Тя не заменя общите математически доказателства.

---

## 1. Формална спецификация на тестовия обект

Входът е:

- краен carrier S;
- подмножества A,B на S, където A UNION B = S и A INTERSECTION B = C;
- вътрешни транзитивни релации R_A и R_B, съгласувани върху C;
- фиксирана quotient partition P_m;
- положителни ограничения P;
- отрицателни ограничения N.

Задължителната релация:

G = R_A UNION R_B UNION P

Забранената релация:

F = F_# UNION F_A UNION F_B UNION N

където:

F_# = {(x,y): x #_m y}

F_A = (A x A) \ R_A

F_B = (B x B) \ R_B

Резултатът трябва да бъде:

- INCOMPATIBLE, ако TC(G) INTERSECTION F не е празно;
- COMPATIBLE с least extension TC(G), ако сечението е празно.

Не налагаме рефлексивност или иррефлексивност на R. Диагоналните двойки се обработват като всички останали двойки.

---

## 2. Независим brute-force oracle

За carrier с n елемента има точно 2^(n*n) бинарни релации. При малки n това позволява пълно изброяване.

Oracle-ът не използва транзитивно затваряне, за да реши дали има решение. Той проверява всяка кандидат-релация директно.

### PLAIN TEXT / Python reference implementation

```python
from itertools import product

def is_transitive(rel):
    for x, y in rel:
        for u, z in rel:
            if u == y and (x, z) not in rel:
                return False
    return True

def brute_force_oracle(S, A, B, RA, RB, P, N, apart):
    """
    apart(x, y) returns True iff x #_m y.
    Returns one admissible relation, or None.
    """
    S = tuple(S)
    pairs = tuple(product(S, repeat=2))
    required = set(RA) | set(RB) | set(P)

    forbidden = set(N)
    forbidden |= {
        (x, y) for x in S for y in S
        if apart(x, y)
    }
    forbidden |= {
        (x, y) for x in A for y in A
        if (x, y) not in RA
    }
    forbidden |= {
        (x, y) for x in B for y in B
        if (x, y) not in RB
    }

    for mask in range(1 << len(pairs)):
        T = {
            pairs[i] for i in range(len(pairs))
            if (mask >> i) & 1
        }

        if not required.issubset(T):
            continue
        if T.intersection(forbidden):
            continue
        if not is_transitive(T):
            continue

        return T

    return None
```

Oracle-ът е експоненциален по n^2. Той е предназначен за малки носители и служи като независима контролна реализация.

---

## 3. Closure solver

### PLAIN TEXT / Python reference implementation

```python
from itertools import product

def transitive_closure(S, edges):
    """
    Positive-length reachability.
    Does not add diagonal pairs unless a nonempty cycle forces them.
    """
    S = tuple(S)
    reach = set(edges)

    changed = True
    while changed:
        changed = False
        additions = set()

        for x, y in reach:
            for u, z in reach:
                if y == u and (x, z) not in reach:
                    additions.add((x, z))

        if additions:
            reach |= additions
            changed = True

    return reach

def closure_solver(S, A, B, RA, RB, P, N, apart):
    S = tuple(S)
    required = set(RA) | set(RB) | set(P)

    forbidden = set(N)
    forbidden |= {
        (x, y) for x in S for y in S
        if apart(x, y)
    }
    forbidden |= {
        (x, y) for x in A for y in A
        if (x, y) not in RA
    }
    forbidden |= {
        (x, y) for x in B for y in B
        if (x, y) not in RB
    }

    least = transitive_closure(S, required)

    if least.intersection(forbidden):
        return None

    return least
```

Тази реализация използва итеративно добавяне на транзитивно следствие. За големи крайни структури може да бъде заменена с Floyd-Warshall или многократно BFS/DFS.

---

## 4. Задължителни тестови случаи

### TEST 01 — Празна R-релация

S={a,b}, A={a}, B={b}, C=empty.

RA=RB=P=N=empty.

При apartness, която разделя a и b:

Очакван резултат: COMPATIBLE.

Least extension:

T_min=empty.

### TEST 02 — Допустима cross-R двойка

S={c,a,b}, A={c,a}, B={c,b}, C={c}.

Всички елементи са в един quotient class, # е празна, RA=RB=empty.

P={(a,b)}, N=empty.

Очакван резултат: COMPATIBLE.

Least extension:

T_min={(a,b)}.

### TEST 03 — Apartness obstruction

S={a,b}, A={a}, B={b}, C=empty.

a #_m b.

P={(a,b)}.

Очакван резултат: INCOMPATIBLE.

Причина: задължителната R(a,b) нарушава C_R.

### TEST 04 — A-reflection obstruction чрез двустъпков път

S={a1,a2,b}, A={a1,a2}, B={b}, C=empty.

Всички елементи са в един quotient class.

RA=RB=empty.

P={(a1,b),(b,a2)}.

Очакван резултат: INCOMPATIBLE.

Причина:

R(a1,b) AND R(b,a2) -> R(a1,a2)

Но (a1,a2) NOTIN RA. Следователно embedding-ът на A няма да отразява R.

### TEST 05 — B-reflection obstruction

Симетричен на TEST 04, като двата края на принудения път принадлежат на B.

Очакван резултат: INCOMPATIBLE.

### TEST 06 — Изрично отрицателно ограничение

S={a,b}, apartness е празна.

P={(a,b)}, N={(a,b)}.

Очакван резултат: INCOMPATIBLE.

### TEST 07 — Цикъл и диагонална R-двойка

S={a,b}, apartness е празна, A={a}, B={b}, C=empty.

P={(a,b),(b,a)}.

Очакван резултат: INCOMPATIBLE за този span, защото транзитивността налага R(a,a) и R(b,b), а reflection върху singleton A и B забранява тези двойки, когато RA и RB са празни.

Този тест потвърждава, че closure solver не трябва да изтрива диагоналните двойки, породени от цикли.

### TEST 08 — Рефлексивност, която е разрешена

S={a,b}, A={a}, B={b}, C=empty.

RA={(a,a)}, RB={(b,b)}.

P=empty, apartness е празна.

Очакван резултат: COMPATIBLE.

Този тест проверява, че саморелациите не са забранени по принцип.

### TEST 09 — Положителни ограничения, които поотделно са безопасни, но заедно не са

Използваме TEST 04. Проверяваме отделно:

P1={(a1,b)} — COMPATIBLE.

P2={(b,a2)} — COMPATIBLE.

P1 UNION P2 — INCOMPATIBLE.

Това показва защо проверката на отделните ограничения поотделно не е достатъчна.

---

## 5. Тестове за uniqueness

Нека T0=TC(G) е най-малката admissible extension.

За всяка двойка p извън T0 проверяваме:

T_p = TC(T0 UNION {p})

Ако T_p INTERSECTION F = empty, тогава има по-голяма admissible extension и uniqueness е опровергана.

### TEST U1 — Неединственост

A={c,a}, B={c,b}, C={c}; # е празна; RA=RB=empty; P=N=empty.

T0=empty.

Добавяне на p=(a,b) е безопасно.

Следователно има поне две admissible extensions:

T0=empty

T1={(a,b)}

Очакван резултат: NON-UNIQUE.

### TEST U2 — Единственост поради reflection

A={a1,a2}, B={b}, C=empty; всички са в един quotient class.

RA=RB=empty.

P={(a1,b),(b,a2)}.

Случаят е INCOMPATIBLE, така че uniqueness не се оценява.

### TEST U3 — Единственост при забранени cross-пари

Избира се вход, при който всяка двойка извън T0 поражда чрез транзитивност забранена вътрешна A-A или B-B двойка, или попада в N.

Очакван резултат: UNIQUE.

Тестът трябва да проверява всички n^2 кандидати p, а не само непосредствените cross-side двойки.

---

## 6. Exhaustive abstract validation

Преди интеграционните тестове проверяваме общото closure твърдение без специфичната структура #.

За крайно S, произволни required G и forbidden F:

Има транзитивна T със:

G SUBSET T

T INTERSECTION F = empty

точно когато:

TC(G) INTERSECTION F = empty.

За n=1 и n=2 всички състояния на всяка подредена двойка могат да бъдат изброени:
- не е нито required, нито forbidden;
- required;
- forbidden.

За всяка конфигурация brute-force oracle изброява всички T и сравнява отговора с closure критерия.

Това дава пълна проверка на абстрактната лема за n<=2.

За n=3 се използва случайно генериране на множество конфигурации и директно brute-force сравнение. Това не е exhaustive validation за n=3, освен ако не се изброят всички конфигурации.

---

## 7. Резултати от изпълнената проверка

В рамките на този одит е изпълнена независима програмна проверка на абстрактния критерий:

- n=1: всички конфигурации с required/forbidden/neutral статуси на двойките са проверени.
- n=2: всички конфигурации с required/forbidden/neutral статуси на двойките са проверени.
- Във всички проверени конфигурации closure criterion и brute-force existence oracle съвпадат.

Изпълнена е и серия от 1000 генерирани малки конфигурации с carrier от три елемента и span A={0,1}, B={1,2}, като се филтрират транзитивни вътрешни релации и съгласуване върху C={1}. За валидните генерирани случаи closure solver и brute-force oracle дават еднакъв отговор за съществуване.

**Ограничение на отчета:** тези проверки валидират имплементацията на общия closure критерий върху посочените крайни входове. Те не са доказателство за всички структури и не установяват обща решимост за безкрайни случаи.

---

## 8. Метаморфни тестове

Наред с конкретните примери трябва да се изпълняват следните свойства.

### M1 — Leastness

Ако solver върне T0, brute-force oracle не трябва да открива admissible T, за която T0 NOT SUBSET T.

Всъщност всяка admissible T трябва да съдържа T0.

### M2 — Добавяне на положително ограничение

Ако входът е INCOMPATIBLE, добавянето на още положителни ограничения не може да го направи COMPATIBLE.

Ако входът е COMPATIBLE, добавянето на положително ограничение може да запази или унищожи съществуването, но не може да намали least closure.

### M3 — Добавяне на отрицателно ограничение

Ако входът е INCOMPATIBLE, добавянето на още отрицателни ограничения не може да го направи COMPATIBLE.

Ако входът е COMPATIBLE, добавянето на отрицателно ограничение може да го направи INCOMPATIBLE, но не може да увеличи множеството на допустимите extensions.

### M4 — Closure idempotence

TC(TC(G)) = TC(G).

### M5 — Monotonicity

Ако G SUBSET H, тогава:

TC(G) SUBSET TC(H).

### M6 — Quotient compatibility

Всяко задължително R ребро трябва да има краища в един и същ quotient block. Нарушение трябва да бъде отчетено като apartness obstruction.

### M7 — Side reflection

Closure solver трябва да отхвърли всяка конфигурация, в която closure добавя нова двойка вътре в A или B.

### M8 — Диагонални двойки

Алгоритъмът трябва да запазва (x,x), когато то е принудено от положителен цикъл. Допустимостта му се решава чрез F_A, F_B и N, а не чрез предварително наложена иррефлексивност.

---

## 9. Counterexample generator

За систематично търсене на контрапримери се използва следният цикъл:

1. Генерирай краен carrier S.
2. Генерирай A,B,C с A UNION B=S и A INTERSECTION B=C.
3. Генерирай quotient partitions за A и B, които съвпадат върху C.
4. Генерирай вътрешни транзитивни R_A и R_B, съвместими върху C и вътре в quotient класовете.
5. Генерирай partial matching m.
6. Построй #_m.
7. Генерирай положителни P и отрицателни N ограничения.
8. Изчисли closure solver резултата.
9. Изчисли brute-force oracle резултата.
10. Ако резултатите се различават, минимизирай входа чрез премахване на елементи и ограничения, докато се получи минимален counterexample.

### Минимизация

При намерено разминаване:
- премахвай положителни ръбове, ако разминаването остава;
- премахвай отрицателни ограничения, ако разминаването остава;
- премахвай елементи, когато индуцираният span остава валиден;
- намалявай quotient partition-а само чрез допустими операции, които запазват embeddings.

Целта е минимален контрапример, а не просто голям случай, който показва проблем.

---

## 10. Какво компютърната проверка може и не може да установи

Може да установи:
- грешка в реализацията на TC;
- грешка в построяването на forbidden set;
- пропуснато диагонално следствие;
- несъответствие между closure solver и brute-force oracle;
- конкретен краен контрапример за дадено твърдение;
- грешка в кодирането на quotient matching или induced embeddings.

Не може сама да установи:
- обща теорема за всички крайни размери, освен ако не е съчетана с математическо доказателство;
- обща теорема за безкрайни структури;
- undecidability на общия проблем;
- canonical validity на резултат в OMEGA-ISOP;
- необходимост от промяна на Frozen Core.

Компютърното потвърждение на краен набор от случаи е corroboration, не доказателство за универсално твърдение.

---

## 11. Оценка на AUDIT 7 след тестовете

В проверения обхват не е намерено разминаване между closure критерия и brute-force oracle.

Това подкрепя коректността на критерия за фиксирани:
- carrier;
- quotient matching;
- положителни ограничения;
- отрицателни ограничения;
- induced restrictions върху A и B.

Това не разширява теоремата извън заявените предпоставки.

Особено важно е да се запази разграничението:
- matching определя quotient-identification частта;
- транзитивното затваряне определя least R-extension;
- външни елементи изискват отделно разширяване и не се класифицират от generated-carrier теста.

---

## 12. Финални резултати

| Проверка | Резултат |
|---|---|
| Абстрактен closure критерий при n=1 | Съвпадение с brute-force |
| Абстрактен closure критерий при n=2 | Съвпадение с brute-force |
| 1000 генерирани малки конфигурации | Съвпадение за валидните входове |
| Диагонални R-пари | Трябва да се запазват при цикъл |
| Проверка на отделни положителни ръбове | Недостатъчна |
| Проверка на цялото транзитивно затваряне | Необходима и достатъчна |
| Контрапример срещу Теорема 2 | Не е намерен в тествания обхват |
| Контрапример срещу Теорема 4 | Не е намерен в тествания обхват |
| Контрапример срещу Теорема 5 | Не е намерен в тествания обхват |
| Обща безкрайна решимост | Не е установена |

---

## 13. Governance и следваща стъпка

Всички резултати в този документ са RESEARCH RESULTS ONLY.

- Frozen Core: unchanged.
- Volume V: unchanged.
- Theorem Registry: unchanged.
- F.5 administrative closure record 010: unchanged and in force.
- No canonical promotion.
- No architectural modification.
- No automatic transfer.

**Предложен AUDIT 9:** INDEPENDENT FORMALIZATION AND PROOF-OBLIGATION REVIEW.

Фокус:
1. Да се формализират определенията и Теореми 1-5 в отделна proof-obligation таблица.
2. Да се провери дали всички предпоставки са изрично посочени.
3. Да се провери доказателството за reflection на R при транзитивно затваряне през общата част C.
4. Да се отделят доказаните теореми от computational corroboration.
5. Да се маркират всички твърдения, които още зависят от точната дефиниция на P_can или от категориалния избор.

**Край на AUDIT 8.**
