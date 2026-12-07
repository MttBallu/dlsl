---
status: draft
author: Mattéo Ballu
kind: meta
---

# Glossary

## Terms

**Coding principle** (or **principle**) — A value or priority that guides
decisions about code. It helps a developer or agent weigh alternatives when
several approaches are possible.

>[!NOTE]
> Preserve compatibility for users of the public API.

**Coding rule** (or **rule**) — A specific instruction about what to do or
avoid in a given situation. It should be clear enough for a reviewer to say
when it applies and whether a change follows it, even if that judgment cannot
be automated.

>[!NOTE]
> When renaming a public function, mark the old name as deprecated and keep it working for at least one release.

## Telling them apart

A principle answers *what should guide this decision?* A rule answers *what
does the project expect me to do in this situation?*

In the example above, the principle explains why callers should have time to
migrate. The rule specifies how much time to give them. A coding agent that
finds only the principle can suggest a transition period, but it has no basis
for claiming that the project requires one release.

One principle can motivate several rules, and a rule can serve several
principles. Either can stand on its own.

The distinction is independent of status and scope. A proposed rule is still
a rule, even though the project has yet to adopt it. An adopted rule about
public functions has no bearing on a purely private rename.
