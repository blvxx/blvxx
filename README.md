<!--
  blvxx / GitHub profile README
  Visual direction: dark terminal, muted lavender accent, clean engineering sections.
-->

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=wave&color=0:252431,50:51475B,100:9A879B&height=180&section=header&text=ARTEM%20KALININ&fontSize=42&fontColor=F4EFF7&fontAlignY=42&desc=APPLICATION%20SUPPORT%20%2F%20PYTHON%20%2F%20QA%20AUTOMATION&descSize=13&descAlignY=63&animation=fadeIn" width="100%" alt="Artem Kalinin — Application Support Engineer">

# Артём Калинин · `blvxx`

### Application Support Engineer · Technical Support L1/L2 · Help Desk / Service Desk

**Python · REST API · Incident Investigation · QA Automation**

Москва · Опыт по резюме: **2 года 3 месяца**

<br>

<a href="mailto:blvx8x@gmail.com">
  <img src="https://img.shields.io/badge/EMAIL-252431?style=for-the-badge&logo=gmail&logoColor=F4EFF7" alt="Email">
</a>
<a href="https://t.me/blvlxx">
  <img src="https://img.shields.io/badge/TELEGRAM-51475B?style=for-the-badge&logo=telegram&logoColor=FFFFFF" alt="Telegram">
</a>
<a href="https://blvxx.github.io/portfolio/">
  <img src="https://img.shields.io/badge/PORTFOLIO-77677D?style=for-the-badge&logo=githubpages&logoColor=FFFFFF" alt="Portfolio">
</a>

</div>

---

## / 10-second overview

Инженерная поддержка приложений и инфраструктуры: диагностика инцидентов, анализ логов, API и интеграций, SQL-проверки, документирование RCA и безопасное восстановление. Дополнительный практический фокус — Python-инструменты, автоматизация проверок и QA.

**Основная роль:** Application Support Engineer L2.  
**Смежные задачи:** Python automation, API troubleshooting, QA automation.

<div align="center">

| SUPPORT & OPERATIONS | API & INTEGRATIONS | ENGINEERING |
|:---:|:---:|:---:|
| L1 / L2 · Help Desk | REST · Postman · OpenAPI | Python · FastAPI |
| Incident triage · RCA | Webhooks · HTTP | pytest · Playwright |
| Windows · Linux · AD | SQL · PostgreSQL | Git · GitHub Actions |

</div>

## / Evidence in 60 seconds

Ниже — не список технологий, а точки входа в исходный код, тесты, сценарии диагностики и разборы инцидентов.

### 01. Application Support L2 Engineering Lab

**[Открыть лабораторию →](https://github.com/blvxx/application-support-labs/tree/main/application-support-l2-lab)**

- Python CLI для анализа JSONL-логов и корреляции событий по request-ID.
- Метрики p95 latency и HTTP 5xx rate.
- Read-only SQL для расследования состояния платежей и webhook-событий в PostgreSQL.
- Sample incident report, runbook, CI и **9 unit-тестов**.
- Синтетический инцидент; показатели из sample-логов не являются production SLO.

### 02. Help Desk & Service Desk Operations Lab

**[Открыть лабораторию →](https://github.com/blvxx/application-support-labs/tree/main/help-desk-operations-lab)**

- **8 тикет-кейсов**: учётные записи, доступы, VPN, сеть, DNS, приложения, печать и производительность.
- PowerShell-скрипт локальной read-only диагностики Windows.
- Ticket triage, приоритизация, escalation, шаблоны заметок и закрытия.
- Локальный интерактивный Ticket Simulator; сценарии учебные.

### 03. Linux Support Engineering Lab

**[Открыть лабораторию →](https://github.com/blvxx/application-support-labs/tree/main/support-engineering-lab)**

- **10 incident playbooks**: systemd, journalctl, disk/inodes, Nginx 502/504, DNS, TLS, OOM, PostgreSQL pool, permissions и port conflicts.
- Python CLI для log triage с severity, source line и следующим диагностическим шагом.
- Unit-тесты и GitHub Actions workflow.

### 04. Incident Investigation Lab

**[Открыть лабораторию →](https://github.com/blvxx/application-support-labs/tree/main/incident-lab)**

- Симуляция сбоя платёжных webhook-интеграций.
- Анализ логов, SQL reconciliation, поиск дубликатов и рассинхронизации статусов.
- Timeline, investigation findings, RCA, recovery и reconciliation runbooks.
- Все платежи, заказы и события — синтетические.

---

## / Engineering projects

### HookStorm — flagship open-source project

<a href="https://github.com/blvxx/HookStorm">
  <img src="https://img.shields.io/badge/HookStorm-Public%20Alpha%200.1.0a4-51475B?style=for-the-badge&logo=github&logoColor=white" alt="HookStorm public alpha 0.1.0a4">
</a>

**[Repository](https://github.com/blvxx/HookStorm) · [Releases](https://github.com/blvxx/HookStorm/releases) · [Issues](https://github.com/blvxx/HookStorm/issues)**

Open-source CLI для проверки надёжности webhook-интеграций: retries, duplicate delivery, out-of-order events, timeouts и signature validation.

<div align="center">

<a href="https://github.com/blvxx/HookStorm">
  <img src="https://img.shields.io/github/stars/blvxx/HookStorm?style=social" alt="Star HookStorm">
</a>
<a href="https://github.com/blvxx/HookStorm/issues/new/choose">
  <img src="https://img.shields.io/badge/TRY%20IT-Run%20the%20CLI-77677D?style=flat" alt="Try HookStorm">
</a>

</div>

Подробности установки и безопасного запуска — в README проекта. Это Alpha: совместимость и стабильность интерфейсов пока не гарантируются; используйте тестовые данные и непроизводственные окружения.

### QA Engineering Evidence

**[QA Engineering Labs →](https://github.com/blvxx/qa-engineering-labs)**

API automation, contract/negative checks, checkout regression, FinTech payment/ledger sandbox и DWH data-quality проверки. Внутри репозитория доступны тестовые сценарии и CI-конфигурации.

### Playwright QA Lab

**[E2E Automation →](https://github.com/blvxx/E2E-Automation)**

Playwright regression для браузерных приложений, плюс React/TypeScript Workboard с Vitest domain tests и Chromium E2E scenarios.

### Python Backend Projects

**[Python Backend Projects →](https://github.com/blvxx/python-backend-projects)**

FastAPI и Telegram-проекты с PostgreSQL, Redis, webhook processing, idempotency и transactional outbox. В README проектов отмечены границы demo и deploy scope.

### Analytics Projects

**[Data Analytics Projects & Dashboards →](https://github.com/blvxx/Data-Analytics-Projects-Dashboards)**

SQL, Python, pandas и DuckDB: аналитические кейсы, подготовка данных и dashboards.

---

## / Stack & tools

### Infrastructure and support

<p>
  <img src="https://img.shields.io/badge/Windows-252431?style=flat&logo=windows&logoColor=8FA9FF" alt="Windows">
  <img src="https://img.shields.io/badge/Linux-252431?style=flat&logo=linux&logoColor=F4EFF7" alt="Linux">
  <img src="https://img.shields.io/badge/Active%20Directory-252431?style=flat&logo=microsoft&logoColor=8FA9FF" alt="Active Directory">
  <img src="https://img.shields.io/badge/PowerShell-252431?style=flat&logo=powershell&logoColor=8FA9FF" alt="PowerShell">
  <img src="https://img.shields.io/badge/systemd%20%2F%20journalctl-252431?style=flat&logo=linux&logoColor=F4EFF7" alt="systemd and journalctl">
  <img src="https://img.shields.io/badge/Nginx-252431?style=flat&logo=nginx&logoColor=7FC7A5" alt="Nginx">
  <img src="https://img.shields.io/badge/DNS%20%2F%20TLS%20%2F%20TCP%2FIP-252431?style=flat&logo=cloudflare&logoColor=F4EFF7" alt="DNS TLS TCP IP">
  <img src="https://img.shields.io/badge/VPN-252431?style=flat&logo=wireguard&logoColor=F4EFF7" alt="VPN">
</p>

### API, development and quality

<p>
  <img src="https://img.shields.io/badge/Python-252431?style=flat&logo=python&logoColor=FFE873" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-252431?style=flat&logo=fastapi&logoColor=7FC7A5" alt="FastAPI">
  <img src="https://img.shields.io/badge/REST%20API-252431?style=flat&logo=fastapi&logoColor=F4EFF7" alt="REST API">
  <img src="https://img.shields.io/badge/Postman-252431?style=flat&logo=postman&logoColor=FF8A65" alt="Postman">
  <img src="https://img.shields.io/badge/OpenAPI-252431?style=flat&logo=swagger&logoColor=7FC7A5" alt="OpenAPI">
  <img src="https://img.shields.io/badge/Webhooks-252431?style=flat&logo=webhooks&logoColor=F4EFF7" alt="Webhooks">
  <img src="https://img.shields.io/badge/pytest-252431?style=flat&logo=pytest&logoColor=8FA9FF" alt="pytest">
  <img src="https://img.shields.io/badge/Playwright-252431?style=flat&logo=playwright&logoColor=7FC7A5" alt="Playwright">
  <img src="https://img.shields.io/badge/Bash-252431?style=flat&logo=gnubash&logoColor=F4EFF7" alt="Bash">
  <img src="https://img.shields.io/badge/Git-252431?style=flat&logo=git&logoColor=FF8A65" alt="Git">
  <img src="https://img.shields.io/badge/GitHub%20Actions-252431?style=flat&logo=githubactions&logoColor=8FA9FF" alt="GitHub Actions">
</p>

### Data and operations

<p>
  <img src="https://img.shields.io/badge/SQL-252431?style=flat&logo=postgresql&logoColor=8FA9FF" alt="SQL">
  <img src="https://img.shields.io/badge/PostgreSQL-252431?style=flat&logo=postgresql&logoColor=8FA9FF" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/SQLite-252431?style=flat&logo=sqlite&logoColor=8FA9FF" alt="SQLite">
  <img src="https://img.shields.io/badge/Redis-252431?style=flat&logo=redis&logoColor=FF8A65" alt="Redis">
  <img src="https://img.shields.io/badge/Jira-252431?style=flat&logo=jira&logoColor=8FA9FF" alt="Jira">
  <img src="https://img.shields.io/badge/Bitrix24-252431?style=flat&logo=bitrix24&logoColor=F4EFF7" alt="Bitrix24">
</p>

---

## / What I bring to a support team

- **Incident handling:** impact assessment, structured triage, evidence collection, escalation and recovery verification.
- **Application diagnostics:** HTTP status codes, API behavior, webhooks, logs, request correlation and dependency checks.
- **Data integrity checks:** SQL read-only investigation, reconciliation, duplicate detection and state mismatch analysis.
- **Operational documentation:** incident timeline, RCA, runbooks, ticket notes and clear handover.
- **Automation:** Python/Bash/PowerShell utilities, repeatable checks, tests and CI workflows.

## / Contact

<div align="center">

**Открыт к обсуждению задач и собеседованиям по Application Support L2, Python, API и QA automation.**

<a href="mailto:blvx8x@gmail.com">
  <img src="https://img.shields.io/badge/Написать%20на%20Email-51475B?style=for-the-badge&logo=gmail&logoColor=white" alt="Написать на Email">
</a>
<a href="https://t.me/blvlxx">
  <img src="https://img.shields.io/badge/Связаться%20в%20Telegram-252431?style=for-the-badge&logo=telegram&logoColor=white" alt="Связаться в Telegram">
</a>
<a href="https://blvxx.github.io/Web-Development-Services/">
  <img src="https://img.shields.io/badge/WEB%20DEVELOPMENT%20%26%20SMM-77677D?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Web Development and SMM services">
</a>

<br><br>

<a href="https://blvxx.github.io/portfolio/"><strong>Полное портфолио</strong></a>
&nbsp;·&nbsp;
<a href="https://github.com/blvxx?tab=repositories"><strong>Все репозитории</strong></a>

<img src="https://capsule-render.vercel.app/api?type=wave&color=0:9A879B,50:51475B,100:252431&height=100&section=footer" width="100%" alt="">

</div>

<!--
  Optional fields to complete when verified:
  [ЗАПОЛНИТЬ: ссылка на актуальное резюме, если оно будет опубликовано]
-->
