# Chain completeness

**Date:** 2026-11-28

## Question

Does a longer prefer-unseen walk surface something that overlaps the original query more than the first hop?

## Result

Query: "what does the needle produce"

| Spiral | First overlap | Best overlap on path |
|--------|---------------|----------------------|
| Short | 1084 | 1084 |
| Long | 1062 | 1084 |

The first surface is already at or near the best. Extra hops do not improve completeness against the query. They add labels.

## Reading

Walk length and answer completeness are different. Prefer-unseen lengthens the walk. It does not make the answer more complete under this overlap measure.

## Boundary

One query, hash-overlap as the completeness proxy. Not a claim that later hops are useless for other questions.
