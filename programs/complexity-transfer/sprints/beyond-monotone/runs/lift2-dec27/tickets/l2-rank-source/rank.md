# Full row rank with a linear wire budget

**HOST · compare · candidate deduction.** Let $A$ be binary of size $`r\times p`$ and rank $r$. Write $`D(A)`$ for the minimum exact monotone circuit size of the predicate that the subset of columns enabled by independent input bits spans the whole row-coordinate space. Count binary AND and OR gates once, allowing sharing, arbitrary depth and fan-out, free inputs, constants and wires. Separately charge $N$ for all vertices and wires of a bounded fan-in and fan-out binary linear implementation of $`z\mapsto A^{\mathsf T}z`$, including input sites and distinct output terminals.

For every sufficiently large integer $w$ there is such a matrix with

```math
\begin{aligned}
 L&=\lceil\log_2 w\rceil,\qquad r=2^{17}wL,\qquad p=2^{50}wr,\\[0pt]
 N&=\Theta(p),\qquad D(A)\gt 2^w .
\end{aligned}
```

Thus $`\log_2 D(A)=\Omega(\sqrt{N/\log_2 N})`$. The large constants serve only to make the inequalities explicit. This is a nonuniform existence result. I use two published ingredients as external premises. The first is [Drucker and Li, arXiv:2402.00378v1, Section 3 and Corollary 3.14, pp. 8 and 16](https://arxiv.org/pdf/2402.00378v1#page=16) on linear encoders. The second is [Sheshadri, arXiv:2608.07611v2, Lemma 14, p. 24](https://arxiv.org/pdf/2608.07611v2#page=24) on simultaneous compression of terms at a gate. The combination below is my deduction. I make no priority claim.

## Both distances in one small network

Take a fixed binary linear encoder $`E:\mathbb F_2^p\to\mathbb F_2^{32p}`$ with minimum nonzero output weight at least $`4p`$ and $`O(p)`$ wires, as in the first premise. A random map $`T_b`$ on $p$ bits has $b$ outputs. Independently for each output, choose a uniform coordinate of the encoding with replacement and multiply that bit by an independent fair bit. All these choices will be fixed. For fixed nonzero input, each output is one with probability between $`1/16`$ and $`1/2`$. In particular the probability of agreeing with any prescribed bit is at most $`15/16`$, independently across the outputs.

Let $J$ pad $r$ bits with zeros to $p$ bits. With independent choices put

```math
 B=T_p J,\qquad H=T_r,\qquad A^{\mathsf T}=B+H^{\mathsf T}.
```

1. Fix $H$ and a nonzero $z$ of length $r$. The bits of $`Bz+H^{\mathsf T}z`$ are independent, each one with probability at least $`1/16`$. For their weight $U$, the mean of $`2^{-U}`$ is at most $`(31/32)^p`$. Thus the probability of $`U\le p/256`$ is at most $`2^{p/256}(31/32)^p\le 2^{-7p/256}`$. Union over the fewer than $`2^r`$ choices of $z$. Outside this event $A$ has rank $r$ and the row code has distance greater than $`p/256`$.
2. Fix $B$ and a nonzero $y$ of length $p$ and weight at most $`404w`$. The chance that $`Hy=B^{\mathsf T}y`$ is at most $`(15/16)^r\le 2^{-r/16}`$. There are at most $`p^{404w+1}`$ such vectors. For $`L\ge4`$, $`\log_2 p\le 67+3L`$ and $`(404w+1)(67+3L)\le 405w(67+3L)\lt 8192wL=r/16`$. The slack tends to infinity. Outside this second event every set of at most $`404w`$ columns is independent, equivalently the dual distance exceeds $`404w`$.

Average the two conditional bounds separately. Their sum is less than one for large $w$, so fix one pair satisfying both conclusions. No independence of the two bad events is required.

Each $`T_b`$ adds at most $`O(b)`$ wires and sites to the one encoder. Repeated samples cost one wire per use. Hardwire the zero choices. For a transpose, inject signals at the old outputs, reverse the wires, sum arriving signals at each vertex and send that sum to each predecessor. The coefficient of an input at an output counts directed paths modulo two, and reversal preserves these counts with endpoints exchanged. This also handles shared internal nodes. Split all sums into binary trees and all uses into binary copy trees. Their total cost is linear in the incident wires. Separate a sum from a branch by a wire, provide terminals and zero sources, and subdivide any parallel edges. This gives a simple subcubic guest including the final $p$ additions and the distinct source outlets, with size $`O(p)`$. The terminals alone cost $`p`$. No bound on how efficiently one can **find** the successful choices is used.

## A full-rank version of the gate argument

Use the two distributions of [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, arXiv:2512.19515v1, Definition 4.7 and Lemmas 4.6–4.9](https://arxiv.org/pdf/2512.19515v1#page=25). Here the distance parameter can be taken as $`p/256`$. In detail, let $Y$ enable a uniform set of exactly $`h=256r`$ columns. Each proper hyperplane contains at most $`(1-1/256)p`$ columns, so

```math
 \Pr[\mathrm{rank} A_Y\lt r]\le 2^r(1-1/256)^h\le (2/e)^r\lt 1/2 .
```

For every fixed $j$-set the containment probability is at most $`(h/p)^j`$ by sampling without replacement. Let $Z$ enable exactly the columns orthogonal to a uniform $z$ in the row-coordinate space, including $`z=0`$. Then $Z$ has unbiased $`404w`$-wise independent bits by the second distance property. Its full-rank probability is exactly $`2^{-r}`$. Conditioning on a nonzero vector could spoil exact independence.

Put $`R=2^{25}w`$. Use the following part of Sheshadri's Lemma 14 for each family $`F_i`$ of terms of size $`1\le i\le 2w`$. It supplies a family $`G_i`$ whose DNF dominates the DNF of $`F_i`$, all terms of size at most $i$, at most $`\binom{i}{j}R^j`$ of size $j$, with

```math
 \Pr[G_i(Z)=1,\ F_i(Z)=0]\le 2^{-90w}.
```

This bound holds for the entire replacement of that layer. The simultaneous estimate is important.

Follow [the gate step in Sheshadri, Section 8, pp. 26–27](https://arxiv.org/pdf/2608.07611v2#page=27). Start with exact DNFs for variables and constants. At each gate combine the approximants by union for OR or pairwise union of terms for AND. The resulting DNF $F$ has width at most $`2w-2`$. Keep the empty term if present, replace each nonempty layer as above, and discard all resulting terms of size at least $w$. Call the result $G$. The choices are fixed independently of the sampled input. A loss on $Y$ requires a discarded term to be present, and a gain on $Z$ requires a gain in some layer. Hence

```math
\begin{aligned}
 \Pr[F(Y)\gt G(Y)]
 &\le \sum_{i=1}^{2w}\sum_{j=w}^i \binom{i}{j}(Rh/p)^j
 \le 2^{2w+1}2^{-17w},\\[0pt]
 \Pr[G(Z)\gt F(Z)]&\le 2w\,2^{-90w}.
\end{aligned}
```

Here $`Rh/p=2^{-17}`$. In the absence of any local loss, every approximant on $Y$ dominates its true gate by induction. In the absence of any local gain the reverse holds on $Z$. Apply a union bound once per gate, even for a DAG.

Suppose the circuit is exact with at most $`2^w`$ gates. Its final approximant accepts $Y$ with probability at least $`1/2-2^{1-14w}\gt0`$, hence has a term of size less than $w$. Just that term accepts $Z$ with probability at least $`2^{1-w}`$. Yet the final approximant accepts $Z$ with probability at most

```math
 2^{-r}+2^w\,2w\,2^{-90w}\lt 2^{1-w}.
```

This contradiction proves the claim. The output argument uses exactness. It needs neither a one-target span reduction nor a distributional conclusion for circuits with error.

## Where the remaining logarithm enters

This proof uses unbiased independence of the zero indicators through $`404w`$ and spread at scale $`R=\Theta(w)`$ on positive inputs. Distinct subsets of $`202w`$ columns have distinct sums, since equality would give a short dependence. Thus $`2^r\ge\binom p{202w}\ge (p/(202w))^{202w}`$. A law with full rank with probability at least one half has mean size at least $`r/2`$. A marginal bound $`O(1/w)`$ therefore needs $`p=\Omega(wr)`$. As independence already gives $`r\ge404w`$ in this range, the subset count forces $`r=\Omega(w\log w)`$ and $`p=\Omega(w^2\log w)`$. These are limits of these sufficient hypotheses. They give no general upper bound on $`D(A)`$.
