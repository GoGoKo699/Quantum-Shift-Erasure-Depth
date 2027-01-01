# What happens inside the depth window?

Keep the [flagged channel](results.md). Write a=1−p and m=d+1. For d=log n/log(1/a)+O(1), λ=np a^m stays bounded and bounded away from zero. Using actual integer depth retains the lattice oscillation.

## Compression through the moving cut

Open the ring outside the [test cone](moving-cut.md) of m consecutive survivors. Move the cut left once per layer. Assign the traversed site's gate to the left when it pairs left, and to the right when it pairs right. Every cut wire goes from left to right, either the rightmost output of a left gate or the leftmost input of a right gate. An idle site gives the same direction. With no returning wire all left operations can be evaluated first.

For independent Bell inputs the desired D=q^m dimensional system passes through a register of size R=q^d. Other inputs entering the decoder have a fixed independent marginal. For encoder and decoder Kraus operators Eᵢ and Fⱼ the Bell acceptance is at most

    D⁻² Σᵢⱼ |Tr(Eᵢ Fⱼ)|² ≤ R D⁻² Σᵢⱼ Tr(Fⱼ† Eᵢ† Eᵢ Fⱼ) = R²/D².

Cyclicity gives an R-dimensional Cauchy inequality. Trace preservation gives the last equality. The bound is q⁻².

## Isolated runs

Count K starts of an erased site followed by m survivors. Each has probability p a^m. Starts within m are incompatible. More distant starts use disjoint windows. For each fixed j the jth factorial moment is λ^j + o(1) since only Oⱼ(m n^(j−1)) ordered tuples are excluded. Thus K has a Poisson limit along every subsequence where λ converges. Two starts within 6m occur with probability O(nm a^(2m)) tending to zero. Otherwise test the first m outputs of each such run. Conditional on mask and coins the tests have disjoint cones and independent inputs. Joint acceptance is at most q^(−2K). The ideal flag-controlled test always passes, so error is at least 1−E q^(−2K)−o(1).

## One deliberate loss

Runs longer than 2d+1 have probability at most n a^(2d+2)=o(1). On a run of length d+1 through 2d+1 declare its (d+1)st output a temporary cut. Both remaining stretches fit the [swap schedule](results.md). Randomize that output by a uniform generalized Pauli. Fold this gate into the last two-site gate there or an idle layer. Apply the prescribed flags only at the original losses. Each deliberate cut averages to I/q independent of all references. Every other survivor receives its intended input. This averaged channel equals the intended shift followed by K completely depolarizing channels. Their effective Pauli decomposition contains the identity with probability q^(−2K), regardless of the physical permutations. Convexity gives the matching upper bound. Use the original fallback on exceptional masks.

The Poisson generating function gives error 1−exp[−(1−q⁻²)λ]+o(1). For qubits with λ tending to one this is about 0.5276. The lower test requires visible flags.

[Run the finite check](../verification/check_critical_window.py) · [Project home](../README.md)
