# Two calls suffice, one call forces too many lengths

## Result and access assumptions

Keep the [source-query model](groups.md#access-and-correctness), but allow **both orientations** of an exchange to compute. Require the original three events to be equivalent for every clocked source and every unary bound.

1. Some digraph through the bound has two labellings with different source answers.
2. Some directed path through the translated bound has two labellings with different target answers.
3. There is such a path whose labellings differ by swapping just `1,2` in the first two positions.

The target must vanish off directed paths. We impose no condition on the answers of two equal-valued mates. The query cap $q$ applies to each labelling separately. The translation is deterministic, with one size map and no access to the source except its answer bits. In particular it cannot specialize the tests after reading the source code or doing uncharged preprocessing. All queries can be clocked as in [the first reduction](path.md). A lower bound here applies only under this access restriction.

For size $u\ge2$ write $N=2^{u^2}$, let $C$ count isomorphism classes of the labelled matrices and put $R=(u+1)2^{u^2-u}$. We have $C\le R$ by sorting the diagonal.

* **One query** per labelling requires at least $(N-4)/u!$ distinct path lengths through the bound. Even allowing an arbitrary exchange witness cannot give a polynomial vertex bound.
* **Two fixed queries** per labelling suffice with polynomial size and the designated exchange. More generally, for each fixed $q\ge2$, asymptotically $N/q$ designated pairs suffice and are necessary in the worst case, measured before rounding to factorials. This leading cost holds even against adaptive tests.
* At $u=12$ the optimum for $q=2$ in this model is 39 vertices for either query rule. The [40-vertex lower bound](groups.md#a-strict-vertex-saving) for fixed queries requires the other orientation to be forced to zero along with all non-`1,2` prefixes.

## Why one query fails

Fix all source values outside size $u$ to zero. At one target length, each labelling now has a constant answer or returns a source bit, possibly negated. On invariant sources the bits on distinct isomorphism classes can be set independently. Every such table extends to a clocked evaluator by finite lookup.

Condition 2 forces all labellings of that length to compute the **same function** on invariant tables. A constant cannot equal a signed coordinate as a function on that cube. Two signed coordinates agree throughout the cube exactly when they have the same sign and class. Consequently at most one source class can affect variation at this length, even on arbitrary tables. Changing a single bit inside any nontrivial class must cause variation at some length. There are $N-4$ matrices in nontrivial classes since only a constant diagonal and constant off-diagonal give a fixed matrix. Each class contains at most $u!$ matrices. This proves the length bound, superpolynomial by $u!\le u^u$.

Both directions of the specification matter. If only condition 3 had to match condition 1, encode a pair $(G,p)$ in the [suffix](path.md#using-the-full-permutation-of-a-suffix) and return $E(G)$ on one orientation and $E(G^p)$ on the other. One call on each side works for that variant. For the invariant predicate “there is a loop”, an empty matrix and a fully looped diagonal give different answers across pairs of the same length, violating condition 2.

## Compiling the branch into the orientation

Use the [grouped slots](groups.md#uniform-construction) with the adaptive count $S_A$. Each slot first queries a head bit $a$. It has two fixed lists of at most $q-1$ further queries, selected by $a$. The adjacent comparisons for sorted roots are the special case of two identical lists. Give each legal suffix two programs.

| First labels | Fixed reads | Return 1 exactly when |
|---|---|---|
| `1,2` | Head and zero-branch list | $a=0$ and some list bit is one |
| `2,1` | Head and one-branch list | $a=1$ and some list bit is zero |

Reject every other prefix and all unused slots. Each row chooses all queries **before** reading any answer. The two rows cannot both accept, and their difference is the adaptive test. Thus invariant sources give zero everywhere, while every positive test yields its designated exchange. This verifies conditions 1–3. The two evaluations together can use more than $q$ queries. Each is separately within the cap. The size map and its strict growth, inverse and bit costs are unchanged.

## A lower bound that allows both sides to compute

Let $B$ count all designated pairs through a bound $V$, so $`B=\sum_{i=0}^{V-2} i!`$ for $V\ge2$. Then

```math
qB\ge N-C\ge N-R.
```

To see this, hold the source zero outside size $u$ and pin one member of each isomorphism class to zero. On the remaining $N-C$ coordinates invariance is equivalent to the all-zero assignment. Pinning is a proof device, with no need for an efficient procedure to find the classes. A test querying a pinned value can just follow its zero branch.

For each designated pair write $f_i,g_i$ for the two output bits as functions of the free coordinates. A decision tree of depth at most $q$ has degree at most $q$ over the two-element field. At each query multiply the two branch polynomials by $1+x$ and $x$ respectively and add. Thus the indicator of simultaneous agreement is

```math
\prod_{i=1}^B (1+f_i+g_i).
```

Its degree is at most $qB$. The formula uses **addition** of the two sides of an exchange. A product of their two output polynomials would cost up to twice that degree. By conditions 1 and 3, simultaneous agreement on the pinned cube holds only at zero and holds there. Every monomial missing some coordinate has even sum over the cube by pairing its two values on that coordinate. The indicator has odd sum, proving the bound. This argument allows arbitrary answers away from the designated pairs and even uses only conditions 1 and 3.

Together with $`S_A\le N/q+uR`$, this proves the slot estimate. At $u=12$, $q=2$, the exact inequalities $`2\sum_{i=0}^{36} i!\lt N-R`$ and $`S_A\le37!`$ give 39 vertices. The same proof gives 164, 218 and 300 at $u=31,37,45$ respectively.

## Verification and limits

Run `python3 -B exchange.py` here. [The program](exchange.py) checks 8,024 assignments on the distinct queried coordinates of legal tests for $u=2,3$ and $q=2,3,4$. It checks mutual exclusion of the two orientations, identity with each adaptive test, the orbit signatures of signed single queries, the loop counterexample and the four exact factorial bounds. These supplement [the grouped tests](groups.py).

In [Blocks.lean](Blocks.lean) under the [pinned command](blocks.md#formal-coverage), `PathBlocks.Exchange.degree_agree` and `exchange_lower` cover a list of pairs of arbitrary adaptive trees on a Boolean cube. The premise of the latter is equality of the agreement indicator with the all-zero indicator on a duplicate-free list of coordinates. The degree predicate uses XOR sums of functions of at most the stated number of coordinates. The proof checks closure, cancellation of each summand with a missing coordinate and odd parity at a singleton. The respective `#print axioms` reports are `propext, Quot.sound` and `propext, Classical.choice, Quot.sound`. Pinning graph classes and constructing the compiler are hand arguments.

The polynomial method is standard. Compare [Buhrman and de Wolf, 2002](https://doi.org/10.1016/S0304-3975(01)00144-X) on decision trees and polynomial degree. Here the two-element field lets one charge the maximum depth across the two sides in each pair. No prior theorem is assumed for the path translation. No priority claim, restriction on general inspectors or decision-time lower bound follows.
