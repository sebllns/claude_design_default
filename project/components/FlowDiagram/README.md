# FlowDiagram

Inline SVG diagram for a process or a decision.

- Provide: nodes, edges with arrowheads, and an `aria-label` that describes the flow.
- Nodes: `node` by default, `decision` for a test, `accent` for the main path, `warm` for the step to notice.
- Text on an `accent` node uses `on-accent`. Seven nodes at most.
