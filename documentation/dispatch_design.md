# Roy — dispatch design review

AI-assisted working notes for CSC8202. Review against the exam guidance. Record your own decisions and test evidence before committing.

## Milestone 1 — proposed design

At minute 2 both reports are waiting. Rank by severity, arrival and ID. Pick the fastest reachable free ambulance. If Bwaise is isolated, flag it for review and consider Kawempe. Explain when a long wait should prompt review.

Explain the inputs, constraints, data structures and one alternative in your own words. Record one decision from the team review and its reason.

## Milestone 2 — implementation

Add a second eligible ambulance in a test. Verify the faster one wins and explain how a tie is resolved.

The shared interface is find_shortest_path(graph, start, end). The result contains status, route and travel_time in minutes. An unreachable result has an empty route and None for travel_time. Roy and Gabriel use small substitute functions for independent tests. The combined demo uses Emma’s real router.

## Milestone 3 — analysis

Define input sizes and justify time and space bounds. Separate graph queries from the work done by this module. Explain one limitation and a possible alternative.

## Milestone 4 — evaluation

Compare priority and arrival order on identical report streams. Define service duration and unit release before measuring waits. Report unserved cases separately.

Record the dataset, seed, repetitions, raw results and interpretation. The supplied fixtures are correctness examples.

## Milestone 5 — reflection

Describe a failure you observed, its impact on the dispatcher and a possible remedy. Add a link to your own evidence for each milestone in the team log.
