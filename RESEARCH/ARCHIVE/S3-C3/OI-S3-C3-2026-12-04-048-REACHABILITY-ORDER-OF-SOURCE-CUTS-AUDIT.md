# OMEGA-ISOP — S3-C3 / C_R + T_R
## AUDIT 48: REACHABILITY ORDER OF SOURCE CUT SETS

**Дата:** 2026-12-04
**Статус:** RESEARCH RESULTS ONLY
**Обект:** exact equality and inclusion properties of source-specific reachability cuts from AUDIT 47.
**Зависимости:** AUDIT 45, AUDIT 46, AUDIT 47.
**Governance:** Frozen Core, Volume V, Theorem Registry, F.5 administrative closure record 010 и frontier recurrence остават непроменени.

---

## 0. Причина за проверката

AUDIT 47 дефинира за фиксирано e=(u,v):

A=Anc_G(u)
G_e=G-e
X_a=Reach_{G_e}(a), за a IN A.

Той групира източниците по равенство на X_a.

Тук се проверява дали различни източници в DAG могат действително да имат еднакви X_a. Резултатът уточнява реалния обхват на shared-cut grouping от AUDIT 47.

## 1. Теорема 1: различни източници имат различни reachable sets

За всеки краен DAG G, всяко e IN E и всички a,b IN A:

X_a=X_b IFF a=b.

### Доказателство

Ако a=b, очевидно X_a=X_b.

Обратно, нека X_a=X_b.

По рефлексивност a IN X_a и b IN X_b.

От X_a=X_b следва:
- a IN X_b, следователно b Reach_{G_e} a;
- b IN X_a, следователно a Reach_{G_e} b.

Ако a!=b, тези две достижимости образуват насочен цикъл в G_e. Но G_e е DAG, защото се получава чрез изтриване на ребро от DAG G.

Следователно a=b. □

### Следствие 1.1

За всеки X IN F_e:

A_X={a IN A : X_a=X}

съдържа точно един източник.

Следователно:

|F_e|=|A|.

Групирането по точно равенство на X_a не обединява различни източници. Shared-cut decomposition от AUDIT 47 е exact, но не компресира source dimension чрез равни reachable sets.

## 2. Теорема 2: включването на reachable sets точно отразява reachability

За всички a,b IN A:

X_b SUBSET X_a
IFF
a Reach_{G_e} b.

### Доказателство

Ако a Reach_{G_e} b, нека z IN X_b. Тогава b Reach_{G_e} z. По транзитивност a Reach_{G_e} z, следователно z IN X_a. Значи X_b SUBSET X_a.

Обратно, ако X_b SUBSET X_a, то b IN X_b по рефлексивност. Следователно b IN X_a, т.е. a Reach_{G_e} b. □

### Следствие 2.1

Включването между множествата X_a не дава нова независима подредба. То е точно обратната inclusion-форма на вече дефинираната reachability relation върху A в G_e.

Следователно частичният ред на source cuts е изцяло определен от reachability между самите източници.

## 3. Контрамодел: семейството на cuts не е задължително laminar

Нека върховете са:

V={a1,a2,x,u,v}

а ребрата:

a1 -> x
a2 -> x
x -> u
u -> v = e.

Това е DAG. За e=(u,v):

A=Anc_G(u)={a1,a2,x,u}.

След deletion e:

X_a1={a1,x,u}
X_a2={a2,x,u}.

Тогава:

X_a1 INTERSECT X_a2={x,u}

но:

X_a1 NOT SUBSET X_a2
и
X_a2 NOT SUBSET X_a1.

Следователно семейството {X_a : a IN A} не е задължително laminar. Не може общо да се организира като laminar/nested cut family само въз основа на тези множества.

Контрамоделът е краен DAG и удовлетворява определенията от AUDIT 47.

## 4. Точна корекция на интерпретацията от AUDIT 47

Формулата от AUDIT 47 остава вярна:

MIndex_G(e)
=
UNION_{X IN F_e} [A_X × (B\X)].

Но от Теорема 1 следва, че всеки A_X е singleton:

A_X={a} за единственото a с X=X_a.

Следователно формулата е еквивалентна на:

MIndex_G(e)
=
UNION_{a IN A} [{a} × (B\X_a)].

Това е точна source-by-source cut decomposition.

Важна последица: AUDIT 47 не е доказал компресия между различни source vertices чрез идентични X_a. Такова обединяване е невъзможно в DAG, освен когато източниците са един и същ връх.

Това уточнение не опровергава Теорема 1 от AUDIT 47 и не променя нейното set identity. То коригира само възможната интерпретация на grouping-а като споделяне между различни източници.

## 5. Доказано / опровергано / нерешено

### ДОКАЗАНО

1. В DAG различни source vertices a,b имат различни reachable sets X_a и X_b в G-e.
2. За a,b IN Anc_G(u): X_b SUBSET X_a iff a Reach_{G-e} b.
3. Всеки клас A_X от AUDIT 47 е singleton.
4. |F_e|=|Anc_G(u)|.
5. Семейството на X_a не е задължително laminar.
6. Точната декомпозиция от AUDIT 47 остава валидна, но е source-by-source decomposition.

### ОПРОВЕРГАНО

За общия клас крайни DAG-и е опровергано, че равенството на reachable sets може да групира различни източници.

Също така е опровергано, че семейството X_a задължително е laminar.

### НЕРЕШЕНО

Остава само по-тесният въпрос:

Може ли source-by-source семейството X_a да бъде представено или изчислено чрез друга обща структура, която не изисква отделно пълно reachability обхождане за всеки a?

AUDIT 48 не предлага такава структура и не твърди, че тя съществува или че е невъзможна.

## 6. Заключение

В DAG точните reachable sets X_a са различни за всички различни източници. Inclusion между тях е еквивалентно на reachability между source vertices. Семейството може да съдържа припокриващи се, несравними множества и не е задължително laminar.

Следователно exact cut decomposition от AUDIT 47 е коректна, но не осигурява компресия чрез групиране на различни източници с еднакъв cut.

Това е единственото уточнение, необходимо за следващата стъпка.

## 7. Governance

Статус: RESEARCH RESULTS ONLY.

AUDIT 43–47 не се презаписват.
Frozen Core: unchanged.
Volume V: unchanged.
Theorem Registry: unchanged.
F.5 administrative closure record 010: unchanged.
Frontier recurrence: unchanged.
No canonical promotion.
No architectural modification.

Frozen ≠ Closed.

---
Край на AUDIT 48.
