# When hardness after mixing suffices

There is a useful regime between [componentwise hardness](hall.md) and the [unrestricted representation](mixing.md). Only the **mixed native gaps** are needed if sufficiently much yes mass is visible using polynomially many matching projections at a sufficiently high fixed polynomial price. The native no law may be arbitrary. The chosen projections need not be those used to generate the laws.

## Recovering flags on a general native word

For a positive edge projection take the disjoint nonempty sets $`B_e`$ of positions reading each flag $e$, and the set of positions pinned high. On an **arbitrary** native word $X$ set
```math
g_e(X)=\bigwedge_{i\in B_e}X_i,\qquad H(X)=[\text{all pinned ones are high}].
```
Leave all positions pinned zero unchecked. On $`H=1`$ the projected image of $`g(X)`$ lies below $X$ coordinatewise. Hence if $X$ is a native no word and $`H=1`$, the recovered word is a matching no. This needs only that a matching yes projects to a native yes.

The crucial additional property is a **positive** account of the remaining weight. For each set of size $b$ use as additional outputs all the thresholds from one to $`b-1`$ on its bits. Include every coordinate outside the flag sets unchanged, even a pin. Denote this vector by $`r(X)`$. For $u$ ones in the set, these thresholds contribute $`\min(u,b-1)`$ while the recovered flag contributes $`[u=b]`$. Thus
```math
|g(X)|+|r(X)|=|X| \qquad (16)
```
on **every** native input. This charges repetitions, partial groups and extra edges on pinned-zero positions. All outputs together cost $`O(N^2)`$ gates by prefix counting. In particular they are available separately for each projection on the list.

## A single native test for each cut

At one forward link allow a list of at most $M$ such projections. To cover a native yes word by one of them demand $`H=1`$ and that the recovered word is a matching yes with at most $L$ extra flags above the side $h$ of that host. Exact images of qualifying yes words are covered, as are some extra native words. No common index, coupling or restriction on the no support is required.

Take $`d\ge1`$ and $`e=d+1`$. For one projection and each integer $`0\le l\le L`$ let $`C_l`$ be [(6)](slack.md) on its recovered flags. For each $`1\le t\le N+e`$ use the following **one** native positive test. Start with $`[|X|\ge t]`$ and OR over the whole list and all $l$ the terms
```math
H(X)\land C_l(g(X))\land [\,|r(X)|+h+l+e\ge t\,]. \qquad (17)
```
On any native no word a true term requires a failed matching that passes $`C_l`$, hence at least $`h+l+e`$ recovered ones. By (16) the native weight is already at least $t$. On any covered yes word choose the covering projection and its **actual** extra count $l$. Then $`C_l`$ passes and (17) is high for all $`t\le |X|+e`$. Other yes words retain the ordinary threshold. Summing the mixed directed gaps over cuts and paying the intervening native wires gives
```math
K\big(e\rho-(2N+e)\epsilon\big)\le N, \qquad (18)
```
where $`\rho`$ is the mean covered yes mass. The list may change at every link. A sufficient price per test, for a suitable absolute constant $c$, is
```math
c(M+1)(L+1)\left((N+2)^2+(N+2)^{c_0}2^{c_1d\log_2(2+L/d)}\right).
```
This allows $`M\le N^B`$, $`L\le C\log_2 N`$ at a sufficiently high fixed polynomial price with $`e=\Theta(\log N)`$, just as in [the profile estimate](profiles.md). For minterms alone take $`L=0`$ and one conjunction of **all** [connected Hall tests](hall.md#a-small-collection-of-cheap-tests) through size $`e+1`$ instead of $`C_0`$. By (2) any no passing it has at least $`h+e`$ flags. This variant costs $`O((M+1)(N^2+N36^{e+1}(e+1)^2))`$, which fits even at any fixed $`A\gt B+2`$ for sufficiently small constant in $e$.

For $`J\ge1`$ and $`\rho`$ bounded below by a positive constant the order ceiling follows. In particular **any** mixture of polynomially many projections, even with arbitrarily many histories inside each projection, suffices in this regime for minterms. Componentwise wire inequalities are unnecessary. A polynomial number of components is a stronger requirement than the cover used here.

## Other ways to satisfy the hypothesis

* A distribution on projections independent of the tested word suffices if a fresh draw covers each of a fixed fraction of yes words with probability at least $`1/M`$. Take $M$ independent draws. The expected covered fraction is at least $`1-\exp(-1)`$ times that fraction. Fix a successful list. In particular the acceptance of a polynomial list can hide the working index from the test.
* The [profile version](profiles.md) works by using $R$ in place of $h$ and the corresponding floor guard and tests. One may also test the dual on the native missing flags. For an exact projection $`\pi`$, the dual projection $`x\mapsto 1-\pi(1-x)`$ swaps the pins, retains positive variables and realizes the dual matching predicate in the dual native problem. Dualizing its test back gives the gap in the original direction. At each link one may take the larger of the two covered masses.
* More generally, the proof uses only positive circuits for $`H,g,r`$ satisfying (16) and $`H(X)\land F(g(X))\Rightarrow\mathrm{HC}(X)`$, where $F$ supplies the shifted tests. Charge their actual gates. For instance one may use a network of comparators replacing two bits by their AND and OR, and take $g$ and $r$ as complementary sublists of its outputs, **provided** the stated implication holds. Each comparator preserves weight. Such networks need not implement just one choice of a labeled subgraph.

The [embedding at order fourteen times the original](mixing.md) uses a projection chosen after seeing a whole yes/no pair. The theorem here explains a necessary price for using that freedom to violate the ceiling at arbitrarily high degrees. Every fixed polynomial list would have to cover vanishing mass in the relevant range. This does not follow merely from a large number of indices, since many indices can share a projection.
