# Even the best mixed cover can lose a logarithm

The [mixed sufficient condition](mixed.md) uses a partition of questions into blocks with pairwise intersecting supplier supports, $m$ ordinary rectangles and rectangles of total weight $L$ confined to individual blocks. Here the least $`m+L`$ over **all** such choices is $`\Theta(w\ln w)`$. The proof also allows the following preprocessing of the whole question set. Enlarge the incidence relation arbitrarily, subject to keeping disjoint supports disjoint.

This preprocessing is valid for the one-bit model. A supplier in the enlarged relation cannot meet questions forcing opposite labels for the same observer input, since those questions originally had disjoint supports. Give it the unique forced label if any. Ignore originally empty supports throughout. Thus any chain obtained on the enlarged relation works on the original legal inputs.

## The incidence relation

Let $`H=d`$ tend to infinity, $`n=4^d`$ and $`\ell=\log_2 n=2d`$. A supplier is $`(i,A)`$ with a group $`i\in[H]`$ and a $d$-subset of $`[n]`$. Use two kinds of questions.

1. A pair question $`(S,B)`$ uses two groups $`|S|=2`$ and a $d$-subset $B$. Require $`i\in S`$ and $`A\cap B=\varnothing`$.
2. A membership question $`(j,b)`$ requires $i=j$ and $`b\in A`$.

No allowed enlargement can add an incidence at a pair question. For a supplier in the wrong group its membership question for any $`b\in A`$ is disjoint from this pair question. For a supplier meeting $B$ use $`b\in A\cap B`$ instead.

The weight satisfies $`w=\Theta(Hn)`$. For the upper bound, use one rectangle per membership question. In each group choose a uniform random subset $T$ of $`[n]`$. Use suppliers there with $`A\subseteq T`$ and pair questions including that group with $`B\cap T=\varnothing`$. Each relevant incidence is covered with probability $`4^{-d}=1/n`$, so scale this finite law by $n$. Thus $`w\le 2Hn`$. Repeating the pair construction separately for every pair of groups instead gives a block cover of weight $`O(H^2 n)`$, since all questions on one fixed pair have intersecting supports. Membership questions can remain ordinary.

For the converse, consider a rectangle touching pair questions. Its left side uses at most two groups. Put $T$ equal to the union of the sets $A$ on its left. Then every pair question on the right has $B$ disjoint from $T$. For uniform ordered disjoint $s$-sets $`(A_0,B_0)`$ with $`s=d`$ or $`s=d-1`$,

```math
\Pr[A_0\subseteq T,\ B_0\cap T=\varnothing]
=\frac{(|T|)_s(n-|T|)_s}{(n)_{2s}}
\le 2\cdot 4^{-s}. \qquad (9)
```

Here the subscripts are falling factorials. The numerator is at most $`(n^2/4)^s`$ and the denominator is at least $`n^{2s}/2`$ for large $d$, by the union bound on repetitions in $`2s`$ draws. For each group fix one pair containing it and average coverage there with $s=d$. The sum of the weights of rectangles using that group and touching pair questions is at least $`n/2`$. Each term counts at most twice, proving $`w\ge Hn/4`$.

## Forcing the weighted part to pay separately for many pairs

In any mixed cover write $`m_i`$ for the number of ordinary rectangles touching pair questions and using group $i$ on the left. We have $`\sum m_i\le 2m`$. If $`m\ge Hn\ell/512`$ we already have the lower bound. Otherwise at least half the groups have $`m_i\le n\ell/128`$. Call these groups small.

Fix two small groups $i,j$ and put $`S=\{i,j\}`$. Take $s=d-1$ in (9). Say a rectangle survives the restriction when it touches pair questions and the event in (9) holds. The expected number of surviving ordinary rectangles using either group is at most

```math
(m_i+m_j)8/n\le \ell/8 .
```

With probability at least $`3/4`$ fewer than $`\ell/2`$ of them survive. For any such restriction, associate with each remaining element $a$ of the ground set the pattern of its membership in the sets $T$ of those survivors. Since $`n-2(d-1)\gt 2^{\ell/2}`$, distinct $a,b$ have the same pattern. Take

```math
A=A_0\cup\{a\},\qquad B=B_0\cup\{b\}.
```

Neither incidence of $`(S,B)`$ at $`(i,A)`$ and $`(j,A)`$ can be covered by an ordinary rectangle. Such a rectangle would have survived and its $T$ would separate $a$ from $b$. Thus each of these two incidences has at least one unit of surviving weighted coverage **in the same block of questions**.

To count those charges, in each block look only at the distinct group pairs occurring there. They are pairwise intersecting since the supports intersect. They form a star or a subset of a triangle. Indeed if two pairs share a group, a third missing it must join their two other endpoints, after which no other pair is possible. Distinguish one endpoint of each pair, using a different endpoint for every pair of the block. For a star take the leaves. For a triangle orient cyclically and take the heads.

Charge the surviving coverage at the distinguished endpoint of $S$ in the block of $`(S,B)`$. The choice of block can depend on the restriction. For a fixed restriction, a weighted rectangle contributing to a charge can be charged to at most two pairs. It belongs to just one block and uses at most two groups on the left, with at most one distinguished pair per group in that block. Using the **same random restriction** for all small pairs, (9) now gives

```math
\frac34\binom{\lceil H/2\rceil}{2}\le
2\sum_{\text{weighted }i}w_i\Pr[i\text{ survives}]\le 16L/n .
```

This proves $`m+L=\Omega(H^2 n)`$ in the second case too. The argument depends on simultaneous failure for the two endpoints of a single question. Separate lower bounds for covering each endpoint could charge different blocks.

## What the obstruction implies for the ticket

In fact the original relation needs at most $`2H`$ report bits **for every** legal one-bit factorization, with no first message. For each group send one label for pair questions containing that group and one for membership questions in it. Within each of the two lists, any two questions intersect in support. For pair questions one can avoid two exclusion sets, and for membership one can contain both elements. Thus all forced labels within a list agree. The reader uses either listed group for a pair and the named group for a membership question. The result is $`o(w^{1/4})`$. This illustrates why separate treatment of question types can help even though a single enlargement of the entire relation failed.

For a matching-scale control append a disjoint [ordinary indexing component](examples.md#equal-size-measures) with $`h=2\lceil(Hn)^{1/4}/2\rceil`$ and $`h^3`$ rows. Use disjoint supplier and question alphabets and disallow all cross incidences. A nonempty rectangle cannot span the components, so the weight is $`w+h^4=\Theta(Hn)`$. Intersecting any mixed representation with the first component still gives the lower bound above. This remains true under the allowed enlargement, since any original nonempty question in the second component has support disjoint from every question in the first. Suppliers originally having no incidence in the second component can be discarded first.

Use matching component tags in the observer promise. Take the hard indexing output and, in the first component, either constant or arbitrary one-bit factored output. The budget $`\lfloor(w+h^4)^{3/4}\rfloor`$ is $`O(h^3)`$. On ordinary words in the indexing component, some class projects to at least $`h 2^{-p/h^3}=\Omega(h)`$ groups in a row, forcing that many bits by arbitrary table entries. Conversely send the whole requested table in that component and the $`2H`$-bit report in the other, using the question's tag for interpretation. Thus the optimized cost has the target order while every mixed cover as defined here still loses a logarithm.

## Source comparison

[Hajiabolhassan and Moazami, v2, Theorem 1, PDF pp. 3–4](https://arxiv.org/pdf/1008.3691v2#page=3), [journal version](https://doi.org/10.1016/j.disc.2012.08.016), identify the ordinary disjoint-subset biclique problem with cover-free families. Their proof uses the union of the left sets as a separator, as above. The calculation here requires the same omitted completion in two groups and then counts weight subject to one block per fractional term. The ordinary equivalence by itself supplies neither the weighted charge nor a communication lower bound. The [previous source search](comparison.md#search-coverage) was supplemented on 28 December UTC by checking the primary proof, the shared semantic search and the academic graph under the title and preprint identifier. There were no local S2AG links for that identifier and one mined Crossref citation. Priority remains open.
