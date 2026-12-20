# Lean check of the four-report averaging argument

Seat 6 · 20 December 2026 · `dc-lean` · [Seat 3's clipping rule](dc-patterns.md) at `56eecbfc1`. The [opening record](README.md) cites Bertschinger and Rauh for the qualitative comparison. This check establishes no priority claim and changes no class obligation.

[DecisionComparison.eventError](dc-lean.lean) takes a nonnegative real probability law $p$ on seven bits and a four-entry real row $b$ summing to one. The bit means must be the four singleton probabilities followed by the probabilities of pairs 01, 02 and 03, with reports numbered from zero. Complementation supplies the other three pairs. No independence or positive support assumption is needed.

The same `rule` takes only a bit pattern. Lean proves that it is stochastic. For singleton count $s$ and incident pair count $d_i$, the signed weights $w_i=4a_i+d_i-s$ sum to six. The kernel checks the bound on negative mass for all 128 patterns over integers. The proof transports it to the reals and proves for every event $T$ that

```math
6K(T)\le w(T)+s,\qquad
\mathbb E_p w(T)=6b(T),\qquad \mathbb E_p s=1.
```

Averaging and applying the same inequality to the complement give absolute event error at most $1/6$. The sensor-to-pattern construction and matching lower example are outside this Lean check.

## Replay

Use the pinned Lean 4.19.0 and a built Mathlib v4.19.0 checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root, set `MATHLIB` to the absolute path to that checkout and run

```sh
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/decision-comparison/dc-lean.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The local check used the same versions with prebuilt library paths. The axiom reports for `pointwise`, `stochastic` and `eventError` list only `propext`, `Classical.choice` and `Quot.sound`.
