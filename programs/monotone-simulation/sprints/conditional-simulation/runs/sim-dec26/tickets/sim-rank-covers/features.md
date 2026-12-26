# When each score can combine local tests

Here is an extension of [the weighted obstruction (4)](scores.md#weighted-comparisons). It allows one score to test a sum of conjunctions, disjunctions or other local functions. Sharing edges between local functions is allowed and quantified.

Use the same native graph, the same [directional guards](diagonal.md#model-and-same-length-price) of arbitrary lengths and the same rank certificate assumption. Replace each raw comparison by one of the form

```math
\left[\sum_j w_j g_j(x|_{A_j})\ge t\right],\quad
w_j\ge0,\quad 1\le |A_j|\le r .
```

Here $r$ is fixed and each $`g_j`$ is a nonconstant increasing Boolean function of its indicated raw edges. Constant terms can be removed by shifting the threshold. Count occurrences, including repeats. A given raw edge occurs in at most $D$ supports **within a comparison**, $`D\ge1`$. There is no such bound across comparisons. Rank $i$ on a yes of [the hidden-clique family](scores.md#a-necessary-condition-on-any-rank) has a certificate for $`R\ge i`$ of at most $`b-1`$ true comparisons. Count the selected raw guard as one more comparison by summing singleton features, so $`b\ge1`$. This requires only the certificate for that input, even if the whole rank circuit has a different description.

**Claim.** With a polynomial pool of comparisons, including the guards, one has

```math
bD=o(v/\log n)\quad\Longrightarrow\quad KbD=\Omega_r(n). \qquad (8)
```

For fixed $b,D,r$ this rules out every sublinear rank of this type. The assumption of eventual ordinary size $`n^A`$ does not enter the proof. Even a free comparison would face this obstruction. Any proposed circuit still has to pay for all its gates.

## Many fresh occurrences

Write $`q=2^{-2r}`$, $`\alpha=q/8`$, $`p=\lfloor n/(64rb)\rfloor`$. In each comparison put the occurrences in nonincreasing order of weight with fixed tie breaking. Include a dummy order on all raw edges as singleton features. Consider all prefixes $Q$ of length $`l\ge p`$ across these orders. There are polynomially many since each order has length at most $`nD`$. Shorter orders will be handled by excluding every edge they use.

Choose a core $C$ of $`h=\lceil v/2\rceil`$ vertices, with edge set $B$, and optional edges $P$ outside it as in (3). We may arrange that every $Q$ has at least $`\alpha l`$ occurrences supported entirely on $P$. For the proof color vertices independently with equal probabilities. In a fixed prefix each vertex belongs to the endpoint sets of at most $`Dv`$ occurrences. Greedily form batches of

```math
d=\lfloor l/(8rDv)\rfloor
```

occurrences with pairwise disjoint endpoint sets in each batch until at least half the prefix is covered. While more than half remain a greedy packing has at least $`l/(4rDv)`$ members because a choice meets at most $`2rDv`$ occurrences, counting itself. Return the unchosen occurrences for later batches.

Within a batch, successes of being entirely outside $C$ are independent and have probability at least $q$. For the number $X$ of successes,

```math
\Pr[X\lt qd/2]\le (2^{q/2}(1-q/2))^d .
```

Use the expectation of $`2^{-X}`$. The base is below one since $`1-q/2\le\exp(-q/2)`$. The hypothesis implies $`d=\omega(\log n)`$ uniformly. Thus we can satisfy all batches and condition on the required core size as in (5). At least $`ql/4`$ occurrences are outside the core. Omitting one outside vertex costs at most $`Dv=o(p)`$ occurrences, proving the assertion.

Start at $`x=B\cup U`$ with $`U=\varnothing`$. Require that in each prefix strictly fewer than $`\alpha l/2`$ occurrences touch $U$. Then more than $`\alpha l/2`$ in the prefix have their supports contained in $`P\setminus U`$. Call these fresh. The dummy order ensures there are more than $`\alpha n/2`$ fresh raw edges.

## Replacing several losses without counting one gain twice

Choose the rank certificate and the raw guard witnessing a yes at $x$. Discard the core edges in the first $p$ supports of each of the at most $b$ chosen comparisons, taking the entire order if shorter. At least $`|B|-rpb\ge n/8`$ eligible core edges remain for large $v$.

In one chosen comparison form all pairs $`(e,j)`$ of an eligible edge $e$ and an occurrence $j$ that uses it. Assign each pair to a fresh occurrence in the same comparison, in order of increasing $j$. Use the following rules.

1. An assigned occurrence must be no later than $j$.
2. Each fresh occurrence accepts at most $`H=4r/\alpha`$ pairs.
3. The pairs of **one edge** must have distinct assignments in this comparison.

Indeed, $`j\gt p`$. Among more than $`\alpha j/2`$ fresh options, fewer than $D$ are forbidden by rule 3. This leaves more than $`\alpha j/4`$ options since $`D=o(p)`$. Their total capacity exceeds $`rj`$, while at most $`rj`$ pairs have appeared, including the current pair. This proves feasibility. Repeating the argument separately in each comparison is allowed.

Pick an eligible core edge $e$ uniformly. Take $Y$ to be the union of all the supports assigned to its pairs in the selected comparisons and a uniform pair of distinct fresh raw edges. The union is fresh and $`2\le |Y|\le (r+2)bD`$. At $`y=(x\setminus\{e\})\cup Y`$ every selected comparison is still true. Only occurrences touching $e$ can be lost. For each possible loss the assigned occurrence has at least that weight and goes from zero to one, since it was entirely fresh. Rule 3 ensures that the gains are distinct within this comparison. Overlap between the supports of the gaining occurrences is harmless. The same reasoning retains the guard. Thus [the heavier no argument](scores.md#one-step-with-controlled-consumption) forces $`R(x\cup Y)\gt R(x)`$.

Any raw edge appears in at most $D$ assigned occurrences per comparison, each serving at most $H$ pairs. Its inclusion probability in $Y$ is therefore at most

```math
8HbD/n+4/(\alpha n)\le JbD/n,\qquad J=8H+4/\alpha .
```

Each particular feature touches $Y$ with probability at most $`rJbD/n`$, by a union bound. The law serves only to select one extension.

## Paying for the used occurrences

Let $`a_Q(U)`$ count the occurrences in $Q$ touching $U$. Use

```math
\lambda=\frac{p}{(r+2)bD^2},\qquad
\Phi(U)=\sum_Q\exp\left(\lambda\frac{a_Q(U)}{|Q|}\right).
```

Each increment in the exponent is at most one, since $`D|Y|\le(r+2)bD^2`$. Its mean is at most $`\lambda rJbD/n`$. As in the [linear case](scores.md#keeping-later-choices-available), fix an outcome increasing the potential by a factor of at most $`1+2\lambda rJbD/n`$. This works even when the chosen comparisons change adaptively. For

```math
s\le\left\lfloor\frac{\alpha n}{8rJbD}\right\rfloor,\qquad
\Phi(U_s)\le\Phi(\varnothing)\exp(\lambda\alpha/4)
\lt\exp(\lambda\alpha/2).
```

Indeed $`\lambda=\Omega_r(n/(bD)^2)=\omega(\log n)`$ and $`\Phi(\varnothing)`$ is polynomial. Thus every prefix keeps the required slack through these steps. Each step strictly increases the rank, proving (8).

**Limit.** A local feature can be nonlinear. For example a matching of two-edge terms can reward having at least one complete pair, which one linear threshold on the underlying bits cannot do for two disjoint pairs. Summing the two accepting inequalities would conflict with summing the inequalities on the two complementary cross choices. The count in (8) charges those terms within one comparison. In contrast, the sum over all triangles has each edge in $`v-2`$ supports. The proof has no applicable bound in that case. Nor does counting occurrences in a written score control the number of positive certificates implicit in an arbitrary shared DAG.

## Verification

[Gains.lean](Gains.lean) proves that mapping losses into actual gains of at least their value suffices when assigned gains are distinct. Its premises are exchange of summands, nonnegativity and monotonicity of addition on the nonnegative values. [features.py](features.py) tests 46,656 interleaved orders, allowing repeated supports, with three fresh and three core occurrences of arity at most two. All 139,968 deletion checks pass, including 52,002 with intersecting gain supports. The check allows a touched core support to lose its entire weight. Two unit conjunctions sharing the lost edge versus only one fresh unit conjunction demonstrate the failure if a single gain were counted twice. The finite orders are a control for the assignment argument. The simultaneous prefix estimates, capacity proof and asymptotic deduction are by hand.
