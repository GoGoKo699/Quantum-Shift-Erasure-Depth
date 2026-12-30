# The moving cut and the probability of a long run

## Testing one interval

Prepare independent normalized maximally entangled pairs, one half at each input, the other at an inert reference. For d+1 intact outputs numbered 1 through d+1, project each output j and reference j−1 onto their original Bell state. The target always passes. Condition the simulator on its entire classical choice.

Suppose n is larger than 6(d+1), enough to break the ring at an edge outside the backward light cone. Deleting its gates preserves the test distribution because gates outside the backwards support cancel. Work with the pure state before final replacements. Consider a left-right bipartition with references through site d on the left, and outputs through site 0 on the left. All d+1 intended Bell pairs cross it.

The state has Schmidt rank at most $`q^d`$ across this partition. At height zero place a dividing line after site d. At each layer move it left by one site. If it used to be after site s, the only gate whose sides can disagree involves s. Assign a gate on (s−1,s) to the left, cutting one output wire, or a gate on (s,s+1) to the right, cutting one input wire. A single-site gate or idle wire also costs one wire. Disjointness excludes simultaneous conflicting choices. Every initial entangled pair lies entirely on one side. Expanding the d sliced wire indices gives at most $`q^d`$ product vectors.

A normalized product vector on two D-dimensional systems overlaps a maximally entangled vector with squared modulus at most 1/D by Cauchy–Schwarz. A normalized rank-R vector gives at most R/D by summing its Schmidt terms. Local tracing on each side preserves this bound because resolving the discarded indices in product bases gives a mixture of such vectors. With $`D=q^{d+1}`$, the pass probability is at most 1/q.

## Many trials inside one channel use

Set m=d+1 and divide the ring into $`B=\lfloor n/(6m)\rfloor`$ disjoint blocks of size 6m. Use positions 2m+1 through 3m within each block as m possible **erased** sites immediately followed by m survivors. These events are mutually exclusive within a block because a later candidate would have to survive. Thus a block provides a test with probability $`b=mpa^m`$. All candidates and their depth-d test cones fit inside the block.

Given the mask, select the unique test in each qualifying block. Its Bell projections and the other selected tests have disjoint backward cones. For a fixed circuit the initial pairs are a product across these cones. Joint acceptance therefore costs at most $`q^{-K}`$ for K qualifying blocks, even when the circuit depends globally on the mask. Averaging the coins preserves this inequality. The blocks qualify independently, so a single input and flag-controlled measurement lower-bound the half-diamond error by

```math
1-\mathbb E q^{-K}
=1-[1-b(1-1/q)]^B
\ge 1-\exp[-B b(1-1/q)] .
```

For $`n\ge12m`$, the exponent magnitude is at least $`npa^m(1-1/q)/12`$. This removes the extra logarithmic loss one would incur by trying only one position per block. Inverting at fixed error and combining with [the swap schedule](results.md) proves the theorem.

A second quantum rail would change the conclusion. One layer could exchange every input with the adjacent right-hand auxiliary, then on-site swaps could return the data to the primary rail. The wire count uses the stipulated single rail throughout.

[Model and theorem](results.md) · [Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
