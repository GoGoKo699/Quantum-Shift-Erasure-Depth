# A shift with hidden replacements

A ring of n qubits shifts right by one. Independently each output survives with probability a = 1/4 and otherwise becomes I/2, with no flag at the receiver. The simulator sees the sampled mask in advance and may use independent classical coins. Before the prescribed replacements it has disjoint nearest-neighbor unitary layers and on-site gates on the original ring only. Depth is capped on every branch. Error is half the diamond norm on the averaged channel.

**The least depth for any fixed error strictly between zero and one is ln(n)/ln(7) + O(1).** Error tends to one or zero below or above this value by a fixed fractional margin.

## A test that ignores the mask

Prepare independent Bell pairs between inputs and references. For each output project it and its predecessor's reference onto the original pair. On the ideal channel each test independently passes with probability b = a + (1−a)/4 = 7/16. All three signed Pauli correlations shrink by a. The target has a [recoverable index](https://github.com/GoGoKo699/Chiral-Index-Under-Noise/blob/58c439e7d83e92612cfbb4ece8150022f787a98b/science/recovery.md). Its simulator can use a different reversible step for each mask, so recovering the target index alone gives no lower bound against this mixture.

For depth d let m = d+1. Take B = ⌊n/(6m)⌋ predetermined windows of length m with disjoint backward cones, one in the middle of each block of 6m sites. Count the windows where **all** tests pass. The target has mean B b^m and variance at most that mean.

Condition on all masks and controller coins. In a window with h replaced outputs the pass probability is at most 4^(−h). Tracing a Bell projector against I/2 gives I/4 on the reference, even for a correlated state. In a clean window the bound improves from 1 to 1/2 by the [moving cut](moving-cut.md). The cut moves left once per layer, so at most d wires can carry the entanglement needed for m Bell pairs. Opening the ring outside the test cone preserves its distribution.

Given the circuit the window outcomes are independent by the disjoint cones and product input. Thus the count is stochastically dominated by a sum of independent coins with the preceding upper probabilities for those masks. These probabilities depend only on the respective windows. Averaging makes the dominating sum binomial with parameters B and b^m − a^m/2, regardless of global controller decisions. A threshold halfway between the means has vanishing errors by Chebyshev when

> B (a²/b)^m = B 7^(−m) → ∞.

This proves the lower side, with no selection by hidden flags.

## A randomized schedule

Take d = ⌈(1+η) ln(n)/ln(7)⌉ with fixed η positive. Partition the ring into intervals of lengths between L and 2L, L = ⌊n^(1/3)⌋. Within each interval find the first pattern consisting of a replacement followed by m surviving sites, entirely inside the interval. Mark its last site for an extra depolarization, if such a pattern exists. Decisions are independent across intervals.

Treat marked sites as cuts along with real replacements. Whenever every remaining run has length at most d and there is a cut, use the [reverse SWAP schedule](results.md) on all runs in parallel, including the cut at the start of each run. Apply independent uniform Pauli gates to the marked outputs before the final replacements. This takes at most one extra layer. Each marked site is then averaged to I/2 and decoupled, even on entangled inputs. Every other surviving site gets exactly its predecessor. On bad masks use identity gates instead.

The probability of needing this fallback is at most

> a^n + O((n/L)m a^m + n L a^(2m) + n a^(2m)) = o(1).

The terms cover no cut, a pattern crossing an interval boundary, two patterns in one interval, and a run of at least 2m. Distinct overlapping patterns are incompatible. Otherwise their probabilities multiply. Outside these events every long run gets a cut at its mth site, leaving at most m−1 survivors on either side. The estimates use 2/3 < ln(4)/ln(7) and 4/3 < ln(16)/ln(7).

## Why extra cuts disappear

Compare the hypothetical enlarged replacement channel on **all** masks with the ideal one. Their half-diamond distance is bounded by total variation of Pauli strings after the shift. Indeed, use an independent uniform Pauli at every replacement and identity elsewhere. For the ideal strings the product law P has identity probability b and each other Pauli probability 3/16. The modified law Q is also independent across the analysis intervals. Physical SWAPs can cross the interval boundaries.

Within one interval write Q−P as the sum of differences for each possible selected pattern position i. Each difference is the modified subprobability law on that selection event minus its original subprobability law. In absolute density relative to P it is bounded by the sum of the two densities obtained by dropping the first-occurrence restriction and requiring only the pattern at i. Call this nonnegative envelope Hᵢ. It depends on just m+1 letters. It has mean at most 2a^m and second moment at most C 7^(−m) for a universal constant C.

Indeed, a forced surviving letter has joint density a times the identity indicator divided by b. Its second moment is a²/b. The first replaced letter contributes a bounded factor, and the last letter changes at most one such factor to the bounded density for a uniform Pauli times a. Squaring the sum costs at most twice the sum of squares.

For overlapping patterns use Cauchy–Schwarz on the envelopes. For disjoint patterns their expectations multiply. Consequently the sum over intervals of the chi-squared divergences, each defined as the P expectation of (Q/P−1)² on its interval, is

> O(n m 7^(−m) + n L a^(2m)) = o(1).

One plus chi-squared divergence multiplies across independent intervals. Cauchy–Schwarz therefore gives vanishing total variation for the entire string. Adding the fallback probability proves the upper side.

## An additive bound by counting all windows

The same construction and test give depth ln(n)/ln(7) + O(1) at every fixed error strictly between zero and one. Here are the two changes needed to avoid logarithmic factors.

For the converse take **all n cyclic windows** of length m. Let W count their passes, and F be the sum over windows of 4^(−h) minus 1/2 for each clean window. Conditioned on masks and coins the mean W is at most F. The mean of F is n(b^m − a^m/2). Both the variance of F and the mean conditional variance of W are O(n b^m). Indeed, disjoint cones have zero conditional covariance and disjoint windows give independent summands of F. At cyclic offsets 0 ≤ j < m the joint pass probability, averaged over masks, is at most b^(m+j) since replacements in the union each cost 1/4. The same upper bound holds for the expected product of F summands, since a repeated factor costs at least as much as a single one. For disjoint windows with intersecting cones, only O(m) offsets remain and b^(2m) suffices. Summing the geometric series proves the bounds. The ideal count likewise has variance O(n b^m). Set a threshold halfway between the two comparison means. For the simulator split its gap equally between a deviation of F and a conditional deviation of W above its mean. Chebyshev bounds the sum of both decision errors by O(7^m/n).

For achievability the overlapping envelopes at offset 0 ≤ j ≤ m have expected product O(7^(−m) b^j). Indeed drop the first and last letter factors of each pattern by replacing them with a constant upper bound. The remaining m−1 consecutive factors are each a times the identity indicator divided by b. For j ≤ m−1 the expectation is 7^(−(m−1−j)) a^(2j). At j = m it is a^(2m−2). Both estimates have the claimed form since 7a² = b. Summing these geometric terms replaces n m 7^(−m) in the divergence bound by n 7^(−m). The remaining fallback and divergence terms vanish even for d = ln(n)/ln(7) + O(1), by the strict exponent inequalities. At a sufficiently large positive additive constant the total variation upper bound is arbitrarily small. A sufficiently large negative additive constant makes the test error arbitrarily small in the converse. The extra single-site layer affects only the additive term.

[Gross, Nesme, Vogts and Werner](https://arxiv.org/abs/0910.3675) treat reversible one-dimensional transport. For the reference test and channel norm see [Watrous, *The Theory of Quantum Information* (2018), §§2.2 and 3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

Run `python3 verification/check_hidden_replacements.py` from the repository root for the [companion checks](../verification/check_hidden_replacements.py).

[Overview](../README.md)
