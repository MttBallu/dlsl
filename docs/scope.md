---
status: draft
author: Mattéo Ballu
kind: meta
---

# Scope

## Responsibilities

Dura Lex Sed Lex (DLSL) manages two kinds of guidance in a local project.

- A [coding principle](glossary.md#terms) expresses a priority, such as
  keeping public interfaces stable.
- A [coding rule](glossary.md#terms) states what to do under particular
  conditions, such as keeping a deprecated public function available for at
  least one release. A rule can cite the principle that motivates it.

DLSL helps maintainers record, check, revise, and retire that guidance. It
answers task-specific queries and gives callers enough evidence to inspect the
answer. The first useful release should cover that entire workflow in one
repository, with one working example of a coding agent skill.

## In scope

### Maintain guidance locally

Keep the text in human-readable Markdown files that can travel with the code.
Record enough information to identify an entry, locate its source, describe
when it applies, and tell whether the project has adopted or replaced it.
Allow maintainers to record exceptions and link to the reasoning behind a rule.

Rules specify a language and version range and may be restricted to local
packages. The [relationships and coherence draft](relationships.md) describes
how rules implement principles, refine other rules, and change through review.

Provide local checks for mistakes that would undermine a query, including
ambiguous references, unknown statuses, and invalid refinements. Report the
file and the problem so the author can correct it.

### Query for a task

A developer or skill supplies the available context, such as the operation,
affected paths, and whether an interface is public. Evaluate two questions
separately.

1. **Relevance.** Do the stated conditions match the task? Which facts are
   missing? A project-wide principle can still matter when no specific rule
   matches.
2. **Reliability.** What evidence supports using this entry now? Show its
   source and standing in the project. A matching draft may be worth discussing.
   A superseded rule may explain existing code. Neither should direct a change.

Return a short, citable answer. Distinguish applicable guidance from items
that need clarification. Make exclusions inspectable without putting every
discarded entry into the agent's context. Preserve exceptions stated in the
rule and flag known conflicts for review. An empty result
should say whether nothing matched or the query could not be evaluated.

### Exercise the query through a skill

Expose the query through a local CLI that a person can also run directly.
Ship an example skill that gathers task context, queries before editing or
reviewing, follows references when needed, and asks about unresolved choices.
If the change expands to other files or interfaces, the skill can query again.
Keep project policy in the source files so the skill works across projects.

### Test the answer

Use a small example repository with expected answers. Suppose a contributor
is renaming a function and the project has adopted the compatibility principle
and deprecation rule above.

| Task or change in evidence | Expected answer |
| --- | --- |
| Rename an exported public function | Return the principle and rule, with their sources. |
| Rename a private helper with no public effect | Omit the public deprecation rule. |
| The function's visibility is unknown | Ask whether it is public before applying the rule. |
| A draft proposes immediate removal | Keep the adopted rule and label the proposal if shown. |
| An adopted replacement changes the waiting period | Use the replacement and explain why the old period no longer applies. |

Run the same cases through the CLI and the example skill. Record what each
misses or overstates. These cases give Cairn a way to compare query approaches
without first settling on a general ranking algorithm or knowledge model.

## Out of scope

- Combining personal, team, and repository collections with competing defaults.
- Inferring rules from source code or chat history, semantic search, and
  automatic detection of contradictions in prose.
- Generating configuration for many agent products, distributing skills
  through a registry, or running an agent.
- Generating linters, enforcing merge policies, or rewriting code to comply.

## Boundaries

**Maintainers** decide what is authoritative. Validation can establish that
a reference resolves. It cannot establish that a rule is sound or still reflects
the team's intent.

**Agents and skills** supply context and decide how to use the result. DLSL
reads local files and makes no network calls. A caller controls what it passes
to a model. Sharing a repository shares the guidance through the developer's
existing workflow.

**Cairn** can contribute implementation pieces, particularly Markdown
front matter parsing, identifier checks, and reference validation. Reuse them
where they simplify the standalone tool. Installing Cairn or adopting its
full document model should never be a prerequisite.

## Non-Goals

The [vision](vision.md#non-goals) sets the permanent limits. DLSL stays local,
deals only with coding principles and rules, and leaves policy decisions with
the project.
