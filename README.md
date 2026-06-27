# Security Awareness Micro Labs

Short instructor-friendly security lessons with a local quiz runner and answer explanations.

## Job Signal

This repository is designed to demonstrate readiness for: **cybersecurity instructor, security awareness trainer, GRC analyst**.

## Problem

Teaching roles need proof that a candidate can explain security concepts simply and assess learning.

## What It Shows

- Ship short lessons for phishing, MFA, data handling, and incident reporting.
- Run local multiple-choice quizzes from JSON lesson files.
- Explain answers in learner-friendly language.

## Quickstart

```bash
python -m pip install -e .
python -m unittest discover -s tests
python -m security_awareness_labs examples/phishing_lesson.json --answers B A
```

## Portfolio Talking Points

- I can turn ambiguous security work into repeatable workflows.
- I can write clear documentation for analysts, engineers, and learners.
- I can build safe, local-first examples that avoid real secrets and third-party targets.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Safety

This project is for defensive security, education, and local synthetic data only.
