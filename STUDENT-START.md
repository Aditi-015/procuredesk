# Start here

1. Fork [Zenith-Opensource/procuredesk](https://github.com/Zenith-Opensource/procuredesk) and clone your fork.
2. From the repository root, run `git switch -c evaluation/your-handle`.
3. Run `python3 app.py` and open http://127.0.0.1:8765. Use Python 3.9 or newer. On Windows, replace `python3` with `py -3`.
4. In a second terminal, run `python3 -m unittest discover -v`. The baseline is **62 passing and 238 intentional failures** out of 300. Keep the supplied tests. The optional offline demo is `python3 demo.py`.
5. Read [ISSUES.md](ISSUES.md), fix the three workflows and add regression tests. Show ranked quotes with delivered-cost arithmetic, list overdue active orders and show on-time supplier rates. Build one original feature with HTML/CSS and Python.
6. Complete the documentation and open one PR from your fork branch to `Zenith-Opensource/procuredesk:main`. Follow [CONTRIBUTING.md](CONTRIBUTING.md).

If port 8765 is busy, run `python3 app.py --port 8766` and open http://127.0.0.1:8766.
