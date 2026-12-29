# What a paid tie would buy

**GUARD · reuse · candidate.** Use [the same hypotheses](slices.md) and exactly [the proposed reduction (1) and (2)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. In this file $s$ is the **whole positive supplier size** for one augmented matrix. It includes processing every trial used to create that one answer. Keep the ordered split graph and first-core singleton charge, all constants, split link trees, requests and matching from `c060812c806717c8acbca153a2de1d39121b3dfc`. The final decisions must be deterministic, nonuniform and correct on both full closures. Charge binary AND, binary OR and unary NOT once per physical gate, including raw complements and shared producers. Inputs, constants, wires, fan-out and depth are free. Retain induced packing, full Index lifting at $`2^{32784}`$ and the connected odd rational Tseitin degree input for the lower comparison.

## A completion on the large omitted set

Let $E$ be the counted positions, $`|E|=r`$, and $J$ the omitted set of size $`N-r`$. At $`X=|T\cap E|=i`$ replace the complement of an exterior bit by the threshold at $i$ on **the other positions of $E$**. These are exact negative rails on the tie. Use all prefix and suffix threshold tables and OR over splits of $i$ to omit each position in $`O(r^2+1)`$ gates total. Given a tie calculation $H$, use

```math
            [X\ge i+1]\lor([X\ge i]\land H).                  \qquad (25)
```

This is a positive raw test if $H$ uses only positive gates on the supplied signals and the remaining raw bits. Both signs of **every** disclosed bit are paid. No gate receives the mask weight, rank, pivot information or validity.

Here is a sufficient, explicitly priced condition for completing the tie. On that tie let $F$ be an increasing function of the inside bits agreeing with span on every required word. Suppose one circuit of cost $C$ on the two exterior rails and inside bits uses opposite literals of only $p$ inside positions, and computes $F$ on the **whole** inside cube for each tied exterior pattern. In particular the true span predicate is increasing everywhere. A paid permutation of the inside positions depending on both signs of the exterior is allowed before this step, provided it gives such a circuit with the same $p$ signed slots. Count that permutation in $C$. This condition also allows an ordinary signed circuit with all $`p=N-r`$ slots. Keep both rails of internal gates where available, using De Morgan duality. More precisely $C$ counts a positive calculation with the $p$ indicated substitute literals as extra inputs. An unrestricted signed computation supplied with **all** input signs gives this representation at constant factor. We do not assume that an internal complement can use a negative rail that has not been supplied.

Fix an exterior pattern on its tie, and put $`a=M-i`$. With $z$ the current inside weight, use the clipped recurrence

```math
\begin{aligned}
     J_0(x)&=[z\ge a],\\[0pt]
     J_b(x)&=[z\ge a+b]\lor
       \left([z\ge a]\land H_0\left(x,
            \big(J_{b-1}(x\setminus\{j\})\big)_{j\text{ signed}}\right)\right).
\end{aligned}                                                     \qquad (26)
```

Here $`H_0`$ denotes the supplied positive calculation with external rails held fixed. Clearing a slot affects every use of that input. The permutation is determined by the exterior only. The [clipping induction](../l3-review-projections/review.md#paying-for-the-two-outputs-together) gives

```math
           J_b(x)=[z\ge a+b]\lor([z\ge a]\land F(x)).
```

Inside the active interval, a true word supplies a one for each absent signed bit because clearing it changes nothing. On a false word clearing a present bit keeps $F$ false and drops $z$ below the child's upper guard. Thus substitute literals suffice in both directions. A previously cleared slot has constant negative rail one. Consequently from $`b=g`$ only the subset of **distinct** cleared slots needs to be stored. Each subset has remaining width $g$ minus its cardinality. Never recurse on a slot already cleared. Omitting those children preserves the proof by the correct constant literals. This is one computation for every possible tied pattern. It cannot be replaced by a different circuit chosen freely on each pattern.

Counting all state copies and threshold tables gives the following sufficient size $u$ per clipped test.

```math
       u=O\left(r^2+1+(C+M^2)
                     \sum_{l=0}^{\min(g,p)}\binom p l\right).     \qquad (27)
```

In particular at a **known single layer**, an omission threshold for every inside bit at the known inside weight supplies the true negative rails directly. Signed span has size $`O(M^3)`$ by the [reviewed binary projection cost](../l3-review-windows/review.md#direct-gate-check-for-the-projection), eliminating selected columns with their mark and using both polarities. Thus any size of omitted set works at a known layer with $`O(M^3)`$ positive gates. One can take no exterior and answer perfectly. For growing $g$ the direct use of (27) at $`p=N-r=\Theta(M)`$ instantiates more than any fixed power of $M$. This is the first price failure. The subset count is a bound on this particular implementation.

A concrete opposite extreme at the cubic price is to enumerate all $`2^{|J|}`$ inside subsets, requiring the enumerated bits by an AND, fixing that subset for the signed exterior calculation and ORing over subsets. On a tie the actual subset gives completeness. Subsets cannot introduce false membership by monotonicity. This costs $`O(2^{|J|}M^3)`$ with ordinary elimination. [PRODUCT's signed projection and live residues](../l3-distinguishing-span/compression.md#what-this-compression-retains-at-growing-widths) at `85a712e1a61b8b08fe5f50ecf54fa9c29a05ca20` even allow $`|J|\le\ell/10`$ at subcubic price using exponent $`\log_2 7`$ for the fixed layer. But such a long exterior fails (5) on our laws even with perfect tied bits. This includes examples where the omitted bits interact with the true span computation.

## Three ways of using a completion

**One choice per pair of laws.** Suppose that for every matrix in (1) and every pair of required laws a positive test of price $u$ has directed advantage at least $\xi$. If a sign is absent take a constant supplier. Otherwise finite minimax gives a distribution over such tests whose minimum positive mean exceeds the maximum negative mean by at least $\xi$. The payoff for any distribution on pairs depends only on the two marginals. Approximate each word's mean to within $`\xi/4`$ by a common list of $`O(M/\xi^2)`$ samples, by the Bernoulli tail and a union bound over $`2^{2M}`$ masks. Threshold the count between the two sides. The binary recurrence for counts gives

```math
            s=O\left(Mu/\xi^2+M^2/\xi^4\right).                  \qquad (28)
```

All samples are fixed nonuniformly. At $`u=O(M^3)`$ and $`\xi=1/(M g^{1/3})`$ this is $`O(M^6 g^{4/3})=o(P^6g^2)`$. The [adaptive obstruction](completion.md) and [simultaneous count obstruction](scale.md) apply even to the weaker demand of positive advantage on our single pair at this scale.

**A tied circuit for every exterior of one size.** Choose $`r=\lfloor N/(2d)\rfloor`$ and $`i=\lfloor r/2\rfloor`$. For a perfect completion on each such tie, [the averaging estimate](boundary.md#cancellation-at-the-transition) gives $`\xi=\Omega(\sqrt{g/M})`$ for every matrix and pair of laws. The same follows with a fixed sufficiently small constant loss in units of $`\sqrt{g/M}`$ from the sum of the two unconditional tie error masses averaged over the exteriors. Thus

```math
             s=O(M^2u/g+M^4/g^2).
```

It suffices that $`u=o(M^4g^3)`$ per tied test. For example (27) with $`C=O(M^3)`$ and $`p\le\lfloor\log_2 M\rfloor`$ suffices for the literal cap. This is conditional on getting a small signed support after exposing only $`\Theta(M/g)`$ bits.

**One fixed partition with all cutoff levels.** Here is a different sufficient condition which removes the sampling overhead. Split the $N$ positions in advance into $q$ disjoint parts of roughly equal size, $`g\le q\le2g`$. For each part use (25) for **every** integer cutoff zero through its size. For a word with count $X$ on this part there are exactly $X$ forced ones and exactly one tied term. Summing over parts gives

```math
                      |T|+\sum_{j=1}^{q}H_j(T),                    \qquad (29)
```

where $`H_j`$ is the actual tied answer on part $j$. Require at most $`e_+`$ missed tied answers per required success and $`e_-`$ false tied answers per required failure, with $`e_++e_-\le q-g`$. Successes give at least $`M+q-e_+`$, failures at most $`M+g-1+e_-`$. A single threshold separates. It sees $`N+q`$ signals. At $`q=g`$ and perfect ties (29) is exactly $`|T|+g f(T)`$ with $f$ the requested bit. At $`q=2g`$ a substantial error allowance is available even with correlated mistakes. Conversely $`q\lt g`$ fails with this sum and even exact ties when the bottom and top weights have the opposite signs as in (3). The scores are then $`M+q\le M+g-1`$ in the wrong order. This necessity concerns this particular threshold.

This uses $`s=O(Mu+M^2)`$. Thus $`u=o(M^5g^2)`$ per term suffices, including all auxiliary gates. At $`C=O(M^3)`$ one sufficient condition in (27) is

```math
                 \sum_{l=0}^{\min(g,p)}\binom p l\le M^2 .
```

This permits $`p\le\lfloor2\log_2 M\rfloor`$, or $`g\le p\le (g/e)M^{2/g}`$ by the standard binomial sum bound. Those choices give $`s=O(M^6)`$. All $q$ and $g$ scalings have fixed exponents. Estimate (22) treats up to a small constant times $`\sqrt g`$ cells. The partition construction needs order $g$ parts. The small signed support hypothesis in (27) has not been established. A different route through [the reviewed positive trials](paid.md) does give actual affordable completions, with a full gate count. The calculation supplying the signed literals must agree with its increasing extension on the deletions in (26). Agreement with the promised inputs alone need not suffice.

**An explicit signed escape at low cost.** On the mask promise alone the $g$ exact layers can instead be selected by $`\lceil\log_2 g\rceil`$ physical NOTs and a common quadratic threshold table. Use the live leaf for the total to select the corresponding omission threshold for every bit, then one two-rail signed span computation. The total size is $`O(M^3)`$ including selection and all signs. This is not a positive supplier. At the host, the corresponding raw-weight selector over all $`P+1`$ counts and direct port span give $`O(P^3)`$ gates and $`\lceil\log_2(P+1)\rceil`$ NOTs, exact on both full closures. These comparisons separate the elementary computational cost from the requirement of providing the right signs with the single shared selector.
