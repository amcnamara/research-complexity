# Fair choices on both sides and the size of the loss

Use the [pair, notation and extraction (1)](obstruction.md) at `0343f413fdfaf6b15f92df8834a6c68264c9438f`. The proof there already disproves the proposed $`(n+1)^{O(1)}(s+1)`$ simulation. Here we separate the role of a fair source from the gate cost of positive coin inputs and give sharper size comparisons. All success bounds are pointwise on the **whole pair**.

## The law can itself use a bounded fair tape

Suppose the three external circuits compute both increasing targets correctly in at least two of the three rows at every input. Let $`H=3L+1`$ be the smallest power of four with $`L\ge2^n`$. Use $L$ triples of the rows and an extra arbitrary constant pair. Assign a different triple to each data word $x$.

Modify each of the three circuits of the assigned triple as follows. For its answer $`a_i(y)`$ on actual data $y$, return

```math
\begin{cases}
a_i(y)\lor\displaystyle\bigwedge_{j:x_j=1} y_j & F_i(x)=1,\\[0pt]
a_i(y)\land\displaystyle\bigvee_{j:x_j=0} y_j & F_i(x)=0.
\end{cases} \qquad (10)
```

The empty conjunction is one and the empty disjunction zero. In the first case a forced one is correct since $`y\ge x`$. In the second case a forced zero is correct since $`y\le x`$. These facts use that each target is increasing. All modifications use positive gates, and none can spoil a jointly correct row at any datum. At $x$ its own triple gives three correct words. Thus at every input at least $`2L+1`$ words succeed.

The law chooses by an input-independent uniform tape of $`\log_2 H\le n+4`$ bits. Its support can be exponentially large. The sampled circuits pay $`O(n+1)`$ extra gates and no new NOT. This is the two-output version of the earlier [finite repair](../neg-share-dyadic/coins.md#a-finite-construction-for-increasing-targets) at `beb89e357aac099794c7f572a173fb3024c848a6`. In this example the sampler can even produce the extra constants by an ordinary small circuit. Number the words from zero, use quotient and remainder upon division by three for the triple and row, and compute $`F(x)`$ by the given block formula for a named triple. Binary long division by three uses a constant-size update per bit. This description cost is external. A circuit that uses the random wires as positive inputs and counts all NOTs is still subject to (1).

For fixed $q$ the separation also occurs with a **constant-length external fair list** if both sides use a slightly lower common success. Take $H$ to be the smallest power of four at least $`56t`$. Use $`(H-1)/3`$ unmodified triples and a constant pair. Their guaranteed success is

```math
\frac{2(H-1)}{3H}\ge\frac23-\frac1{84t}.
```

The left side is dyadic. It is therefore possible to prescribe a dyadic success threshold and finite fair external choices yet still force the separation. This also obstructs exact reproduction of the vector law at each individual datum, which would preserve the success probability there. No correlation across different data inputs is being requested.

## A power of the supplied size

Let an increasing family on $m$ bits have polynomial ordinary size and positive size at least $`2^{c m^\alpha}`$ along unbounded lengths, for constants $`c,\alpha\gt0`$. With $`S`$ denoting the cap on the external circuits of the constructed pair, there are lengths $`n=S^{o(1)}`$ for which every internal receiver as in (1) has

```math
u\ \ge\ S^{2^\alpha-o(1)} . \qquad (11)
```

This holds for every fixed $`q\ge1`$, and more generally for $q$ depending on $m$ with $`1\le q=O(\log(m+1))`$. In the latter case $`n=3(2^q-1)m`$ and the error allowance in (1) depends on $q$. In particular $`q=1`$ already suffices for the size obstruction. The law may use (10).

To see this, use the binary interval path from [the split argument](obstruction.md#why-this-disproves-the-proposed-size-bound). Put $`l=\lceil\log_2(m+1)\rceil`$, and assign each interval the number

```math
L(I)=\max\{l^2,\ \log_2(1+M(h_I))\}.
```

Choose each time a child with larger $L$. The leaf has $`L=l^2`$, the root at least $`c m^\alpha`$ and the path has length at most $l$. Comparing the product of successive **ratios of these logarithms** with the ratio of the endpoints gives a parent with

```math
L(\mathrm{parent})/L(\mathrm{child})
\ \ge\ (c m^\alpha/l^2)^{1/l}=2^{\alpha-o(1)}.
```

Here the ratio exceeds one for large lengths. Both children have positive size at most $`K=2^{L(\mathrm{child})}`$, and the parent has positive size at least $`K^{2^\alpha-o(1)}`$. Its one-NOT size is $`O(K)`$. All polynomial factors in $m$ are $`K^{o(1)}`$ by the floor on $L$, including $t$ and $n$. We may use $`S=K^{1+o(1)}`$ and (1) proves (11). This is the asymptotic version of [the logarithmic comparison](../neg-share-eliminate/price.md#comparing-the-logarithms-of-the-actual-costs) at `b324db8a895f2e73ae287de5ba46b7959a931809`.

* [Tardos (1987), pp. 141–142](https://www.cs.cornell.edu/~eva/Gap.Between.Monotone.NonMonotone.Circuit.Complexity.is.Exponential.pdf) supplies the premise for each fixed $`0\lt\alpha\lt1/6`$. This established case alone gives an exponent strictly above one.
* **Additional external premise for a near-square.** [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) at `377e003c2f0a2316cacab66131eab604dc40ad76` gives $`\alpha=1`$ using three private edge slots per left vertex of a selected bipartite host. Padding unused slots yields a total increasing function with a polynomial ordinary matching circuit. A positive slot circuit solves the restricted all-pairs problem by wiring the corresponding edge variables, with at most polynomial additional cost. See [HOST's audit](../neg-host/audit.md) and [build receipt](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. This gives $`u\ge S^{2-o(1)}`$ under that premise. It requires no uniform way of selecting hosts or intervals.

For each fixed $`a\gt1`$ and fixed $q$, padding to $`N=\lceil(2S)^{1/a}\rceil`$ gives infinitely many lengths with cap at most $`N^a`$ and required size at least $`N^{a2^\alpha-o(1)}`$. Apply (10) before padding. Any receiver on padded data restricts back by fixing the added bits. This is a degree lower bound. It does not exclude a polynomial of larger degree.

## The remaining polynomial question

Fix $`q\ge1`$. The following statements about nonuniform existence are equivalent.

1. Every increasing bit with an exact one-NOT circuit of size $s$ on $m$ inputs has a positive circuit of size polynomial in $`m+s`$.
2. Every two-output law in this ticket has an internal conversion at the same NOT cap and pointwise joint success $`2/3`$ of size and coin count polynomial in $`n+s`$.

For the second-to-first direction take the three-row example from any such bit and apply (1). The implication still holds if statement 2 is restricted to external laws using at most $`n+4`$ fair bits, by (10).

Conversely, use the [common rank and cuts (7)](upper.md#one-empirical-rank-for-all-outputs) at `16521d051286e26490c5123b5b425603effa5837`. The same empirical proof works for $`b\ge n`$ when $q$ is fixed. For each increasing target bit clip it to an interval of ranks of $v$, setting it to zero below that interval and one above. Such a clip is increasing since both the rank and target are increasing. Singleton clips are (7). A parent is its upper child OR its lower child AND the negated positive cut for reaching the upper child. Apply statement 1 at every merge. The depth is bounded in terms of $q$ only. Thus both outputs can even be computed exactly by a positive DAG of polynomial size. This argument does not give a uniform exponent in $q$.

In particular the negative answer to the question with a **linear** factor in $s$ leaves deterministic last-NOT elimination at unrestricted polynomial overhead open.
