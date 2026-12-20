# Product screenshots

Images in this directory are generated against the actual application, not manually designed mockups. All demo information is fictional and all agent runs use local template mode.

From the root, install the optional screenshot dependencies and run:

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/capture-screenshots.py
```

To include full dashboard screenshots, start the full stack first with `python3 start.py --full` (use a fresh local database), then run `python3 scripts/capture-screenshots.py --full`.

Screenshot artifacts can also be downloaded from successful [verification runs](https://github.com/raj-intha/ai-marketing-velocity-os/actions/workflows/verify.yml). 
