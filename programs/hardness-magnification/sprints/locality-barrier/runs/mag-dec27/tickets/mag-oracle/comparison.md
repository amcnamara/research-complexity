# What fails when a local merge costs one gate?

**Result for the locality obligation.** On the exact $`s=n^2`$ decision, a proof charging [joint product degree](degree.md) one unit per physical gate fails already at a bottom validity bit. The valid joint price for arbitrary outputs on $r$ data pins is at most $`r-1`$ for $`r\ge1`$. On the actual decision tree the sum of these allowances is $`N+o(N)`$, although the number of bit queries is $`o(N)`$. The same potential forces nearly $N$ of that sum. This explains the apparent contradiction. The [general substitution lemma](transfer.md) also excludes getting a superlinear bound by changing only the scalar score in that test.

## Which published parameters apply?

* Chen, Hirahara, Oliveira, Pich, Rajgopal and Santhanam, [full version v1, 19 November 2019, Definition 11](https://arxiv.org/pdf/1911.08297v1#page=13), [ITCS 2020](https://doi.org/10.4230/LIPIcs.ITCS.2020.70), [journal record](https://doi.org/10.1145/3538391). The triple $`[q,\ell,a]`$ counts oracle gates, maximum oracle fan-in and maximum number on an input-output path. One language answers the queries. [Proposition 63, last item](https://arxiv.org/pdf/1911.08297v1#page=52) reports exact MCSP with $`q=O(N/\mathrm{poly}(s))`$, polynomial arity, $`a=O(n/\log s)`$ and gate budget $`N/\mathrm{poly}(s)`$. Here $`N=2^n`$. The one-layer approximate formula entry has an error gap. The adjacent gap-decision circuit entry has different parameters. Neither justifies a one-layer conclusion for our target.
* McKay, Murray and Williams, [STOC 2019, Lemma 3.1 and its proof](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=6). With $`s\ge n`$ and $`\ell\ge s^2`$ time constructible, they give uniform AC circuits with Circuit-Min-Merge gates, size $`\widetilde O(Ns/\ell)`$ and depth $`O(n/\log\ell)`$. Their gates return descriptions on intervals. They conjoin validity bits and explain how to expose a witness. Their subsequent implementation using a decision oracle incurs additional gates. [Theorem 1.4, third item and Section 5](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=9) concerns search with a fixed inner oracle in PH and simultaneous size and depth bounds. A search lower bound need not imply a decision lower bound.
* The [CSLib decision specialization](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/MCSP/Magnification.lean#L455) uses binary subcubes, a validity bit, and a canonical certificate under a size cap. [The bit language](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/MCSP/Magnification.lean#L269) checks both child flags. The inductive invariant appears in `mergeVec_eq_subcubeState` at line 539. [The decision implication](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/MCSP/Magnification.lean#L868) has no depth restriction on the decision lower bound.

The following calculation derives the full triple directly for the library's **inner basis**. It uses arbitrary local gates only in the **outer circuit**. It does not assume that a change of inner basis preserves an exact threshold, nor that the arbitrary language has cheap ordinary circuits. We only need nonuniform circuits. The published constructions are comparisons, and the parameter accounting below is a deduction.

## Exact interface and oracle

Use the [charged De Morgan basis and description count](degree.md#the-exact-slice). The decision input is the entire table. No promise, randomness, auxiliary advice input, threshold input or witness output is present. Each bit oracle gate costs one in the outer size. A wire is one incoming pin, including a constant or a repeated use. Input and designated output nodes are free. All fan-out is allowed.

Use width $w$, including a validity flag. Two useful choices are

```math
\begin{aligned}
w_{\mathrm{lib}}&=1+s+(n+s)+s\big(3+2(n+s)\big)=\Theta(s^2),\\[0pt]
w_{\mathrm{short}}&=1+H=\Theta(s\log s).
\end{aligned}
```

The first is [`certLength`](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Circuit/Boolean/Encoding/Certificate.lean#L168) plus the flag. In the second, rank possible ordered circuit descriptions from zero within the finite list counted in [the sparsity bound](degree.md#the-exact-slice). Either encoding names actual circuits of at most $s$ gates. The second changes the representation and can change which witness is selected.

For a subcube with fixed prefix, assign the all-zero word if no such circuit agrees on that subcube. Otherwise use flag one and the least valid description in the chosen encoding that agrees there. At the bottom this word is a function of the raw block. At a join, an invalid child forces invalidity. For valid children the named circuits specify all labels in the child subcubes. Agreement with these labels is exactly agreement on the parent. Thus the same canonical parent word is well-defined from the child words. Induction proves correctness on all inputs, including incompatible valid children. Propagating failure makes the root flag alone sufficient. Only this flag is requested there. No ordinary circuit for selecting descriptions is constructed.

A single fixed Boolean language can return individual bits of these maps. For definiteness, use a header with unary $n$ and terminator, a unary prefix length padded to $`n+1`$ bits, the prefix padded to $n$ bits, two bits for raw/join and encoding choice, and a binary bit selector of length $`\lceil\log_2(w+1)\rceil`$. The remaining length gives the number of equal-size children for a join, in prefix order. Unused and malformed queries can answer zero. Thus each call uses

```math
h=3n+4+\lceil\log_2(w+1)\rceil
```

fixed header pins, driven by two shared constant gates. The data pins for the answers of a node are identical. Each output is a separate simultaneous call, so all calls at the node add one oracle level on a path. There are no other gates. Hardwiring the headers is allowed in the degree calculation because they are constants, and every header occurrence is counted in the wire budget.

## Two trees for the same decision

Take a raw block size $`b=2^v`$ with $`0\lt v\lt n`$, a maximum branching factor $`t=2^u`$, $`u\ge1`$, and $`p=n-v`$. The $`L=2^p=N/b`$ bottom nodes have $b$ raw pins each. Remove $u$ prefix bits at each join level, or all remaining bits at the last level. Thus the root may have fewer than $t$ children. With $`d_*`$ its actual number of children and $I$ the number of nodes including the root and the raw-block nodes, we get

```math
\begin{aligned}
a&=1+\lceil p/u\rceil,\qquad
I=\sum_{j=0}^{a-1}2^{\max(p-ju,0)}=\Theta(N/b),\\[0pt]
q&=w(I-1)+1,\qquad
\ell\le h+\max(b,tw),\qquad
\mathrm{gates}=q+2,\\[0pt]
W&=hq+wN+w^2(I-1-d_*)+w d_* .
\end{aligned}
```

The $`q-1`$ nonroot answers include every flag and every auxiliary description bit. Raw data contribute $w$ copies per input. Each of the $`I-1`$ tree edges carries $w$ bits, each repeated $w$ times unless the parent is the root, where it is used once. This gives the last two terms of $W$. The number of nodes follows by summing the levels, which shrink by at least a factor of two.

1. **Binary.** Set $`u=v=1`$, starting the first pair directly from its raw bits. Then $`I=N-1`$, $`q=w(N-2)+1`$, $`a=n`$ and $`W=\Theta(Nw^2)`$ for these widths. This preserves binary subcube semantics. The binary tree alone misses the sublinear query and shorter path bounds.
2. **Packed.** For all sufficiently large $n$ set $`u=\lfloor\log_2 s\rfloor`$, $`v=3u`$, so $`t=\Theta(s)`$ and $`b=\Theta(s^3)`$. This groups subcubes into larger operations. The maximum arity is $`\Theta(s^3)`$ and $`a=\Theta(n/\log s)`$. Finite small lengths can be handled separately and do not affect the orders. With the library width, $`q=\Theta(N/s)`$ and $`W=\Theta(Ns^2)`$. With short descriptions, $`q=\Theta(N\log s/s^2)`$ and $`W=\Theta(Ns\log s)`$. The latter matches the soft size order of Lemma 3.1 at cubic arity. Both meet the shape of Proposition 63 in **bit gates**. Their wire counts exceed $N$.

## Match the lower test to the packed construction

For a node $i$ with $`r_i`$ data pins let $`G_i`$ be its tuple of answers with the header values fixed for each bit. Each internal tree edge supplies $w$ data pins to the parent tuple. Equation (1) in the [degree proof](degree.md) gives

```math
N-H-1\ \le\ \deg f-1\ \le\ \sum_i D(G_i)
\ \le\ \sum_i(r_i-1)
=N-1+(w-1)(I-1).
\qquad (5)
```

The first inequality uses nonempty sparse support. The sum at the right counts each common data list once, since $`\sum_i r_i=N+w(I-1)`$. With the library width on the packed tree this is $`N+O(N/s)`$. With short descriptions the excess is $`O(N\log s/s^2)`$. Both $q$ and $W$ include the auxiliary outputs.

In fact the bottom cut alone carries at least $`N-H-wN/b`$ by (2), regardless of the choice of messages at that width. On each actual raw block, the **validity bit** accepts precisely the projections of accepted full tables. This set is nonempty and has size at most $`2^H`$. Its degree is at least $`b-H`$ by the support argument on that block. Its own price is therefore at least $`b-H-1`$, which exceeds one for large $n$. This failure occurs under the actual distribution-free decision specification. No artificial auxiliary bit or replacement by a different target is needed. Even changing the entire interface cannot avoid (3) on the qualifying blocks.

There is a useful further distinction for an arbitrary recoding with $w$ messages. For **every** outside word $z$ admitting at least one accepting completion, the restricted decision has nonempty support of size at most $`2^H`$. Its degree is at least $`b-H`$, so the specialized messages have joint price at least $`b-H-w`$. On blocks satisfying the symmetry hypothesis, (3) improves this to $`b-w`$ for **some** fixing. The second conclusion forces full degree in a product but need not put full degree in an individual message.

Consequently the extension at unit price would contradict the matched gate count, and the extension at the proved price is compatible. A proof that charges wires, permits only nonadaptive queries, or requires a smaller arity is a different comparison. No ordinary simulation follows. To improve the conclusion one needs a charge that detects internal ordinary work beyond the [free decoder bound](transfer.md), valid on arbitrary shared implementations. The class premise still requires for every positive integer $c$ some $n$ with $`C(f_{n,2})\gt cN(n+1)^c`$. None of these statements supplies it.
