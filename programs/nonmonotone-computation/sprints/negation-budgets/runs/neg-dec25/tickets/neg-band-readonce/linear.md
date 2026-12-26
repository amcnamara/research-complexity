# Linear advice on two fixed guard families

Take either of these guards $G$ on $N$ independent ports.

* The perfect alternating $`C_j`$ [defined here](balanced.md), $`N=4^j`$.
* An OR of $w$ rows of $w$ disjoint two-port clauses each, $`N=2w^2`$, with AND within rows.

**Claim.** Fix any call exponent $`c\ge1`$ and pointwise advantage $`\gamma\gt0`$. For all sufficiently large lengths of the indicated form, an [inspection menu](menus.md#model) with at most $`N^c`$ sites per draw serving all sources of size at most $`32N`$ needs $`\Omega_c(N)`$ bits of selection. This persists with every input essential to both guard and output, one NOT on this exact guard, and total increasing outputs. The hard test family itself has an $`O_c(N)`$-bit selection with one site. Its members have **linear-size positive DAGs** by redesign. The theorem prices the selection among wirings that only access the supplied two frozen branches.

## Small projections of large guards

Choose an integer $`a\ge256(c+6)`$ and set

```math
L=\lceil\log_2 N\rceil,\qquad m=64a^2 L,\qquad
K=2^{\lfloor\log_2(N/(64a^2))\rfloor}.
```

Select an active subtree $W$ and reserve the other positions as follows.

* In $`C_j`$, let $W$ be the entire first OR, whose two children are copies of $`C_{j-1}`$. Use a whole copy of $`C_{j-1}`$ in the other OR for padding. Let $p$ be the AND of its bits, $`q=0`$.
* In the square take all but the last row for $W$. Reserve the first clause of the last row for padding. Let $q$ be its OR, $`p=1`$.

Thus $`p=1,q=0`$ forces $`G=W`$ and leaves room for $m$ raw positions, $`2\log_2 K`$ address positions, two selectors $u,v$ and an extra bit, even in the square. All remaining positions can also serve as extra bits.

Label the ports of $W$ by variables from $m$ bits, with repetitions. A fixed labeling $P$ exists such that the projected function $`H(x)=W(P(x))`$ satisfies

```math
|x|\le m/8\ \Longrightarrow\ H(x)=0,\qquad
|x|\ge m-2aL\ \Longrightarrow\ H(x)=1 . \qquad (17)
```

**Alternating tree.** Choose labels independently and uniformly. At a fixed word of density $z$, the success probability evolves over pairs of levels by $`z\mapsto(2z-z^2)^2`$. Below $`1/8`$ the new error is at most $`4z^2`$. Above $`7/8`$ it is at most $`2(1-z)^2`$. Starting at error at most $`1/8`$, after $`j-1`$ steps the error on one copy is at most $`2^{-2^{j-1}}/4`$, by squaring four times the error at each step. The final OR incurs at most twice this. Since $`2^{j-1}=\sqrt N/2`$ and $`m=O_c(\log N)`$, a union bound over all $`2^m`$ words suffices. This is the familiar probabilistic amplification idea for monotone formulas.

**Square.** In each active row place an independent uniform perfect matching of the $m$ variables, one pair per clause. Repeat the first pair in any remaining clauses. Eventually $`w\ge m/2`$. A full row always requires at least $`m/2`$ ones. For a word with $`z\le2aL`$ zeros, expose the partners of its zeros one after another, conditional on success so far. The probability of passing one row is

```math
\prod_{i=0}^{z-1}\left(1-\frac{z-i-1}{m-2i-1}\right)
\ge\exp(-4z^2/m)\ge\exp(-L/4).
```

Indeed each fraction is at most $`2z/m\le1/2`$, and $`\ln(1-u)\ge-2u`$ on that interval. The failure probability for the whole OR is at most $`\exp(-(w-1)\exp(-L/4))`$. The inner product in this exponent grows as a positive power of $N$ since $`1/2-1/(4\ln 2)\gt0`$. Again take a union bound over all words.

**Independent queries.** Add the raw copies to $P$. As in [the projection decoder](balanced.md#equivalence), set $`D_i=L_i\lor(W\land U_i)`$, using the AND and OR of each label class including its raw copy. Then $`D(P(x))=x`$ and $`H(D(z))=W(z)`$ for every independent word $z$ on the active and raw positions. Neither the source nor the entry needs to compute $H$ separately. In particular arbitrary site queries need not respect the labeling.

## Hidden endpoints

On $m$ bits sample uniformly from $`X\subseteq Y`$ with $`|X|=m/16`$ and $`|Y|=m-aL`$. By (17) these are low and high for $H$. Every fixed high query has at least $`m/16`$ positions outside $X$ that the $`aL`$ uniform omissions outside $X$ must avoid. For a fixed low query there are at least $`aL`$ positions of $Y$ outside the query that the uniform $`m/16`$-set $X$ inside $Y$ must avoid. In either case sampling without replacement bounds the required probability by $`\exp(-aL/16)`$. Thus (14) holds with

```math
\lambda=aL/(16\ln 2).
```

## A whole role vector in linear size

Take the [role vector construction](menus.md#a-general-bound) on the $m$ decoded bits with guard $H$, using the $K$ addresses. Call its positive target $`f_r`$. Let $R$ be the OR of all nonpadding ports except $u,v$. Form the output

```math
T_r=q\lor\left(p\land((u\land f_r(D))\lor(v\land R))\right),\qquad
A_r=G\land T_r,\qquad B_r=G\lor T_r. \qquad (18)
```

The address bits pass directly to $`f_r`$. Use $`A_r\lor(B_r\land\neg G)`$, exactly $`T_r`$. This uses one shared NOT and is increasing on the full cube. The frozen branches are precisely those displayed. Every nonpadding bit other than the selectors is exposed with $`p=v=1,q=u=0`$. The extra bit exposes $v$. A double address exposes $u$ with $`p=1,q=v=0`$. Padding bits are exposed with both selectors zero in the square, or by a double address with $`u=1,v=0`$ in the alternating tree.

To count gates, share $W$ inside $G$ and use it in place of $`H(D)`$. Computing $G$ and the decoder costs at most $`3N+2m`$, since the label classes are disjoint. All selector and padding tests $p,q,R$ together take at most $`2N`$ gates. Generate the $K$ address tests with fewer than $`2K`$ gates using all prefixes, and the double test in at most $`2\log_2 K`$ gates.

Partition the $m$ decoder outputs into groups of at most $`\lfloor L/2\rfloor`$ bits. There are at most $`192a^2+1`$ groups. In each, precompute every subset AND and OR, at most two gates per subset by removing one position. This costs $`O(a^2\sqrt N)=o(N)`$ for fixed $a$. An endpoint test is an AND of selected subset ANDs or an OR of selected subset ORs, one wire per group. The tests, role operations, address conjunctions and final OR together cost at most $`(192a^2+5)K`$ gates. The remaining outer gates including (15) in the form (18) and the sole NOT take at most twelve. The sum is below $`32N`$ for all sufficiently large $N$, with the same coefficient for every fixed $c$.

## Why an arbitrary adaptive query is covered

The test inputs of (16) have $`p=u=1,q=v=0`$ with extras zero and the projected endpoints in both active and raw positions. They are ordered across the two roles at the differing address. A first drop on ordered queries needs a drop of $`T_r`$ against $`T_s`$. Thus $`p=u=1,q=0`$ and $`v\land R=0`$ on both queries, by positivity of these common tests. This forces $`G=W=H(D)`$ on each. Decoding preserves order. The proof of (16) now applies literally to the **decoded** queries, including the conditional independence argument since each decoded query is fixed given the visible endpoints. Each source's constants depend only on its selected endpoints and roles. The projection and decoder are common.

Even after the pointwise amplification in [the menu bound](menus.md#a-general-bound), the site count is $`Q'=O_\gamma(N^{c+2})`$. The chosen $a$ gives $`\lambda\ge\log_2(KQ')+64`$ eventually. Thus $`\log_2 M\ge K/2=\Omega_c(N)`$.

For the matching order on this family, choose the $K$ role bits. Use one call to (18) at the original input. In the expression for $`T_r`$ replace $`f_r(D)`$ by the role decoder from the menu bound using the returned branches. Whenever the replacement matters we have $`p=u=1,q=0,v\land R=0`$, so those branches are precisely (15) for the decoded input. Otherwise the common outer gates already determine the answer. This verifies the claimed upper bound even on words outside the projection.

Consequently a polynomial simulation for all read-once formula guards by this interface would require at least linear information about the source in its selected wiring, even at linear source size. The construction does not constrain source-specific DAG size beyond that interface.
