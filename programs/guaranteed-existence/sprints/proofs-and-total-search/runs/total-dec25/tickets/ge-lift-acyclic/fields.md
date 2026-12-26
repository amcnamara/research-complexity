# The price of an arbitrary answer on the enlarged relation

Let $`R_p`$ be [the joint relation (1)–(2)](extension.md) with $`p\ge17`$ a sufficiently large odd prime. Use the exact two-party model of [Göös, Kamath, Robere and Sokolov (GKRS), ITCS 2019, Remark 9 and Appendix A](https://doi.org/10.4230/LIPIcs.ITCS.2019.38). A field partition sums rank-one matrices with arbitrary field entries to the all-ones matrix. The support of each summand must have a common valid answer. Write $`\chi_K`$ for the minimum number over field $K$. Each graph protocol costs $`\log_2|W|+q`$, with a fixed label for each vertex of $W$ and a maximum of $q$ deterministic communication bits per local report. All input pairs, all legal labels and all protocol choices of valid labels are covered.

**Claim.** On the same $L$ input bits, with $`D=rp/16=n/1024=L/36864`$,

```math
\begin{aligned}
 \chi_K(R_p)&\le 10M\,2^{36r} &&(\mathrm{char}(K)\ne p),\\[0pt]
 \chi_K(R_p)&\gt 2^{D/2} &&(\mathrm{char}(K)=p),\\[0pt]
 \mathrm{PPAD}^{cc}(R_p)&\gt L/221184,\qquad
 \mathrm{PPAD}^{cc}(R_p)=O(L).
\end{aligned}
\qquad (3)
```

Further, at least $p/48$ labels are needed to cover all inputs. The field partition lower bound must be proved again because adding the pyramid offers a new answer on **every** input.

## The cheap partitions

Apply [the original identity](../ge-lift-fields/fields.md) to the unchanged matching predicates. At a site, with $`s_0=0`$,

```math
1-\sum_{i=1}^d x_i=1-s_d+\sum_{i=1}^d(s_i-s_{i-1}-x_i).
```

The first update has two nonzero patterns, later updates at most five each. Each nonzero pattern violates at least one local clause. Choose the first such clause, and use the unit itself for the final error. Thus there are at most $5d$ terms, each a weighted pattern on at most three bits. Sum the right sites minus the left sites. Edges cancel and the constant is $p$. Divide through by $p$ whenever invertible. This uses at most $10M$ terms, with rational weights of magnitude at most $2/p$ before specialization. Split each pattern by its at most $3kr$ distinct addresses. On each part Alice checks the addresses and Bob checks the pattern using his specified entries. Each part is a rectangle and the matching label stays valid regardless of the pyramid. This proves the first line of (3).

## A joint logical test over the exceptional field

Work over any field of characteristic $p$. First allow the **full logical cube**. A refinement of a violation fixes all of its clause bits to their failing pattern and may fix other bits. There is a linear functional $Q$ with $Q(1)=1$ that kills all such indicators fixing fewer than $p$ bits.

* **Matching factor.** Use [the split-site proof](../ge-lift-fields/selectors.md) at `5bc9b9779e659aaba87e049424b8e22fbc74686d`, based on [Braulov, Filmus and Smal, v1, §2.5 and Lemmas 5.3–5.4](https://arxiv.org/pdf/2612.37676v1#page=15). On old complete graph edge monomials of degree below $p$ use zero on collisions and moments $`c_0=1,\ (-1-j)c_{j+1}=c_j`$ for matchings with $`0\le j\le p-2`$ in the recurrence. Both part sizes equal minus one in the field. Thus extending a matching from any uncovered site preserves its moment after summing over the incident edge. At a covered site just the covering edge contributes. This kills one minus the site sum times any multiplier of degree at most $p-2$.
* For clarity, write $`S_i`$ for the sum of the first $i$ old edge variables at a split site. Put $`1-S_i,S_i`$ on the successive internal edges through $`B_i`$ and use affine prefix sums. Every singleton selection at the old site satisfies all the local tests. Substituting in the squarefree failing pattern therefore gives a polynomial zero at each singleton. After Boolean reduction its terms of degree at least two are collisions and its affine part is a multiple of one minus the site sum. The remaining distinct literals in a refinement multiply this polynomial within the degree budget. The resulting moments on squarefree monomials define the functional, extended arbitrarily above budget. This calculation needs no global Booleanity of the affine forms.
* **Pyramid factor.** Follow [de Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) and [the acyclic parent](../ge-synth-intersection/matching.md) at `a066cf8c2a19aa714f8cdf051f342ac679915a68`. Give each squarefree monomial value one if its set is reachable from empty by reversible toggles using fewer than $p$ pebbles throughout, zero otherwise. A toggle requires both immediate predecessors for a nonsingleton, none for a source. On expanding extra literals, each refined implication failure is a sum of differences of paired monomials related by an allowed toggle. Their values agree. The apex cannot be pebbled within this budget, so its negative unit also passes the test.
* To see the apex bound, consider the first move blocking every source-to-apex path. Placing a nonsource requires its predecessors already blocked by pebbles. Removal cannot first block. Thus a source $[i,i]$ has just been added on a previously free path. Along this path the remaining $p-1$ indices enter its growing intervals one by one. For each new index $j$ join the first path interval containing it from $[j,j]$ by extending toward the opposite endpoint, then follow the free suffix. A pebble must occur strictly before joining, as the suffix excludes the new source. Every vertex before joining contains $j$ and excludes all later entrants. Thus these initial pieces are disjoint by order of entry. Together with the new source at least $p$ pebbles are present. Reaching the apex would block all paths.
* **Product.** Define $Q$ on monomials by multiplying the two values on their disjoint logical supports. A refinement factors and one factor vanishes, even when the refinement uses both blocks. This is the product argument in [Hubáček, Khaniki and Thapen, ITCS 2024, Theorem 18](https://doi.org/10.4230/LIPIcs.ITCS.2024.63). The empty monomial keeps value one.

## Restricting to the shared inputs

Now apply [the Walsh argument (4)–(5)](../ge-lift-fields/condensation.md) **once to the combined list**. For a set $T$ let $`\chi_T`$ be the sign character on those coordinates. This is a basis in odd characteristic. Define a seed functional by

```math
Y(\chi_T)=
\begin{cases}
 Q(\chi_B)& AB=T,\ 2|B|\le p,\\[0pt]
 0&\text{otherwise}.
\end{cases}
```

Two short preimages would contradict (2) on their symmetric difference. Thus $Y(1)=1$. For $`|T|\lt D`$, every preimage of size at most $p$ has size at most $`4|T|/r\lt p/4`$. This is where the extra factor two in the denominator of $D$ enters.

Write $a$ for any logical label's failure indicator. Its Walsh expansion uses only sets $S$ of at most three bits. If $T$ has a short preimage $B$, all $`B\triangle S`$ are still short. The corresponding sum of translated values is $`Q(\chi_B a)=0`$ by partitioning into refinements on the union of these bits with the clause bits. If $T$ has no short preimage, a short preimage of $`T\triangle AS`$ would give one of size at most $`p/2+3\le p`$ for $T$ by toggling $S$ back. It would then have size below $p/4$, a contradiction. Hence

```math
Y\!\left(\chi_T(z)\,a(A^\top z)\right)=0
\qquad (|T|\lt D).
\qquad (4)
```

This also holds with the character replaced by any function of fewer than $D$ seed bits. It immediately proves the cover claim. If $j$ labels cover every input, by surjectivity onto seeds their tests cover every seed. Partition into cells on their at most $3rj$ involved seed bits. Each cell indicator is unchanged on multiplying by one chosen valid test. If $`3rj\lt D`$, (4) kills all the cells despite their sum being one.

## Rank on any valid support

Put $`y_z=Y(1_{\{z\}})`$ and $`h(z)=(-1)^{n-|z|}y_z`$. Boolean interpolation gives full multilinear coefficient $`\sum_z y_z=1`$. In $`h(z)a(A^\top z)`$, the coefficient of a set $J$ is $`(-1)^{n-|J|}`$ times $Y$ applied to the failure indicator times the condition that all bits outside $J$ vanish. By (4) the degree is at most $n-D$.

Evaluate $h$ on the communication domain to form a matrix $H$. There are $`m=2^k=4096`$ Alice words per seed, each made of twelve separate binary addresses. For any given binary mask on those twelve positions Bob can realize its dot product modulo two with Alice's word by identity and constant-zero tables. Complementing both cells of one table realizes its complement. Take the column difference, complemented minus original, in each seed group successively. Every proper monomial of $h$ disappears. Its top monomial yields the product of the chosen Walsh characters. Their Gram matrix is $`2^{kn}I`$, invertible in odd characteristic. Thus $H$ has rank $`m^n`$.

Multiply the partition identity entrywise by $H$. On the entire support of each labelled rank-one matrix we can replace $h$ by its product with that label's failure indicator. For fixed Bob input each monomial depends on at most $n-D$ Alice words. The sum of the function spaces on sets of exactly $n-D$ words has dimension at most $`\binom nD m^{n-D}`$. Multiplication by the row factor and scaling each column cannot increase this bound. Adding ranks gives

```math
\chi_K(R_p)\ge \frac{m^D}{\binom nD}
 \ge \left(\frac{mD}{en}\right)^D
 = (4/e)^D \gt 2^{D/2}.
```

## All PPAD proposals

For each vertex $v$ in any Definition 15 protocol, run its report and those of its two proposed neighbors. This determines the mutual indegree and outdegree at cost at most $3q$, including loops and malformed proposals. On the resulting transcript rectangles use weights

```math
1[v=v_*]+\deg^-(v)-\deg^+(v).
```

Away from the root, nonzero weight requires a source or sink. At the root, weight is zero for a source with an outgoing edge, and otherwise its label must be valid, including for weight two. All weights sum to one pointwise by edge cancellation. Reduction to characteristic $p$ gives $`\chi_K(R_p)\le |W|2^{3q}`$. Consequently the cost exceeds $D/6$. Conversely, communicate both strings, choose the first failure and use a fixed directed triangle per answer. Open just the chosen triangle into a path by deleting one edge and entering its head from the distinguished root. The only other endpoint has the chosen label. Cost is at most $`L+\log_2(1+3F)`$.

This proves (3). One polynomial works eventually for each fixed field, since at most one prime equals its characteristic. Choosing the field after seeing the size allows an exponential obstruction at every prime. The distinction concerns exact labelled partitions and nonuniform communication.
