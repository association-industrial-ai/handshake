# Contributing to /handshake

Try the [two-chat example](README.md) with a different pair of assistants or a different shared workspace. Open an issue with the host names, skill revision, public test input, expected result and observed behavior. Include whether the receiving assistant had access to the first chat.

A useful contribution is a small example that exposes an ambiguous handoff. Keep all examples fictional. Remove personal data, private URLs, customer information and credentials before sharing anything.

For changes to the helper, run `python3 -m unittest discover -s tests` with Python 3.10 or later. For changes to the agreement or skill, replay the [walkthrough](docs/walkthrough.md) and explain which behavior changed.
