# Python

`get_profile.py` looks up a subject and prints its facts with trust level and source. It handles the three answers `exact`, `ambiguous` and `not_found`. Standard library only, Python 3.9+.

```bash
python get_profile.py SAP
python get_profile.py --lei 529900D6BF99LW9R2E68
python get_profile.py --domain siemens.com
python get_profile.py Volvo          # ambiguous: lists candidates instead of guessing
python get_profile.py ab-volvo       # pick one candidate by its slug
```

`ask.py` asks a question:

```bash
python ask.py "capital of Germany"
```
