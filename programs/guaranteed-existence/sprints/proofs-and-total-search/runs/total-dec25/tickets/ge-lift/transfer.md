# What an Index lift preserves

**Decision for lift.** Degree over the chosen field gives a lower bound on the number of monochromatic rank-one summands. Even the smallest real coefficient mass on the original cubes does not price this operation. The proof below gives a field-uniform inequality for the full Index gadget. It distinguishes two losses on the very same clause labels. A private ordering output is expensive to certify, and a cheap rational matching certificate needs a denominator divisible by a specified prime.

## Published comparison and cost units

Use [Göös, Kamath, Robere and Sokolov, ITCS 2019, §3, Theorem 6, third line](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) (GKRS, published, pp. 38:9–10). For constant $k\ge1$, an unsatisfiable Boolean $k$-CSP on $N$ variables and $`m=N^C`$ for a sufficiently large constant $C$, the statement for $K$ equal to a prime field or the reals is

```math
c_1\,\mathrm{NS}_K(F)\log_2 N
\ \le\ \log_2\chi_K(\mathrm{Search}(F)\circ \mathrm{Ind}_m^N)
\ \le\ c_2\,\mathrm{NS}_K(F)\log_2 N .
```

Here the constants are positive in the stated regime. Use the clause version, encoding each falsifier as a product of literals and including Boolean axioms (see the field convention on p. 38:9). The proof parameter is maximum product degree. Below we prove the needed inequalities directly in the Boolean quotient, avoiding any assumption about uniform constants across fields or arities. In particular, the growing star width is outside this citation.

* Alice has $`a\in[m]^N`$, Bob has $`b\in(\{0,1\}^m)^N`$. Their inputs take $`N\lceil\log_2 m\rceil`$ and $Nm$ bits, respectively, with unused address codes excluded. Decode $`z_i=b_i(a_i)`$ once. Every clause whose falsifying subcube contains $z$ is a valid answer, with no auxiliary output or promise on the assignment.
* A $K$-partition is an exact sum of rank-one matrices $`u(a)v(b)`$ equal to the all-ones matrix. Every nonzero support is a rectangle labelled by **one** answer valid on its whole support. There is no error or randomness. Minimize the number of matrices $`\chi_K`$, allowing arbitrary field values. A real weighted indicator rectangle is a special case, and charging its absolute weight is another measure. Neither a partition nor its log specifies an interactive protocol.
* With $D$ the deterministic worst-case number of bits to reach a common labelled leaf and $T$ the base decision-tree depth, $`\log_2\chi_K\le D\le(1+\lceil\log_2 m\rceil)T`$. Leaves partition the domain, and one query costs an address and a reply. This chain alone gives no lower bound on $D$ from $T$. No monotone circuit is specified here. GKRS Theorem 5 uses a Karchmer–Wigderson relation for span program **size**. Converting a protocol depth bound to a size bound for circuits with sharing would require another argument.
* In particular, adding the addresses of all $w$ clause variables to the output, as in the canonical rectangular refinement in [Pitassi–Robere, STOC 2018, §2 and Theorem 1.1](https://doi.org/10.1145/3188745.3188914), may split a rectangle into as many as $`m^w`$ pieces. Forgetting these addresses is free. The proof here works on the unrefined relation in both directions.

## An explicit cost inequality for all widths

Write $A$ for a clause falsifier, $`w_A`$ for its number of fixed bits, and $W$ for any consistent refinement by additional literals. Discard tautological clauses. Define $d$ as the minimum maximum width of a pointwise identity $`1=\sum c_{A,W}1_W`$ over $K$. This is twin-literal Nullstellensatz degree modulo Boolean evaluation. A multiplier of degree at most $`d-w_A`$ expands into such cubes, and the converse uses the extra literals as multiplier. In ordinary variables, replacing complements by one minus the variable then multilinearizing needs only Boolean corrections of at most the same degree, since each power reduction subtracts a multiple of $`z_i^2-z_i`$. No coefficient bound follows from this step.

For $m\ge2$ and any field, if $`r_A`$ summands bear label $A$, then

```math
m^N \le \sum_A r_A
  \sum_{j=0}^{\min(N-w_A,N-d)}
      \binom{N-w_A}{j}(m-1)^j . \qquad (1)
```

Consequently, for any supplied identity and $s$ nonzero terms in one of degree $d$,

```math
\frac{m^d}{\binom Nd}\le\chi_K
 \le \sum_{c_{A,W}\ne0}m^{\lvert W\rvert},
\qquad \chi_K\le s m^d . \qquad (2)
```

Here $`\lvert W\rvert`$ counts **fixed bits**. One can take $`s\le\sum_{j=0}^d\binom Nj`$ by keeping an independent set of columns in the degree space. The lower bound in (2) uses that each summand in (1) has dimension at most $`\binom Nd m^{N-d}`$, covering all sets of at most $N-d$ addresses by sets of exactly that size. For the upper bound split each $W$ by its Alice addresses on the fixed bits. Bob checks those bits. Each product gives a labelled rectangle with the old coefficient. With succinct literal tests this takes time polynomial in the expanded list length and the input descriptions, assuming coefficients can be copied. The converse is an existence bound, with no efficient reconstruction from an implicit protocol promised.

**Proof of (1).** If $d=0$ the bound follows from the presence of a nonzero summand. Otherwise finite-dimensional separation gives weights $`y_z\in K`$ of sum one annihilating every allowed $W$ of width below $d$. Put

```math
h(z)=(-1)^{N-\lvert z\rvert} y_z,\qquad H(a,b)=h(z),
```

where $`\lvert z\rvert`$ is Hamming weight. In the multilinear representation of $h$ the full coefficient is one by inclusion-exclusion. On $A$ every coefficient indexed by a subset $S$ of the free variables with $`\lvert S\rvert\gt N-d`$ vanishes. Indeed it is, up to a fixed sign, the sum of $y$ on $A$ with all other free bits fixed to zero, a refinement of width $`N-\lvert S\rvert\lt d`$. The signs also work in characteristic two.

The columns of $H$ span the entire address space. For a desired row $u$, alternate over Bob tables that in each block are either zero or one-hot at $`u_i`$, with sign minus for every zero table. On row $u$ this is the full coefficient. On a different row, flipping the choice in any mismatching block pairs equal values with opposite signs. This extracts the unit vector at $u$, without a loss in alphabet size.

Multiply the partition entrywise by $H$. On the support of one summand, replace $h$ by its restriction to the label, valid even when addresses are correlated. Each resulting column before the common row scaling belongs to the span of functions depending on at most $N-d$ free addresses, by the degree bound. A product basis uses the constant and $m-1$ singleton indicators at each address. Counting basis functions with at most $N-d$ nonconstant factors gives the inner sum in (1). Row and column scaling cannot increase rank. Sum the ranks to bound the rank of $H$. This is the needed direction from **any** small partition to a restriction on possible degree.

This specializes the algebraic gap and rank argument of Pitassi–Robere, Theorem 3.5 and §6, and [de Rezende et al., arXiv:2001.02144v1, 7 January 2020, Appendix A, Theorems A.7–8](https://arxiv.org/pdf/2001.02144v1) (FOCS 2020). The full Index tables permit column differences and a per-label dimension count. We use no arbitrary-gadget rank estimate.

## Ordering, with the original answer labels

Take the [ordering control at the starting revision](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/2026-12-25-total-search/ordering.md). There are $`N=\binom n2`$ bits on $n\ge3$ vertices, with outgoing stars and directed triangles as violations. Fix a transitive order and let $`t_e`$ indicate agreement with it on edge $e$. Let $S$ be its minimum's star, $L=N-n+1$ and use

```math
h=\prod_e t_e-\prod_{e\notin S} t_e .
```

The full coefficient is a unit. On $S$ the two products agree. Every other label kills the first product and fixes at least one edge outside $S$. Hence the remaining degree is at most $L-1=N-n$. This proves $d\ge n$ directly by pairing with refinements as above, or by noting that multiplying the restriction by fewer than $n$ fixed-bit indicators cannot restore full degree. [Potechin–Zhang, ICALP 2024, Definitions 30–31 and Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) give the opposite bound by $n$ bare stars and $`2^n-2n`$ triangle refinements of width $n$, all unit positive. Thus $d=n$ over **every** field.

The second product depends on at most $L-1$ free addresses after any rival restriction. Each rival costs at most $`m^{L-1}`$ in the rank argument and the chosen star contributes zero. Therefore, for the lifted search,

```math
m^n\ \le\ \chi_K\ \le\ n m^{n-1}+(2^n-2n)m^n . \qquad (3)
```

This includes the three-label case. Each star by itself already requires $`m^{n-1}`$ terms with its label. Fix all remaining bits to a transitive order and on each star edge let Bob encode agreement exactly at one address of his choice. The diagonal pairs have only that star valid and two different diagonal pairs cannot share its rectangle. For comparison the base query cost is at least $n-1$ by a transitive input and at most $2n-3$ by eliminating one loser per comparison then checking the winner. If it loses to a vertex, follow parent edges from that vertex toward the winner until the orientation relative to the winner changes, giving a triangle. All comparisons with the winner were checked and one was already known. Thus even a direct protocol has cost $O(n\log m)$. When $m$ grows, the dominant communication expense is already visible in width. Equation (3) counts summands and gives no improved lower bound on unlifted total coefficient size.

## Changing the coefficient domain at constant width

Use [Braulov–Filmus–Smal, arXiv:2612.37676v1, 22 December 2026](https://arxiv.org/pdf/2612.37676v1), §2.5, Lemmas 2.7, 2.9, 5.3–4 (external preprint). Keep their prefix matching CNF **before** XOR throughout. For prime $p$ the graph is $`K_{p-1,2p-1}`$, with $E=(p-1)(2p-1)$ edges, $N=3E$ bits, $8E-(3p-2)$ clauses and maximum width three. Every edge bit and both endpoints' prefix bits are independent input coordinates. Use any fixed incidence orders. With $`s_0=0`$, at each vertex enforce $`s_i=s_{i-1}\lor x_i`$, forbid $`s_{i-1}=x_i=1`$, and require the final $`s_\Delta=1`$. At the first position use just the two equivalence clauses. Output any violated clause, including prefix errors.

The local identity $`1-\sum_i x_i=1-s_\Delta+\sum_i(s_i-s_{i-1}-x_i)`$ expands by the two nonzero first-position patterns and five per later position, each falsifying a local clause. Subtract the left vertex sum from the right and divide by $p$. This gives fewer than $10E$ terms, each of magnitude at most $2/p$ with $O(\log p)$ coefficient bits. Thus rational rectangle count is at most $`10E m^3`$ and absolute mass at most $`20E m^3/p`$, with explicit polynomial construction for polynomial $m$.

In contrast the same CNF has $`d\ge p`$ over $`\mathbb F_p`$. The preprint uses matching moments $`c_0=1`$, $`c_{j+1}=c_j/(-1-j)`$ through size $p-1$, zero on nonmatchings. Both side sizes are minus one in the field. Substitution of prefix sums is linear and every local error except the last clause vanishes on assignments of local weight at most one, so its multilinear image is generated by collisions without increasing degree. These are the hypotheses of Lemmas 5.3–4. Apply the proof of (1) with threshold $p$ and $m=64p$. Since $`N\lt6p^2`$,

```math
\chi_{\mathbb F_p}\ge m^p/\binom Np
  \ge (mp/(eN))^p \gt 2^p . \qquad (4)
```

Every rational rank-one partition whose **entries** all have denominators prime to $p$ reduces to one over $`\mathbb F_p`$ after deleting zeros. The two-by-two minors remain zero and supports only shrink. Thus a shorter partition must use a denominator divisible by $p$. This covers integer weights even with unlimited bit length. Total lifted input is $`\Theta(p^3)`$ bits, so the lower bound is exponential in the cube root of that length. A protocol cannot evade it by choosing a different valid label. The rational upper bound does not give a deterministic protocol.

In GKRS Definition 15 put $V$ for the vertex set, $`v_*`$ for the designated vertex and $q$ for the maximum local communication. Check a vertex's proposed successor and predecessor and query both proposals' other ends to test mutual edges, using at most $3q$ bits. Weight each leaf at vertex $v$ by

```math
1[v=v_*]+\deg^-(v)-\deg^+(v).
```

The weights sum to one. A nonzero weight away from the designated vertex implies a source or sink. At the designated vertex it implies a sink or a non-source, exactly the exceptional rule, with weight two possible. The fixed vertex output is therefore valid on every retained leaf. This makes [GKRS Remark 9](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) explicit even with inconsistent proposals. There are at most $`\lvert V\rvert 2^{3q}`$ integer rectangles and at most twice that unit mass. Equation (4) forces $`\log_2\lvert V\rvert+q\gt p/3`$ in this communication model. No claim about ordinary PPAD, binary versus unary integer simulation, or P versus NP follows.

GKRS §4.3 already separates fields via a bijective pigeonhole obstruction. The comparison here tracks the changing prime, the specific prefix clauses and the unrefined Index input length. The unrelated personal communication cited on p. 14 of the preprint is not a premise. These applications and (1)–(4) are hand arguments. Independent verification and priority remain open.
