# Python Games Collection

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GUI](https://img.shields.io/badge/GUI-Tkinter-0F766E)](https://docs.python.org/3/library/tkinter.html)
[![Game Tests](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection/actions/workflows/game-tests.yml/badge.svg)](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection/actions/workflows/game-tests.yml)

A collaborative collection of Python desktop games, developed as a single repository with independently runnable games. The project is intended to help students and developers practice software engineering, algorithms, testing, GUI development, and collaborative development using Git and GitHub.

**Project maintainer and engineering supervisor:** [Eng. Hasan Hajjar](https://github.com/Eng-Hasan-Hajjar)

[Games](#games) · [Getting started](#getting-started) · [Testing](#testing) · [Contributing](#contributing) · [Roadmap](#roadmap) · [العربية](#arabic)

## Games

| Game | Description | Technology | Status |
| --- | --- | --- | --- |
| [VELOCITY — Arcade Car Racing](games/CarRacing_Python/CarRacing/) | Top-down endless racing, traffic, coins, nitro, increasing difficulty and local high scores. | Python, Tkinter | Initial playable version |
| [Memory Match — Desktop Edition](games/MemoryMatch_Python/MemoryMatch/) | Card-matching puzzles with difficulty levels, scoring, a timer and local records. | Python, Tkinter | Initial playable version |

Both games currently use Python's standard library and programmatically drawn graphics. Neither requires third-party Python packages or internet access during gameplay.

## Engineering approach

- **Monorepo:** one repository and a separate directory for each game.
- **Modular design:** game logic, UI and persistence are separated in the existing projects.
- **Independent execution:** each game has its own entry point, dependencies, tests and documentation.
- **Collaborative development:** issues, feature branches, pull requests and maintainer review.
- **Quality assurance:** unit tests and automated GitHub Actions checks; GUI changes also require manual testing.
- **Responsible AI development:** AI-assisted code must be understood, reviewed and tested by its contributor.

## Repository structure

```text
Python-Games-Collection/
├── games/
│   ├── CarRacing_Python/CarRacing/
│   │   ├── car_racing/
│   │   ├── tests/
│   │   ├── main.py
│   │   ├── requirements.txt
│   │   ├── README.md
│   │   └── run.bat
│   └── MemoryMatch_Python/MemoryMatch/
│       ├── memory_match/
│       ├── tests/
│       ├── main.py
│       ├── requirements.txt
│       ├── README.md
│       └── run.bat
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/game-tests.yml
├── .gitignore
├── CONTRIBUTING.md
└── README.md
```

New games should live in their own directory under `games/`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the minimum requirements.

## Getting started

Install Git and Python 3.10 or later with Tcl/Tk support. On Windows, Tcl/Tk is normally included in the official Python installer. On Debian/Ubuntu, install `python3-tk` if your system Python lacks Tkinter. On macOS, use a Python distribution with Tkinter support. To verify GUI support locally, run `python -m tkinter`.

```bash
git clone https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection.git
cd Python-Games-Collection
```

### Run Car Racing

From the repository root:

```bash
cd games/CarRacing_Python/CarRacing
python main.py
```

Controls: arrow keys or WASD to drive, Space for nitro, P/Escape to pause, Enter to start or replay.

### Run Memory Match

From the repository root:

```bash
cd games/MemoryMatch_Python/MemoryMatch
python main.py
```

Use the mouse or arrow keys with Enter/Space to flip cards. P/Escape pauses; R starts a new round; M toggles sound.

On Windows you can alternatively double-click each game's `run.bat`. On some systems use `python3` instead of `python`. For further details, read each game's README. If a future game needs external dependencies, install them in a dedicated virtual environment according to its README.

## Testing

Run tests from each game's directory:

```bash
python -m unittest discover -s tests -v
```

The existing tests cover game rules, scoring, motion/collisions where applicable, and local record storage. They do not prove that the visual interface works on every system. Launch the game locally and exercise the affected UI before submitting a pull request.

GitHub Actions runs the unit test suites independently on pushes to `main` and pull requests targeting `main`. See [Actions](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection/actions). New games must be included in the workflow matrix when they are added.

## Contributing

Students and external contributors are welcome to propose improvements, bug fixes, tests, documentation and new games. Start by discussing the task in an [issue](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection/issues), then fork the repository, create a feature branch, test your work and submit a pull request to `main`.

Read the full [contribution guide](CONTRIBUTING.md) before making changes. Do not push directly to the official `main` branch or modify unrelated games.

Contributors are credited through their Git commit authorship and merged pull requests. See [contributors](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection/graphs/contributors).

## Roadmap

The following are proposed development directions, not claims of currently implemented features:

- Improve gameplay, accessibility, interface design and test coverage.
- Add new levels, game modes and independently runnable games.
- Explore adaptive difficulty, search algorithms and intelligent opponents.
- Experiment with pathfinding, minimax and reinforcement learning where appropriate.
- Add demonstrations and release notes as stable milestones are reached.

## Licensing and assets

A repository-wide license has not yet been selected. Public visibility alone does not grant unrestricted reuse rights. Only submit code and assets that you have permission to contribute. Do not add a license or redistribute third-party assets without maintainer approval. Contributions should include any necessary attribution.

## Arabic

**مجموعة ألعاب بايثون — مشروع برمجي تعاوني**

يهدف المشروع إلى تدريب الطلاب والمطورين على هندسة البرمجيات، والخوارزميات، وتطوير الألعاب والذكاء الاصطناعي والعمل الجماعي باستخدام GitHub. يضم حالياً لعبتي سباق السيارات ومطابقة البطاقات، ويمكن تطويرهما أو إضافة ألعاب مستقلة داخل مجلد `games/`.

الإشراف الهندسي: المهندس حسن حجار. للمشاركة يرجى قراءة [دليل المساهمة](CONTRIBUTING.md)، ثم اختيار مهمة وإنشاء Fork وفرع تطوير مستقل وإرسال Pull Request بعد الاختبار. لا تُعدّل ألعاب الزملاء دون تنسيق مسبق.
