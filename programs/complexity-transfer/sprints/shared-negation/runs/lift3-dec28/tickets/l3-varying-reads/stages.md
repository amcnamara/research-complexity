# More changes on longer intervals, even with a separate weight rank

There is a second way to iterate the splice. After each early test, enable **both leaf choices everywhere in that copy**. The next test can then start from the same mask no matter where the change was forced. The final test has no such expense. The combination gives a stronger range requirement for long intervals. It also handles an extra independent weight rank like the one used by the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md).

## Statement

Keep the [same gates, closures, residual and observations](chains.md#signals-and-proof-cost). Write $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`s\le P^a`$, with fixed $`a\ge1`$, $`b\ge0`$, $`c\gt0`$. Use an integer $`R\ge1`$. Consider an interval of $W$ consecutive central weights with common outer flags. Give the positive continuation the additional rank

```math
 \left\lfloor |x|/w\right\rfloor,\qquad w=\lfloor c\ell\rfloor ,
```

in any encoding constant on each rank interval. **The inputs of the recorded NOTs must still be positive in the raw ports and earlier recorded bits after the common substitutions, across the entire interval.** In particular, rank flags varying between the tests may go to the continuation, but cannot reset the recorded word. Output gates and suppliers must all be priced for an implementation claim. For a direct lower test this amounts to allowing extra information to the continuation.

There are constants $`A_1,C`$ depending only on $a,b,c$ such that the following holds for all sufficiently large orders. Use any integer $`0\le p\le P^{1/16}`$ with

```math
 R^2\le\ell/C,\qquad W\ge(p+1)\ell\,2^{A_1 R^2}.
 \qquad (5)
```

The common test below has $p$ smaller placements before the [large test](chains.md#the-common-test-family). Assume a fraction at least $`P^{-b}`$ of its product of coherent bases qualifies at **all** of these stages.

* At the start of each early stage some joint proofs use at most $`R n_*`$ ordinary occurrences **in that stage's copy**, with $`n_*`$ the number of its ordinary positions.
* In the last stage use the [original coverage condition](chains.md#change-theorem) for $g=w-1$, indexing the large copies only. This bounds joint proofs at histories, including the empty one.

A bound per designated ordinary position in the joint proofs suffices. The local bound at each stage can allow concentrated reads. It is a separate premise from a single bound averaged across the entire installation. Set $r=2R$, $`B=256r^2+1`$, $T=64B$ and $`k=\lceil20(a+b+12)B\rceil`$. Then **one positive chain** starting at a qualifying base exhibits at least

```math
 p+D,\qquad D=\left\lfloor\log_2\left(1+\frac{w-1}{6k}\right)\right\rfloor
 \ge L-2\log_2 R-O_{a,b,c}(1)
 \qquad (6)
```

strict recorded word changes. In particular the range on that chain has at least $p+D+1$ values. If there is no extra rank, the same assertion holds for any list of $W$ increasing central weights with common flags. These need not be consecutive.

## The small test fits a single rank interval

Choose a sufficiently large constant $A$ depending on $a,b,c$, then $`A_1`$ large relative to $A$ and finally $C$ sufficiently large relative to both. Put

```math
 n_*=4\left\lceil\ell\,2^{A R^2}/4\right\rceil,\qquad
 k_*=2\left\lfloor(w-1)/12\right\rfloor,\qquad
 m_*=\left\lfloor\frac{n_*}{32\cdot2^{32r}}\right\rfloor .
```

We have $`6k_*\le w-1`$, $`k_*=\Theta_c(\ell)`$, $`m_*\ge n_* /(64\cdot2^{32r})\ge k_*`$ and $`r\le(\log_2 n_*)/128`$ by the choices of constants. Use a single copy with $`n_*`$ ordinary positions, $T$ matchings and one common parity. With all other copies held fixed, start this copy at its coherent singleton base at the first weight of a full rank interval. Allow its leaves to double, keeping exterior padding unchanged through $w-1$ additions.

Consider qualifying bases at which there is **no change** on any such enlargement by at most $`6k_*`$ leaves. Use [the record argument](chains.md#the-records-of-the-proofs) at the empty history, with this one copy and $`k_*`$ flips. The bound on occurrences lets us cut the joint proofs here without choosing among copies. The common upper mask of two grouped donors has at most $`6k_*`$ additional leaves and the mixed mask at most $`4k_*`$. Both are in the current rank interval. The same actual-word argument excludes odd one-sided differences. The rank is at most the following sum by a [squarefree expansion](Squarefree.lean).

```math
 \sum_{i=0}^{k_*/2}\binom{n_*/2}{i}
 \le \left(\frac{\mathrm e n_*}{k_*}\right)^{k_*/2}.
```

Indeed for each fixed column $E$ the product of shifted distances in [the diagonal matrix](chains.md#density-and-iteration) is a polynomial of degree at most $`k_*/2`$ in the incidence coordinates of the row set $F$. Repeated powers of a binary coordinate reduce to that coordinate. Consequently each column is in the span of the evaluations of the indicated squarefree monomials. For the sum bound multiply by $`(k_*/n_*)^{k_*/2}`$ and bound by $`(1+k_*/n_*)^{n_*/2}`$. This is the elementary dimension argument behind the [uniform intersection bound](https://www.i-repository.net/contents/osakacu/sugaku/111F0000002-01203-15.pdf#page=6).

The number of choices of flips per donor divided by this upper bound is at least

```math
 \left(\frac{\sqrt{n_*/k_*}}{64\sqrt{\mathrm e}\,2^{32r}}\right)^{k_*}
 \ge P^{(a+2)B+b+5}.
 \qquad (7)
```

To see the last inequality take binary logs. The left exponent is at least $`k_*(A R^2/2-64R-O_c(1))`$, and $`(a+2)B+b+5=O_{a,b}(R^2)`$. This fixes $A$ independently of the eventual number of stages or desired saving. The pattern, matching and coloring cost at most $`P^{(a+2)B}`$ as in (2) there, omitting the set of earlier copies since it is fixed. The count remains valid with $`q\le s`$ virtual slots. The excluded fraction is at most $`P^{-b-5}`$ in each fiber of fixed exterior base bits. This proves the early change requirement.

The refinement of the intersection estimate is important. Simply using $`(1+n_*/2)^{k_*/2}`$ would lose a factor growing like $`k_*^{k_*/2}`$ at this scale. At fixed $R$ the small test needs just $`O_{a,b,c,R}(\ell)`$ leaves in total.

## One placement and one chain

Each early copy has $`z=T n_*/2+n_*+1`$ leaves. Install all $p$ early copies and the $M$ large copies simultaneously. Take $C$ large enough for $`A/C\le1/16`$. Then $`pn_*=O(\ell P^{1/8})`$, $`T=O(\ell)`$ and $`n=\Theta(v^{1/4})`$ in the last stage. Thus the [same routing estimate](chains.md#the-common-test-family) for $`O((p n_*+Mn)T\lceil v^{1/8}\rceil)`$ segments gives disjoint routes on $o(v)$ rows with the required avoidance. Every copy has private pins. Regional constants, extra checks, the negative witnesses in one copy and the positive repairs are unchanged even when some other copies have both values everywhere at their leaves.

Start at the first full rank interval in the common stretch of $W$ weights. At every early stage only the current copy varies. Earlier copies have both choices enabled at all leaves. Later copies have their base values. Advance to the next stage by doubling all remaining singletons in the current copy and increasing exterior padding in the fixed order to the first convenient rank boundary. More precisely, if the stage starts at weight $w'$ choose the next start as the first multiple of $w$ at least $`w'+\max(z,w)`$. Thus each advance uses at most $z+2w$ weight positions. The initial alignment and final interval need at most $2w$ more. The total fits by (5) since $`z+2w\le\ell\,2^{A_1 R^2}`$ and $`2w\le\ell\,2^{A_1 R^2}`$ with $`A_1`$ sufficiently large. Exterior padding can always be added on the original host.

The base product consists of independent information strings for every copy. At each early stage, average the excluded fraction in (7) over all strings outside that copy. Eligibility can depend on the entire product. The earlier doubles and exterior padding at this stage are already fixed, independent of every previous choice of enlargement. In the final interval hold the earlier copies completely doubled and apply the large test to all last-stage copies together. Conditional on the early strings, the large theorem excludes at most $`P^{-b-2}`$ of the last base product. The sum $`pP^{-b-5}+P^{-b-2}`$ is less than $`P^{-b}`$.

Choose one qualifying base outside that union. In each early interval take an enlargement giving a change, then complete the doubling and padding just specified. The next starting mask includes that enlargement **for any of the possible choices**. In the last interval take the whole chain supplied by the large test. The recorded word is lexicographically nonincreasing throughout the resulting positive chain, including between rank intervals, by the hypothesis on the recorded computations. Every strict change counts, proving (6).

Without an extra rank, do the same construction on indices in the increasing list, in blocks of $w$ indices. When the index advances by $j$ with $`h\le j`$ additional doubles, add the actual weight increase minus $h$ in exterior ports. This number is nonnegative, including at every intermediate index used by a splice. Thus inclusion and the width accounting are preserved.

## Consequence for an independent rank

Let $H$ be a nonnegative integer bound on actual changes on these chains. Let $u$ physical NOT outputs give a common configuration on $`W\ge (8v+1)/2^u`$ consecutive central weights. A sufficient condition is that these form a prefix in a raw computation independent of the additional rank and determined by weight on both required signs. Indeed on one padded positive chain through the central weights the prefix drops lexicographically, so there are at most $`2^u`$ intervals. Weight determinism transfers their settings to both signs. Without the extra rank the same count of weights suffices even for a nonconsecutive configuration.

Under the stated coverage on the indicated tests,

```math
 u+H\ge\ell-O_{a,b,c}(R^2).
 \qquad (8)
```

Here is a direct proof including the choice of test. Assume $`\ell-u-H\gt C'R^2`$ for a sufficiently large constant $`C'\ge C`$. Then (5) holds for the read scale, $`H\le\ell`$ and $`W\ge2^{H+C'R^2-1}`$. Set $`p=\max(0,H-D+1)`$. It is at most $`\ell+1`$. When $`p\ge1`$,

```math
 W\ge 2^{p-2}2^D 2^{C'R^2}
 = \Omega_{a,b,c}\left(2^p\ell\,2^{C'R^2}/R^2\right).
```

Since $`2^p\ge p+1`$ here, (5) follows for $C'$ sufficiently large. By (6) we get $H+1$ changes.

For $p=0$, if $`W\ge 2w`$, take one full rank interval, or simply the first $w$ selected weights without a rank. Apply the [large theorem](chains.md#change-theorem) alone to obtain $`D\gt H`$ changes. If $`W\lt2w`$, at most three rank intervals intersect the stretch. In the largest intersection (or the entire list without a rank) apply the large theorem alone. It gives $`W=O_{a,b}(R^2 2^H)`$, contradicting $`W\ge 2^{H+C'R^2-1}`$. In both cases use the coverage hypothesis for just this large test at the selected weights. The choice of test throughout is determined by the parameters and the common configuration before looking at the proofs.

With $q$ remaining recorded NOTs, this gives a raw requirement $`u+q\ge\ell-(H-q)-O_{a,b,c}(R^2)`$ **even if the continuation sees the independent rank**. For parallel observations or boundedly many nonsingleton paths, constant read bounds still exclude every growing saving in the raw budget, on every subsequence and for each fixed degree. With arbitrary dependencies the two restricted gains at $`q\le\lfloor\log_2 L\rfloor-1`$ and $`q\le\lfloor\log_2 L\rfloor`$ in [the cost table](prices.md#scales-at-fixed-degree) likewise survive for constant reads. With $`H\le q+O(1)`$ a growing saving $S$ now requires $`R=\Omega_{a,b,c}(\sqrt S)`$ on the specified tests. The stronger scales without that rank are in [the direct comparison](prices.md#scales-at-fixed-degree).

In a physical circuit the suppliers of the two sets of observations still count once each where used. The independent-rank argument lower bounds the raw count even when granting that rank as extra information. A new joint implementation must separately meet the hypotheses on its actual producers before the argument can be applied to it. If an early varying NOT can use rank flags, its value can return high at the next boundary. The concatenation step would then be unjustified.
