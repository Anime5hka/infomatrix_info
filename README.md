# INFOMATRIX-ASIA 2027 — Правила и разбор секций

> [!NOTE]
> **О чем этот репозиторий:** здесь собрана и структурирована вся ключевая информация о международном конкурсе школьников **INFOMATRIX-ASIA 2027** (Астана, Казахстан).
> Материалы взяты из официального документа правил 2027 года и карточек секций с сайта конкурса и разделены на две папки:
> - [`docsforHumans/`](docsforHumans) — **подробные руководства на понятном русском языке** для участников, наставников и команд (без потери деталей, с таблицами, акцентами и чек-листами).
> - [`docsforAI/`](docsforAI) — **дословные оригиналы на английском языке** без единого изменения текста (удобно скармливать LLM/ИИ-ассистентам, проверять точные формулировки правил и цитировать требования).

> [!IMPORTANT]
> В репозитории оставлены только **Общие правила (Sections 1–17)** и **4 выбранные технические/научные секции**:
> **01 AI Solutions**, **02 AI Hackathon with IoT**, **04 Hardware Control** и **05 Science & Data**.
> Неактуальные для нашей команды секции (Computer Art AI, Short Movie, Arduino Hackathon, Media Competition) намеренно исключены из детальных разборов.

---

## Быстрая навигация

### Для людей (на русском, с полными деталями)

| Документ | Что внутри | Ссылка |
| --- | --- | --- |
| **Общие правила (Sections 1–17)** | Возраст, команды, дедлайны, регистрация, стенды, запреты, штрафы, квоты дипломов | [docsforHumans/00_General_Rules_RU.md](docsforHumans/00_General_Rules_RU.md) |
| **01. AI Solutions** | Софт с обязательным ИИ-компонентом, код-ревью и живое демо | [docsforHumans/01_AI_Solutions_RU.md](docsforHumans/01_AI_Solutions_RU.md) |
| **02. AI Hackathon with IoT** | Отбор с CRUDL (без ИИ!) + доработка ИИ-задач на очном хакатоне | [docsforHumans/02_AI_Hackathon_with_IoT_RU.md](docsforHumans/02_AI_Hackathon_with_IoT_RU.md) |
| **04. Hardware Control** | Свое физическое устройство («железо» в основе), журнал разработки и GitHub | [docsforHumans/04_Hardware_Control_RU.md](docsforHumans/04_Hardware_Control_RU.md) |
| **05. Science & Data** | Научное исследование с гипотезой, реальными данными, анализом и Word-отчетом | [docsforHumans/05_Science_and_Data_RU.md](docsforHumans/05_Science_and_Data_RU.md) |

### Для ИИ и сверки с оригиналом (verbatim English)

<details>
<summary>Развернуть список всех 9 исходных файлов в <code>docsforAI/</code> и оригинальный PDF</summary>

**Из официального PDF-регламента:**
- [docsforAI/00_General_Rules.md](docsforAI/00_General_Rules.md) — General Rules (Sections 1–17)
- [docsforAI/Appendix_1_AI_Solutions.md](docsforAI/Appendix_1_AI_Solutions.md) — Appendix 1: AI Solutions
- [docsforAI/Appendix_2_AI_Hackathon_with_IoT.md](docsforAI/Appendix_2_AI_Hackathon_with_IoT.md) — Appendix 2: AI Hackathon with IoT
- [docsforAI/Appendix_3_Hardware_Control.md](docsforAI/Appendix_3_Hardware_Control.md) — Appendix 3: Hardware Control
- [docsforAI/Appendix_4_Science_and_Data.md](docsforAI/Appendix_4_Science_and_Data.md) — Appendix 4: Science and Data

**Карточки секций с сайта (дословно):**
- [docsforAI/01_AI_Solutions.md](docsforAI/01_AI_Solutions.md)
- [docsforAI/02_AI_Hackathon_with_IoT.md](docsforAI/02_AI_Hackathon_with_IoT.md)
- [docsforAI/04_Hardware_Control.md](docsforAI/04_Hardware_Control.md)
- [docsforAI/05_Science_and_Data.md](docsforAI/05_Science_and_Data.md)

**Исходный PDF-документ:**
- [2027 Rules for Organizing and Conducting the International Competition \_INFOMATRIX-ASIA\_.pdf](2027%20Rules%20for%20Organizing%20and%20Conducting%20the%20International%20Competition%20_INFOMATRIX-ASIA_.pdf)

</details>

---

## Сравнение 4 выбранных секций

| Секция | Формат Финала | Документация на отбор | Видео | GitHub / GitLab | Особенности по ИИ и защите |
| --- | --- | --- | --- | --- | --- |
| [**01. AI Solutions**](docsforHumans/01_AI_Solutions_RU.md) | Презентация, код-ревью и стенд | PDF (EN, A4, 5–10 стр.) | YouTube, до 2 мин (живое приложение) | Опционально (публичный) | **ИИ-компонент обязателен** (без него 0 баллов). Защита 10 мин + код-ревью |
| [**02. AI Hackathon with IoT**](docsforHumans/02_AI_Hackathon_with_IoT_RU.md) | Очная разработка (хакатон) + защита | PDF (EN, A4, 5–10 стр., с CRUDL) | YouTube, до 2 мин (все 5 CRUDL) | Опционально (публичный) | **На отбор — СТРОГО БЕЗ ИИ!** ИИ добавляют на Финале. На защите обязательны все участники |
| [**04. Hardware Control**](docsforHumans/04_Hardware_Control_RU.md) | Презентация и стенд | PDF-отчет (EN, 5 разделов + журнал с датами) | YouTube (устройство в действии) | **Обязательно** (код, схемы, parts list, CAD/PCB/3D) | Главная функция — на «железе». Повтор прошлогоднего проекта запрещен. На Финал привезти бумажный отчет |
| [**05. Science & Data**](docsforHumans/05_Science_and_Data_RU.md) | Презентация и стенд | **MS Word** (`.doc`/`.docx`, EN, TNR 12 pt, A4) | YouTube (гипотеза, метод, результаты) | Excel/CSV датасет (рекомендуется) | Обязательна проверяемая гипотеза. Опровергнутая гипотеза оценивается полноценно. На Финал привезти бумажный отчет |

---

## Ключевые даты (время Астаны, UTC+5, до 23:59)

| Этап | Дата |
| --- | --- |
| Публикация правил и открытие регистрации | **01.12.2026** |
| Дедлайн регистрации и подачи работ (международные команды) | **15.01.2027** |
| Дедлайн регистрации и подачи работ (команды из Казахстана) | **31.01.2027** |
| Результаты Онлайн-отбора | **21.02.2027** |
| Финал в Астане (**Spectrum IS**) | **25.03.2027 – 27.03.2027** |

---

## Структура репозитория

```text
infomatrix_research/
├── README.md
├── 2027 Rules for Organizing and Conducting the International Competition _INFOMATRIX-ASIA_.pdf
├── docsforAI/                                  # Дословные тексты на английском (без правок)
│   ├── 00_General_Rules.md
│   ├── 01_AI_Solutions.md
│   ├── 02_AI_Hackathon_with_IoT.md
│   ├── 04_Hardware_Control.md
│   ├── 05_Science_and_Data.md
│   ├── Appendix_1_AI_Solutions.md
│   ├── Appendix_2_AI_Hackathon_with_IoT.md
│   ├── Appendix_3_Hardware_Control.md
│   └── Appendix_4_Science_and_Data.md
└── docsforHumans/                              # Понятные разборы на русском (для людей)
    ├── 00_General_Rules_RU.md
    ├── 01_AI_Solutions_RU.md
    ├── 02_AI_Hackathon_with_IoT_RU.md
    ├── 04_Hardware_Control_RU.md
    └── 05_Science_and_Data_RU.md
```

**Официальные каналы конкурса:** [www.infomatrix.asia](https://www.infomatrix.asia) · Telegram `@infomatrixasia` · `infomatrix@bil.edu.kz`
