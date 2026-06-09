# Python Essentials for SDETs

> **The 20% of Python that covers 80% of what a tester writes.**
> Not a generic language tour — every concept is introduced through a real testing task, taught against a runnable suite you can break and extend.

This course assumes you can test, not that you can already write Python. If you've automated *anything* — clicked through a manual script you wish was code, written a Postman collection, read a colleague's pytest file — you're in the right place. It refuses to pad the runtime with "what is a variable." It teaches the handful of Python ideas you actually reach for when you write tests, and the gotchas that bite testers specifically.

## Who this is for

A tester or QA engineer who needs working Python *now* — to write pytest, model API payloads, build test data, and read failures. Not a CS course; not a beginner's 40-hour slog. The seven essentials, plus a 90-second setup.

No particular language background is assumed — least of all Java. If you *are* a Java SDET, take the [Python for Java SDETs transfer track](https://www.halmurattahir.com/course/python-for-java-sdets) instead: it teaches by translation from TestNG/Maven and goes further, into API testing, UI automation, parallel execution, and CI.

## The lessons

| # | Lesson | What it owns |
|---|--------|--------------|
| 00 | [Setup in 90 seconds](https://www.halmurattahir.com/course/python-essentials-for-sdets/00-setup) | clone → `uv run pytest` → green |
| 01 | [The 4 structures you test with](https://www.halmurattahir.com/course/python-essentials-for-sdets/01-data-structures-you-test-with) | `str` / `list` / `dict` / `set` |
| 02 | [Functions, `*args`/`**kwargs` & type hints](https://www.halmurattahir.com/course/python-essentials-for-sdets/02-functions-args-kwargs-type-hints) | the shape of helpers & fixtures |
| 03 | [Classes & the dunders that matter](https://www.halmurattahir.com/course/python-essentials-for-sdets/03-classes-and-dunders-that-matter) | `__init__` / `__repr__` / `__eq__` / `__lt__` |
| 04 | [Comprehensions & generators](https://www.halmurattahir.com/course/python-essentials-for-sdets/04-comprehensions-and-generators) | build & stream test data |
| 05 | [Exceptions & `pytest.raises`](https://www.halmurattahir.com/course/python-essentials-for-sdets/05-exceptions-and-pytest-raises) | the `try/except` you actually write |
| 06 | [Files, JSON & `pathlib`](https://www.halmurattahir.com/course/python-essentials-for-sdets/06-files-json-and-pathlib) | fixtures & test data on disk |
| 07 | [venv, imports & project layout](https://www.halmurattahir.com/course/python-essentials-for-sdets/07-venv-imports-and-project-layout) | why src-layout; how imports resolve |

## How the course is built

- **The lessons** — read in order, top to bottom; each one is linked in the table above and lives at [halmurattahir.com](https://www.halmurattahir.com/course/python-essentials-for-sdets).
- [`code/`](https://github.com/Halmurat-Uyghur/python-essentials-for-sdets/tree/main/code) — a **real, runnable** `shop` suite (Money, catalog, orders) every lesson teaches against. You run it, break it, and extend it.

## Get the code

```bash
git clone https://github.com/Halmurat-Uyghur/python-essentials-for-sdets.git
cd python-essentials-for-sdets/code
uv run pytest -v     # uv resolves pytest into a .venv and runs — no activate step
```
