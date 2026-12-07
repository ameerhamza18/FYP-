# TrustLayer — 30-Day Complete Project Mastery & FYP Viva Defense Roadmap

> **Author / Student Focus:** Final Year Project Mastery Guide for **TrustLayer (Web + Mobile AI Cybersecurity Platform)**  
> **Codebase Audited:** Every non-binary source file across `backend/`, `services/`, `ml/`, `web/`, `apps/mobile/`, `tests/`, `security/`, `infrastructure/`, and `.github/`  
> **Goal:** Take you from *“AI helped me build this”* to *“I can explain, trace, debug, modify, demonstrate, and defend every single line and architectural decision independently in front of any external examiner.”*

---

## Table of Contents

- [0. Project Blueprint, Complete File Inventory & Honest Audit Notes](#0-project-blueprint-complete-file-inventory--honest-audit-notes)
  - [0.1 What TrustLayer Actually Is (In Plain English & Professional Terms)](#01-what-trustlayer-actually-is-in-plain-english--professional-terms)
  - [0.2 Complete Technology Stack Matrix (Verified From Source)](#02-complete-technology-stack-matrix-verified-from-source)
  - [0.3 Master Repository Map (Every Important File Accounted For)](#03-master-repository-map-every-important-file-accounted-for)
  - [0.4 Beginner-to-Pro Core Glossary](#04-beginner-to-pro-core-glossary)
  - [0.5 Critical Honesty Checklist (Real Code Truths Examiners Love Catching)](#05-critical-honesty-checklist-real-code-truths-examiners-love-catching)
  - [0.6 How to Study This 30-Day Plan (Daily 2-Hour Protocol)](#06-how-to-study-this-30-day-plan-daily-2-hour-protocol)
- [Week 1 (Days 1–6): Foundations, Backend API, Database & Security Core](#week-1-days-16-foundations-backend-api-database--security-core)
  - [Day 1: The Big Picture — Problem, Architecture & Tracing Your First Request](#day-1-the-big-picture--problem-architecture--tracing-your-first-request)
  - [Day 2: Python, FastAPI, Application Bootstrap, Middleware & Configuration](#day-2-python-fastapi-application-bootstrap-middleware--configuration)
  - [Day 3: Relational Databases, SQLAlchemy ORM & All 8 TrustLayer Models](#day-3-relational-databases-sqlalchemy-orm--all-8-trustlayer-models)
  - [Day 4: Schema Migrations with Alembic, Cascading Deletes & Data Retention](#day-4-schema-migrations-with-alembic-cascading-deletes--data-retention)
  - [Day 5: Authentication, Password Hashing, JWTs, RBAC & Account Lockout](#day-5-authentication-password-hashing-jwts-rbac--account-lockout)
  - [Day 6: Encryption at Rest, Chained HMAC Audit Logs, Validation & Rate Limiting](#day-6-encryption-at-rest-chained-hmac-audit-logs-validation--rate-limiting)
- [Week 2 (Days 7–13): AI/ML Pipeline, NLP, Threat Intelligence & Risk Fusion](#week-2-days-713-aiml-pipeline-nlp-threat-intelligence--risk-fusion)
  - [Day 7: NLP Preprocessing, Homoglyph Defense, Entity Extraction & PII Redaction](#day-7-nlp-preprocessing-homoglyph-defense-entity-extraction--pii-redaction)
  - [Day 8: Bilingual Dataset Generation, Template Design & TF-IDF Feature Engineering](#day-8-bilingual-dataset-generation-template-design--tf-idf-feature-engineering)
  - [Day 9: Calibrated ML Classification, Metrics & Defending the "100% Accuracy" Result](#day-9-calibrated-ml-classification-metrics--defending-the-100-accuracy-result)
  - [Day 10: 16-Rule Deterministic Engine & 8-Vector Social Engineering Taxonomy](#day-10-16-rule-deterministic-engine--8-vector-social-engineering-taxonomy)
  - [Day 11: Static URL Intelligence (SSRF-Safe) & Smishing Sender Reputation](#day-11-static-url-intelligence-ssrf-safe--smishing-sender-reputation)
  - [Day 12: Threat Intelligence IOCs, Campaign Correlation & Risk Score Fusion Math](#day-12-threat-intelligence-iocs-campaign-correlation--risk-score-fusion-math)
  - [Day 13: In-Memory Bilingual OCR, Decoupled LLM Explainer & Parallel Engine Orchestrator](#day-13-in-memory-bilingual-ocr-decoupled-llm-explainer--parallel-engine-orchestrator)
- [Week 3 (Days 14–19): REST/SSE APIs & Next.js Web + SOC Dashboard](#week-3-days-1419-restsse-apis--nextjs-web--soc-dashboard)
  - [Day 14: Analyze, Notification & SOC Admin Routers — SSE, Dynamic IOCs & CSV Exports](#day-14-analyze-notification--soc-admin-routers--sse-dynamic-iocs--csv-exports)
  - [Day 15: Next.js 16 App Router, TypeScript Types, Tailwind v4 & Security Headers](#day-15-nextjs-16-app-router-typescript-types-tailwind-v4--security-headers)
  - [Day 16: Web API Client, Auth Context, Sliding Refresh & Protected Routes](#day-16-web-api-client-auth-context-sliding-refresh--protected-routes)
  - [Day 17: Interactive Scanner Page, Forensic Result Reports & Notification Polling](#day-17-interactive-scanner-page-forensic-result-reports--notification-polling)
  - [Day 18: Enterprise SOC Dashboard — React Query, IOCs, Audit Verification & User Roster](#day-18-enterprise-soc-dashboard--react-query-iocs-audit-verification--user-roster)
  - [Day 19: Real-Time 3D WebGL Visualizations with Three.js & React Three Fiber](#day-19-real-time-3d-webgl-visualizations-with-threejs--react-three-fiber)
- [Week 4 (Days 20–25): Flutter Mobile App, Native Kotlin Android & Debugging](#week-4-days-2025-flutter-mobile-app-native-kotlin-android--debugging)
  - [Day 20: Flutter App Architecture, Navigation, Secure Token Storage & API Client](#day-20-flutter-app-architecture-navigation-secure-token-storage--api-client)
  - [Day 21: Offline Idempotent Queue, Mobile AI Hub, Result Screen & Profile Settings](#day-21-offline-idempotent-queue-mobile-ai-hub-result-screen--profile-settings)
  - [Day 22: Native Kotlin Interception — AndroidManifest, SMS Receiver & 18-App Notification Listener](#day-22-native-kotlin-interception--androidmanifest-sms-receiver--18-app-notification-listener)
  - [Day 23: Offline On-Device Heuristics, MethodChannel Bridge, Local Buffer & Threat Alerts](#day-23-offline-on-device-heuristics-methodchannel-bridge-local-buffer--threat-alerts)
  - [Day 24: Android Security Hardening, Custom 3D Flutter Painters & Mobile Tests](#day-24-android-security-hardening-custom-3d-flutter-painters--mobile-tests)
  - [Day 25: Full-Stack Debugging Mastery — Backend, DB, Web, Mobile & Android Logcat](#day-25-full-stack-debugging-mastery--backend-db-web-mobile--android-logcat)
- [Final Sprint (Days 26–30): Testing, Security, DevOps, UML/DFD & Viva Simulation](#final-sprint-days-2630-testing-security-devops-umldfd--viva-simulation)
  - [Day 26: Automated Testing — 15 Pytest Suites, Fixtures, Async Offloading & Compliance](#day-26-automated-testing--15-pytest-suites-fixtures-async-offloading--compliance)
  - [Day 27: Security Engineering — STRIDE Threat Model, OWASP API Top 10 & Self-Attack Suite](#day-27-security-engineering--stride-threat-model-owasp-api-top-10--self-attack-suite)
  - [Day 28: Production DevOps — Multi-Stage Docker, Compose, Backups, Terraform & CI/CD](#day-28-production-devops--multi-stage-docker-compose-backups-terraform--cicd)
  - [Day 29: System Design Artifacts — Architecture, DFD (Level 0 & 1), ERD & UML Diagrams](#day-29-system-design-artifacts--architecture-dfd-level-0--1-erd--uml-diagrams)
  - [Day 30: FYP Presentation Script, Live Demo Playbook & Viva Defense Mastery](#day-30-fyp-presentation-script-live-demo-playbook--viva-defense-mastery)
- [Complete Mock External Viva (115 Questions & TrustLayer Model Answers)](#complete-mock-external-viva-115-questions--trustlayer-model-answers)

---

## 0. Project Blueprint, Complete File Inventory & Honest Audit Notes

### 0.1 What TrustLayer Actually Is (In Plain English & Professional Terms)

**In Simple Everyday Language:**  
Imagine someone sends you a scary SMS saying *"Your HBL account will be blocked in 2 hours! Click http://verify-acct-alert.xyz and enter your OTP"* or a Roman Urdu WhatsApp message claiming you won a BISP/Raast prize. Traditional spam filters only throw it into a spam folder or say "Spam / Not Spam" without teaching you *why*. **TrustLayer** acts like a personal cybersecurity analyst in your pocket and browser:
1. You paste a message, type a suspicious link, upload a screenshot—or on Android, TrustLayer quietly watches incoming SMS and chat notifications offline on your phone.
2. Behind the scenes, **four independent detectives** examine the message simultaneously (a Machine Learning model, a 16-rule expert system + 8 psychological tactic detectors, a Threat & Sender Intelligence database, and a Static URL Inspector).
3. They combine their findings using a strict, auditable mathematical formula into a **0–100 Risk Score** (`LOW`, `MEDIUM`, `HIGH`, or `CRITICAL`).
4. Only *after* the verdict is mathematically locked in, an AI explainer (Google Gemini, or a built-in deterministic template if offline) translates the technical findings into clear, human-friendly advice—without ever seeing the raw personal message!
5. Meanwhile, Security Operations Center (**SOC**) administrators monitor attack trends, detect coordinated multi-user scam campaigns, manage live blocklists (IOCs), and audit tamper-evident security logs from a web dashboard.

**In Senior Software Engineering / Viva Terminology:**  
TrustLayer is a **multimodal, privacy-preserving, explainable threat-detection platform** spanning a **FastAPI/SQLAlchemy/PostgreSQL** backend, a **scikit-learn TF-IDF + Platt-calibrated Logistic Regression** NLP pipeline, a **Next.js 16 / React 19 / Three.js** web and SOC dashboard, and a **Flutter + Native Kotlin Android** client featuring an offline-first heuristic interception engine. Its defining architectural principle is **Decoupled Deterministic Scoring**: risk scores are produced solely by reproducible, parallelized non-LLM engines (`ThreadPoolExecutor`), while the LLM serves strictly as a post-verdict forensic narrator shielded by prompt-injection detection, zero-raw-text prompting, and strict output-contract validation.

---

### 0.2 Complete Technology Stack Matrix (Verified From Source)

| Layer | Technologies & Exact Versions (From Manifests) | Where Used |
|---|---|---|
| **Backend API** | Python 3.12, `fastapi==0.115.6`, `uvicorn[standard]==0.34.0`, `pydantic==2.10.4`, `email-validator==2.2.0`, `python-multipart==0.0.20`, `httpx==0.28.1` | `backend/app/`, `backend/requirements.txt` |
| **Database & ORM** | `sqlalchemy==2.0.36`, `alembic==1.19.1`, `psycopg2-binary==2.9.10`, SQLite 3 (dev), PostgreSQL 16 (prod) | `backend/app/database.py`, `models.py`, `alembic/` |
| **Caching & Multi-Worker Sync** | `redis==8.1.0` (optional, Redis 7 Alpine in Compose; graceful in-memory fallback) | `security/auth.py`, `security/rate_limit.py`, `docker-compose.yml` |
| **Security & Cryptography** | `PyJWT==2.10.1` (HS256), `bcrypt==4.2.1` (cost 12), `cryptography==49.0.0` (`MultiFernet` AES-128-CBC + HMAC-SHA256), `hmac`/`hashlib` (HMAC-SHA256 audit chain) | `backend/app/security/` |
| **Observability** | `sentry-sdk==2.71.0` (optional, `send_default_pii=False`), Python `logging`, `X-Request-ID` tracing | `backend/app/main.py` |
| **Machine Learning & NLP** | `scikit-learn==1.6.0` (`FeatureUnion`, `TfidfVectorizer`, `LogisticRegression`, `CalibratedClassifierCV`), `joblib==1.4.2`, Python `re` / `unicodedata` / `difflib` | `ml/`, `services/nlp/`, `services/threat_engine/`, `services/url_intelligence/` |
| **Vision OCR** | `pillow==11.1.0`, `pytesseract==0.3.13`, Tesseract OCR (`eng` + `urd` packs) | `services/vision/ocr.py`, `Dockerfile` |
| **LLM Explainer** | Google Gemini REST API (`gemini-1.5-flash` via `httpx`), deprecated OpenAI fallback (`gpt-4o-mini`), deterministic template fallback | `services/llm/explainer.py` |
| **Web Frontend** | Next.js `16.3.5`, React `19.2.8`, TypeScript `5`, Tailwind CSS `v4`, `@tanstack/react-query` `5.103.1`, `react-hook-form` `7.88.0`, `zod` `4.6.5`, `recharts` `3.10.1`, `sonner` `2.0.8` | `web/src/`, `web/package.json` |
| **Web 3D Graphics** | `three` `0.186.0`, `@react-three/fiber` `9.7.0`, `@react-three/drei` `10.7.8` (WebGL) | `web/src/components/3d/`, `analysis/RiskVortex.tsx` |
| **Mobile (Cross-Platform)** | Flutter / Dart `>=3.3.0 <4.0.0`, `http` `1.2.2`, `http_parser` `4.0.2`, `flutter_secure_storage` `9.2.2`, `shared_preferences` `2.3.3`, `image_picker` `1.1.2`, `google_fonts` `6.2.1` | `apps/mobile/lib/`, `apps/mobile/pubspec.yaml` |
| **Mobile (Native Android)** | Kotlin `1.9.22`, Android Gradle Plugin `8.2.2`, Java 17, `compileSdk 34`, `minSdk 26`, `targetSdk 34`, `androidx.core:core-ktx:1.12.0`, R8/ProGuard | `apps/mobile/android/` |
| **Testing** | `pytest==8.3.4` (15 files, 153 test funcs / 165 cases), `flutter_test` (5 files, 45 tests), live self-attack suite (`run_security_checks.py`, 9 checks) | `tests/`, `apps/mobile/test/`, `security/security-tests/` |
| **DevOps & IaC** | Docker (API + 3-stage Next.js standalone), Docker Compose (4 services, 2 networks), Terraform (`hashicorp/aws ~> 5.0`), GitHub Actions CI (4 jobs) | `infrastructure/`, `.github/workflows/ci.yml` |

---

### 0.3 Master Repository Map (Every Important File Accounted For)

```text
trustlayer/
├── backend/
│   ├── requirements.txt                # 19 pinned Python dependencies
│   ├── .env.example                    # Environment variable template (never commit .env!)
│   ├── alembic.ini                     # Alembic CLI & logging config
│   ├── alembic/
│   │   ├── env.py                      # Dynamic DB URL + SQLite batch mode
│   │   └── versions/
│   │       ├── b4d7525065b0_initial_schema.py
│   │       ├── 075035851dee_add_notification_model.py
│   │       ├── 525910f96c52_add_cascade_delete_to_foreign_keys.py
│   │       └── c8f91a23d4e5_add_hmac_audit_and_threat_iocs.py
│   └── app/
│       ├── __init__.py                 # Adds repo root to sys.path for services.*
│       ├── config.py                   # .env loader, frozen Settings, assert_production_ready()
│       ├── database.py                 # Engine, SQLite FK PRAGMA, Postgres pool, run_migrations()
│       ├── main.py                     # FastAPI app, lifespan, CORS/RateLimit/Headers, /health, /ready
│       ├── models.py                   # 8 ORM tables + before_insert HMAC audit hook
│       ├── schemas.py                  # All Pydantic request/response schemas & validators
│       ├── routers/
│       │   ├── auth.py                 # 7 endpoints: register, login, refresh, logout, me, password, delete
│       │   ├── analyze.py              # 6 endpoints: text, url, screenshot, history, detail, export-report
│       │   ├── notifications.py        # 5 endpoints: list, unread-count, read, read-all, delete
│       │   └── admin.py                # 18 SOC endpoints: stats, analyses, campaigns, iocs, audit, users, metrics, SSE, CSV, retention
│       ├── security/
│       │   ├── auth.py                 # bcrypt(12), HS256 JWT, JTI revocation, login lockout, RBAC deps
│       │   ├── crypto.py               # MultiFernet EncryptedText SQLAlchemy TypeDecorator + key rotation
│       │   ├── audit.py                # Chained HMAC-SHA256 ledger + PG advisory lock + chain verifier
│       │   ├── llm_guard.py            # 8 prompt-injection regexes, neutralizer, output contract validator
│       │   ├── rate_limit.py           # TokenBucketRateLimiter (Redis/memory), trusted proxy IP, middleware
│       │   └── validation.py           # Text sanitizer, CSV formula guard, PNG/JPEG/WebP magic-byte validator
│       ├── services/
│       │   ├── analysis_engine.py      # 4-engine ThreadPoolExecutor orchestrator + zero-storage persistence
│       │   └── retention.py            # Automated retention purge + cross-DB cascade user deletion
│       └── scripts/generate_key.py     # Generates cryptographic SECRET_KEY + FIELD_ENCRYPTION_KEY
├── services/                           # Modular domain engines (shared by API & ML)
│   ├── nlp/
│   │   ├── preprocessing.py            # NFKC + 35-char homoglyph fold, entity regexes, PII redaction
│   │   ├── classifier.py               # ScamClassifier singleton loading ml/models/scam_model.joblib
│   │   └── se_techniques.py            # 8 psychological manipulation categories & intensity scoring
│   ├── threat_engine/
│   │   ├── rule_engine.py              # 16 compiled rules (English + Roman Urdu) + synergy boosts
│   │   ├── risk_scoring.py             # 0-100 weighted fusion + dynamic weight renorm + escalation floors
│   │   ├── sender_intel.py             # Smishing sender scoring (34 brands, difflib typosquatting, masking)
│   │   ├── threat_intel.py             # Offline/dynamic IOC matching (11 domains, 12 keywords + SOC DB)
│   │   └── campaign_detector.py        # Tier-1 IOC SHA-256 & Tier-2 template skeleton SHA-256 + webhooks
│   ├── url_intelligence/analyzer.py    # 13 static URL heuristics (SSRF-safe, Levenshtein typosquatting)
│   ├── vision/ocr.py                   # In-memory Pillow grayscale + Tesseract eng+urd OCR
│   └── llm/explainer.py                # Gemini/OpenAI/template post-verdict narrator (no raw text sent)
├── ml/
│   ├── data/                           # dataset.csv (6000), train_split.csv (4800), test_split.csv (1200), real_sms_spam.tsv (5572)
│   ├── training/
│   │   ├── templates.py                # 69 bilingual templates (49 scam, 20 ham) across 11 categories
│   │   ├── generate_dataset.py         # Synthetic generator + optional UCI loader (include_real=False)
│   │   └── train_model.py              # FeatureUnion (word+char TF-IDF) + Calibrated LogisticRegression
│   ├── evaluation/
│   │   ├── evaluate.py                 # Held-out test evaluation (precision/recall/F1/AUC/OTP-FPR/latency)
│   │   └── reports/evaluation_report.json
│   └── models/scam_model.joblib        # Serialized 10,135-feature calibrated pipeline
├── web/                                # Next.js 16 + React 19 + Tailwind v4 + Three.js
│   ├── next.config.ts                  # Standalone output + 8 security headers (no CSP by design)
│   └── src/
│       ├── app/                        # layout, providers, globals.css, /, /login, /analyze, /dashboard, /privacy
│       ├── lib/                        # api.ts, auth.tsx, types.ts, presentation.ts
│       └── components/                 # Navbar, Hero, Features, HowItWorks, SecurityBand, Footer, NotificationTray,
│                                       # PasswordChangeModal, ThemeToggle, ui, 3d/*, analysis/*, dashboard/*
├── apps/mobile/                        # Flutter + Native Kotlin Android
│   ├── pubspec.yaml                    # Flutter deps (http, flutter_secure_storage, image_picker, google_fonts)
│   ├── android/app/
│   │   ├── build.gradle                # compileSdk 34, minSdk 26, R8 minify, release signing
│   │   ├── proguard-rules.pro          # Keep rules for Flutter, security-crypto, native interceptors
│   │   └── src/main/
│   │       ├── AndroidManifest.xml     # Permissions (NO READ_SMS!), share targets, receivers/services
│   │       ├── res/xml/                # network_security_config.xml, data_extraction_rules.xml
│   │       └── kotlin/com/trustlayer/app/
│   │           ├── MainActivity.kt     # MethodChannel wiring + text/image share & notification tap intents
│   │           ├── SmsInterceptor.kt   # BroadcastReceiver (BROADCAST_SMS) + offline pre-filter
│   │           ├── NotificationInterceptorService.kt  # 18 monitored apps + 60s dedupe + Quiet Mode cancel
│   │           ├── ThreatHeuristics.kt # 10 content rules + 3 half-weight sender rules (zero network)
│   │           ├── InterceptionBridge.kt # Bidirectional MethodChannel ("com.trustlayer.app/interception")
│   │           ├── InterceptionStore.kt  # SharedPreferences 50-item FIFO ring buffer + quiet_mode
│   │           └── ThreatAlerts.kt     # High-priority Android notification channel + PendingIntent
│   ├── lib/
│   │   ├── main.dart                   # Theme, SplashScreen, global 401 navigator, resume session refresh
│   │   ├── models/analysis_result.dart # AnalysisResult, Indicator, SETechnique JSON models
│   │   ├── services/                   # api_client.dart, token_store.dart, analysis_queue.dart, protection_service.dart
│   │   ├── screens/                    # onboarding, login, home (5-tab hub), result, history_profile
│   │   └── widgets/                    # cyber_shield_3d, defense_shield_3d, protection_card, scanning_overlay
│   ├── test/                           # 5 Dart VM test suites (45 tests)
│   └── tool/                           # bootstrap_android.ps1, generate_icons.py
├── tests/                              # 15 pytest files (conftest.py + 14 modules, 153 funcs / 165 cases)
├── security/                           # security-policy.md, threat-model.md (STRIDE T1-T14), run_security_checks.py
├── infrastructure/
│   ├── docker/                         # Dockerfile, Dockerfile.web, docker-compose.yml, backup_db.py, .env.example
│   └── terraform/main.tf               # AWS EC2 t3.medium + encrypted gp3 EBS + SG
├── .github/workflows/ci.yml            # 4 parallel CI jobs (backend+self-attack, web, docker, flutter+APK)
└── demo_live.py                        # End-to-end 9-step live API walkthrough script
```

---

### 0.4 Beginner-to-Pro Core Glossary

| Everyday Analogy | Professional Term | How TrustLayer Uses It |
|---|---|---|
| A waiter carrying orders between your table and the kitchen | **REST API** (FastAPI) | Web and Mobile send HTTP JSON requests to `backend/app/routers/*.py` and receive structured verdicts. |
| A museum wristband stamped with an unforgeable wax seal that expires after 1 hour | **JWT** (`HS256` JSON Web Token) | Issued at `/api/auth/login` with `sub`, `email`, `role`, `exp` (60m), and unique `jti` for revocation. |
| Mixing a password with random salt and running it through a deliberately slow shredder 4,096 times | **bcrypt (cost 12)** | `hash_password()` in `security/auth.py`; makes offline cracking infeasible even if the DB leaks. |
| A locked filing cabinet where only the manager has the master key | **Field-Level Encryption at Rest (`MultiFernet`)** | `EncryptedText` in `security/crypto.py` encrypts `content_snippet`, `explanation`, `recommendation`, `detail`, `evidence`, `sample_snippet` with `enc:v1:`. |
| A numbered ledger book where each page prints a cryptographic fingerprint of the previous page | **Chained HMAC-SHA256 Audit Log** | `AuditLog` + `verify_audit_chain()` detect if even 1 character of historical audit logs is tampered with in SQL. |
| A translator that turns Python objects into database rows automatically | **ORM (SQLAlchemy 2.0)** | Maps 8 Python classes in `models.py` to SQLite (dev) or PostgreSQL (prod) tables, preventing SQL injection via parameterized queries. |
| Version control (like Git) for your database tables | **Database Migrations (Alembic)** | 4 versioned scripts in `backend/alembic/versions/` safely upgrade/downgrade schema without losing user data. |
| Checking ID at the VIP door AND checking the name on your locker | **RBAC & BOLA Defense** | `require_admin` checks role (VIP door); `analysis.user_id != user.id` stops users reading other users' scans (locker check). |
| Reading a letter through glass without ever clicking links or calling numbers inside it | **Static URL Analysis (SSRF-Safe)** | `services/url_intelligence/analyzer.py` inspects lexical features only—never opens sockets to attacker URLs. |
| Converting words and letter-chunks into numbers that measure how unique/scammy they are | **TF-IDF (Word + Char N-Grams)** | `FeatureUnion` of 1–2 word n-grams and 3–5 character n-grams (`char_wb`) feeding calibrated Logistic Regression. |
| A walkie-talkie bridge between Flutter's UI code and Android's native OS code | **Flutter `MethodChannel`** | `"com.trustlayer.app/interception"` connects Kotlin SMS/Notification interceptors to Dart's `ProtectionService`. |
| Shipping your app inside a sealed cargo container with its exact Python, Tesseract, and libraries | **Docker & Docker Compose** | Packages `api`, `web`, `postgres:16-alpine`, and `redis:7-alpine` into reproducible containers. |

---

### 0.5 Critical Honesty Checklist (Real Code Truths Examiners Love Catching)

Never claim something the code doesn't do! Memorizing these **8 honest engineering truths** will turn potential traps into impressive signs of true authorship:

1. **Why ML evaluation metrics are `1.000` (100% accuracy):** `ml/data/real_sms_spam.tsv` (5,572 UCI messages) exists in the repo and `load_real_sms()` is implemented, **but** `generate_dataset.py` defaults to `include_real=False`. Therefore, the 6,000-row `dataset.csv` is 100% synthetic from 69 templates (4,400 scam / 1,600 ham). Although exact-string deduplication prevents identical texts across the 80/20 split, train and test share the same 69 underlying template structures with different slot values—explaining the `1.0` F1 score. *Defense:* Acknowledge this openly, explain why synthetic templates were required for Pakistani Roman Urdu/Raast/BISP scams where no labeled open dataset exists, explain why `CalibratedClassifierCV` + the 35% Rule Engine + 20% Threat Intel prevent blind reliance on ML, and propose cross-template & real-world collected evaluation as future work.
2. **External Threat Intel APIs:** TrustLayer makes **zero calls** to VirusTotal, AbuseIPDB, PhishTank, or Google Safe Browsing. `threat_intel.py` is an offline curated IOC engine + live SOC database table (`threat_iocs`) synced every 5 seconds across workers. *Defense:* Intentional privacy, zero-cost, low-latency (`<50ms`), and SSRF-safe design; structured cleanly so external feeds can be pushed via `POST /api/admin/iocs/sync`.
3. **Campaign Detector Algorithm:** The docstring mentions *"SimHash/skeleton SHA-256"*, but the actual implementation uses **deterministic 2-tier SHA-256** (Tier 1: sorted IOCs; Tier 2: cue-gated normalized template skeleton with digits replaced by `#`), NOT SimHash/MinHash, and counts cumulatively without a sliding time window.
4. **Web JWT Storage (`localStorage`) & Omitted CSP:** The Next.js frontend stores the JWT in `localStorage` (`trustlayer.token`) rather than `HttpOnly` cookies, and `next.config.ts` intentionally omits `Content-Security-Policy` because `layout.tsx` uses a tiny inline `<script>` for flicker-free dark-mode hydration. *Defense:* Explain the exact architectural trade-off (cross-origin decoupled FastAPI + Flutter + Next.js Bearer auth; moving to BFF `HttpOnly; SameSite=Lax` cookies + nonce-based CSP is the next hardening step).
5. **Unused Web Components:** `ThreatFeed.tsx`, `ThreatCloud.tsx`, `MobileThreatCloud.tsx`, and `RiskGauge.tsx` exist in `web/src/components/` from earlier UI iterations; the current pages use `ResultReport.tsx` + `RiskVortex.tsx` + `dashboard/page.tsx`'s inline Threat Performance table + `VectorNodesMap3D.tsx`.
6. **`ZERO_STORAGE_MODE` Default Difference:** `backend/app/config.py` defaults `ZERO_STORAGE_MODE=True` (storing `[REDACTED sha256:... words:...]` hashes), whereas `infrastructure/docker/docker-compose.yml` explicitly sets `ZERO_STORAGE_MODE=false` (storing PII-redacted 300-char snippets encrypted at rest so SOC analysts can inspect sanitized previews in the demo). Both modes encrypt stored text with `MultiFernet`.
7. **Mobile Preference Switches:** In `history_profile_screen.dart`, **Quiet Mode** is wired end-to-end to Kotlin `InterceptionStore` (cancelling scam notifications from the Android shade), whereas **Real-time Alerts** and **Regional Protection** currently persist only in Flutter `SharedPreferences` as UI preference placeholders.
8. **Doc-vs-Code Evolution:** Older markdown files (`README.md`, `docs/api/api.md`, `apps/mobile/PROTECTION.md`, `PROJECT_OVERVIEW.txt`) lag slightly behind the final code (for example, `api.md` documents 14 routes while the backend implements 38; `PROTECTION.md` says `image/*` sharing isn't implemented and `minSdk 21`, whereas the code DOES implement `image/*` sharing and sets `minSdk 26`). Always trust the **source code** as ground truth!

---

### 0.6 How to Study This 30-Day Plan (Daily 2-Hour Protocol)

Every day follows the exact same battle-tested loop:
- **00:00 – 00:30 (Concept & Mental Model):** Read the day's beginner explanation, then the professional architecture notes.
- **00:30 – 01:15 (Active Code Walkthrough):** Open the exact files listed in your IDE. Read every function mentioned. Add a temporary comment or trace a variable with a debugger/print to prove you understand it.
- **01:15 – 01:40 (Hands-On Practical Task):** Run the exact command, API request, SQL query, or deliberate bug-break exercise.
- **01:40 – 02:00 (Out-Loud Viva Rehearsal):** Cover the model answers and answer all daily viva/scenario questions **out loud without looking at notes**. If you stumble, re-read the exact code block until you can explain it smoothly.

---

# Week 1 (Days 1–6): Foundations, Backend API, Database & Security Core

---

## Day 1: The Big Picture — Problem, Architecture & Tracing Your First Request

### Learning Objectives
- Articulate the real-world cybersecurity problem TrustLayer solves (and why binary "Spam / Not Spam" fails).
- Identify all 5 major tiers of TrustLayer (Flutter/Kotlin Mobile, Next.js Web, FastAPI Backend, AI/Threat Services, PostgreSQL/Redis) and how they talk to each other.
- Run the backend and web app locally and trace a single scam SMS from HTTP request to stored database verdict.

### Simple Explanation First → Professional Terminology
**Beginner Level:**  
Think of TrustLayer as a hospital emergency room for suspicious messages. A patient (a text message, URL, or screenshot) arrives at the **front desk** (FastAPI router). The nurse checks their ID card (JWT Authentication) and makes sure the lobby isn't being flooded (Rate Limiter). Then four specialists examine the patient *at the exact same time*: a Pattern Doctor (Machine Learning), a Checklist Doctor (16 Expert Rules + 8 Psychology Detectors), a Wanted-Poster Detective (Threat & Sender Intel), and a Link Inspector (Static URL Analyzer). A Chief Surgeon (`risk_scoring.py`) combines their scores into one final 0–100 diagnosis. Finally, a Communications Specialist (Gemini LLM or offline Template) writes a clear explanation for the patient.

**Professional Level:**  
TrustLayer implements a **decoupled client-server, layered-service architecture**. Clients (`web/` Next.js SPA/SSR and `apps/mobile/` Flutter + native Android) communicate over HTTPS/JSON REST APIs (plus Server-Sent Events for live SOC threat streaming) with a stateless FastAPI ASGI backend (`backend/app/`). The backend orchestrates modular domain services (`services/nlp`, `services/threat_engine`, `services/url_intelligence`, `services/vision`, `services/llm`), persists encrypted/redacted forensic metadata in SQLAlchemy-managed SQLite/PostgreSQL, and shares multi-worker security state (JWT revocation, lockouts, rate limits) via Redis.

### Code Walkthrough
1. Open `README.md` and `docs/architecture/architecture.md` to see the original architectural vision.
2. Compare against the **actual entrypoints** of each subsystem:
   - **Backend entrypoint:** `backend/app/main.py` — mounts 4 routers (`auth`, `analyze`, `admin`, `notifications`), registers `RateLimitMiddleware`, `CORSMiddleware`, and security-header middleware, and exposes `/health` and `/ready`.
   - **Core orchestrator:** `backend/app/services/analysis_engine.py` (`analyze_content()`, lines 208–408) — the central brain that calls preprocessing, spawns 4 parallel threads via `_ENGINE_POOL`, fuses scores, calls the explainer, persists to DB, and correlates campaigns.
   - **Web entrypoint:** `web/src/app/layout.tsx` → `web/src/app/providers.tsx` → `web/src/app/analyze/page.tsx` & `dashboard/page.tsx`.
   - **Mobile entrypoint:** `apps/mobile/lib/main.dart` (`TrustLayerApp` → `SplashScreen` → `HomeScreen`) + native Android `apps/mobile/android/app/src/main/kotlin/com/trustlayer/app/MainActivity.kt`.
3. Open `demo_live.py` (lines 1–118) — read it top to bottom. It executes a complete 9-step journey: `/health` → register/login → scam SMS → scam URL → clean message → prompt injection → history → RBAC rejection (`403`) → admin SOC stats & audit logs.

### Practical Hands-On Tasks
1. **Start the Backend Locally:**
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer\backend
   uvicorn app.main:app --reload --port 8000
   ```
2. **Probe Health & OpenAPI Docs:** Open `http://127.0.0.1:8000/health`, `http://127.0.0.1:8000/ready`, and `http://127.0.0.1:8000/docs` in your browser. Verify `ml_model` says `"loaded"`.
3. **Run the Live Demo Script:** In a second terminal:
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer
   python demo_live.py http://127.0.0.1:8000
   ```
4. **Draw on Paper (Without Looking):** Draw the 5 tiers and trace arrows showing the exact path of `POST /api/analyze/text`.

### Study Resources
- **Official Docs:** [FastAPI First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/) | [MDN HTTP Overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)
- **YouTube Search Queries:** `"System Design client server REST API architecture for beginners"` (ByteByteGo or freeCodeCamp)

### Day 1 Viva & Technical Questions (With TrustLayer Model Answers)
1. **[Viva] What gap does TrustLayer fill compared to standard spam filters?**  
   *Model Answer:* Standard carrier/email spam filters output opaque binary verdicts ("Spam / Not Spam") and rarely handle bilingual Roman Urdu/Pakistani payment scams (Raast, JazzCash, EasyPaisa, BISP). TrustLayer outputs a calibrated 0–100 score (`LOW`/`MEDIUM`/`HIGH`/`CRITICAL`), identifies which of 8 psychological social-engineering tactics are being used, explains *why* in plain language, and protects users proactively on Android across SMS and 18 messaging apps.
2. **[Architectural] Why did you separate `services/` at the repository root from `backend/app/`?**  
   *Model Answer:* Placing domain engines (`nlp`, `threat_engine`, `url_intelligence`, `vision`, `llm`) in `services/` decouples pure detection logic from FastAPI HTTP transport and SQLAlchemy persistence. This allows the ML training/evaluation scripts (`ml/training/train_model.py`, `ml/evaluation/evaluate.py`) and unit tests (`tests/test_threat_engine.py`, `tests/test_url_analyzer.py`) to import and benchmark detection services directly without booting FastAPI or a database. `backend/app/__init__.py` and `main.py` insert `_REPO_ROOT` onto `sys.path` so both `app.*` and `services.*` import cleanly from any working directory.
3. **[Scenario] What happens if a user submits a message when the Gemini LLM API is down or no API key is configured?**  
   *Model Answer:* Scoring is completely unaffected because the LLM is decoupled from risk scoring. In `services/llm/explainer.py`, `generate_explanation()` catches any timeout (`2.0s` default) or missing key and seamlessly falls back to `template_explanation()`, returning a deterministic 3-section explanation (`Summary`, `Why this is risky`, `What you should do`) marked with `explanation_source="template"`.

---

## Day 2: Python, FastAPI, Application Bootstrap, Middleware & Configuration

### Learning Objectives
- Understand how FastAPI handles requests, ASGI lifecycle (`lifespan`), and middleware execution order.
- Master `backend/app/config.py`: `.env` precedence, frozen `Settings`, secret redaction, and fail-fast production checks.
- Explain why `CORSMiddleware` is registered *after* `RateLimitMiddleware` (LIFO order) and how `/health` differs from `/ready`.

### Simple Explanation First → Professional Terminology
**Beginner Level:**  
Before opening a restaurant, the manager checks that the gas is connected, the safe is locked, and the kitchen staff are present. That is FastAPI's `lifespan` function. Every customer request passes through **security checkpoints (middleware)** wrapped around the restaurant like onion layers: first an outer wrapper stamps a tracking number (`X-Request-ID`) and adds security labels, next a CORS bouncer checks which website the browser came from, and inside that a Rate Limit bouncer stops anyone asking too fast.

**Professional Level:**  
`backend/app/main.py` instantiates an ASGI `FastAPI` application with an `@asynccontextmanager` `lifespan` hook (replacing deprecated `@app.on_event`). Starlette executes middleware in **LIFO (Last-In, First-Out)** order for incoming requests: the *last* middleware added runs *outermost*. Configuration uses a frozen `@dataclass(frozen=True)` cached via `@lru_cache(maxsize=1)` (`get_settings()`) and validates 10 strict production invariants at startup via `assert_production_ready()`.

### Code Walkthrough
1. **`backend/app/config.py` (Lines 15–367):**
   - **Multi-path `.env` loading (`resolve_dotenv_files`, `_load_dotenv`, L36–82):** Searches in priority order: `ENV_FILE`/`DOTENV_PATH` → `backend/.env` → `<repo_root>/.env` → `cwd/.env`. Uses `os.environ.setdefault()` so container/OS env vars always override `.env` files.
   - **Secret masking (`__repr__`, `to_safe_dict`, L250–290):** Every secret field (`secret_key`, `admin_password`, `gemini_api_key`, `openai_api_key`, `field_encryption_key`, `field_encryption_key_old`) uses `repr=False` and custom `__repr__` replaces them with `"***"` so accidental logging never leaks credentials.
   - **Fail-Fast Production Guard (`assert_production_ready`, L293–367):** When `APP_ENV=production`, startup **aborts with `RuntimeError`** unless ALL 10 checks pass:
     1. Explicit `SECRET_KEY` ≥ 32 chars and not in `_INSECURE_SECRET_KEYS`
     2. Explicit `ADMIN_PASSWORD` ≥ 12 chars and not in `_INSECURE_ADMIN_PASSWORDS`
     3. `DATABASE_URL` does NOT start with `"sqlite"`
     4. `"*"` is NOT in `CORS_ORIGINS`
     5. `DEBUG` is `False`
     6. `RATE_LIMIT_ENABLED` is `True`
     7. `FIELD_ENCRYPTION_KEY` is present and valid Fernet key material
     8. `RETENTION_ANALYSIS_DAYS > 0` and `RETENTION_AUDIT_DAYS > 0`
     9. `CAMPAIGN_WEBHOOK_URL` (if set) starts with `"https://"`
     10. `SENTRY_DSN` (if set) starts with `"https://"`
2. **`backend/app/main.py` (Lines 1–242):**
   - **Lifespan startup (L95–110):** Runs `assert_production_ready(settings)` → `init_sentry(settings)` (`send_default_pii=False`) → `init_db()` → `_bootstrap_admin()` → `_sync_custom_iocs()` → spawns `asyncio.create_task(_periodic_retention_worker())` (runs every 24h via `run_in_threadpool`). On shutdown, cancels and cleanly awaits `retention_task`.
   - **Production OpenAPI Lockout (L117–118):** `docs_url=None if settings.is_production else "/docs"` and `redoc_url=None if settings.is_production else "/redoc"` hides Swagger UI in production to reduce API reconnaissance surface.
   - **Middleware Stack (L123–165):**
     - `app.add_middleware(RateLimitMiddleware)` added first (inner).
     - `app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True, ...)` added second (wraps `RateLimitMiddleware` so browsers still receive CORS headers on `429 Too Many Requests` instead of opaque network errors!).
     - `@app.middleware("http") request_id_and_security_headers` added third (outermost!): echoes or generates UUID `X-Request-ID`, catches unhandled exceptions in production (returning generic 500 + `request_id` without leaking stack traces), and injects `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, `Cross-Origin-Opener-Policy: same-origin`, `Content-Security-Policy`, and production-only `Strict-Transport-Security: max-age=31536000; includeSubDomains`.
   - **Kubernetes/Docker Probes (L206–233):**
     - `GET /health` (**Liveness**): lightweight check confirming the process is alive and reporting `ml_model: "loaded" | "rules-only"` without hitting the DB.
     - `GET /ready` (**Readiness**): executes `SELECT 1` against the database; returns `503 Service Unavailable` if PostgreSQL/SQLite is unreachable (used by Docker Compose's `api` healthcheck!).

### Practical Hands-On Tasks
1. **Inspect Safe Settings Output:**
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer\backend
   python -c "from app.config import get_settings; s = get_settings(); print(repr(s)); print(s.to_safe_dict())"
   ```
   Verify that NO secret values print!
2. **Trigger the Production Fail-Fast Guard Deliberately:**
   ```powershell
   $env:APP_ENV="production"; python -c "from app.config import Settings, assert_production_ready; assert_production_ready(Settings())"
   ```
   Read every error listed in the `RuntimeError`.
3. **Inspect Live Security Headers:** With `uvicorn` running on port 8000, run:
   ```powershell
   Invoke-WebRequest http://127.0.0.1:8000/health | Select-Object -ExpandProperty Headers
   ```
   Confirm `X-Request-ID`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`.

### Study Resources
- **Official Docs:** [FastAPI Lifespan Events](https://fastapi.tiangolo.com/advanced/events/) | [FastAPI Middleware & CORS](https://fastapi.tiangolo.com/tutorial/cors/) | [OWASP Secure Headers Project](https://owasp.org/www-project-secure-headers/)
- **YouTube Search Queries:** `"FastAPI full course lifespan middleware dependency injection"` (ArjanCodes or freeCodeCamp)

### Day 2 Viva & Technical Questions (With TrustLayer Model Answers)
1. **[Technical] Why does `main.py` register `RateLimitMiddleware` BEFORE `CORSMiddleware`?**  
   *Model Answer:* Starlette wraps middleware in LIFO order—the last middleware added executes first on requests and last on responses. If `RateLimitMiddleware` ran outside `CORSMiddleware`, a `429 Too Many Requests` early return would bypass `CORSMiddleware`, omitting `Access-Control-Allow-Origin`. Browsers would then hide the `429` behind a generic CORS error instead of letting the Next.js UI tell the user they are rate-limited.
2. **[Viva] What is the difference between `/health` and `/ready` in TrustLayer?**  
   *Model Answer:* `/health` is a **liveness probe**—it checks that the Python process is responsive and reports whether `scam_model.joblib` is loaded (`loaded` vs `rules-only`), without touching the database. `/ready` is a **readiness probe**—it executes `SELECT 1` on a fresh `SessionLocal()` and returns HTTP `503` if the database is down. Docker Compose waits on `/ready` (`service_healthy`) before starting the Next.js `web` container.
3. **[Tough Examiner] Why did you use `@lru_cache(maxsize=1)` on `get_settings()` and make `Settings` a `frozen=True` dataclass?**  
   *Model Answer:* Parsing `.env` files and reading `os.environ` on every HTTP request is wasteful. `@lru_cache` computes `Settings` once per worker process, while `frozen=True` makes configuration immutable at runtime so no request handler can accidentally mutate security flags like `rate_limit_enabled` or `is_production`. In unit tests (`test_phase2_security_config.py`), `get_settings.cache_clear()` cleanly resets it between test cases.

---

## Day 3: Relational Databases, SQLAlchemy ORM & All 8 TrustLayer Models

### Learning Objectives
- Understand how TrustLayer supports **both** SQLite (zero-setup local dev) and PostgreSQL 16 (production concurrency) through one SQLAlchemy codebase.
- Memorize all **8 database tables**, their primary/foreign keys, composite indexes, unique constraints, and cascade behaviors.
- Understand why `AuditLog` intentionally has **no foreign key** to `users` and how SQLAlchemy `lazy="joined"` avoids N+1 queries on analysis details.

### Simple Explanation First → Professional Terminology
**Beginner Level:**  
Think of a database as a set of 8 linked Excel spreadsheets: `users` (who has an account), `analyses` (every message/URL/screenshot scanned), `indicators` (red flags found in a scan), `se_findings` (psychological tricks found in a scan), `campaigns` (groupings of identical scams hitting multiple users), `audit_logs` (tamper-proof security camera footage of every login/action), `notifications` (bell-icon alerts), and `threat_iocs` (admin-managed blocklists). Instead of writing fragile SQL strings by hand, **SQLAlchemy ORM** lets us work with normal Python objects (`User`, `Analysis`), and automatically converts them into safe parameterized SQL.

**Professional Level:**  
`backend/app/database.py` configures a SQLAlchemy 2.0 `Engine` with dialect-aware pooling (`check_same_thread=False` + `PRAGMA foreign_keys=ON` listener for SQLite; `pool_size=10`, `max_overflow=20`, `pool_recycle=3600`, `pool_pre_ping=True` for PostgreSQL). `backend/app/models.py` declares 8 normalized ORM tables using `EncryptedText` custom column types for at-rest field encryption, composite indexes tuned for SOC/history queries, idempotency unique constraints, and an ORM `before_insert` event listener guaranteeing cryptographic audit-chain integrity.

### Code Walkthrough
1. **`backend/app/database.py` (Lines 1–45):**
   - `pool_pre_ping=True` tests idle connections before checkout, preventing `"server closed the connection unexpectedly"` errors after PostgreSQL restarts.
   - `@event.listens_for(engine, "connect")` executes `PRAGMA foreign_keys=ON` for SQLite—because SQLite disables foreign-key enforcement (`ON DELETE CASCADE`) by default unless enabled per connection!
   - `get_db()` is a FastAPI dependency generator (`yield db` inside `try/finally: db.close()`) guaranteeing every request gets its own scoped session and never leaks connections.
2. **`backend/app/models.py` (Lines 35–250) — Complete 8-Table Reference:**
   - **`users` (`User`):** `id` (PK), `email` (unique, indexed), `password_hash` (bcrypt), `role` (`user | admin`), `is_active` (bool), `created_at`, `last_login_at`. One-to-many with `analyses` and `notifications` (`cascade="all, delete-orphan"`, `passive_deletes=True`).
   - **`analyses` (`Analysis`):** `id` (PK), `user_id` (FK → `users.id` `ON DELETE CASCADE`), `input_type` (`text|url|screenshot`), `content_hash` (SHA-256), `content_snippet` (`EncryptedText`), `client_request_id` (nullable, idempotency key), `risk_score` (0–100 int), `risk_level` (`LOW|MEDIUM|HIGH|CRITICAL`), `threat_type`, `ml_score`/`rule_score`/`intel_score`/`url_score` (floats), `recommendation` (`EncryptedText`), `explanation` (`EncryptedText`), `explanation_source` (`template|llm`), `engine_breakdown` (`JSON`), `campaign_signature`, `campaign_flagged`, `latency_ms`, `created_at`.
     - **Unique Constraint:** `uq_analysis_user_request (user_id, client_request_id)` — enforces mobile/web offline-retry idempotency!
     - **Composite Indexes:** `ix_analyses_user_created (user_id, created_at)` (fast user history), `ix_analyses_risk_created (risk_level, created_at)` (fast SOC high-risk filtering), `ix_analyses_campaign_user (campaign_signature, user_id)` (fast distinct-user campaign counting!).
     - **Eager Loading:** `indicators` and `se_techniques` use `lazy="joined"` so fetching one `Analysis` loads its children via SQL `LEFT OUTER JOIN` in a single query.
   - **`indicators` (`Indicator`):** `id`, `analysis_id` (FK `CASCADE`), `category`, `severity`, `title`, `detail` (`EncryptedText`).
   - **`se_findings` (`SEFinding`):** `id`, `analysis_id` (FK `CASCADE`), `technique`, `intensity` (`NONE|LOW|MEDIUM|HIGH`), `evidence` (`EncryptedText`).
   - **`campaigns` (`Campaign`):** `id`, `signature` (unique 64-char SHA-256), `hits`, `distinct_users`, `severity`, `sample_snippet` (`EncryptedText`), `first_seen`, `last_seen`.
   - **`audit_logs` (`AuditLog`):** `id`, `user_id` (nullable integer, **NO FK**!), `action`, `resource`, `ip`, `user_agent`, `meta` (`JSON`), `prev_hash` (64 hex, default `GENESIS_AUDIT_HASH = "0"*64`), `hmac_signature` (64 hex), `created_at`. Has `@event.listens_for(AuditLog, "before_insert")` hook `_sign_audit_log_before_insert` so even direct ORM inserts are cryptographically chained!
   - **`notifications` (`Notification`):** `id`, `user_id` (FK `CASCADE`), `title`, `message`, `notification_type` (`alert|campaign|system`), `is_read`, `created_at`, plus composite index `ix_notifications_user_read (user_id, is_read)` (makes the 15-second unread-count poll instantaneous).
   - **`threat_iocs` (`ThreatIOC`):** `id`, `ioc_type` (`domain|keyword|sender`), `value`, `severity`, `description`, `is_active`, `created_by` (FK → `users.id` `ON DELETE SET NULL`), `created_at`, plus `UniqueConstraint("ioc_type", "value", name="uq_threat_ioc_type_value")`.

### Practical Hands-On Tasks
1. **Inspect the Live SQLite Schema with Python:**
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer\backend
   python -c "import sqlite3; c=sqlite3.connect('trustlayer.db'); print([r[0] for r in c.execute(\"SELECT name FROM sqlite_master WHERE type='table'\")])"
   ```
2. **Observe Raw Encrypted Data vs ORM Decrypted Data:**
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer\backend
   python -c "import sqlite3; c=sqlite3.connect('trustlayer.db'); print(c.execute('SELECT id, substr(content_snippet,1,30), substr(explanation,1,30) FROM analyses LIMIT 3').fetchall())"
   ```
   Notice the `enc:v1:gAAAAA...` ciphertext stored raw in SQLite!
3. **Check Composite Indexes:** Query `SELECT name, tbl_name FROM sqlite_master WHERE type='index'` and verify every composite index from `models.py`.

### Study Resources
- **Official Docs:** [SQLAlchemy 2.0 ORM Quickstart](https://docs.sqlalchemy.org/en/20/orm/quickstart.html) | [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html)
- **YouTube Search Queries:** `"SQLAlchemy 2.0 tutorial models relationships FastAPI"` | `"Database Indexing explained simply B-Tree composite index"`

### Day 3 Viva & Technical Questions (With TrustLayer Model Answers)
1. **[Database Design] Why does `audit_logs.user_id` NOT have a Foreign Key to `users.id`, whereas `analyses.user_id` uses `ON DELETE CASCADE` and `threat_iocs.created_by` uses `ON DELETE SET NULL`?**  
   *Model Answer:* Each relationship matches its security and compliance semantics:
   - `analyses` and `notifications` belong to a user's personal data, so GDPR/PDPA right-to-erasure (`DELETE /api/auth/me`) must cascade-delete them (`ON DELETE CASCADE`).
   - `threat_iocs` are organizational SOC blocklist entries; if an admin leaves and their account is deleted, we must **preserve** the blocklist rule (`ON DELETE SET NULL`).
   - `audit_logs` is an append-only HMAC-chained forensic ledger; deleting a user must NEVER delete or alter historical audit rows (which would break the HMAC chain!), so `user_id` is stored as a plain nullable integer without an FK constraint.
2. **[Performance] Why did you add `ix_analyses_campaign_user` and `ix_notifications_user_read`?**  
   *Model Answer:* Every time a scan matches a campaign signature, `_persist_campaign()` runs `SELECT COUNT(DISTINCT user_id) FROM analyses WHERE campaign_signature = ?`—the composite index `(campaign_signature, user_id)` allows an index-only scan instead of a full table scan. Similarly, `NotificationTray.tsx` polls `GET /api/notifications/unread-count` every 15 seconds per user; `(user_id, is_read)` serves that query in logarithmic time.
3. **[SQLAlchemy] Why does `database.py` run `PRAGMA foreign_keys=ON` on connect for SQLite?**  
   *Model Answer:* Unlike PostgreSQL, SQLite ignores `ON DELETE CASCADE` constraints by default for legacy backwards compatibility unless `PRAGMA foreign_keys=ON` is executed on every new connection. Registering an `@event.listens_for(engine, "connect")` listener ensures SQLite behaves consistently with PostgreSQL in dev and tests.

---

## Day 4: Schema Migrations with Alembic, Cascading Deletes & Data Retention

### Learning Objectives
- Explain why `Base.metadata.create_all()` is acceptable in local dev/tests but dangerous in production, and how Alembic solves schema evolution.
- Walk through all **4 Alembic migrations** in `backend/alembic/versions/` and understand SQLite batch mode (`render_as_batch`).
- Explain TrustLayer's automated GDPR/PDPA retention purge (`retention.py`) and how it protects the append-only audit chain.

### Simple Explanation First → Professional Terminology
**Beginner Level:**  
Imagine renovating a house while a family is living inside. `create_all()` can only build empty rooms—it cannot safely knock down a wall or add a new bathroom to an existing room without wrecking the furniture. **Alembic** is a numbered renovation blueprint (`rev 1 → rev 2 → rev 3 → rev 4`) with an undo button (`downgrade()`) and a sticky note in the database (`alembic_version` table) tracking which renovation step was last completed.

**Professional Level:**  
TrustLayer manages production DDL transitions using **Alembic 1.19.1** configured programmatically via `backend/alembic/env.py` and `backend/app/database.py:run_migrations()`. In production (`APP_ENV=production`), `init_db()` delegates exclusively to Alembic (`alembic upgrade head`), refusing to start if a partially corrupted legacy schema is detected. Data lifecycle governance is enforced by `backend/app/services/retention.py`, executing both scheduled 24-hour TTL purges and cross-dialect explicit cascade deletion (`delete_user_cascade`).

### Code Walkthrough
1. **`backend/alembic/env.py` (Lines 1–65):**
   - Dynamically pulls `get_settings().database_url` (escaping `%` as `%%` for ConfigParser) so `alembic.ini` never hardcodes production DB credentials!
   - Sets `render_as_batch=connection.dialect.name == "sqlite"` (L57): SQLite has limited `ALTER TABLE` support (e.g., altering constraints/columns), so Alembic's batch mode creates a temp table, copies rows, drops the old table, and renames.
2. **All 4 Migrations in `backend/alembic/versions/`:**
   - **Rev 1 (`b4d7525065b0_initial_schema.py`):** Creates the 6 original tables (`audit_logs`, `campaigns`, `users`, `analyses`, `indicators`, `se_findings`) and initial indexes/unique constraints.
   - **Rev 2 (`075035851dee_add_notification_model.py`):** Idempotently creates `notifications` with `ON DELETE CASCADE` and 4 indexes (`ix_notifications_user_read`, etc.); on PostgreSQL, repairs existing FK if needed.
   - **Rev 3 (`525910f96c52_add_cascade_delete_to_foreign_keys.py`):** PostgreSQL-only (`if bind.dialect.name == "postgresql"`): recreates `analyses_user_id_fkey`, `indicators_analysis_id_fkey`, and `se_findings_analysis_id_fkey` with `ondelete="CASCADE"`.
   - **Rev 4 (`c8f91a23d4e5_add_hmac_audit_and_threat_iocs.py`):** Uses `batch_alter_table("audit_logs")` to add `prev_hash` (`DEFAULT '0'*64`) and `hmac_signature` (`DEFAULT ''`), and creates `threat_iocs` (`uq_threat_ioc_type_value`, `created_by SET NULL`).
3. **Legacy-DB Safety in `database.py` (`run_migrations`, L61–96):**
   - If a DB has tables but no `alembic_version`: if all 6 `REQUIRED_INITIAL_TABLES` exist, it stamps `b4d7525065b0` and upgrades to `head`. If only *some* exist (corrupted partial schema), it raises `RuntimeError` rather than silently corrupting data!
4. **`backend/app/services/retention.py` (Lines 1–86):**
   - **`purge_expired_records(db)`:** Deletes `Analysis` rows older than `RETENTION_ANALYSIS_DAYS` (default **90 days**) via ORM `db.delete(a)` (triggering cascade cleanup of `Indicator` and `SEFinding`). Crucially, checks `if not cfg.audit_log_append_only:` before touching `AuditLog`—because `AUDIT_LOG_APPEND_ONLY=True` by default, deleting old audit rows would break the genesis link of the HMAC chain!
   - **`delete_user_cascade(db, user)`:** Explicitly deletes `Notification` → `Indicator` → `SEFinding` → `Analysis` → `User` inside one atomic transaction (`db.commit()` / `db.rollback()`), guaranteeing consistent GDPR account erasure across both SQLite and PostgreSQL regardless of legacy FK constraints.

### Practical Hands-On Tasks
1. **Run the Alembic Migration Tests:**
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer
   pytest tests/test_alembic_migrations.py -v
   ```
   Read `tests/test_alembic_migrations.py` to see how it tests `upgrade → insert data → upgrade → downgrade → re-upgrade` and partial-schema rejection!
2. **Check Current Migration History via CLI:**
   ```powershell
   cd c:\Users\PMYLS\Desktop\FYP1\trustlayer\backend
   alembic history --verbose
   ```
3. **Inspect `Dockerfile` CMD (`infrastructure/docker/Dockerfile`):** Note line `alembic upgrade head && exec uvicorn ...` — migrations automatically run before the API starts in containers.

### Study Resources
- **Official Docs:** [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) | [Alembic Batch Mode for SQLite](https://alembic.sqlalchemy.org/en/latest/batch.html)
- **YouTube Search Queries:** `"Alembic database migrations with SQLAlchemy and FastAPI explained"`

### Day 4 Viva & Technical Questions (With TrustLayer Model Answers)
1. **[Viva] Why not just use `Base.metadata.create_all()` in production?**  
   *Model Answer:* `create_all()` only creates missing tables—it never adds new columns (like `audit_logs.hmac_signature`), modifies foreign keys (`ON DELETE CASCADE`), or supports rollbacks. In production (`APP_ENV=production`), TrustLayer disables `create_all()` and runs versioned Alembic migrations (`alembic upgrade head`), ensuring zero-data-loss schema evolution with full downgrade scripts.
2. **[Compliance / Scenario] If `RETENTION_AUDIT_DAYS=365` is configured, why does `purge_expired_records()` still delete `0` audit logs by default?**  
   *Model Answer:* Because `AUDIT_LOG_APPEND_ONLY` defaults to `True` (enforcing FR-10). Deleting old rows from the head of a chained HMAC-SHA256 ledger would break `verify_audit_chain()` since the next surviving row's `prev_hash` would no longer equal `GENESIS_AUDIT_HASH`. Audit logs are only pruned if an organization explicitly opts out (`AUDIT_LOG_APPEND_ONLY=false`), after archiving the ledger.
3. **[Engineering] Why does `delete_user_cascade()` delete child tables explicitly in Python even though the models define `ON DELETE CASCADE`?**  
   *Model Answer:* Defense in depth across database dialects. Older SQLite databases created before Rev 3 or opened by external tools without `PRAGMA foreign_keys=ON` might leave orphaned `indicators` or `se_findings` rows. Explicit ordered deletion inside a single DB transaction guarantees deterministic GDPR erasure on every SQLite and PostgreSQL instance.
