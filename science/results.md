# A flagged shift on a ring

There are n sites of fixed dimension $`q\ge2`$. Each output j independently survives with probability a=1−p. A survivor must hold the input of j−1, with indices modulo n. Other outputs become orthogonal erasure flags. The entire mask is part of the output. This specifies a quantum channel on arbitrary inputs, including those entangled with external reference systems.

A simulator samples the prescribed mask independently of the input. It may use that mask and private classical randomness to choose any depth-d circuit. Layers contain disjoint nearest-neighbor unitaries and local unitaries. The simulator has only the original sites up to the final replacements. The depth is a hard cap over all masks and coins. Computing the schedule and replacing the lost sites are free. No intermediate measurements or auxiliary quantum systems are supplied.

**Theorem.** Fix p and a half-diamond error tolerance ε strictly between zero and one. The least depth is

```math
d_\epsilon(n)=\frac{\ln n}{-\ln a}+O_{p,q,\epsilon}(1).
```

In fact for depth below this center by a diverging amount the minimum error tends to one. Above it by a diverging amount the error tends to zero.

## Synthesis

Cut the ring into blocks, each beginning at an erased output and followed by a maximal run of survivors. Consecutive erased outputs allow blocks of size one. A block with r survivors, numbered locally from 1 through r, applies SWAP on r−1 and r, then r−2 and r−1, down to 0 and 1. After r layers the former last input is at site 0 and every other input has moved right. The final flag erases exactly the unused input. Blocks run concurrently.

If a run has length greater than d, use any allowed circuit, for example the identity. For the no-erasure mask use this fallback as well. For $`d\lt n`$ the failure probability is at most $`na^{d+1}`$ by a union bound over starting positions. Convexity and the unit upper bound on half-diamond distance prove the achievability claims using d of order log n. Larger budgets can always leave layers unused.

**Continue with [The moving cut and the probability of a long run](moving-cut.md).**

[Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
