# How much access suffices to recover an index?

CLOCK · [literal interface](literal.md) and [paired censuses](tally.md) · candidate

**With the effective general recoder, even a positive nondeterministic range test for one source suffices.** For a single isolated instance the same inference, uniformly as a theorem about all such instances, costs exactly a complement closure. The two uses of uniformity have different hypotheses.

## One range

Assume $R$. Fix any recoding $`(V,F)`$ of the universal source $J$ in [the literal argument](literal.md). Use the range $`I=F(\mathbb N)`$, including outputs for indices with no accepting history. No test for which verifier descriptions have the promise is needed. The following are equivalent.

* $`\mathrm{NE}=\mathcal S`$.
* $`I\in\mathcal S`$.
* $`\mathbb N\setminus I\in\mathcal S`$.
* $`\{(t,m):F(t)=m\}\in\mathcal S`$.

All three access predicates are in $`\mathrm E`$. In particular $`F(t)\ge t`$ lets us find or exclude a preimage of $m$ by trying indices through $m$ and paying for complete unary evaluations. This costs polynomial time in $`m+2`$, including any oversized answer. Therefore the first assertion implies all the others. Graph access alone suffices by [the universal source](literal.md#one-universal-source-and-one-universal-decider).

For the remaining implications, $R$ implies $`\mathrm{Tally}(\mathrm E)\subseteq\mathcal S`$ by [the two separated counts](tally.md#necessity-by-two-separated-counts). Hence

```math
 \mathrm E\cap\mathcal S \text{ is closed under complement.}
```

Indeed take $`D\in\mathrm E\cap\mathcal S`$ and input $x$ of length $n$. Choose the next power of two $`k\ge n+1`$, so $`k\le2(n+1)`$. Certify the total number of strings of $D$ through length $k$ by the [dyadic tally encoding](tally.md#sufficiency-by-routing-accepted-indices-in-order). Exhibit exactly that many distinct strings of length at most $k$ in length-lexicographic order, omitting $x$, certifying every positive answer in $`\mathcal S`$. Reuse storage and impose the time and length bounds on every branch. A full list excluding $x$ exists exactly when $`x\notin D`$. There are fewer than $`2^{k+1}`$ entries. Single exponential time and quadratic space suffice even to recognize the negative side. In fact the whole procedure needs only the exact counts through those sparse endpoints.

Apply this to either side of $I$. Now scan $`0,\ldots,m`$, nondeterministically certifying a correct bit at each index using the two machines. For $`F(t)=m`$ require a hit at $m$ and exactly $t$ hits strictly before it. No false bit has a successful path. A sequence of true bits has a joint successful path. Binary loop counters take linear space and the certificates are sequential, so this graph test is in $`\mathcal S`$ even with arbitrarily long gaps. A deterministic range test in the same bounds would already supply both sides without $R$.

Thus among effective compilers, adding a positive test just for this one range is necessary and sufficient for the full collapse. A separate program for that one binary language suffices. There is no simultaneous requirement over descriptions. The same proof applies to one-sided access to the binary bits of $F$, or to either inequality test on the graph, since these too are $`\mathrm E`$ predicates. With direct inverse certificates one can even leave every rejected output unspecified as in [the literal comparison](literal.md). A test of **accepted lengths only** is always available by the window simulation and need not tell us how many skipped image points intervene.

## An isolated recoding with long gaps

Fix $`H\in\mathrm E\cap\mathcal S`$ on indices and write $`h_z=[z\in H]`$. We build an actual blank source and ordinary promised verifier. The verifier will ignore the individual bits. The positive range test uses only the positive test of $H$.

Use the [literal timer](../logic-clock-count/literal.md) $`P(z)=T_r(z)`$ for a trivial always-yes predicate, at a sufficiently large fixed depth $r$ chosen below. Apply the [literal fill](../logic-clock-count/fill.md) with $`G(j)=2^{4p}(j+1)^{p+2}`$. This gives a promised verifier with

```math
 B=\{G(P(z)):z\ge0\}.
```

Take all $`G(j)`$ as candidate image points. Keep every point except that $`G(P(z)+1)`$ is kept only if $`h_z=1`$. The gaps of $P$ exceed two, so this rule never removes a point of $B$. Let $F$ enumerate the retained points in increasing order from index zero.

* Its gaps grow without bound. To compute $`F(t)`$ it suffices to scan $`j\le2t+1`$ because omissions are isolated. Testing each omission by deterministic simulation of $H$ and writing the result take polynomial time on unary $t$.
* To recognize the range in $`\mathcal S`$, first invert the fixed polynomial $G$ by binary search, testing equality. Detect $`j=P(z)+1`$ in the same way. These computations require only linear space and polynomial time on binary inputs. On a special point certify $`h_z=1`$. At the other points of the candidate image accept unconditionally.
* The required source indices are exactly

```math
 a_z=P(z)-z+\sum_{u\lt z}h_u.
```

There are precisely $`z-\sum_{u\lt z}h_u`$ omitted points before $`G(P(z))`$. Hence $`F(a_z)=G(P(z))`$ and the source set $`A=\{a_z:z\ge0\}`$ has the full exact image $B$.

**Realizing $A$ at those times.** On a binary time $s$, find the possible $z$ by binary search in the disjoint intervals $`[P(z)-z,P(z)]`$. Disjointness follows directly from the literal formula for $`r\ge2`$, since $`P(z+1)-P(z)\gt z+1`$. Evaluate the sum by the deterministic $`\mathrm E`$ procedure. This costs a polynomial in $`z+2`$ of degree independent of $r$, plus a fixed polynomial in $`L(s)`$ for the search and arithmetic. Choose $r$ larger than that first degree. Since $`s\ge P(z)-z`$ for candidates, the cost is $`o(s)`$, also on no instances. Use the [depth-one residue timer](../logic-clock-sparse/return.md#fitting-exactly-the-desired-number-of-ticks) with $`s=14n+7+u`$, $`n\ge2`$, $`0\le u\lt14`$. Its timed portion supplies $`7n+3`$ ticks. Run this test including input conversion, latch and stop at the specified time. Treat the finitely many smaller times by fixed paths and disallow their timer choices. The growth bounds give an effective threshold from the deterministic clock. No assumption on space for this source is used.

**Where the negative test enters.** Suppose $`A\in\mathcal S`$. To certify a proposed $`a=a_z`$ require both of the following.

1. Exhibit $`z+1`$ distinct source hits at or below $a$ using the assumed procedure for $A$. This forces $`a\ge a_z`$.
2. Exhibit $a$ distinct range hits strictly below $`G(P(z))`$ using just the positive test. This forces $`a\le a_z`$.

All lists can be increasing and sequential. Restrict $`a\le P(z)`$, so time and space fit the simultaneous bounds on $`\sigma(z)`$. Certify both $`a_z`$ and $`a_{z+1}`$. The identity

```math
 a_{z+1}-a_z=P(z+1)-P(z)-1+h_z
```

now tests $`h_z=0`$ in $`\mathcal S`$. Graph access alone would also give this conclusion, by checking $`F(a)=G(P(z))`$.

Consequently each of the following **universal assertions about isolated instances** is equivalent to closure of $`\mathrm E\cap\mathcal S`$ under complement.

* Positive range access in $`\mathcal S`$ suffices for graph access in $`\mathcal S`$.
* Positive range access in $`\mathcal S`$ suffices to put the recoded source spectrum in $`\mathcal S`$.

Sufficiency follows by the two-sided scan, using the closure premise in place of the effective compiler. The construction proves necessity. It also explains why enumerating a guessed increasing list of positive range points without a total is insufficient as a proof. Such a list may skip an earlier point.

## How little movement can hide an unrestricted bit?

Drop the positive range test and take any $`H\in\mathrm E`$. On branch $z$, the literal timer computes $`h_z`$ with sufficient slack and takes one extra forced step just when it is one. This gives exact accepting times $`P(z)+h_z`$. Use the same promised target $B$ as above, made from a dummy procedure at the same large depth. Set $`F(s)=G(s)`$ except at the following disjoint pairs.

```math
 F(P(z))=G(P(z))-h_z,\qquad
 F(P(z)+1)=G(P(z))+1-h_z.
```

The gaps of $G$ on both sides exceed two. This map is strictly increasing including at the two exterior boundaries and is unary polynomial-time. The only source hit of the pair goes exactly to $`G(P(z))`$. Against the binary-easy baseline using zeros for all $`h_z`$, the perturbation is at most **one** everywhere. Reading the source spectrum at $`P(z)+1`$ recovers $H$. Thus an inference to $`\mathcal S`$ for every isolated recoding even with this small perturbation would imply $`\mathrm E\subseteq\mathcal S`$. The baseline is piecewise defined. This example does not refute the literal polynomial theorem or separate the ordinary classes.

## Verification of the count arguments

Run `python3 -B recoding.py` from this directory. The [arithmetic check](recoding.py) exhausted 4,104 Boolean blocks, 1,022 complementary count pairs and 256 patterns of eight optional holes and one-unit shifts. It also checked 14,406 distinct tally addresses, both ends of 48 scale intervals and a late increase of a sampled exponent. The ordinal inequalities at actual, preceding and following guesses in the hole example exercise the need for both bounds. Polynomial sizes in this check are symbolic examples. It does not generate a compiler or test a class inclusion.

From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` with the path to [Census.lean](Census.lean) prefixed by `../`. Lean 4.19.0 proves within-block bounds and strictness, ordered equality of the accepted positions with the slots and their arithmetic formula, uniqueness from complementary lower bounds and completeness of a full-length sublist. All printed axiom sets are subsets of `propext`, `Classical.choice` and `Quot.sound`. The self-application, bounds on resources, machine constructions and class consequences are hand arguments. These results have no independent review here.
