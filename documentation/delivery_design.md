# Gabriel — delivery design review

AI-assisted working notes for CSC8202. Review against the exam guidance. Record your own decisions and test evidence before committing.

## Milestone 1 — proposed design

Start and finish at L006. Use three shelters, six candidate orders and twelve directed route queries on a read-only graph. Explain why the nearest stop can lead to a longer tour. Discuss the choice to flag a blocked stop and defer the tour.

Explain the inputs, constraints, data structures and one alternative in your own words. Record one decision from the team review and its reason.

## Milestone 2 — implementation

Add a test with two equally near shelters and explain how their IDs determine the next stop.

The shared interface is find_shortest_path(graph, start, end). The result contains status, route and travel_time in minutes. An unreachable result has an empty route and None for travel_time. Roy and Gabriel use small substitute functions for independent tests. The combined demo uses Emma’s real router.

## Milestone 3 — analysis

Define input sizes and justify time and space bounds. Separate graph queries from the work done by this module. Explain one limitation and a possible alternative.

## Milestone 4 — evaluation

Compare greedy and exact costs for 3, 5 and 7 stops. Measure serial and threaded batches separately. Check equal costs and report the timings even if threads are slower.

Record the dataset, seed, repetitions, raw results and interpretation. The supplied fixtures are correctness examples.

## Milestone 5 — reflection

Describe a failure you observed, its impact on the dispatcher and a possible remedy. Add a link to your own evidence for each milestone in the team log.
