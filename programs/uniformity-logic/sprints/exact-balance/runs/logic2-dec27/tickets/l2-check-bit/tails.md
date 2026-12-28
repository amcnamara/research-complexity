# Can two actual threshold replies reverse?

CHECK · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Pinned grid proof](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies)

**No, once the tests share the stated seed distribution and satisfy the bit guarantee.** This is a check of a possible failure mode. The parent already tolerates reversed replies under a weaker set of inequalities. Its reduction and exponent choices need no change.

## A population bound

Use $`M=2q^2`$ sample indices. Let $`U=2^r`$, let $A$ be the number of positive words, and let $N$ denote the number of seeds. For each seed $s$ write $`Z(s)`$ for the number of positive **indices**, so equal positive words at different indices contribute repeatedly. The threshold at $i$ is $`2iq`$. All thresholds refer to this same population.

Set $`D(s)=U Z(s)-MA`$ and $`w=qU`$. The [second moment](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies) from the ordered pair counts gives

```math
V=\sum_s D(s)^2=2Nq^2A(U-A),\qquad
2V\le Nw^2.
```

The slack in the inequality is $`Nq^2(U-2A)^2`$. For any $`i\lt j`$ take $F$ to be the seeds failing at $i$, and $P$ those passing at $j$. For every $`x\in F`$ and $`y\in P`$,

```math
D(y)-D(x)\ge 2w,\qquad D(x)^2+D(y)^2\ge 2w^2.
```

The first inequality uses the distance between consecutive thresholds. The second follows by adding the square of the sum to the square of the difference.

Choose $`m=\min(|F|,|P|)`$ points on each side. Pair them arbitrarily. They are all distinct, so $`2mw^2\le V`$ and # Can two actual threshold replies reverse?

CHECK · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Pinned grid proof](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies)

**No, once the tests share the stated seed distribution and satisfy the bit guarantee.** This is a check of a possible failure mode. The parent already tolerates reversed replies under a weaker set of inequalities. Its reduction and exponent choices need no change.

## A population bound

Use $`M=2q^2`$ sample indices. Let $`U=2^r`$, let $A$ be the number of positive words, and let $N$ denote the number of seeds. For each seed $s$ write $`Z(s)`$ for the number of positive **indices**, so equal positive words at different indices contribute repeatedly. The threshold at $i$ is $`2iq`$. All thresholds refer to this same population.

Set $`D(s)=U Z(s)-MA`$ and $`w=qU`$. The [second moment](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies) from the ordered pair counts gives

```math
V=\sum_s D(s)^2=2Nq^2A(U-A),\qquad
2V\le Nw^2.
```

The slack in the inequality is $`Nq^2(U-2A)^2`$. For any $`i\lt j`$ take $F$ to be the seeds failing at $i$, and $P$ those passing at $j$. For every $`x\in F`$ and $`y\in P`$,

```math
D(y)-D(x)\ge 2w,\qquad D(x)^2+D(y)^2\ge 2w^2.
```

The first inequality uses the distance between consecutive thresholds. The second follows by adding the square of the sum to the square of the difference.

Choose $`m=\min(|F|,|P|)`$ points on each side. Pair them arbitrarily. They are all distinct, so $`2mw^2\le V`$ and 4m\le N`$. A zero reply at $i$ requires more than a third to fail there, and a one reply at $j$ requires more than a third to pass there. Both together contradict the bound. Thus at most one threshold can have population strictly inside the promise gap, and every valid reply vector is an initial segment of ones followed by zeros. This conclusion allows a different free choice at every length, including infinitely often.

The proof requires both the second moment and the common statistic across thresholds. Under just the parent's pointwise forced implications, take $`q=8`$ and $`A/U=7/16`$. Both indices three and four are unconstrained. The reply word `1101000` meets those implications and still gives the required readout. The 1,650 nonmonotone stress cases of [the pinned script](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/controls.py) similarly test the weaker readout conditions. They are not observations of actual threshold populations.

## Verification

[Tails.lean](Tails.lean) proves the moment budget from the equality, the two-tail bound for arbitrary finite sets with the indicated separation and the impossibility of reversed replies from the two strict mass inequalities. It sums over the full product of two equal-sized subsets instead of choosing a pairing. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report `propext`, `Classical.choice` and `Quot.sound` for `fromMoment`, `twoTails` and `noReversal`. The common statistic and its moment remain hypotheses of this check.

[profiles.py](profiles.py) counts actual seed multiplicities for synthetic sets of positive words, with no acceptance search.

* At $`r=4,q=2`$ it groups the unused seed bits and checks the empty, two singleton, clustered and full populations. One singleton label is supplied twice. On the full population, deduplicating equal words within the sample would lose the threshold on 448 effective seeds.
* For $`q=4,8`$ it takes $`r=M/2-2`$, leaving one unused bit. The corresponding lengths are 14 and 62. It tests all 256 predicates on the first three letters at each length. For every mask prefix, a polynomial per previous two letters counts all window continuations by hits. The radix $`2^{M+3}`$ exceeds the total $`2^{M+2}`$ of relevant window strings. Multiplication by the number of unobserved completions restores the full seed population.
* In total 517 populations passed the exact moment, threshold and readout checks. There were 6,144 pairs of distinct thresholds. Of the populations, 380 allowed a free reply, giving 897 actual reply vectors across cases. None reversed.

These finite parameters test the identities. They do not certify an asymptotic onset or the size of a particular interpreter.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bit
python3 -B "$here/profiles.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Tails.lean"
)
```
