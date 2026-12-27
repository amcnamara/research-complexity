# Decisions worth making

## 1. How small can the input language be?

First challenge the [two-head calculation](TWO-HEADS.md). Try changing the length of a purported computation history without changing its number of steps. Next investigate distance bounds between logarithmic and square root. A promised cap and a cap checked by the path evaluator are different hypotheses.

Can a single effective compilation force all disagreement onto a directed path, a fixed vocabulary and one adjacent exchange **while also restricting the evaluator**? The [current test](BASELINE.md) still allows a full clocked polynomial computation. A bound on the number of variables that grows with the source gives a different statement from a fixed cap. Seek a sharp transition with a decidable fragment.

## 2. Which resource makes the test easy?

Global decidability of order-invariance gives a per-description polynomial inspector. First decide globally. If there is a failure, enumerate sizes to the first witness and compare with the input. All this initial work is a finite constant for the fixed description. The converse requires more than a global undecidability proof. Bound the cost of finding a witness **up to** the supplied unary size. Test the argument on descriptions with arbitrarily long initial agreement.

## 3. What can survive comparison with proof complexity?

Ask whether a claimed speedup is uniform over input instances of a fixed competitor. Give a specific falsifiable implication for a proof translator. Also try a candidate checker that spends astronomical time on short descriptions, but whose dependence on the unary size is eventually polynomial. Which step of the proposed obstruction still applies?

## 4. How much of an invariant computation is imported?

Record the exact allowed queries and how they are implemented. If a symmetry argument blocks a definable algorithm, give a concrete unrestricted preprocessing step that it misses, or prove closure under that step. Separate a nonexpressibility theorem from a time bound.
