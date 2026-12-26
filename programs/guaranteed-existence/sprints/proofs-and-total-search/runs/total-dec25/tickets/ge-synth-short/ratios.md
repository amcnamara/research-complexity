# Changing the ratio already gives the qualitative gap

**Attribution test.** The [short-board handback](../ge-surplus-short/verification.md) at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5` uses two rows per hole and actual occupancy inputs. Distinguish three statements.

1. At that ratio the exponential support versus **polynomial** real mass gap on an ungated bounded-degree graph follows from existing proofs.
2. If the ratio may change, **constant** mass, exact triples and maximum occurrence seventeen follow by the same proofs and ordinary padding. This deduction alone gives a bound of 175.
3. A further local construction below gives mass below **62**, exact triples and maximum occurrence eighteen, with no occupancy inputs. Even the headline numerical existence statement can be recovered after adding satisfiable components. This third step is a candidate deduction here. It does not attribute those constants, the occupancy calculation or the specific formulas to an earlier paper.

## What follows from the papers

Take $t$ holes, $m$ rows of degree three and $h$ available edges at every hole, so $`3m=ht`$. Use one independent bit per edge. An empty row or a pair of marks at either endpoint is a violation. No onto clause is present. Columns are indicators of any consistent literal restrictions containing such a violation. On the full cube require one finite sum to equal one identically. Merge equal columns. Use $J$ for support, $M$ for the sum of absolute coefficients, and count degree including all source bits. All upper bounds below concern lists with both literal polarities.

### Real cost after sparsifying

Set the nonedges to zero in the **construction** in [Tripodo, Hexagon v1, Proposition 14 and Corollary 16](https://hexagonmath.org/pdf/2611.01187v1#page=6). Recount the surviving numerator terms. With $p,q$ occupied rows and holes and $w$ marks, the signed numerator is

```math
 (m-p)+(w-q)-(w-p)=m-q=d+z,\qquad d=m-t,\quad z=t-q.
```

The first summand counts empty rows. Each excess counts marks after the first on a line, at one term for each pair using earlier exclusions. Thus the numerator costs $`R=m+3m+t\binom h2`$. For $`Z_j`$ the empty-hole indicator and $`H\subseteq[t]`$, use

```math
 \frac1{d+z}
 =\sum_H \frac{(-1)^{|H|}}{d\binom{d+|H|}{|H|}}\prod_{j\in H}Z_j,
 \qquad I(d,t)=\int_0^1 u^{d-1}(2-u)^t\,du .
```

Indeed integrate $`u^{d-1}\prod_j(1+(u-1)Z_j)`$ and sum absolute coefficients for $I$. Multiplication preserves a source or gives zero, so $`M\le R I(d,t)`$. For $`m=2t`$ the original Gaussian integral estimate gives $`I=O(t^{-1/2})`$. For $`m\gt2t`$, use $`u(2-u)\le1`$ to get $`I\lt1/(m-2t)`$. This last inequality is strict for positive $t$. At any fixed ratio above two the linear numerator gives **constant** cost. Keeping the numerical complete-board upper bound and omitting the recount would lose this conclusion.

The coefficient at level $k$ is a signed binomial sum of reciprocals $`1/(d+i)`$, $`0\le i\le k`$, by expansion inside the integral. A common denominator divides $`\mathrm{lcm}(1,\ldots,m)`$, with $`O(m)`$ bits. For instance the prime powers newly crossed between $a$ and $`2a`$ each contribute their prime to $`\binom{2a}a`$ by the factorial valuation formula, with at most one new power per prime. Iterate at powers of two. Polynomial total mass bounds the merged numerator bit lengths by $`O(m)`$ too.

### Graph choice

For fixed $`h\in\{6,7,9\}`$ one can take $`t=3s`$. Use $h$ row groups and three hole groups, each group of size $s$. Put an independent uniform bijection at each pair of groups. This is simple and biregular. For $`h=9`$ and **any** large $t$ instead take three batches of $t$ rows, each sending three independent bijections to the holes. In either scheme for a fixed $a$ rows and $`b=\lfloor7a/4\rfloor`$ holes the chance all their edges land there is at most $`(3b/t)^{3a}`$. Within a bijection this follows by sampling without replacement. For small fixed $`\eta\gt0`$ the failure probability up to $`a\le\eta t`$ is at most

```math
 \sum_{a=1}^{\lfloor\eta t\rfloor}
 \binom ma \binom tb (3b/t)^{3a}
 \le \sum_{a=1}^{\lfloor\eta t\rfloor}
 \big(C(a/t)^{1/4}\big)^a=o(1).
```

Here $C$ is absolute for these three choices. Take $`C\eta^{1/4}\lt1/2`$ and use convergence at fixed $a$ with a geometric tail. More than $`7a/4`$ neighbors guarantee more than $`a/2`$ unique neighbors by counting the $`3a`$ edges.

For the batch version, conditional on $k$ disjoint bijections in a batch, the next must avoid their union, $`k=1,2`$. For fixed $j$ the number of compatible unordered choices of $j$ forbidden hits is $`(kt)^j/j!+O_j(t^{j-1})`$, since each edge conflicts with only boundedly many. Each such set occurs with probability $`(t-j)!/t!`$. Even and odd truncations of inclusion-exclusion give limiting avoidance probability $`e^{-k}`$ uniformly. Simplicity thus has limiting probability $`e^{-9}`$ for all three batches. This repeats the [parent graph argument](../ge-surplus-short/projection.md) at `4ff6560c024fdab7759817a3a2e27590f3c28360` with a changed ratio. Choose a successful graph. The argument gives existence without an efficient graph selection claim.

### Support, integer cost and degree

[Mikša and Nordström, CCC 2015, Theorem 4.9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol033-ccc2015/LIPIcs.CCC.2015.467/LIPIcs.CCC.2015.467.pdf#page=17) and [JACM, Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) give PC degree greater than $`\lfloor\eta t\rfloor/12`$ and exponential PC and PCR size for this functional graph formula over any field. The denominator in the size–degree tradeoff is linear in $t$ because there are $`ht`$ edge inputs. The two sides of each edge bit are formal twins in PCR. Reverse the mark convention if necessary.

For clarity the [Braulov–Filmus–Smal v1 sparse completion, Lemma 3.1](https://arxiv.org/pdf/2612.37676v1#page=10) plugs the formal gap. Subtract one from the $J$ terms considered as polynomials in twin symbols. The polynomial vanishes on complementary Boolean assignments. For one pair write it as $`f+xg+yh'`$. When $f$ has fewest terms use

```math
 -f(x+y-1)+x(f+g)+y(f+h').
```

When $g$ has fewest use $`g(x+y-1)+(f+g)+y(h'-g)`$, exchanging the roles when needed. Both residuals vanish on all valid remaining inputs. For slice sizes $`a\le b\le c`$ the child sparsities are at most $`a+b,a+c`$ in some order. Since $`a+(a+b)^2+(a+c)^2\le(a+b+c)^2`$ for these integers, induction on pairs gives at most $`(J+1)^2`$ side multiples. This argument works with arbitrary field coefficients. The guarded clause multiples and side multiples yield ordinary PCR by successive variable multiplications and a balanced sum of the lines, polynomial in $`t+J`$ regardless of coefficient magnitudes. Hence $`J=2^{\Omega(t)}`$ at unrestricted degree. Also, a degree $D$ list gives a degree $`O(D)`$ PC proof by multiplying out the guards one literal at a time and multilinearizing, using uniqueness on the Boolean cube. Thus $`D=\Omega(t)`$.

This is the same support deduction as [the earlier project comparison](../ge-primal-actions/arbitrary.md) at `83395b406d5b1e3b5216fb8df6889cfbe5b199fb`. Every nonzero integer costs at least one. For any of these formulas on linearly many bits, partition into complete assignments and name a violation at each to obtain a positive unit integer list of mass $`2^{O(t)}`$. So minimum support and minimum integer mass are exponential, including when the real optimum stays bounded. No rounding or symmetry assumption occurs here.

## Immediate exact-triple consequence

At $`h=6`$ the unpadded sparse bound is $`23t I(t,t)=O(\sqrt t)`$ and all edges have eight occurrences. At $`h=7`$ it is $`(91t/3) I(4t/3,t)\lt91`$ and all edges have nine occurrences.

Now give each binary pair clause $C$ its own independent input $z$ and use both $`C\lor z`$ and $`C\lor\neg z`$. Split each affected term on that bit. The same equality holds at every value of every pad. Conversely fix all pads to zero in any proposed identity. Each surviving term still has an original source, so support and degree do not increase. For seven edges per hole this gives

```math
 N=35t,\qquad \#\text{clauses}=175t/3,\qquad
 \text{maximum occurrence}=17,\qquad M\lt175 .
```

Indeed each original edge has one row clause and eight doubled pairs, and the $`28t`$ pads occur twice each. The numerator count after splitting is the clause count. The degree is at most $`7t+1`$. Every nonzero mask has uniform probability at most $`1/8`$, implying $`M\ge8`$. This establishes the qualitative constant-versus-exponential gap for exact triples directly, with the graph calculation and standard padding. The exact numerical bound 88 is a different test.

## Using a third literal already in the term

Here is an additional calculation for $`h=9`$, $`m=3t`$. It adapts the first-mark expansion in Proposition 14 to control occurrences. It gives $`23t`$ inputs, $`62t`$ clauses, degree at most $`9t+1`$, mass below 62 and maximum occurrence eighteen.

For each later position $j$ on a line, order the earlier positions by a permutation $`\pi_j`$. For every earlier $i$ use

```math
 x_i x_j \prod_{\ell\text{ before }i\text{ in }\pi_j}(1-x_\ell).
```

Summing over $i$ gives $`x_j`$ times the indicator of at least one earlier mark. Thus each nonempty line is charged for all marks except its first in the original line order. The auxiliary orders may depend on $j$.

* For the first entry of each permutation, use the fresh-pad split of its bare pair.
* For every other entry choose one preceding position $k$ in that permutation. Insert only the clause $`\neg x_i\lor\neg x_j\lor x_k`$. The term already contains its violation. On any two or more marks at least one term fires. Conversely each violation contains a marked pair.

The following words specify the local construction. In a guard word, the successive digits give $k$ for entries two onward. A dash denotes the empty list.

| Line | Later position | Earlier order | Guards |
|---|---:|---|---|
| Row | 2 | 1 | — |
| Row | 3 | 21 | 2 |
| Hole | 2 | 1 | — |
| Hole | 3 | 12 | 1 |
| Hole | 4 | 123 | 11 |
| Hole | 5 | 2134 | 222 |
| Hole | 6 | 31245 | 3333 |
| Hole | 7 | 451236 | 44445 |
| Hole | 8 | 5612347 | 555666 |
| Hole | 9 | 76812345 | 7766888 |

Each hole has eight pads and $`36+8=44`$ clauses. The incidences on its marks, including positive guards, are $`14,13,14,14,14,14,12,12,9`$. Each row has two pads and six clauses including its positive triple. Its mark incidences are $`4,6,4`$. In each of the three batches choose the middle row position to be the edge of its second bijection. Every hole has exactly three such edges. Place them at positions seven through nine there, and place the rest arbitrarily. Every mark has at most eighteen occurrences. Each pad occurs twice. There are $`9t+8t+6t=23t`$ inputs and $`44t+18t=62t`$ clauses.

There is one numerator term per clause. The two branches of a bare pair fix its pad to opposite values. All sources are legitimate even at arbitrary pad values. Multiply by the earlier reciprocal, now with $`d=2t`$. This gives $`M\le62t I(2t,t)\lt62`$. A term tests at most all $`9t`$ edge bits and one pad. Coefficients have $`O(t)`$ bits and the expanded list has at most $`62t\,2^t`$ occurrences. Given the graph one can print and merge in $`2^{O(t)}`$ bit operations with $`O(t)`$ bits per entry using ternary masks.

In fact for $`I_j=\int_0^1u^{2t-1}(2-u)^{t-j}\,du`$ the merged mass here is $`t(3I_0+44I_1+15I_2)`$. The number of excluded holes in the reciprocal expansion is zero for an empty row, one for a hole pair and two for a row pair. Opposite types cannot merge since their positive edge sets distinguish them. The fully negative holes recover the selected set in each type. A line guard alone cannot empty another hole, so duplicate masks have the same sign. In particular the bound 62 is asymptotically attained by this vector. With $`u=1-v/t`$, dominated convergence gives $`tI_j\to1`$, since the integrand after the change is bounded by $`e^{-v/2}`$ for $`t\ge2`$ using $`u(2-u)\le1`$.

For the lower bounds fix all pads. Every surviving pair-clause violation contains an original pair and every row triple is unchanged. This is sufficient to transfer any list on the whole cube to the original graph. The support and degree estimates above apply. In particular, with $`N=23t`$, the minima of real support, integer support and integer mass are each $`2^{\Theta(N)}`$, whereas real mass lies in $`[8,62)`$. This argument does not transfer the constant upper in the reverse direction to a board of ratio two.

### Recovering a literal numerical existence statement

For all sufficiently large $n$ take $`t=\lfloor n/9\rfloor`$. On $`r=42n-23t`$ additional variables place $`f=69n-62t`$ satisfiable clauses. We have $`r\le f\lt 2r`$. Number these variables cyclically from zero. Use all $r$ positive triples at offsets $`(0,1,2)`$ and the first $`f-r`$ at offsets $`(0,2,4)`$. They are distinct and each variable occurs at most six times. All are satisfied by setting the added bits to one.

The upper list ignores these extra variables. Any other list restricts back to the hard part by that all-one assignment. Since $`t=\Theta(n)`$, the exponential orders remain. Thus even $`42n`$ inputs, $`69n`$ clauses of three distinct literals, maximum occurrence eighteen, degree at most $`n+1`$, $`O(n)`$ bits per rational coefficient and mass below 62 can hold together. This explicit padding uses disconnected satisfiable clauses and a different graph. The counts alone do not capture the two-to-one construction with occupancy trees. There is no minimality or equal occurrence claim.

### Reproduction and limits

[ordered.py](ordered.py) checks both line tables at every mark and pad assignment, computes the exact prices and sums the squared residual on cyclic examples at three, four and five holes using compatible pairs of masks. There are 682, 1,821 and 4,551 merged terms respectively. These small graphs test algebra only. It also checks the additional variable and clause counts through $`n=74`$ starting at 27. [Excess.lean](Excess.lean) proves the first-mark sum, invariance under changing the earlier order, the induction step and two signed identities. Its five axiom reports use only `propext` and `Quot.sound`. The counting table, graph construction, integral, use of PC and PCR bounds and global implications are hand arguments. Neither this nor the underlying short-board comparison receives independent review here.
