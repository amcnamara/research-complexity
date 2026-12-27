# Even a projection per pair attains the causal bound

The [causal upper bound](causal.md) used signed disagreements with changing predictions. There is a stronger version. Charge ordinary gates for reading a pair in the simplest possible way, choosing one of the two raw inputs by a Boolean selector. Allow free processing of the direct inputs, advice and earlier readings to produce each selector and the final local list. Then $`O(T\log\log n)`$ answers still suffice. Consequently the condition from [the local merger proof](reuse.md#a-common-center-at-a-merger) that **at least one** change at a prescribed center is invisible, with the choice depending on earlier values, does not by itself restore the full $H$ price. With a projection at least one change is invisible at every center for each fixed history.

Retain the same catalog size bound $`2^{h_0}`$, direct coordinates, pair order and conditional predictions as in [the fixed-order argument](causal.md#direct-positions-and-pair-order). Pairs of two uncertain coordinates are treated as there. Read the first coordinate and give the second one through the padded advice stream of length $`J=O(t)`$. Ignore those pairs for the following accounting. Call a prediction error **rare** if the predicted minority probability is below $`\tau=n^{-1/4}`$. For every true word, by the same candidate-count products,

* At most $`h_0`$ steps have any error.
* At most $`K=\lceil h_0/\log_2(1/\tau)\rceil=O(t)`$ steps have a rare error.

### Choosing a policy

A policy specifies for each pair number and each of the three possible remaining types which coordinate to read. The type records whether the first, second, or neither coordinate is uncertain. In the absence of an uncertain coordinate choose either side uniformly. Otherwise read the uncertain one with probability $`1-\alpha`$, the other with probability $`\alpha=1/\lceil\log n\rceil`$. Choose entries independently. This randomness is used only to prove existence of fixed tables.

For one word, compute the types from its true prefixes. At each step with any error require the policy to read an erroneous coordinate. A step with a rare error succeeds with probability at least $`\alpha`$. An error without any rare error must be on the unique uncertain coordinate and succeeds with probability $`1-\alpha`$. Distinct steps use independent entries. Thus success throughout has probability at least

```math
p=\alpha^K(1-\alpha)^{\lceil h_0\rceil},
\qquad
\log_2(1/p)=O(t\log\log n)
```

since $`\alpha h_0=O(t)`$. This bias is important. A fair coin on all mixed steps could cost order $`h_0`$ bits. Take $`\lceil(2h_0+1)/p\rceil`$ independent policies. The probability one of the at most $`2^{h_0}`$ words has none that succeeds is at most $`2^{h_0}\exp(-2h_0-1)\lt1`$. Fix a covering table. Give the index of one successful policy in the advice.

On a projection agreeing with its prediction, both predictions are correct. On a disagreement the unread coordinate is assumed correct unless this is a double error. Every double error includes a rare error. Give the at most $K$ double-error indices among the at most $`\lfloor h_0\rfloor`$ disagreements with the projections. As in [the first code](causal.md#one-answer-to-the-pair-and-a-short-record-of-mistakes), this uses $`O(t\log\log n)`$ bits. Correcting that coordinate by complementation recovers the entire pair, so induction gives the true history at the next step. Type information for the next pair is computed from this recovered history and the direct sample alone. The true future values are used only to choose advice, never as uncharged pair readings.

### What is paid

For a supplied selector $z$, the reading

```math
(x\land z)\lor(y\land\neg z)
```

uses at most four paid gates, hence at most $2N$ total over all pairs. All advice, including the local membership flags, costs $`O(T\log\log n)`$ queries on raw blocks with arity $B$. With free local processing the decoded local lists can be ordinary index strings of width $`O(Ls\log n)=o(N)`$. One may charge for every internal digit and the root decision in the [usual projection tree](controls.md#for-full-projections). With fan-in $`2^{\lfloor\log s\rfloor}`$ this adds $`O((L/s+1)s\log n)=o(T)`$ answers, still $`O(B)`$ arity, $`O(QB)`$ pins and $`O(n/\log n)`$ answer nesting. Thus both the decision and the full projection requirement fit the stated **relaxation**.

There is no paid implementation here for the history-dependent predictions and uncertainty tests, looking up the policy, tracking and correcting the errors, or turning the recovered local data into the compact list. Supplying all these signals for free is essential to the example. In particular, if a choice of endpoint for every pair could depend only on the answer vector and fixed positions held at a common background, each vector would miss one predetermined raw per pair. On a linear family of such pairs, the walk test of [the sampling proof](sampling.md#visiting-the-targets) applied just on those sources would force $`\Omega(H)`$ answers. The same holds with arbitrary dependence on directly read coordinates disjoint from the pairs, since the sample can leave all of them fixed. So freezing the policy's decisions before the readings does not give this construction.
