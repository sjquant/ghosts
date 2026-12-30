# Engineering

Open every document whose topic relates to what you are building, reviewing, or changing.

- A function returns several values. Keep a tuple or introduce a result type? → [Return values](meaning-at-call-sites.md)
- Deciding whether to reuse, configure or split a module, or to revisit its boundary after repeated workarounds? → [Responsibility and reuse](responsibility-before-reuse.md)
- A script entry point hides fetching, processing or persistence. Should those stages be visible? → [Entry-point flow](entry-point-flow.md)
- A name suggests the wrong state or action. What should callers predict? → [Names and effects](names-and-effects.md)
- Two variables or declarations represent the same fact. Store both or derive one? → [Repeated state](single-source-state.md)
- How should an API test set up data, show the request, and separate routes? → [API test setup](api-test-setup.md)
- Understanding a test requires jumping between parameters, body and helpers. Where should its conditions be visible? → [Test scenarios](visible-test-scenarios.md)
- Where should a new or renamed test go? → [Test file placement](test-file-placement.md)
- Deciding which tests or layer coverage to add, keep, or trim for a change? → [Test value](test-value.md)
- Which revision of a skill works better, and how can you rerun the evaluation? → [Skill evaluation](skill-evaluation.md)
- Should a response field or component control become public? → [Public contracts](public-contract.md)
- Designing a schema migration, API split, or rollout plan—should you add compatibility shims or phased deployment? → [Backward compatibility](backward-compatibility.md)
- Should an event describe an occurrence or request one handler action? → [Events and commands](events-and-commands.md)
- Which logs or notifications will someone actually inspect? → [Operational signals](operational-signals.md)
- Writing or reviewing a docstring, test description, or inline code comment? → [Docstrings and comments](purpose-docstrings.md)
