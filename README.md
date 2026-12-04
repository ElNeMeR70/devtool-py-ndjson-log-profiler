# devtool-py-ndjson-log-profiler — Structured NDJSON Log Aggregator, Latency & Error Fingerprint CLI

> Streams structured JSON/NDJSON application logs, groups error messages by normalized fingerprint, and computes p50/p95/p99 request latency percentiles.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Streams structured JSON/NDJSON application logs, groups error messages by normalized fingerprint, and computes p50/p95/p99 request latency percentiles.

**AR (محلل سجلات NDJSON المجمّع للأخطاء ومقاييس الاستجابة):** يحلل سجلات الخوادم بصيغة NDJSON ويجمع الأخطاء المتشابهة ويحسب مئويات زمن الاستجابة p50 و p95 و p99.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-ndjson-log-profiler.git
cd devtool-py-ndjson-log-profiler
python core.py app.log.ndjson
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-ndjson-log-profiler)
