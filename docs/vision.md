---
status: draft
author: Mattéo Ballu
kind: meta
---

# Vision

## Mission

Dura Lex Sed Lex (DLSL) helps developers maintain coding principles and
rules alongside their code. Before writing or reviewing a change, contributors
and coding agents can see which guidance applies and why they can rely on it.

## Problem

A project may value a stable public interface, require a deprecation period for
public functions, and freely rename private helpers. A developer who knows the
project can usually tell which guidance applies. A contributor or agent starting
with an unfamiliar file may miss the distinction.

Copying every rule into every agent instruction file or skill makes the problem
harder over time. Copies drift, exceptions lose their context, and an abandoned
proposal can read just as convincingly as an agreed rule. Even a perfect text
match tells us little about whether the project still stands behind the advice.

## Audience

DLSL is for developers who want to maintain their coding guidance alongside
their code and share it with contributors and coding agents. It is also for
skill authors who want the same implementation or review procedure to respect
different projects' conventions.

It assumes someone is willing to say what the project values and which rules
it has adopted. Teams looking for a ready-made coding standard would need to
supply or choose one themselves.

## Success criteria

- Given a real change, a contributor can find the applicable guidance, explain
  why it applies, and point a reviewer to the original text.
- When a maintainer replaces a rule, the next agent session using the updated
  files follows the replacement without anyone editing the skill.
- On tasks with known answers, maintainers can identify missed rules, irrelevant
  results, and advice presented with more certainty than its source warrants.
- A developer outside the original project can use DLSL with their own rules
  and an existing coding workflow, entirely from local files.

## Non-goals

DLSL will stay local and focused on coding guidance. It will neither operate a
hosted knowledge service nor manage a project's general documentation. It
leaves the choice of standards, the interpretation of trade-offs, and approval
of exceptions to the people responsible for the code.