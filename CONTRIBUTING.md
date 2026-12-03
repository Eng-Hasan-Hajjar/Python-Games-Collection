# Contributing to Python Games Collection

Thank you for helping build this collaborative educational project. Students and developers are welcome to improve existing games or propose new ones. The maintainer reviews all contributions before integration.

## 1. Choose a task

- Search [existing issues](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection/issues) to avoid duplicate work.
- Comment on an issue to express interest, or open a bug report, feature request or new-game proposal.
- Agree on the scope with the maintainer before starting substantial changes. Work on one clearly defined task per pull request.

## 2. Set up your fork

Install Git, Python 3.10+ with Tkinter and a code editor. Open the [official repository](https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection), select **Fork**, and create a copy under your own GitHub account.

Replace `USERNAME` with your GitHub username:

```bash
git clone https://github.com/USERNAME/Python-Games-Collection.git
cd Python-Games-Collection
git remote add upstream https://github.com/Eng-Hasan-Hajjar/Python-Games-Collection.git
git remote -v
```

For accurate attribution, configure your name and an email linked to your GitHub account (you may use the GitHub-provided no-reply address):

```bash
git config user.name "Your Name"
git config user.email "YOUR_GITHUB_EMAIL"
```

## 3. Start a new branch

Synchronize the fork before each new task. Keep your local `main` free of personal changes.

```bash
git switch main
git fetch upstream
git merge --ff-only upstream/main
git push origin main
git switch -c feature/car-racing-levels
```

If the fast-forward fails, stop and ask for help; do not force-push or overwrite your changes. Example branch names: `feature/memory-match-timer`, `fix/car-racing-collision`, `game/snake`, `docs/game-controls`, `test/memory-match-scoring`.

## 4. Implement your task

- Work inside the selected game's directory; do not change unrelated games or shared settings without approval.
- Use readable Python, clear names, modular design, and consistent formatting. Follow PEP 8 where practical and add useful comments/docstrings for non-obvious logic.
- Separate game logic from UI and persistence so important behavior can be tested independently.
- Preserve existing functionality and avoid unnecessary dependencies. Record necessary external packages in the game's `requirements.txt`.
- Never commit secrets, personal data, virtual environments, caches, builds, or unlicensed assets.
- You may use AI tools, but you are responsible for understanding, testing and explaining the result. Do not upload private data to AI services or claim unverified results.

## 5. Add a new game

Discuss the idea first. For new games (without renaming existing directories), use a structure such as:

```text
games/snake/
├── main.py
├── snake_game/
│   ├── __init__.py
│   ├── engine.py
│   └── ui.py
├── tests/
│   └── test_game.py
├── requirements.txt
└── README.md
```

Include a runnable entry point, installation instructions, controls, dependencies (or a comment if none), meaningful automated tests, and an explanation of the architecture. A `run.bat`, screenshots, and a storage module are optional when appropriate. Avoid committing binaries unless specifically approved. Update the main README games table and add the new directory to `.github/workflows/game-tests.yml` in the same PR. Coordinate these shared-file changes with the maintainer.

## 6. Test before submitting

From the repository root, for example:

```bash
cd games/CarRacing_Python/CarRacing
python -m unittest discover -s tests -v
python main.py
```

Run the relevant existing tests and add tests for new logic or bug fixes. Verify gameplay and UI manually. Report your operating system, Python version, test command, results and any limitations. Never claim that tests passed if you did not run them.

## 7. Commit and push

Return to the repository root and stage only the intended files. For example:

```bash
git status
git add games/CarRacing_Python/CarRacing/
git diff --cached --stat
git diff --cached
git commit -m "feat(car-racing): add new difficulty levels"
git push -u origin feature/car-racing-levels
```

Adjust the staged paths and branch name for your actual task. For shared files approved as part of a new game, stage those paths explicitly. Use concise English commit messages such as `fix(memory-match): correct score calculation`, `test(car-racing): cover collision logic`, or `docs: clarify setup instructions`.

## 8. Open a pull request

On GitHub, create a pull request from your fork's feature branch into `Eng-Hasan-Hajjar/Python-Games-Collection:main`. Confirm the base repository and branch are correct. Use a descriptive title and complete the pull request template. Link the related issue (`Closes #123` only if the PR fully resolves that issue; otherwise `Refs #123`). Include screenshots for visual changes without revealing private information.

Wait for CI and maintainer review. Address feedback by committing and pushing to the same feature branch; the PR updates automatically. Resolve merge conflicts carefully and ask the maintainer if unsure. The maintainer decides when to merge. Do not request elevated repository permissions just to contribute.

## 9. Contributor credit and conduct

Use your own GitHub account and an associated commit email. Credit others when collaborating, obtain permission for borrowed assets, and respect fellow contributors. GitHub may show merged contributions on profiles and contributor graphs according to its attribution rules. Public source visibility is not itself a license; ask the maintainer about contribution and reuse terms if uncertain.

## Arabic quick guide | دليل سريع للطلاب

1. أنشئ حساب GitHub وثبّت Git وPython ومحرر الأكواد.
2. اختر مهمة من Issues ونسّق مع المشرف.
3. أنشئ Fork ثم Clone من حسابك الشخصي.
4. حدّث نسختك قبل كل مهمة، وأنشئ فرعاً مستقلاً.
5. طوّر اللعبة المتفق عليها فقط أو أضف لعبة مستقلة داخل games.
6. شغّل اللعبة والاختبارات محلياً، وتأكد من عدم كسر الوظائف السابقة.
7. أضف الملفات المطلوبة فقط، ثم Commit وPush إلى فرعك.
8. أرسل Pull Request إلى main في المستودع الرسمي، واذكر ما أنجزته وكيف اختبرته.
9. عالج ملاحظات المراجعة من خلال الفرع نفسه؛ لا ترسل طلباً جديداً لكل تصحيح.
10. لا ترفع كلمات المرور أو بيانات خاصة أو وسائط دون إذن، ولا تدمج التعديلات بنفسك في المستودع الرسمي.

**Project maintainer: [Eng. Hasan Hajjar](https://github.com/Eng-Hasan-Hajjar)**
