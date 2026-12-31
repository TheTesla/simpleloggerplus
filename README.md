# SimpleLoggerPlus

A simple, easy to use logging tool. The values of the keys `pass`, `passwd`, `password`, `passwort`, `sharedsecret` and `shared_secret` in logged dictionaries are replaced by `*`.

```python
from simpleloggerplus import simpleloggerplus as log

log.info({'user': 'me', 'passwd': 'secret'})
```

The environment variable `LOGLEVEL` sets the level: `DEBUG`, `INFO` (default), `WARN`, `ERROR` or `CRITICAL`.

## Releasing

The version is maintained in `pyproject.toml` only. Pushing a tag `vX.Y.Z` runs the tests, builds the package and publishes it to PyPI:

```bash
poetry version patch
git commit -am "Release $(poetry version --short)"
git push origin master
git tag -a "v$(poetry version --short)" -m "Release $(poetry version --short)"
git push origin "v$(poetry version --short)"
```

PyPI needs a trusted publisher once: owner `TheTesla`, repository `simpleloggerplus`, workflow `release.yml`, environment `pypi`.
