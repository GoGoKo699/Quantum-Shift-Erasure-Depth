# From the foundations to the result

John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 draft, §§2.2.2 and 3.3.

Normalize the book's Choi operator by the input dimension. Its reference halves tag the sites without copying unknown states. The first ten steps connect those tags to a channel test. The remaining twenty trace how the gates constrain that test on a random mask.

## 30 milestones

Read each entry after the preceding one. The first group builds the vocabulary for the [model](../science/results.md). The second puts those tools to work in the [proof](../science/moving-cut.md).

### Background · Channels and tags

**M01 · What must move?** Identify the predecessor of each output.

**M02 · What is a flag?** Separate a lost system from a surviving qudit.

**M03 · Who knows the mask?** Locate the classical choice before the gates.

**M04 · Can a coin store a state?** Separate random gates from quantum scratch space.

**M05 · Why tag a site?** Attach a maximally entangled reference.

**M06 · How is a channel sampled?** Normalize the Choi input.

**M07 · How does a SWAP act?** Follow both halves of a tagged state.

**M08 · What certifies a transfer?** Use a Bell projector.

**M09 · What limits a product vector?** Bound its Bell overlap.

**M10 · How can one test suffice?** Relate acceptance difference to channel error.

### Narrative · Routing and exclusion

**M11 · Where can a block begin?** Select an erased output.

**M12 · Which input is disposable?** Identify the last input of the block.

**M13 · Why reverse the gate order?** Track three successive swaps.

**M14 · Can all blocks run together?** Check disjointness of their sites.

**M15 · What sets the depth?** Find the longest intact run.

**M16 · Which masks fail?** Include an unbroken ring in the exceptional event.

**M17 · What does a union bound buy?** Turn run tails into channel accuracy.

**M18 · Where can the ring be opened?** Protect the chosen test cone.

**M19 · Why tilt the cut?** Put every requested Bell pair across it.

**M20 · How does one layer count?** Assign the gate that touches the moving site.

**M21 · How do ranks accumulate?** Expand the sliced indices.

**M22 · Can unused sites hide rank?** Resolve them in local bases.

**M23 · What is the acceptance limit?** Compare available and demanded dimensions.

**M24 · Why use erased starts?** Rule out duplicate tests in one block.

**M25 · How much buffer is needed?** Check the backwards neighborhoods.

**M26 · Where does independence enter?** Condition on the entire circuit.

**M27 · What survives shared randomness?** Average the product bound.

**M28 · How many tests occur?** Compute the binomial generating function.

**M29 · What fixes the additive window?** Recover the factor m in the block probability.

**M30 · Which resource removes the barrier?** Compare the single rail with a spare rail.

[Overview](../README.md) · [Sources](../references/README.md)

## A noisy shift without visible flags

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2 and 3.3 alongside the existing milestones. Track the input occupying a new cut when a Pauli twirl splits a long run. Why is the extra site effectively replaced even with a reference?

[Work through the argument](../science/hidden-replacements.md).
