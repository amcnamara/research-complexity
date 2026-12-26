# Sharing a label with no change of marginals

For the [construction with one fixed projection](fixed.md) we need to tell both sides which deficiency the no word has. Conditioning a hard comparison on an arbitrary statistic can destroy its gap. The following transfer gives a joint choice that keeps both original laws exactly. Its cost is a reduction in price and a small **average** error.

## Exact marginal statement

Take two word laws $`X,Z`$ on one Boolean cube. On the first side give each sample a label $i$ among $p$ possibilities, on the second a label $j$ among $q$ possibilities. The labels may be stochastic and need not be efficiently recognizable. Their respective joint laws with their own words are prescribed. Delete labels of zero probability. Write $`\Delta_s`$ for [directed drop](wires.md) in the direction from $X$ to $Z$.

For any positive integer $R$ and nonnegative integer $s$ set
```math
S=pq(Rs+2R^2+1),\qquad \eta_R=\sqrt{\frac{\ln(q+1)}{2R}}+\sqrt{\frac{\ln(p+1)}{2R}} . \qquad (5)
```
There is a coupling of the two **labelled** laws, with label-pair masses $`\lambda_{ij}`$, such that the conditional word marginals satisfy
```math
\sum_{i,j}\lambda_{ij}\Delta_s(X_{ij},Z_{ij}) \le \Delta_S(X,Z)+\eta_R . \qquad (6)
```
Ignore null cells. In particular both sides can reveal the entire pair of labels at this average price. A different test is allowed in each cell. This statement does not bound every conditional gap individually. It does bound the mixed drop when each labelled cell is sent through its own common positive projection, since any output test can be pulled back separately in each cell.

## A proof with finite transportation

Let $x$ denote a point of the first labelled space and $z$ a point of the second. Circuits evaluated at these points use just their words. Minimize the sum on the left over all couplings of the labelled laws. It is a maximum of linear payoffs, one for each table of tests $`G_{ij}`$ of price $s$, since the cell mass times its drop uses unnormalized sums. Constants are available even on cells where no positive difference can be obtained.

Finite minimax interchanges the coupling and a mixture over tables. Indeed the coupling polytope has finitely many extreme points and the tests on a finite cube have finitely many truth tables. For a fixed mixture let $`f_{ij}`$ be the mean of its test in cell $`(i,j)`$. The minimum transportation cost has cost matrix
```math
c(x,z)=f_{ij}(x)-f_{ij}(z)
```
when $x$ has label $i$ and $z$ label $j$. The row and column sum constraints give, by finite linear programming duality, potentials $`A(x),B(z)`$ maximizing
```math
\mathbb E A(X)-\mathbb E B(Z),\qquad A(x)-B(z)\le f_{ij}(x)-f_{ij}(z)\quad\text{for every }x,z .
```
In the expectations here use the prescribed labelled laws. Both optimization problems are feasible and the transportation cost is bounded. Shift both potentials so that $`\min_z B(z)=0`$. Then $`B\ge0`$ and $`A\le1`$, using any minimizing $z$ in the constraints.

For each label pair choose $`t_{ij}=\max_{x\text{ of label }i}(A(x)-f_{ij}(x))`$. The constraints ensure $`t_{ij}\le B(z)-f_{ij}(z)`$ at every $z$ of label $j$. Thus the row minimum at any first point of label $i$ is at least its $A$ value, and the column maximum at any second point of label $j$ is at most its $B$ value. On an **unlabelled** word $w$ use
```math
H(w)=\left[\max_i\min_j\{f_{ij}(w)+t_{ij}\}\right]_{[0,1]},
```
where the outer brackets clip to the indicated interval. It is enough to test this envelope approximately. The maximizing row need not be the true label. No label predicate will be computed.

## Paying for the envelope

Independently in each cell sample $R$ tests from its marginal mixture. Replace each $`f_{ij}`$ by their empirical mean $`\widehat f_{ij}`$ and call the clipped result $`\widehat H`$. For every draw and every $`0\lt u\le1`$ the cut $`[\widehat H\ge u]`$ is one positive circuit of size at most $S$. Each cell tests the number of accepting votes against the integer ceiling of $`R(u-t_{ij})`$, allowing the constant outcomes. A unary prefix table costs at most $`2R^2`$ binary gates. AND within rows, then OR over rows. The real offsets only select integer cutoffs. Integrating these cuts over $u$ bounds the expected difference of $`\widehat H`$ on the two original word laws by $`\Delta_S(X,Z)`$ for **every** draw.

At fixed first point $x$ of label $i$, the value before clipping is at least
```math
A(x)-\max_j(f_{ij}(x)-\widehat f_{ij}(x)).
```
At fixed second point $z$ of label $j$ it is at most
```math
B(z)+\max_i(\widehat f_{ij}(z)-f_{ij}(z)).
```
Clipping preserves the two respective bounds with the **positive part** of each maximum in place of the maximum. Indeed the first bound is then at most one since $`A\le1`$, and the second at least zero since $`B\ge0`$. For a parameter $`t\gt0`$ and a mean error $E$ at one cell in either direction,
```math
\mathbb E\exp(tE)\le\exp(t^2/(8R)).
```
Indeed for a Bernoulli trial the log moment generating function of the centered trial has zero initial value and slope and second derivative the variance of a tilted Bernoulli variable, at most $`1/4`$. Apply this to the $R$ independent trials scaled by $`1/R`$. The positive part of the maximum of $l$ such errors has expectation at most $`\ln(l+1)/t+t/(8R)`$ by including the zero error, exponentiating, summing and applying Jensen. Minimizing in $t$ gives $`\sqrt{\ln(l+1)/(2R)}`$.

Taking expectations in the two bounds and subtracting gives dual value at most $`\Delta_S(X,Z)+\eta_R`$. The proof holds for any test mixture. Minimax and attainment on the coupling polytope give (6). Only the row of the actual first label and the column of the actual second label were needed for the approximation error. The cube size does not enter (5).

## Propagating a label without replacing an interior law

Consider an arbitrary finite path of laws on one cube, with a prescribed stochastic label among $L$ values at a single position. There exists **one** joint experiment on all positions with that label, preserving the original marginals exactly, such that at every link the average conditional gap at price $s$ is at most the original gap at price $S$ plus $`\eta_R`$, taking $`(p,q)=(1,L)`$ in (5). The guarantee is per link, with no dependence on path length.

Proceed outward on both sides. On a new adjacent link use (6) in its original direction with the prescribed label on the already constructed endpoint, giving the other endpoint just one trivial label. Retain the entire previous experiment and sample the new word conditional on the shared endpoint word **and label** using the resulting coupling. This preserves their joint law exactly. Carry the same label to the new word. The other direction uses the transposed label counts, with the same costs. Earlier link bounds persist since their labelled laws are unchanged.

Two arbitrary adjacent labels can first be combined by (6) and their pair propagated outward, at the corresponding prices. More generally a bounded number of marked positions can be handled in successive passes. At each pass condition on the entire previous label, give the newly marked word its prescribed label according to its kernel on that word, and apply the one-position result. Average over the previous labels. Each pass adds its own error and composes its price requirement, with no conditioning loss beyond this average. The preserved data are the word marginals and their joint laws with earlier labels. Inter-position couplings are free to change.

[The earlier mixture theorem, (9)–(12)](https://github.com/amcnamara/research-complexity/blob/97e8418c67bb079d89897757ba005a6a224b9727/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/mixtures.md) keeps every retained component hard on every link while approximating the given marginals in total variation. It allows general trees of splits. Here the marginals are exact, the labels can have prescribed probabilities conditional on a word, and (6) controls the **mean** gap per link. On a path of $k$ links with right sides at most $r$, the total mass of labels exceeding $`\tau\gt0`$ on even one link is at most $`kr/\tau`$ by a union bound. Throwing that mass out would in general lose exactness. No such deletion is used below.

As another consequence, label both sides of a single forward transition by weight. Unlike a coupling of [expensive support pairs](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/layers.md#transport-between-hard-cells), (6) bounds the conditional gaps of this very decomposition. The marginals within a pair of cells can depend on both labels. Conditioning an independent product on the same two labels would impose an additional requirement.

For example let both original laws be uniform on $`10,01`$, and label by the word on each side. The original directed gap is zero at every price. The independent pairing has mean conditional gap $`1/2`$ even for wires. The identical pairing has zero conditional gap throughout.
A higher initial price can be necessary. Take $X$ uniform on $`10,01`$ and $Z$ uniform on $`00,11`$. Both labels reveal their own word. Every individual wire has zero drop before labelling. In every coupling the cells at $`Z=00`$ have conditional wire gap one, so the mean conditional gap is at least one half. The OR of both wires already has drop one half on the unlabelled laws.
