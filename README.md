# How fast can a lossy quantum shift run?

A one-site shift sends each qudit to its neighbor. Why should it ever need more than one layer? On a full ring the unknown inputs occupy every site. Each scheduled erasure opens a place for the information moving back through the circuit.

For independent loss probability p strictly between zero and one, the minimum depth at fixed channel error is **log n divided by −log(1−p), up to an additive constant**. A classical controller sees the mask before the circuit. The unitary layers have no spare sites.

Three consecutive surviving outputs after a lost site can be filled by three successive SWAPs, starting at the far end. A reference test shows why two layers cannot reliably do this on many separated stretches, even with arbitrary two-site gates.

## What happens inside the depth window?

For flagged shifts the optimal half-diamond error is 1 − exp[−(1−q⁻²)np(1−p)^(d+1)] + o(1) throughout the bounded crossover window.

[Read the argument](science/critical-window.md) · [Check the example](verification/check_critical_window.py)

Run `python3 verification/check_critical_window.py` from the repository root.

## Read and reproduce

- [Model and theorem](science/results.md) · [The moving cut and the probability of a long run](science/moving-cut.md)
- [Learning guide and 30 milestones](learning/README.md) · [Bibliography and comparisons](references/README.md) · [Reader map](llms.txt)
- Run `python3 verification/check.py` from the repository root. [Requirements and expected output](verification/README.md)

## A noisy shift without visible flags

With independent replacement by I/2 at rate 3/4, depth at fixed half-diamond error in (0,1) is asymptotic to ln(n)/ln(7).

The moving cut bounds transfer through a clean interval and a reverse SWAP sequence implements short runs. See also [Chiral-Index-Under-Noise](https://github.com/GoGoKo699/Chiral-Index-Under-Noise). The noisy Pauli transfer identifies a Bell statistic for the averaged channel and separates exact index recovery from simulation cost.

[Result and argument](science/hidden-replacements.md) · [Reproducible checks](verification/check_hidden_replacements.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
