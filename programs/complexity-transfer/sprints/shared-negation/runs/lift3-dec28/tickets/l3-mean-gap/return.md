# A sufficient test allowing shared complements and local errors

**PRODUCT · circuit · constructive implication.** Keep the full model of [the hidden law](hidden.md#statement), [the parent mean inequality (9)](../l3-linear-data/laws.md) at `1fc08feefef269682029e9d81547580ee59227a2` and the [remaining signs](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779`. The following test still implies (9) after the failure of (14). It allows the local decisions to use **all** raw inputs positively and to share any earlier results positively. Errors can occur on either sign. The stronger guarantee it asks on the positive sign is local stability at the output.

## The test on any two laws

Let $`\mu,\nu`$ be arbitrary laws on $`X=U\cap Z`$ and $`Y=V\cap Z`$ respectively. Put $`s=P^5`$, $`t=\delta_s`$, $`d(H)=\mathbb E_\nu H-\mathbb E_\mu H`$, $`c(H)=t+d(H)`$ for positive Boolean circuits $H$ of size at most $s$, $`\Delta=\sum_j d(x_j)`$ and $`D=\Delta+Pt`$. Then $`c(H)\ge0`$. Also

```math
 D\ge vt . \qquad (15)
```

Indeed the OR of all 16 inputs at a vertex has value one on both signs by local feasibility on every singleton. Its price is $t$. The price of an OR of raw inputs is at most the sum of their prices by repeated use of the AND/OR identity and nonnegativity. Sum over vertices. This is the nonempty-star observation, using the actual catalogue.

Fix $`C\gt0`$ and $`w=\lfloor c_0\ell\rfloor`$ with $`c_0\gt0`$ small as in [the edit bound (2)](edits.md#distributional-implication) for $C$. One may also take smaller positive $w$. Allow each pair of laws its own trial with the following resources.

* Up to $P$ increasing control bits $`H_j`$ with one positive producer of total size at most $`P^4`$. Their opposites are available in the trial. Let $`Q=\sum_j H_j`$ and $q$ be the number of controls.
* A DAG with at most $`P^2`$ parts and at most $`P^4`$ gates altogether in these parts. Each part is a binary positive circuit using any positive raw bits, earlier outputs **positively**, either sign of the controls, and the complements of raw positions from a set $`S_i`$ of size at most $`C\ell`$. Include input complements in the trial accounting. The $q$ control NOTs cost another $q$ gates. The sets may overlap, and the number of levels is unrestricted. Count the internal gates separately by part with shared results passed between parts. There is one answer $F$.

Define $`F_{\min}`$ recursively on the same raw word. At each part feed in the earlier **lower** outputs, and minimize that part's answer over all ways to add fewer than $w$ raw bits within $`S_i`$. Both polarities at the direct uses of these positions in the part see the change. Keep the controls and earlier outputs fixed during that minimization. Choices are separate between parts. The empty edit and positivity in earlier outputs give $`F_{\min}\le F`$. This is an analysis of the trial. No opposite or minimizing oracle will be given to a monotone test.

Every such trial satisfies

```math
 w\left(\mathbb E_\mu F_{\min}-\mathbb E_\nu F-\sum_j c(H_j)\right)
 \le D+wt. \qquad (16)
```

If the expression in parentheses reaches $`g\gt0`$ for each pair of laws, with potentially different trials, then (15) gives

```math
 D\ge\frac{wg}{1+w/v},\qquad
 W=\left\lfloor\frac{wg}{1+w/v}\right\rfloor
 \quad\Longrightarrow\quad
 \Delta+(P+W)\delta_s\ge W . \qquad (17)
```

Equivalently it suffices to find trials on pairs with $`D\lt W(1-t)`$ earning more than $`(W/w)(1-t)+t`$. These allow $`t\lt W/v`$. This uses just one direction of monotone advantage. There are no tests chosen by the location of a negative veto.

## One monotone test per cut

For $`1\le k\le P+w(q+1)`$ consider the rank $`r(x)=|x|+wQ(x)`$. Return one when $`k\le r`$ and zero when $`k\gt r+w`$. In the intervening window simulate the DAG in order. Each opposite control is supplied from the positive test

```math
 [\,|x|+w(1+\sum_{h\ne j}H_h(x))\ge k\,].
```

It gives the correct sign throughout that window. For part $i$ regard earlier computed positive bits and control rails as parameters. Use (1) of [the edit score](edits.md) on $`S_i`$ with local cut

```math
 k_i=k-|x_{\overline{S_i}}|-wQ.
```

Inside the window it lies strictly above $`|x_{S_i}|`$ and at most $`|x_{S_i}|+w`$. For a local constant $j$ use $`[|x_{\overline{S_i}}|+wQ+j\ge k]`$. Thus actual raw wires remain positive and every constant threshold is monotone. The term $`wQ`$ uses the same **unmodified** control producers even if they read a bit in $`S_i`$.

Inside the window, induct on the parts. An ordinary zero stays zero because the computed incoming bits are bounded above by the ordinary ones and the zero-edit score then has no bonus. A lower one stays one because all allowed edits accept on the earlier lower outputs, so the entire bonus is present. Accordingly each test in the window returns a bit between $`F_{\min}`$ and $F$. No relation between different tests outside their relevant windows is needed.

The size of a single positive test is below $`P^5`$ eventually. Count all raw ranks, the control rank and all single-omission control ranks by separate triangular tables in $`O(P^3)`$ gates. Compare a sum of two counts with a fixed cutoff by OR over the possible first counts of the conjunction with the required second lower bound, with out-of-range thresholds constant. This handles all guards. For each part the outside count and all shifted constants cost $`O(P^2+P\ell)`$ gates. For the local scores use (2), with sum below $`P^{1/4}`$, total cost $`O(P^{1/4}(P^4+P^2(\ell+1)^3))`$. This repeats the gates of the current part only. Earlier results are fixed input wires to its simulation. In particular no product of state counts across levels occurs. On including the producers, this is $`o(P^5)`$.

The sum of the positive bits over all $k$ lies between $`r+wF_{\min}`$ and $`r+wF`$. Each has acceptance advantage at most $t$, so

```math
 w(\mathbb E_\mu F_{\min}-\mathbb E_\nu F)
 \le \Delta+w\sum_j d(H_j)+(P+w(q+1))t .
```

This proves (16). The sum is an accounting identity. The circuit budget $s$ applies to a **single** cut.

## How close this is to necessary

Here is a converse for the option with **only paid controls**, with two powers of sampling cost. Suppose (9) holds at width $V$ tending to infinity through $`O(\ell)`$ and test size $`s'`$. Put $`b=\lfloor V/2\rfloor`$, $`M=P+V`$. For any two laws there is a signed classifier with error sum at most $`1/128`$ using only the opposites of global weight thresholds at spacings $b$, with total control price at most $`D/b`$. Here $`D,t`$ still refer to the price budget $`s=P^5`$ in (15). A gate bound is

```math
 N s'+N(N+1)+O(P^2),\qquad
 N=\left\lceil\frac{64 M^2}{(V-b)^2}\right\rceil . \qquad (18)
```

Choose the phase of the thresholds in $`1,\ldots,P`$ minimizing their total price. Summed over phases the price is $D$, by adding the probabilities of all raw thresholds. This uses the entire range, including truncated end bins. The positive count table, a NOT per selected threshold and the adjacent ANDs give exact bin flags.

By the [finite minimax argument](../l3-linear-data/laws.md#one-ordinary-monotone-test-at-a-time), (9) gives a mixture with mean $p$ and constant $`a_*`$ such that $`Mp(x)-|x|\ge a_*+V`$ on $X$ and $`Mp(y)-|y|\le a_*`$ on $Y$. Sample $N$ tests and let $`\widehat p`$ be their empirical mean. In a bin with first weight $u$ use

```math
 M\widehat p\ge a_*+u+(b+V)/2 .
```

The cutoff is fixed in the circuit as an integer count threshold, shared across all uses of that bin. Errors require deviation greater than $`(V-b)/(4M)`$ on the particular input. The expected error sum is at most $`4\exp(-8)\lt1/128`$ by Hoeffding. Fix one successful sample for the laws. OR the masked comparisons. This proves (18), including the selector for this auxiliary classifier.

On laws with $`D\lt V/16`$ the price is below $`1/7`$ for all large orders. Thus these paid-control trials have advantage minus price greater than $`3/4`$. At $`s'=P^5`$ the bound in (18) is $`O(P^7/V^2+P^4/V^4)`$, which need not fit the per-test allowance in (16). At $`s'=P^3`$ it is $`o(P^5)`$. With only paid controls one can use the whole positive continuation once per cut, with $`O(P^3)`$ extra gates for the controls and ranks. There is then no local clipping cost. This comparison changes the negative observations, the price and the degree. It gives no converse with raw input complements of small mass.

## What this proves on the installations

On every fixed product used in [the counterexample](hidden.md#the-laws), take the AND of the actual positive piece predicates and require all fixed one ports. Ignore the fixed zero positions. A positive answer gives a successful embedded word below the input. In particular the answer is zero on **all** $Y$. Each piece predicate is increasing and uses $`O(\ell)`$ positions, with a signed circuit of size $`O((\ell+1)^3)`$ by elimination and De Morgan. Make it a single part, containing all its signed uses. It retains every positive answer under all additions, so $`F_{\min}=F`$. The same argument permits an OR over up to $P$ fixed installations with arbitrary overlaps, in the stated part and gate bounds. With no paid controls, mass $`\tau`$ on the covered positives gives $`D+wt\ge w\tau`$ for **arbitrary** correlations in either law. For full coverage this proves (9) at $w$ directly, even without (15). The same statement holds with the roles reversed on complementing the whole cube and interchanging signs, since dualizing each positive test preserves monotone size and the two mean quantities.

This recovers the small-predicate case of [the earlier coverage calculation](../../reports/2026-12-29-013129-game.md#why-changing-the-sweep-alone-cannot-improve-this-test) at `50c4c316df3d81fbb0cbc62e5b0a60cdf82dd815` for a single-test mean rather than a paired hit. More generally (16) allows arbitrary direct positive uses outside the signed coordinates, earlier positive messages, local instability and a shared price for computed complements. The stability qualification is genuine. A part computing $`1-x_i`$ followed by an OR with $`x_i`$ gives the constant one, yet the lower value is zero on $`x_i=0`$ for $`w\ge2`$. Grouping those gates in one part instead retains one. Merely dividing an unrestricted classifier into small parts supplies no bound on the lower value.

For the connected graph, the lower construction uses a face of its full permission cube. One can further mix **full support** on this cube into each sign law with probability $`P^{-(4a+24)}`$, by choosing the uniform conditional distribution on all assignments of that sign. The bound (5) survives up to $`o(1)`$ and the upper bound on $t$ becomes $`P^{-2}+2P^{-(4a+24)}`$. Indeed any expectation changes by at most the mixing probability on each side, and raw sums by at most $P$ times that. The same perturbation for the stronger law in [the computed version](force.md) preserves the inequalities up to $`o(1)`$ with the original coefficients $`K_j`$ since $`K_j\le wP`$ and there are at most $`P^a`$ terms. These laws still have mean gap of order $`\ell`$. Arbitrary correlations on the full connected installation, without concentration on such faces, remain the substantial missing test.

## One exact bit at the receiving cap

If (17) holds with $W$ diverging, apply [the full simultaneous conversion](../l3-linear-data/laws.md#one-ordinary-monotone-test-at-a-time), using $`u=\lfloor W/2\rfloor`$, $`M=P+W`$, $`N_0=\lceil32(P+1)M^2/(W-u)^2\rceil`$. This time use a union bound over all words to fix positive tests approximating the minimax means to within $`(W-u)/(4M)`$ everywhere. One nondecreasing lookup on their count, shifting by the largest empirical negative score minus its raw weight, then flooring and clipping to $`[0,P+u]`$, gives one chain of value at least $`|x|+u`$ on $X$ and at most $`|y|`$ on $Y$. The full price is at most

```math
 N_0P^5+N_0(N_0+1)+2N_0
 +P(P+1)+4(K-1)+m_0+O(P^{7/2})+2 . \qquad (19)
```

Use [the joint selector](../l3-linear-data/return.md#the-joint-physical-price) at `ee958e882af4c8bdeb1493d3672acc638de13ac8` with $`b_0`$ the smaller of $u$ and the reviewed logarithmic allowance, $`m_0=1+\lfloor P/b_0\rfloor`$ and $`K=2^{\lceil\log_2 m_0\rceil}`$. Its flags select the next cut $`(1+\lfloor |x|/b_0\rfloor)b_0`$ and are reused for both reviewed outputs. For cut result $G$, output $`F_-\lor(F_+\land G)`$. This is exact on both full closures including every disagreement. No auxiliary signed classifier or feature complement is furnished to this final circuit.

The first three terms in (19) are $`O(P^8/W^2+P^6/W^4)`$, so the literal total is below $`P^8`$ eventually. The NOT count is $`\ell-\log_2 W+O(1)`$. At $`w=\Theta(\ell)`$ a net margin $`g=\Omega(1/\sqrt\ell)`$ would reach $`\ell-L/2+O(1)`$, a constant would reach $`\ell-L+O(1)`$, and even $`g=\Omega(L/\ell)`$ would save $`\log_2 L-O(1)`$. For positive tests of size $`O(P^b)`$ in place of $`P^5`$, a fixed degree at least $`\max(b+3,6)`$ suffices for diverging $W$. A subsequence gives just that subsequence. None of these full-host improvements is established here.

The open requirement is to earn such a margin on every remaining law pair with small $D$, or otherwise establish (9) there. The obstruction (5) shows why an argument requiring sparse raw opposite inputs for **every** law pair fails. Actual prices of laws that **violate (9)** would have $`D\lt W(1-t)`$ at that width. In contrast (16) gives $`D+wt\ge w`$ on the unperturbed hidden construction, and its $t$ is tiny. Even the lesser requirement $`D=o(\ell)`$ would discard that example.

[Joint.lean](Joint.lean) checks the paid rail, the interior cut, the summed price implication, the nonempty-star margin arithmetic and the sampled guard. [The small audit](joint.py) tries two overlapping signed parts with two nonlinear controls. It checked 435,456 input cuts including 103,680 interior cases, with 3,564 strict differences between ordinary and lower outputs. It also passed 159,086 phase and sampling comparisons.
