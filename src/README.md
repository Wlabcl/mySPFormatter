**Ментальная модель | Карта развития**
Formatting (source)
   ↓
Build (gulp)
   ↓
Artifacts (dist)
   ↓
AJV validate
   ↓
OK → deploy
FAIL → stop pipeline
   ↓
Deploy (API / PS)
   ↓
Validate (Preview / Logs)
   ↓
Governance (версии, контроль (когда станет много форматирования))


**Деплой архитектурно**
dist/*.json
   ↓
loader (Python / PowerShell)
    PowerShell полезен (но не как основной механизм):
    - диагностика
    - ручная проверка
    - аварийное восстановление
    - администрирование вне pipeline
   ↓
REST / Graph (не покрывает: CustomFormatter для View, FormFormatter, Command Bar)
    Graph → discover (site, list, ids)
    REST  → apply (formatter)
   ↓
SharePoint → List / View / Field


**Manifest-подход**
manifest
   ↓
loop targets
   ↓
apply formatter


**Версионирование и контроль изменений**
**Принцип**
formatting — versioned
dist — reproducible
деплой всегда из commit

v1.2.0
 ├── formatting
 ├── dist
 └── manifest


**Принцип пайплайна**
push main
   ↓
npm ci
   ↓
gulp build
   ↓
validate
   ↓
deploy
   ↓
apply_formatter(target)                             ← Не должен знать, откуда берётся ID
   ↓
IdResolver (cache)
   ↓
Graph (discovery)


**Project**
    src
    ├── gulpfile.js
    ├── package.json
    │
    ├── formatting                                          ← ПРАВИТЬ ТОЛЬКО ЭТО БЕЗ $schema
    │   └── ewidencja
    │       └── calendar
    │           ├── column                                  ← Field → CustomFormatter
    │           ├── command-bar                             ← List → CommandBarFormatter
    │           ├── form                                    ← ContentType → FormFormatter
    │           └── view / row / tile / calendar            ← View → CustomFormatter
    │               └── AllDaysByMonth.view.format.json
    │
    ├── dist                                                ← ГЕНЕРИРУЕТСЯ АВТОМАТИЧЕСКИ
    │   ├── ewidencja
    │   │   └── calendar
    │   │       └── AllDaysByMonth.json
    │   └── manifest.json                                   ← Декларация намерений
    │
    └── python/
        └── sp_deployer/
            ├── __init__.py
            ├── auth.py
            ├── graph.py
            ├── spo_rest.py
            ├── manifest.py
            └── deploy.py


**Быстрый чек-лист**
- gulp запущен
- изменил .format.json
- появился файл в dist
- в файле есть $schema
- SP Formatter его принимает


**Универсальная таблица соответствия**
| Manifest `type` | REST endpoint        | Property              |
| --------------- | -------------------- | --------------------- |
| column          | `/fields/...`        | `CustomFormatter`     |
| view            | `/views(...)`        | `CustomFormatter`     |
| row             | `/views(...)`        | `CustomFormatter`     |
| tile            | `/views(...)`        | `CustomFormatter`     |
| calendar        | `/views(...)`        | `CustomFormatter`     |
| form            | `/contenttypes(...)` | `FormFormatter`       |
| command-bar     | `/lists(...)`        | `CommandBarFormatter` |
