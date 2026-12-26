# Which budget comes from HALF-CLIQUE?

**Decision for the family obligation.** At the exact integer depth $j$ the two branches suffice even with a constant third input. The stronger bound below comes entirely from restricting to the third input. It survives replacing the two branches by easy functions attaining opposite values. Both arguments allow arbitrary circuit redesign.

## The fixed output

Use the [shared conventions](../../../../../../../negation-bounds.md) and [Kardeş v1, §§2–3, equations (1)–(6)](https://arxiv.org/pdf/2612.00464v1#page=6), posted 30 November 2026, external preprint. All logs are binary. Write $`L=\log n`$, $`\ell(t)=\lfloor\log t\rfloor`$ and take, at every sufficiently large length,

```math
m=\min\{p\text{ prime}\mid p\ge L^2(\log L)^3\},\qquad
w=\lfloor\sqrt{n/8}\rfloor,\qquad
Q=\binom w2,\qquad j=\ell(Q/m).
```

Use zero on the agreed finite exceptional lengths. Fix the same Harnik–Raz predicate $`h=h_m`$ at all occurrences of a given prime. It accepts if some polynomial of degree below $c$ over $`\mathbb F_m`$ has at least $`\lceil k/2\rceil`$ distinct values on $`1,\ldots,k`$ and all its values there index one bits. Take any **one fixed** admissible [Cavalar–Kumar–Rossman choice](https://arxiv.org/pdf/2012.03883v2#page=11) throughout, with $`k=\Theta(\sqrt m)`$, $`c=\Theta(\sqrt m/\log m)`$ and equation (3) below. The [2022 Algorithmica article, §2, just before Lemma 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9705498/) uses $`k=\sqrt m`$ and $`c=k/(18B\log m)`$ with a sufficiently large absolute constant and suppresses integer rounding. Use the same fixed admissible rounding and constant across lengths and comparisons. The approximation estimates for that choice are the external input to the seed bound. The empty and full strings give opposite values, using the identity polynomial at the latter for large $m$.

Put $`T_0=h`$, $`T_{i+1}=\mathrm{Maj}_3(T_i,T_i,h)`$ on fresh disjoint variables. Let $`H_w`$ test for a clique of size $`\lceil w/2\rceil`$ on the $Q$ unordered distinct vertex pairs. Only $`R=H_w`$ denotes K3 in the following comparison.

```math
F_R(X,Y,Z,P)=\mathrm{Maj}_3(T_{j-1}(X),T_{j-1}(Y),R(Z)). \qquad (6)
```

Each branch uses $`b=m(2^j-1)`$ bits by doubling the seed count and adding one at each step. Allocate $`X,Y,Z,P`$ in that order, with a fixed standard ordering of the edges. The number $a$ of allocated nonpadding bits and the ignored suffix satisfy

```math
m2^j\le Q\lt m2^{j+1},\qquad
a=2b+Q\le3Q-2m,\qquad
\lvert P\rvert=n-a,\qquad Q\le n/16.
```

For K3 each of the first $a$ independent bits is essential for large $n$. Translation of polynomial values makes $h$ transitive and nonconstant. Vertex permutations act transitively on the edges of the nonconstant $`H_w`$. Every component can be exposed through majority by fixing the other two arguments oppositely at each ancestor. Replacements may ignore some $Z$ bits.

**Rounding.** Since $`Q=n/16+O(\sqrt n)`$ and $`m=\Theta(L^2(\log L)^3)`$ by Bertrand's postulate, define $`E=L-2\log L-3\log\log L`$. Then $`j=E+O(1)`$, and in fact $`j\le E-4`$. The final equality in the proof of Theorem 3.2 drops the bounded term. Excluding through $j$ forces at least $`j+1`$ NOTs for polynomial size eventually. That step alone does not give the printed real threshold $E$ at the same parameters. The stronger root implication below exceeds it. We keep $m$ and $j$ unchanged.

## The contribution of the root

Write $`S_q(f)`$ for minimum total size at most $q$ unary NOTs, including input NOTs. Count each binary AND, binary OR and unary NOT once in an arbitrary directed acyclic circuit with one exact output everywhere. Wires, fan-out and constants are free. Fix padding to zero throughout.

Fix $`(X,Y)=(1^b,0^b)`$. This proves $`S_q(F_R)\ge S_q(R)`$ for every $q$. For K3 this keeps *all* $Q$ edge bits with the original threshold. It grants no additional negation. The lengths $`8w^2\le n\lt8(w+1)^2`$ use this same triangular length. In particular $`n=O(Q)`$ as $w$ grows.

Use [Artsemyeu, `halfClique_negations`, lines 221–232](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L221-L232) at the 25 December public Lean pin, with [the edge convention](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Clique.lean#L167-L177). The [earlier build receipt](https://github.com/amcnamara/research-complexity/blob/75b82c391860e11b841543cd38fea6d5519f0c3e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) covers the named declaration. We inspected the same source without rebuilding it. Choose the ceiling threshold and a single deterministic outcome of probability one. Free constants become at most two shared constant gates in that model. For each fixed natural $A$, size at most $`n^A`$ thus gives size at most $`n^A+2\le Q^{A+1}`$ eventually after restriction. Any fixed polynomial fits such a budget by enlarging $A$. The external theorem gives

```math
\forall A\ \exists D_{A+1}\ \forall n\text{ sufficiently large}\ \forall q,\qquad
S_q(F_{H_w})\le n^A\ \Longrightarrow
q\ge \ell(Q)-\ell(\ell(Q))-D_{A+1}.
```

The **excluded** integer budget for this exponent is one less than the right side. To exclude every polynomial at a single budget, take any fixed eventually integer $`d(n)\to\infty`$ with $`d(n)=o(\log L)`$, for instance $`\lceil\log\log\log Q\rceil`$. Eventually $`d(n)\ge D_{A+1}+1`$ for each $A$ separately. Thus

```math
\begin{aligned}
L_*&=\ell(Q)-\ell(\ell(Q))-d(n),&
S_{L_*}(F_{H_w})&=n^{\omega(1)},\\[0pt]
L_*-j&=\log L+3\log\log L-d(n)+O(1),&
\lceil\log n\rceil-1-L_*&=\log L+d(n)+O(1).
\end{aligned}
```

No constant independent of the size exponent was supplied. This improves the starting comparison by importing an existing theorem. It leaves a growing gap and proves no unrestricted separation.

## Why the original depth survives any independent root

Fix $Z$ to a string giving $`R=1`$ if possible. The remaining output is the OR of two independent $`T_{j-1}`$ branches. Set every auxiliary seed at an internal majority of each branch to one as well. The result is an OR of exactly $`2^j`$ copies of $h$ on disjoint blocks. A constant-zero root works by setting all the auxiliary seeds to zero and using AND. In each case the free bits number $`m2^j`$. The other $`m(2^j-2)`$ branch bits, all $Q$ root bits and all padding have one consistent assignment. Even a root reading just $`Z_1`$ works.

Here is the two-block step of [Cruz, TR26-361, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/) as reproduced by [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298). Both are December 2026 preprints. Write $f$ for the OR on one half, so $`f(0)=0`$. With no NOTs just keep one half. Otherwise write $g$ for the input of the first NOT in topological order, and $`C(x,y,u)`$ for the output after replacing *all* its uses by $u$ and retaining the positive wire $g$.

1. If some $a$ with $`f(a)=0`$ has $`g(a,0)=1`$, then $`g(a,y)=1`$ everywhere by monotonicity. Thus $`C(a,y,0)=f(y)`$.
2. Otherwise $`g(x,0)\le f(x)`$ everywhere. Use $`g(x,0)\lor C(x,0,1)`$. When the first term vanishes the replacement is correct, and when it is one the answer must be one.

Both use at most the original total size. The OR costs the gate saved by deleting the NOT, and all shared wires may still be used. Subsequent NOTs need no monotonicity assumption. The AND case follows by gate duality, swapping AND with OR and flipping constants. This maps a function $`u(x)`$ to $`1-u(1-x)`$ with inputs left as wires, so an AND of copies accepting the top becomes an OR of copies rejecting the bottom. Dualize back at the end. Repeating at most $j$ times gives a zero-NOT circuit for one copy. Consequently

```math
S_j(F_R)\ \ge\ \max\{S_j(R),S_0(h)\},\qquad
S_0(h)\ \ge\ 2^{\Omega(\sqrt m/\log m)}=2^{\Omega(L\sqrt{\log L})}=n^{\omega(1)}. \qquad (3)
```

**Seed input and tie.** The second inequality uses [Cavalar, Kumar and Rossman, v2, Lemmas 2.17–2.18 and the proof of Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=11) as follows. The [definition on p. 6](https://arxiv.org/pdf/2012.03883v2#page=6) uses image size strictly greater than $`k/2`$, whereas [Kardeş p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) includes equality. Keep the inclusive predicate. On the image of a random polynomial of degree below $c$, strict acceptance already has probability $`1-o(1)`$ by Lemma 2.3. On independent fair bits, inclusive acceptance has probability at most $`m^c2^{-\lceil k/2\rceil}=o(1)`$ by a union bound over the polynomials, using the CKR margin $`k/2-c\log m=\Omega(k)`$. Thus the sum of positive acceptance and negative rejection exceeds $`9/5`$ eventually. Lemmas 2.17–2.18 bound this sum for any monotone circuit of size $s$ by $`3/2+s2^{-\Omega(c)}`$, giving the required exponent. No comparison of circuit complexities by pointwise domination is used.

The external inputs are the approximation estimates for the fixed admissible parameters. Bounded rounding can also be handled by using a smaller even approximation width $`u=\Theta(c)`$ with $`u\le c`$ and $`6Bu\log(m)\,k/m\le1/4`$. The same estimates then sum the geometric tail from $`u/2`$ and charge $`m^{-u}`$ per gate for closure. This uses independence only up to $u$ positions. See the [more general pinned-seed analysis](../lb-residual/seed.md) at `a9d9396ec32f6161ac736b03d9070f8dd0169a2f`. The seed lower bound is the only hardness input needed for the branch contribution. This gives no upper bound for the easy-root family and no reason to add the two budgets.

## NP attribution

The full family is called NP-complete in Theorem 3.2. Here is a direct hardness argument for the ordered layout that avoids delicate prime comparisons at arbitrary lengths. Given a graph on $v$ vertices with clique threshold $`2\le t\le v`$, choose the least sufficiently large $`n=2^{2^r}`$ with $`n\ge32v^2`$. The next such length squares the preceding one, so the blowup is polynomial. Both logs in the prime cutoff are integers. Trial division up to twice the cutoff suffices to locate $m$. Compute $`w,Q,j,b`$ by integer arithmetic. There are at least $2v$ vertices available. Join a clique of $`\lceil w/2\rceil-t`$ fresh vertices to the original graph, then fill the remaining positions with isolates. A clique of the required size must use at least $t$ original vertices and any original $t$-clique extends. Put the resulting graph at $Z$ and use the opposite branch constants. This establishes the usual many-one hardness from CLIQUE independently of the seed lower bound.

For membership, with the length parameters supplied, certify accepting seeds by coefficients and HC by a vertex list. At each claimed accepting majority certify two accepting children. The tree has polynomially many nodes and the certificates have polynomial length. This verifies membership under the usual polynomial-time length convention. We take the full uniform assertion at all lengths from Kardeş as external. We have not audited the bit complexity of rounding arbitrary real log expressions at every $n$. No uniform assertion is needed for the size bounds. Replacing HC removes the exhibited hardness reduction. It decides neither tractability nor hardness of the remaining Harnik–Raz language.
