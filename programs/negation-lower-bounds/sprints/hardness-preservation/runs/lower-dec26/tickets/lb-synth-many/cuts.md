# Separate regions by successive cuts

SYNTH · candidate for [family](../../../../../../OBLIGATIONS.md). We first obtain the sharp order for a bounded number of outside regions per clause. For unbounded incidence, truncating just the width at order $L$ is expensive. An adaptive exposure gives a smaller loss.

Use [the assigned law, definition (1) and price](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md) with $`A\ge1`$ fixed. For $`L=\log_2 n`$, $`\ell=\log_2 L`$ take $`L\le N\le L\ell^{3/2}`$. Each of at most $N$ mixed clauses has the form $`r_i\lor p_i`$. Its single predicate $`p_i`$ reads region $`H_i`$ of the prescribed partition. The disjunction $`r_i`$ may use any signed literals **outside** $`H_i`$. The count $u$ below bounds the number of other regions per raw part. It does not count signs or repetitions. All models below allow additional pure conjuncts as in the earlier count comparison. Let $`M(F)`$ denote the minimum number of conjunctions of original raw parts needed to cover half the accepting mass using whole-slice implications.

For any term of price at most $`n^A`$ and mass at least $`n^{-A}`$, with $`u\ge1`$,
```math
 \log_2 M(F)
 \le O_A\!\left(\sqrt{NL\min\{u,1+\log_2(N/L)\}}\right). \qquad (8)
```
For any constant $`u\ge1`$, the worst case is therefore $`\Theta_{A,u}(\sqrt{NL})`$. Indeed [the matching construction, (15)–(18)](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#matching-lower-bound-by-blocked-disjointness) already works with one outside region **per clause** if each short slot is placed inside a region. To see the density point carefully, one can instead use one second large fixed region for **all** the slots. The following verification avoids assuming the weight in that second region is fixed.

Select two regions of size $`\Theta(b)`$. They exist by the region count and total size, even after removing the first largest. Use the original addresses in the first. In the second, the fraction of ones lies within $`1/\ell`$ of $`\sigma=p/m`$ except on mass $`2^{-\omega(L)}`$ by the [support comparison (17)](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#price-of-moving-to-the-planted-law) and the product binomial tail. For clarity, (17) with arbitrarily large fixed exponent gives an error smaller than every fixed inverse polynomial, since $`b/\ell^2\gg L`$ and $`|\beta-\sigma|=O(k/m)`$. Inject all the outside slots uniformly into this second region. At any fixed typical input expose only the addressed slots in turn. The failure probability of the next is at most $`(1+o(1))q`$ with $`q=\zeta^a`$ of that construction. Indeed the per-position upper bound is $`\zeta+1/\ell+O(sa/b)`$ where $`s=O(\sqrt{NL})`$ and $`a=O(1+\log_2\ell)`$. Raising to power $a$ has relative loss $`1+o(1)`$. This gives an injection of density at least $`(1-2^{-\omega(L)})(1-(1+o(1))q)^s`$, still above $`n^{-A}`$ by the slack in $`s=\lfloor LB/64\rfloor`$ there. The coverage argument (18) holds for every injection into this region by exactly the same small support estimate. This also gives the lower direction for every larger $u$.

## One outside region first

Work under independent bits of bias $`\beta`$ with no acceptance conditioning. List choices of an index set $I$ such that $`r_i`$ is true for every index in it and $`p_i`$ is true for every other index. This stronger property implies coverage by $`G_I=\bigwedge_{i\in I} r_i`$ on the slice. Extra implications can only help. A clause settled to be raw-true may be put in $I$, a clause with empty raw part left out. Pure raw requirements can always be included. Pure regional requirements hold on accepting inputs.

For one other raw region, regard a clause as an edge directed from its predicate region to its raw region. A cut with each region independently on either side with equal probability captures each edge from left to right with probability $`1/4`$. Choose a cut capturing at least that fraction of **all remaining edges counted with multiplicity**. Group those edges, remove them and repeat on the others.

For a group of $j$ edges, all predicates read the left side and all raw parts the right. Apply [the one-sided product lemma](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#a-one-sided-form-of-the-product-bound), from [Hunter, Milojević, Sudakov and Tomon, Lemma 3 and the proof of Theorem 2](https://arxiv.org/pdf/2603.19490v1#page=3), to the two failure sets on these indices. For $`D=\lceil(2A+8)L\rceil`$ we have a list of log size at most $`C\sqrt{jD}`$ missing passing mass at most
```math
 2(2+\log_2(j+1))2^{-D}. \qquad (9)
```
The scale includes $`j\le D`$ by enumeration. A leaf rectangle yields a single choice by taking all indices with raw part true throughout its raw factor. Every other index has a raw counterexample there, hence its predicate holds on the whole other factor. Omit empty rectangles.

Take the **Cartesian product** of all group lists, uniting the chosen index sets. A passing input missed by this combined list is missed in some group. Sum (9) over at most $N$ groups under the original product measure. In particular, at a later cut one does not require independence conditioned on passage of the earlier cuts. For the log cost, if $`n_s`$ edges are still present immediately before step $s$ starting at zero, then $`n_s\le N(3/4)^s`$. Thus even $`\sum_s\sqrt{n_sD}=O(\sqrt{ND})`$.

## Several other regions

When each remaining raw part meets at most $v$ regions outside its predicate region, put each region on the left independently with probability $`1/(v+1)`$. A clause is captured when its predicate region is on the left and **all** its raw regions are on the right. The captured fraction for some cut is at least
```math
 \frac{1}{v+1}\left(1-\frac1{v+1}\right)^v
 \ge \frac1{\mathrm e(v+1)}=\delta . \qquad (10)
```
Let $`j_s=n_s-n_{s+1}`$ be the group size. Charging $`\sqrt{n_s}`$ at each step would lose a factor of order $v$. Instead
```math
 \sqrt{j_s}
 \le \frac{2}{\sqrt\delta}
       (\sqrt{n_s}-\sqrt{n_{s+1}}),\qquad
 \sum_s\sqrt{j_sD}\le 2\sqrt{ND/\delta}. \qquad (11)
```
Indeed the difference of square roots is at least $`j_s/(2\sqrt{n_s})`$, and $`j_s\ge\delta n_s`$. This gives the $u$ bound in (8) using $`v=u`$. The error accounting and whole-slice passage are unchanged.

## Remove large width on a product input

We can instead take $`v=O(1+\log_2(N/L))`$ after the following preprocessing. This preprocessing only builds an input-independent family of choices. It need not be carried out on a winner.

Put $`t=\lceil\sqrt{N/L}\rceil`$, $`w=\lceil C_0\log_2(2t)\rceil`$, where $`C_0`$ is a sufficiently large absolute constant. Normalize every raw clause by removing repetitions and settling complementary literals. Expose a bit in more than $t$ still undecided raw parts, breaking ties in a fixed way. At least half of these occurrences have one sign. With conditional probability at least $`1/64`$ the new bit satisfies this sign, settling more than $`t/2`$ clauses. Simplify and repeat until no such bit remains. The other bits are independent on each finished transcript. With $`C_A`$ sufficiently large, truncating at $`T=\lceil C_A N/t\rceil`$ queries loses probability at most $`2^{-D}`$. Indeed the number of favorable answers dominates a binomial of parameters $`T,1/64`$ by independent uniforms and dummy trials upon stopping. Continuation requires fewer than $`2N/t`$ favorable answers. Use $`N/t\ge L/2`$ and the binomial lower tail.

In any finished transcript call the remaining raw parts with more than $w$ distinct bits wide. Write $Z$ for their number of failures. Each has failure probability at most $`(63/64)^w\le(2t)^{-4}`$. Each free bit has at most $t$ uses. For $`z=2t`$, the bounded-read Hölder bound of [Finner](https://doi.org/10.1214/aop/1176989534), or [the coordinate proof](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/shared.md#a-typical-set-for-dependent-disjunctions), gives
```math
 \mathbb E z^{Z/t}
 \le (1+(z-1)(2t)^{-4})^{N/t}
 \le \exp(N/(8t^4)). \qquad (12)
```
For $`R=\lfloor C'_A N/(t\log_2(2t))\rfloor`$, Markov at $`Z\gt R`$ gives probability at most $`2^{-D}`$ by choosing $`C'_A`$ large, since $`N/t^2\ge L/4`$. No factor for the transcript count enters this error, as it holds conditionally on each finished transcript.

List the at most $R$ failing wide indices, orienting them to the predicate and all other wide indices to raw. The log number of possible sets is $`O_A(N/t)`$. For $`1\le R\le N/2`$ use $`R\log_2(\mathrm e N/R)`$ and the definition of $R$ (or monotonicity of this expression up to $N$). When $`R\gt N/2`$, $t$ is bounded in terms of $A$. The empty choice costs nothing when $`R=0`$.

For each finished transcript apply (10)–(11) to the remaining short clauses with $`v=w`$. The conditional product law is still valid even if some predicate bits were exposed. **Do not** first condition on the set of wide failures. Pair every wide choice with every short choice. Restore the original indices in all conjunctions, including every raw part already satisfied on the transcript. This never asks for a new raw clause or for a transcript test in $G$. The logarithm of the combined number of choices is at most
```math
 T+1+O_A(N/t)+O(\sqrt{wND})=O_A(\sqrt{NL(1+\log_2(N/L))}). \qquad (13)
```
Averaging over the transcripts and summing the two exceptional probabilities and (9), the missed mass of mixed passers is at most $`(2+2N(2+\log_2(N+1)))2^{-D}`$.

## What must be transferred

The event for the last comparison is that the mixed clauses pass but no **fixed original index set** in the entire constructed list gives true sides. It is observable from the regional predicates and the raw disjunctions separately within regions. It does not include the transcript or the extra conjuncts. Thus [the simultaneous comparison (1)](law.md#the-comparison) applies once, for at most $`2N`$ bits per region. The total actual error is $`o(n^{-A})`$. This proves (8) and indeed covers a $`1-o(1)`$ fraction of the accepting mass.

Writing $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$, we have $`1+\log_2(N/L)=O(\nu)`$ in this range. The unbounded version of (8) by itself gives $`\log_2 M(F)=o(c\nu)`$ for $`N=o(c^2\nu/L)`$. For bounded outside region count it suffices to assume $`N=o((c\nu)^2/L)`$. Under [HOST's noncanonical list bound](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#which-lists-are-covered) these conclusions exclude a dense term rejecting all required losers in the respective ranges. Density alone only proves coverage. In particular, a list argument using (10) has an extra square root of a logarithm in the worst case. The estimate on a captured fraction is a property of this method and does not give a matching obstruction for lists.
