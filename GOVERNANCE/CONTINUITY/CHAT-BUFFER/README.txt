OMEGA-ISOP — CHAT BUFFER PROTOCOL
VERSION: 1.0
STATUS: ACTIVE
LANGUAGE: Bulgarian

PURPOSE
Тази папка пази кратък, актуализируем запис на същественото от текущия чат. Целта е възстановяване при запълване на контекста, внезапно прекъсване или преминаване към нов чат.

FILES
CURRENT-CHAT-BUFFER.txt
Единствен текущ буфер. Съдържа състоянието на незавършената работа, важните решения, проверените факти, точните repository пътища и SHA стойности, пречките и следващото действие.

OPERATING RULE
В началото на всеки нов чат асистентът задължително:
1. Проверява live HEAD на main чрез GitHub.
2. Прочита CURRENT-CHAT-BUFFER.txt.
3. Проверява Active State, Active Research Register, Worklist, Checkpoint Ledger, Evidence Registry и релевантните първични артефакти.
4. Съпоставя записания буфер с действителното repository състояние.

CONTINUATION
Ако предишната сесия няма потвърден research checkpoint или substantive research commit, буферът се запазва и работата продължава от него. Не се започва отначало и не се иска от потребителя повторно въвеждане на вече записана информация.

CLEARING
Ако предишната сесия е достигнала до research checkpoint или substantive research commit:
- Първо се проверява commit/checkpoint чрез GitHub read-back.
- Проверява се, че същественият резултат и неговите доказателствени зависимости са архивирани.
- Едва тогава, в следващия чат, се изчиства съдържанието на CURRENT-CHAT-BUFFER.txt.
- Самият файл и папката се запазват.
- Не се изтриват checkpoint-и, commits, ledger entries, evidence records, research artifacts или исторически материали.

COMMIT CLASSIFICATION
Commit-и, които променят само файлове в CHAT-BUFFER, са CONTINUITY_ONLY. Те не се броят за research checkpoint или substantive research commit и не задействат автоматично изчистване.

Substantive research commit означава commit, който архивира смислен математически/логически резултат, verifier, certificate, proof audit, контрапример, корекция или друг траен изследователски артефакт в съответствие с MASTER OPERATIONAL PROTOCOL.

FAIL-SAFE
При неяснота, непълен read-back, недостъпен GitHub или съмнение дали резултатът е архивиран, НЕ изчиствай буфера. Запази го и отчети ограничението.

UPDATE FREQUENCY
Буферът се актуализира:
- след всяка съществена логическа/математическа стъпка;
- след откриване на blocker или корекция;
- след създаване или проверка на важен артефакт;
- преди приключване на всеки чат.

CONTENT STANDARD
Записвай фактите кратко и проверимо:
- текуща задача и точка на спиране;
- какво е установено;
- какво е само кандидат/числена проверка;
- точни пътища, commit SHA, blob SHA и SHA-256, когато са известни;
- неуспешни проверки и ограничения;
- следващо конкретно действие.

Не записвай пароли, токени или други тайни.
Не представяй резюмето като математическо доказателство.
Не повишавай научен статус заради архивиране.
Не променяй Frozen Architecture или Frozen Core.

END OF PROTOCOL


CANONICAL PROTOCOL ALIGNMENT
The operative protocol is GOVERNANCE/MASTER-RESEARCH-AND-OPERATIONAL-PROTOCOL-v1.0.txt, including its M3.2 CONSOLIDATION ADDENDUM. At each new chat, verify the live canonical file and its Git Blob SHA directly in GitHub. Historical reference identifiers are provenance markers, not a substitute for live verification. The CHAT-BUFFER is a continuity aid and does not replace the canonical protocol or repository registers.


MANDATORY SESSION-CLOSE ADDENDUM — VERSION 1.1

При приключване на ВСЯКА сесия асистентът задължително актуализира
CURRENT-CHAT-BUFFER.txt с основното от сесията, извършва GitHub
read-back и проверява съдържанието. Това важи и когато няма нов
research checkpoint или substantive research commit.

В същия финален отговор асистентът задължително предоставя отделен,
самостоятелен PLAIN TEXT SESSION HANDOFF блок, готов за копиране
от Android. Той е втора, независима точка за възстановяване при
запълване на контекста, срив или недостъпност на GitHub.

Буферът пази постоянния repository запис. Копируемият handoff
пренася същото съществено състояние извън repository. Нито един
канал не се представя за успешно завършен без проверка:
- buffer: GitHub write + read-back;
- handoff: реално включен в потребителския финален отговор.

При прекъсване преди финалния handoff се възстановява от последния
потвърден buffer и от най-новия handoff, който потребителят
действително е копирал/предоставил. При разминаване се проверява
live repository; не се измисля липсващо съдържание.

Минималният session update включва: установеното, статуса и обхвата,
оттеглените грешни кандидати, blocker, следващ ход, точни пътища и
проверени SHA, както и неизвършените операции. Continuity записът
не е научен checkpoint и не променя научния статус.

Ако repository write/read-back не успее, това се заявява изрично,
но Android SESSION HANDOFF пак се предоставя.



SESSION ENTRY PRIORITY ADDENDUM — 2026-12-26
При нова сесия: провери live HEAD на main, след което прочети
ЦЕЛИЯ CURRENT-CHAT-BUFFER.txt преди останалите регистри и доказателства.
След това прегледай OPEN/INDEX.txt, CLOSED/INDEX.txt и
certificates/RESULTS/INDEX.txt. README.md в repository root е
входната карта и трябва да показва тези три директории и BUFFER.

Жизнен цикъл на резултатите:
OPEN -> PROOF AUDIT -> CLOSED -> CERTIFICATE
Статусът CLOSED и сертификатът са ограничени до точно доказания
обхват. Това правило не променя Frozen Architecture/Frozen Core.
