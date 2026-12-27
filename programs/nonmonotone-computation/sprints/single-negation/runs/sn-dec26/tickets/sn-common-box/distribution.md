# A pair chosen before the lists

Use the full model of [the simultaneous estimate](proof.md#statement). There are two different guarantees. One independent pair of distributions can make comparisons with small reverse weight rare for every cheap list. Each prescribed collection of lists may then have its own hard product, even after discarding substantial probability on both sides. The second conclusion uses (6).

## Input and cost

Use [SYNTH's directed comparison, (2)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#the-positive-comparison) at `a9706a6` as an additional input. Its conclusion gives distributions $`\mu,\nu`$ on minimal winners and maximal losers, chosen before the lists. For every positive circuit of size $c$ with acceptance rates $`p,q`$ on the respective distributions,

```math
\frac{(p-q)_+^2}{\min(p+q,2-p-q)}
\le \frac{K d^3(1+c)}{M+1}
\qquad (12)
```

with $`0/0=0`$ and absolute $K$. The use of (12) is confined to this additional comparison. The earlier [greedy one-sided estimate (9)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md#what-survives-after-rewriting) alone gives even better length factors for the next subsection on its own pair of sets. It does not supply the two-sided conclusion below on retained subsets.

## Rare exceptions for every list

In one list $i$ orient all pairs with $`B_i\le bg_i`$ as in [the shared circuit lemma](neighbors.md#setup). For a set $S$ of losing centers write $`N_i^+(S)`$ for all winners reached by an outgoing edge from $S$. OR the prepared corrections at these centers. This rejects every loser and accepts at least $`N_i^+(S)`$. Since $`q=0`$ its score on the left of (12) equals $p$. Similarly AND the corrections at winning centers, giving $`p=1`$ and score $`1-q`$. Thus for any nonempty set of centers on just one side and opposite marginal $`\sigma`$,

```math
\sigma(N_i^+(S))
\le O(d^6)\frac{(1+b)T_i+|S|}{M+1}.
\qquad (13)
```

The shared price is charged once. For $`(1+b)T_i\ge2^m`$ the bound follows directly from $`M\le 2(2^m-1)`$. On independent draws $`y\sim\mu`$ and $`z\sim\nu`$, average the singleton case over each possible source side of the directed edge and sum over lists. Since $`T_i\ge1`$,

```math
\Pr[\exists i:\ B_i(y,z)\le b g_i(y,z)]
\le O(d^6)\frac{(1+b)\sum_i T_i}{M+1}.
\qquad (14)
```

The order of choices matters. A point may have a long list of incoming edges. Independence is what permits using the opposite marginal in the average. This bound concerns the probability of a union, with no cost for computing memberships in the input sets.

## A hard product remains after trimming

Choose any $`Y'\subseteq\mathrm{supp}(\mu)`$ and $`Z'\subseteq\mathrm{supp}(\nu)`$ with masses at least $`3/4`$ each. They may depend on all the prescribed lists. If their minimum separator price is $`M'`$, that separator has $`p\ge3/4`$ and $`q\le1/4`$. The denominator in (12) is at most one. Therefore

```math
M'+1\ge (M+1)/(4Kd^3).
```

Let $`R'`$ maximize the positive separator price of eligible products within $`Y'\times Z'`$, keeping the original lists and base charge. The promise version of (6) on these points gives

```math
M+1\le O(d^{29}t^6)\left((1+b)\sum_i T_i+R'\right).
\qquad (15)
```

In particular if $`t,b`$ are polynomially bounded and $`M/\sum_i T_i`$ grows faster than every polynomial, every such trimming eventually leaves a product requiring $`\Omega(M/(d^{29}t^6))`$ gates and reversed above the prescribed ratio for all lists. The product itself need not have a specified mass. Neither (13) nor (14) alone yields (15) by deleting sparse exceptions.

As a control, targeting one named winner with its minterm of weight $`\sum_j w_{ij}/b`$ makes all pairs at that winner fail the strict reverse test in list $i$. This costs at most $`(a+m)T_i/(ab)`$ extra and preserves all unit gaps. It can be done after seeing a proposed product. Thus these guarantees keep the distributions fixed while allowing the product and exceptional edges to depend on the lists.
