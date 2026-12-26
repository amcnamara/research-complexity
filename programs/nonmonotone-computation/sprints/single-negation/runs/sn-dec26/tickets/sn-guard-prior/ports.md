# The cost of replacing a positive formula by one raw majority

**Candidate obstruction for COMPOSITION.** There are guards with polynomial positive **formulas** for which even a single nonnegative weighted threshold on independent ports is too restrictive for the conversion below. Polynomially many adaptive calls to the two frozen branches and polynomially many choices of wiring fail. Every example in the proof has a cheap unrestricted positive redesign. The result measures a way of converting circuits, leaving the size comparison between unrestricted optima open.

**Relation to COMPOSITION.** After checking the restriction argument I found the [parallel result published at 3b496617](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/statement.md). Both approaches use [switching and parity](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/proof.md#why-every-interpolated-threshold-makes-a-mistake). Count this idea once. COMPOSITION treats successive calls for a common construction. Here the new conclusion concerns source-dependent selection from a list, using the archived multiple-address interpolation with one final threshold. The two models allow different freedoms. This is a use of the published comparison, with no independent verdict on it.

## Statement

Use exact single-output sources on the full cube, with one charged NOT. Write the output as $`A\lor(B\land\neg G)`$ with positive branches $`A\le B`$, obtained by freezing the NOT to zero and one. Require the answer increasing everywhere. Count binary AND, binary OR and unary NOT once each, including the guard and every input complement. Inputs, constants and fan-out are free. The circuits can be nonuniform and shared, with no depth bound.

Use the [menu of conversions](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#the-claim) of `neg-sign-unfold`. Here is the precise access restriction.

* A choice specifies a positive encoder from the original bits to $p$ independent bits, a guard $W$ on those bits, and two positive computations there, one for each frozen value of the new NOT. Each of the three computations may query the two old branches on up to $Q$ words, chosen positively from its inputs and earlier replies. Arbitrary positive gates and calls to the known $G$ are permitted. No other access to the branches occurs within a choice. Even the encoder may use their replies. Each frozen computation may have separate wiring.
* The available list of at most $R$ choices can depend on the guard, size cap and input length. A public random draw independent of the source and input may supply the whole list. Knowing the draw and the full source description, select a choice **before** seeing the input. This selection costs nothing. For each selected choice the switched output must be increasing on **every** port word. On substitution of the encoder require only success at least $2/3$ at each original input over the draws. This includes one fixed exact transformation.
* Each $W$ is a single nonnegative linear threshold on the ports. Allow arbitrary finite weights, arbitrary threshold and ties accepted. This includes unweighted majority of every port. We give even its evaluation away in the lower bound. A charged positive converter would in addition pay for the threshold, all maps, calls and connecting gates. Replacing its lifted function by any positive circuit of size $u$ returns a positive circuit of size at most $u+e$ on that draw, for total positive encoder cost $e$. Only one copy of the encoder is needed.

For all large even $d$ there is a fixed guard on $`N=4d^9`$ data bits and $d$ extra independent address bits and a polynomial size cap such that covering the test sources under these rules with $`Q\le(3/2)^{d/3}`$ requires

```math
\log_2(Rp)=\Omega\!\left(\sqrt{d\log_2 d}\right). \qquad (1)
```

In particular with polynomially many ports, selecting the wiring needs $`\Omega(\sqrt{d\log d})`$ bits in the worst case. A universal rule with no such selection would need superpolynomial raw length. For raw majority a binary circuit computing the guard alone needs at least $p-1$ binary gates, by connecting all essential inputs to the output. This statement allows more choices than just repeating a supplied guard signal.

## The source and the comparison inherited from the archive

Put $d=2m$. On $d$ independent bits form a positive formula $H$ by pairing the inputs and combining subtrees. A pair represents odd and even. At a join of pairs $`(a,b),(c,e)`$ form

```math
((a\land e)\lor(b\land c),\ (a\land c)\lor(b\land e)).
```

Return the first bit at the root of a balanced tree. Expansion costs $`O(m^2)`$ leaves. Only the lower-bound test later sets each pair to $`(x_i,1-x_i)`$. On this substitution $H$ is parity of $m$ bits. No complement is put in the source guard.

Use [the array guard (4)](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/barrier.md#constructing-the-guard). For each input of $H$ make a separate array of $`d\times d`$ cells. Each cell is majority on $`q=4d^6`$ distinct bits, with ties accepted. Take the OR of the ANDs of the rows and use it as that input of $H$. This defines $G$. There are $`d^3`$ cells. The $d$ additional addresses do not enter $G$. A polynomial positive formula for each cell follows from [Valiant (1984)](https://www.sciencedirect.com/science/article/abs/pii/0196677484900166), using an extra one to convert an even tie to an odd majority. See also the [pinned Cslib statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MajorityFormula.lean#L599-L611). Substitution into the expanded tree remains polynomial. For a DAG, prefix counts alone cost $`O(d^3q^2)`$ gates.

For each of up to $d$ addresses use the [two choices in (15)](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#L24-L42). A lower word $X$ has one present position per cell, an upper word $Y$ omits one per cell and $`X\subseteq Y`$. On data $v$ the two choices are

```math
G(v)\lor[X\subseteq v], \qquad G(v)\land[v\not\subseteq Y].
```

OR the chosen functions masked by their respective address bits to obtain $f$, including at multiple active addresses. The supplied pair is $`A=G\land f,\ B=G\lor f`$. Its switched answer is $f$. The displayed positive description of $f$ costs only $`O(d(N+1))`$ gates beyond $G$. These tests force a common conversion to handle many different sources. They never force an unrestricted circuit for $f$ to be expensive.

### Which part of the earlier proof is needed?

Use binary logs. Put $`K=\lceil128\log_2(2dRp)\rceil`$ and suppose $`4000K\le d`$. Apply [the argument through (17)](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#L44-L101), stopping **before** it counts formula leaves or amplifies the results. It gives a single distribution of $p$ positive DNFs $P$ on $d$ variables and thresholds $W$, with

```math
w=\left\lceil\frac{10K}{\log_2 d}\right\rceil,\qquad
\text{each term has width at most } w,\qquad
\forall t\in\{0,1\}^d,\quad
\Pr[W(P(t))\ne H(t)]\le 2^{-9K/2}. \qquad (2)
```

In the earlier notation we removed $T$, the size of a formula for the new guard, from $K$. This uses the intermediate estimates in the proof. The formula-size conclusion alone does not suffice.

1. Use $K$ addresses. A collision is two sources choosing the same entry, correct at opposite anchors at a common address. Without a collision, the correct anchors fit one sign string per entry. The expected maximum agreement with a uniform sign string is at most $`1/2+\sqrt{\ln(R)/(2K)}\le9/16`$. Since the average success is at least $2/3$, collisions have probability above $1/10$. Fix the random draw, entry, ordered strings and address, then all pairs outside their forward disagreements. This retains an event of probability at least $`2^{-3K}`$ under the remaining independent pairs. This step charges $R$ only.
2. Use the [port interpolation lemma](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/ports.md#sampling-and-statement) on the forward cells, at most $`M'=d^3K\le d^4`$. The ordered law independently chooses a present and a different omitted letter in each cell. For each $t$ resample the lower letters on active arrays and the upper letters on inactive arrays, given their opposite letters. The short DNFs place a word between the two encoded anchors except for the interpolation error. On the retained event the lifted outputs at that word are respectively one and zero by full-cube monotonicity. If $H(t)=1$ and $W$ is low there, compare the two low-guard computations starting at the lower encoding. If $H(t)=0$ and $W$ is high, compare the high computations ending at the upper encoding. **Only order of the guard** is used.
3. A first reversed reply requires either a true row fitting inside a hidden upper word or one false cell per row containing its hidden singleton. Conditional on the local query, each costs at most $`\theta^d`$ with $`\theta=q/(2(q-1))`$. For the query made at the interpolated word the required array is active in the first case or inactive in the second. Its hidden letters are still independent in the unconditioned experiment. No estimate conditions on selection or on the first drop. Thus [the joint error in (16)](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#L60-L80) is bounded by

```math
\gamma+\gamma/\lambda+p(2M'/q)^w+2p(M'+1)^w q^w\lambda
\le 2^{-15K},\qquad
\gamma=2KQ\theta^d,\qquad \lambda=\theta^{d/2}.
```

Here $`p\le2^K`$, $`2M'/q\le1/(2d^2)`$, $`(M'+1)^w\le2^{55K}`$ and $`q^w\le2^{88K}`$. The restriction on $Q$ and $`d\ge4000K`$ cover the other factors.

4. For each $t$, the seed and resampled tuple are independent identically distributed completions given their common letters. Conditionally, the probability of error and retention on the **same** seed is at most the smaller of the two probabilities, hence at most the square root of their product. Average by Cauchy–Schwarz and divide by the retention probability. This gives (2) on the seed conditioned on retention. That law is independent of $t$. The only costs so far are $R,p,Q$. The earlier argument next substitutes the DNFs into a formula. Its formula conclusion alone allows the $H$ above.

## Why a single threshold fails

Assume $`K\le\sqrt{d\log_2 d}/64`$, which implies the preceding size condition for large $d$. Substitute complementary pairs **in the test of (2)**. Each port becomes a DNF of width at most $w$ on $m$ variables with both signs allowed. Discard contradictory terms. Choose an independent random restriction leaving each variable free with probability $`\rho=2K/m`$ and setting the others to independent fair bits. Let $J$ count the free variables.

* With probability at least $1-2/K$ we have $`K\le J\le3K`$, by mean $2K$ and variance at most $2K$.
* For each fixed draw of the formulas, [Håstad's switching lemma](https://dspace.mit.edu/entities/publication/9c173e20-1734-4be1-b595-c5b401fc6cdc) in [Rossman's Theorem 2](https://www.math.utoronto.ca/rossman/2429-L6.pdf#page=2) gives decision-tree depth below $K$ simultaneously on all ports except with probability

```math
p(5\rho w)^K\le 2^K(1/16)^K=2^{-3K}.
```

Indeed $`w\le11K/\log_2 d`$ and $`5\rho w\le220K^2/(d\log_2 d)\le220/4096`$.

* For each fixed restriction with $`J\le3K`$, the probability over (2) of even one mistake in its subcube is at most $`2^{3K}2^{-9K/2}=2^{-3K/2}`$. It is important here to use the error **before** the earlier amplification, which would change the top gate.

The three good events therefore intersect. On the remaining $J$ bits a threshold of decision trees of depth below $J$ gives parity or its complement **exactly**. This is impossible. A leaf leaves some variable unread. Flipping that variable pairs equal leaf contributions with opposite parity. Hence the sum on even words minus that on odd words vanishes for each tree, the constant and their weighted sum. A threshold computing parity has one class weakly above the threshold and the other strictly below it, contradicting equal sums. This proves (1).

**Control.** Allow a positive formula at the NOT instead. The identity encoder and the original guard work with one list entry for every pair of branches. Alternatively retain raw majority but ask for agreement only on the code, with no off-code monotonicity. On $n$ original inputs append $n+1$ copies of $G$ to the raw word. The majority of $2n+1$ bits is $G$ there, using positive substitution. For $G(x)=x$ and branches $`A=x,\ B=1`$ the switched answer is constant one. At independent inputs $000\le011$ the new switch drops the answer. Both controls preserve the promise but only the formula control supplies a general total lift.

## Verification

[Parity.lean](Parity.lean) checks the alternating-sum argument for arbitrary lists of integer-labelled decision trees, including repeated queries. Absorb integer weights in the leaves and use twice the threshold margin plus one as the score for accepted ties. The real-weight argument above uses the same cancellation by hand. [restriction.py](restriction.py) checked 2,046 complementary inputs, 1,024 full-cube edges, all 166 width-two DNF functions on three bits under 4,482 restrictions in total, 1,610 strict-depth cancellations and five controls at equality of depth and free dimension. It also checked the numerical inequalities on 336 parameter choices. The switching lemma, probabilistic reduction and size estimates are hand arguments.

I replayed the [upstream checks](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/checks.md) and their three Lean files at the pinned revision, including 1,679,616 address comparisons and 8,192 conditional second-moment cases. The seven upstream and three local axiom reports use only subsets of `propext`, `Quot.sound` and `Classical.choice`. This is a candidate deduction from the earlier unreviewed menu argument. It has no dependence on matching hardness. Reproduce from the checkout root with Lean 4.19.0.

```sh
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior
python3 -B "$p/restriction.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$OLDPWD/$p/Parity.lean")
```
