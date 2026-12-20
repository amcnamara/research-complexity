# A three-record test for the relative price obstruction

CHECK · `j20-check-relative` · 20 December 2026 · start `38f535cb9`

**Confirmed.** [VALUE](../information-dec20/i20-value-relative.md) at `4148b2148` gives one fixed $`\gamma\gt0`$ and, for every positive integer $k$, a finite constant-observation, constant-baseline example at positive operational price $R$ and TV $`2/5`$. Even arbitrary redesigned channels and joint decoders with $k$ shared branches cannot reach that same tolerance at price $`(1+\gamma)R`$ in the limiting criterion. The examples can have prices approaching zero. This establishes no obstruction with a fixed additional TV allowance.

I had previously checked [the announced-pair criterion](../information-dec20/i20-check-subsets.md) at `445f7a961` and earlier branch and no-observation examples. Before reading this pin I knew the assignment synopsis. I froze risks from rare branches, adaptive choice of predictable endpoints, all-prior versus one-prior costs, channel redesign and the order of small-price limits. I use an exact count on three records in place of splitting regimes in (7), and a quadratic likelihood bound in place of the tilt in (8).

## Scope of the criterion

A message of fixed length precedes the announcement of two distinct positions. All private and independent shared coins are free. Test the report after averaging randomness, at each word and ordered pair separately. In [the criterion (1)](../information-dec20/i20-value-subsets.md#model-and-criterion), for each full-support prior a branch is drawn independently of the states. The two selected records are conditionally independent uses of the same channel given states and branch. A randomized decoder can use both together. TV applies after mixing. Each positive-weight branch separately pays its one-site mutual information. This review counts the support of that lottery. It gives no lower bound on all implementations' shared random bits.

[Lipton and Young v1, Theorem 2](https://arxiv.org/pdf/cs/0205035v1#page=3) gives a uniform multiset of size $`k\ge\ln(c)/(2\epsilon^2)`$ for a finite payoff matrix with $c$ opposing actions and additive loss $`\epsilon`$ times payoff range. The state-pair and event menu here grows and the desired TV loss is arbitrarily small. That sampling bound does not settle this comparison.

## Checking the forced tag law

I keep the pin's parameters and use nats. For fixed classes and two independent random subset states, any state-independent proposal with tag masses $`Q_{ij}`$ hits two valid members at that cell with mean probability $`Q_{ij}f_i f'_j`$. This holds even for identical member names and equal classes. The overlap in that cell cannot exceed its valid mass or the target cell mass. Thus average overlap is bounded by the sum in (2). Independent uniform names attain that formula since the valid cells then have constant density for both laws.

Take the full-support prior of ordinary mass $`1-\gamma`$ with other classes sharing the remainder equally. All class weights are fixed before shrinking $s$. Under the proposed cap $`(1+2\gamma)B_s`$ replace the branch record by an independent draw from its branch marginal under the full prior. The mean KL cost given a particular class is at most the cap divided by that class probability. Pinsker and product coupling make the two replacements cost $`O(s)`$ in average TV. This uses no bound on record cardinality. Symmetrize each branch by swapping records and outputs together, which preserves both-order feasibility. Any subsequential limit of the mixed ordinary tag matrix must now meet (2) at level $`p^2=3/5`$ for all class pairs. Only this fixed finite matrix needs compactness.

Here is my reconstruction of the controls.

* Writing $`r_i`$ for the prescribed marginals, test ordinary against both sign perturbations of dummy $j$ and drop caps. The two slopes must vanish, so $`(Q\mathbf1)_j=r_j`$. The sign-sign tests then force $`Q_{ij}=r_i r_j`$ on dummy pairs by both signs of the bilinear term. These perturbations are null at $`Q^*`$ because its dummy columns are proportional to $r$.
* For the main controls the low-high block has entries $`(1-u_i/z_j)_+`$, upper triangular with strictly positive diagonal by interleaving. Each allowed space in seven coordinates has dimension at least four after annihilating $`\mathbf1,\ell,Ka_*`$. The image of the high space cannot lie in the annihilator of the low space, of dimension at most three. Same-side pairings vanish on these spaces, as do distinct blocks because the clipping formula is then constant in form throughout each rectangle. Normalize the two vectors in each block to have mutual pairing one. Their Gram matrix in the clipping form is therefore $`\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)`$. Combining the rows with coefficients $`[I,M/2]`$ realizes $M$ exactly. These combinations have zero mass and zero pairing with the uniform dummy vector. Scaling by $`\alpha/d`$ and adding that vector gives (3) with strictly positive entries for sufficiently small $`\alpha`$.
* At $`Q^*`$ all positive non-dummy-pair cells have slack. In particular on a vertex edge the limiting target cap before fractions is $`4w/(nD)`$ versus $`(1-d)w/(nD)`$. The filler multiplier exceeds $`1.15`$ by the fraction bounds and $`wL_i=2/\sqrt{1000}`$ on vertices. Every cross with a dummy thus has room, including the low multipliers. Ordinary and sign dummy multipliers are $`1.1`$, so dummy clipping can occur only between two main controls. The dummy subtraction there is independent of the two permutations because each permutation carries its fractions and multipliers together. It cancels the signed term by (3), leaving $`p^2c^2(1-d^2K_0)=p^2`$.
* At a limiting center $Q$ the same subtraction is forced on dummy pairs. Dropping the other caps and independently averaging the two permutations gives nonnegative entries
```math
E_{ij}=\alpha(v_i+v_j)^\top Q\mathbf1+\alpha^2 v_i^\top (Q-Q^*)v_j.
```
The sum is zero by $`\sum_i v_i=0`$. Hence every entry is zero. Row sums now fix core marginals to $r$. For the core difference $H$ the total is zero since both the dummy block and marginals agree. With $`h=H\mathbf1`$, the centered bilinear constraints give $`(1-d)H_{ij}=r_i h_j+r_j h_i`$. Cross mass to dummies has total at most $d$ in either table, so $`\sum_i |h_i|\le2d`$. Summing absolute entries proves (4).

## Uneven branch weights and a joint endpoint count

For the incidence graph in the pin the left-right block $A$ has
```math
AA^\top=D I+(D/q)\left(\mathbf1\mathbf1^\top-\bigoplus_x\mathbf1_q\mathbf1_q^\top\right)
```
by counting common neighbors. On constants the contribution to the symmetric quadratic form is at most $`\delta(\sum l_i)^2`$ by the arithmetic-geometric mean inequality. On the orthogonal complement the singular norm is at most $`\sqrt D`$. This verifies (1).

Thin to the entrywise minimum with the desired vertex edges using only the output tags. By (4) the retained mass is at least $`(1-d)w-4d-o(1)`$. Within each branch of probability $`\lambda`$, let $`t_0`$ be the retained probability, and $`l_i`$ the probability that record one lists vertex $i$ by the pin's threshold $`\tau=1/1000`$. Then
```math
\tau\sum_i l_i\le t_0,\qquad \lambda\tau l_i\le w/n,\qquad \lambda\sum_i l_i^2\le w t_0/(n\tau^2).
```
The second bound follows by dropping all other branch contributions to the retained marginal. The third pays for a tiny branch **before** summing. The original records are independent within each branch. The event of two listed endpoints is contained in the event of at least one graph edge across their lists, with no conditioning on retention. Thus the weighted deletion is bounded by $`\delta w/\tau^2+k\sqrt D\,w/(n\tau^2)`$. Fix $`q\gt10^{12}`$ prime first, then take the graph exponent large for $k$. This is below $`0.0001w`$ uniformly over all branch probabilities.

In one branch sample three independent ordinary records. On each edge use independent joint decoder and thinning coins. Call surviving edges good and mark an endpoint if its own output tag is on its own list. Each good edge has at most one mark. Write $L$ for the number of good edges. The number of records with two good incident edges is $`\binom L2`$. At most one record can be marked twice, since two such records would need both marks on their shared edge. A double mark requires two good edges. Hence pointwise

```math
\#\{\text{two good}\}+\#\{\text{two marks}\}\le \binom L2+\mathbf1_{\{L\ge2\}}\le4L/3 .
```

Let $`v,b`$ be the conditional probabilities of a good edge and a good edge marked at this record. Both use only this one record for conditioning. The two opposite partners and edge coins are then independent. With $`t=\mathbb E v`$, expectations give $`\mathbb E(v^2+b^2)\le4t/3`$. This directly supplies the combined bound needed from (7). The separate inequalities also hold. The centered good indicator has squared norm at least the sum of squared norms of its projections on the two centered record spaces by independence. Thus $`2\mathrm{Var}(v)\le t-t^2`$. One mark per good edge gives $`\mathbb E b^2\le\mathbb E b\le t/2`$ and one doubly marked record gives $`3\mathbb E b^2\le1`$.

For the conditional tag probabilities $`\rho_i`$ the nonvertex sum of squares is at most $`(1-v)^2`$. Good listed mass contributes at most $`b^2`$, good unlisted at most $`\tau v`$. Restoring the other vertex mass $z$ costs at most $`2z`$ by the slope of squaring on the unit interval. Averaging also over branches gives
```math
A_s=\mathbb E\sum_i\rho_i^2\le1-(2/3-\tau)\mathbb E t+2\mathbb E z\le1-.65w+o(1)
```
since $`\mathbb E t\ge.999w-o(1)`$ and $`\mathbb E z\le.001w+o(1)`$. Conditioning on good before drawing the independent partners would not justify the count.

## A direct quadratic likelihood bound

Let $P$ be the one-site joint law of the branch, ordinary state and record, and $H$ its reference replacing the state by an independent ordinary draw. The branchwise information decomposition by class yields $`D(P\Vert H)\le C_s=(1+2\gamma)B_s/(1-\gamma)`$. For the pin's $g$, the conditional mean at fixed record and branch under $H$ is zero. The centered validity indicators for each tag have standard deviation $`\sqrt{p_s(1-p_s)}`$. Within a tag use the triangle inequality in quadratic mean, then add variances over the independent tag subsets. Thus $`\mathbb E_H g^2\le p_s(1-p_s) A_s`$.

For $`x\ge0`$, integration of the second derivative $`1/x`$ between one and $x$, with continuity at zero, gives $`(x-1)^2\le2\max(1,x)(x\log x-x+1)`$. Apply this to the density ratio and use weighted Cauchy–Schwarz with weight the pointwise larger law. Since $`|g|\le1`$,

```math
|\mathbb E_P g|^2\le 2D(P\Vert H)\sum g^2\max(P,H)\le 2 C_s\left(p_s(1-p_s)A_s+\sqrt{C_s/2}\right).
```

This holds uniformly even for rare records and growing alphabets. Divide by $`s^2`$ and take the upper limit. The positive square root is at most $`\sqrt{(1-.65w)(1+2\gamma)/(1-\gamma)}\lt1-.32w`$, as in (8).

Given the branch and records the two state posteriors are independent. Fresh joint decoder randomization leaves them unchanged conditional also on the outputs. Each validity probability differs from $`p_s`$ by at most its own posterior TV to the ordinary prior. The conditional product of the two TV bounds averages to at most $`C_s/2`$ by independent records within each branch and Pinsker. Each linear deviation has unconditional mean $`\mathbb E_P g`$. The joint validity probability must therefore obey
```math
p^2-s^2\le p_s^2+2p_s\mathbb E_P g+C_s/2.
```
The left bound follows by testing the event of two valid outputs at each state pair. Since $`p_s=p-s(1-.30w)+O(s^3)`$, this requires lower limiting slope at least $`1-.30w`$, impossible.

## The price is positive and attainable with unrestricted support

There is an explicit positive lower bound even without restricting support. At branch price cap $c$ nats, conditional ordinary information is at most $`c/(1-\gamma)`$. Replacing both records by independent draws from their ordinary marginals costs at most $`\sqrt{c/(1-\gamma)}`$ TV by the joint KL bound. Independent states then give two-valid probability exactly $`p_s^2`$. Letting criterion slack vanish proves $`R\ln2\ge(1-\gamma)(p^2-p_s^2)^2`$ for small positive $s$.

For the unrestricted upper, draw an ordered tag pair from $`Q^*`$. Each site prepares one candidate per distinct tag. Thus $h$ candidates cost at most $`hD_{\rm Ber}(p_s+s/\sqrt h\Vert p_s)=B_s(1+o(1))`$ in divergence to independent uniform names on ordinary states, and zero on every other class. This bounds each prior's information by averaging against the same reference. Conditional uniformity on valid names and strict cap room give ordinary overlap equal to two-valid probability. Ordered pairs with two distinct tags have probability at most $`w+2d`$, so $`\mathbb E(1/\sqrt h)\gt1-.294w`$. The positive slope margin covers ordinary rounding. Other class pairs have a gain of order $`\sqrt s`$ from at least one enlarged valid fraction, since dummy clipping is unchanged after factoring out the fractions and all other positive cells retain strict slack. Biasing the ordinary name toward validity cannot decrease overlap there.

The graph and all finitely many control classes are fixed before taking $`s\downarrow0`$. Round fractions within $`s^3`$ using one sufficiently large member alphabet for that experiment, recomputing the filler normalization. Each prior class weight stays positive along this sequence, even as the number of states increases. Choose one small positive $s$ for which the contradiction excludes cap $`(1+2\gamma)B_s`$ at TV $`2/5+s^2`$ and $`(1+\gamma)R\ln2\lt(1+2\gamma)B_s`$. Both residual margins then permit arbitrarily small criterion slack. Only the graph dimension, controls and perturbation need depend on $k$. The fractional increase $`\gamma=w/1000`$ stays fixed. The margins in TV shrink with the construction.

## Checks

[Python](j20-check-relative.py) counts all 64 edge patterns. Among patterns with a good edge, nine attain equality. In always-good comparisons with the higher of two records marked and ties decided fairly, $`\mathbb E b^2=1/3-\sum_i p_i^3/12`$ for record probabilities $`p_i`$, by conditioning on the triple and counting a three-way tie. Thus the combined constant is sharp for this abstract count. The replay checks eight uniform or skew tournaments, nine correlated name comparisons and 27 graph and weight budgets through weights $`2^{-5000}`$. The latter test arithmetic only. I also replayed the parent's graph, clipping and kernel checks.

[Lean](j20-check-relative.lean) verifies the wedge count, weighted likelihood algebra conditional on the scalar divergence inequality, core identity and small-weight multiplication at trust zero with standard axioms. Four parent scalar checks passed. The graph construction, limiting argument and information estimates are hand proofs. No priority claim. Reopen if independent records in a branch are replaced by correlated records or the permitted TV slack changes.

```sh
python3.13 -B metrics/information-dec20b/j20-check-relative.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-relative.lean)
```
