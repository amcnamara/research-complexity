# A sharp cost on the word differences themselves

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Use the [real triple model](../cc-parabola-defect/heights.md#exact-price) at `11092bb5714a9af66cdc59d9941c3f18783b3b80`. Let $`F_i(x,q)`$ be the $b$ nonnegative column functions paying $`U_W(x)+h(W)-q\cdot W`$ with some nonnegative $`c_i(W)`$. The loss $`U_W`$ averages the monochromatic indicator over triples, with $`U_W(\ast)=0`$ for the additional common winner. Thus
```math
   G_i(x,q)=F_i(x,q)-F_i(\ast,q),\qquad
   \sum_i c_i(W) G_i(x,q)=U_W(x) .                                    \qquad (1)
```
Delete every coordinate constant in the word at every vertex from (1). Write $`k\le b`$ for the remaining count. This deletes arbitrary support-only additions in their separate representations. All bounds below apply again after arbitrary redesign of the body, columns and payments.

Fix a genuine unit anchor $z$ and a partial coloring guaranteeing zero word loss at $z$, leaving $n$ labels free. A pure anchor needs just two labels fixed opposite. At the common price of the parity laws or the normalized corrected $`2J+t_0+\mu_x`$ comparison in [the repaired test](../cc-parabola-defect/heights.md#the-corrected-test), two banks colored oppositely suffice, leaving the largest bank and unused labels free. This uses another coloring than the one indexing that comparison. Take any set $E$ of distinct triples on free labels. Use the prices
```math
            y_e=(1-\rho_e)z+\rho_e t_e,\quad 0\lt\rho_e\le1,
                 \qquad a_{ei}=c_i(y_e)/\rho_e .
```
The radii can differ, arbitrarily small. All payments at the same reading are allowed. On all $`2^n`$ free colorings $x$, $`M_e(x)=U_{y_e}(x)/\rho_e`$ is the indicator that $e$ is monochromatic.

## Bound

Use **any** signed list $`g_i(x)`$ satisfying $`\sum_i a_{ei} g_i(x)=M_e(x)`$ on the test. In particular take $`g_i(x)=G_i(x,q(x))`$, with a different vertex allowed at each word, and allow arbitrary changes in the kernel of the tested rows. For each fixed $`\eta\gt0`$ there is an absolute finite $`C_\eta`$ such that
```math
  \frac{|E|}{4}
   -(1+\eta)\sum_{e\in E}\mathbb E_x\left[
           1_{M_e(x)=0}\sum_i a_{ei}(-g_i(x))_+\right]
                     \ \le\ C_\eta k .                               \qquad (2)
```
Expectations use uniform colors. No coefficient bounds, minimum gaps or regularity are assumed. The penalty is only at **tight nonconstant words**. There the total positive and negative payments in (1) agree exactly.

For example fix any $`0\lt\gamma\lt1/3`$ and any vertex $q$. Except for $`O_\gamma(k)`$ triples,
```math
    \mathbb E_{x\mid M_e(x)=0}
       \sum_i c_i(y_e)\big(F_i(\ast,q)-F_i(x,q)\big)_+
                          \ \ge\ (1/3-\gamma)\rho_e .                 \qquad (3)
```
Indeed apply (2) just to the failures with $`\eta=\gamma`$. One may pick a failing radius and payment **separately for each triple** if either exists. Thus outside the exception set, (3) holds at every radius with every payment. There is no common payment choice across different tests in this assertion. If $q$ wins at any of these prices, the left side is zero there, so those triples must be exceptional. More generally all these losses must be paid by entries which really distinguish the two words at the specified vertex. Every contributing entry vanishes compulsorily at every price where that vertex wins.

The comparison point [DENSE, section 6](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md#6-why-mean-error-suffices) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf` already forces cubic rank for a sufficiently small absolute mean error on the full three-bank table. Here the price is paid only on the mixed-color entries, for arbitrary subsets of triples, with no penalty on excess at the ones. The limiting coefficient in (3) is sharp for the signed representation problem.

## A bound for a single ordered list

For any ordering $`e_1,\ldots,e_N`$ of distinct triples set
```math
   S_r(x)=\sum_{j=1}^r\big(M_{e_j}(x)-(1+\eta)(1-M_{e_j}(x))\big).
```
Then $`\mathbb E\max_{0\le r\le N} S_r\le C_\eta`$ uniformly. To see this write $`\xi=(1+\eta)/(2+\eta)-1/2\gt0`$. A positive prefix score needs more than $`(1/2+\xi)r`$ monochromatic triples. In the prefix call a label heavy if its degree exceeds $`H r^{2/3}`$. There are at most $`3r^{1/3}/H`$ heavy labels, hence at most $`27r/(6H^3)`$ triples entirely heavy. Fix $H$ large enough that this is at most $`\xi r`$.

Condition on all heavy colors. Each remaining triple is monochromatic with probability at most $`1/2`$, so the expected count is at most $`(1/2+\xi/2)r`$. A change of one light color affects at most its degree, and the sum of the squares of the light degrees is at most $`3Hr^{5/3}`$. It follows that
```math
         \Pr(S_r\gt0)\le\exp(-\xi^2 r^{1/3}/(6H)).
```
For completeness, expose independent fair light bits one at a time in the conditional expectation of the count. Each step has two opposite increments bounded in magnitude by half the degree $d$. Its conditional exponential moment at $`t\gt0`$ is at most $`\exp(t^2d^2/8)`$ by the power series for the hyperbolic cosine. Multiply the bounds and apply the exponential Markov inequality with $`t=4(\xi r/2)/(3Hr^{5/3})`$. This proves the display for every conditioning. Since $`S_r\le r`$, sum $r$ times these tail bounds over positive integers. The result is finite, by grouping between successive cubes, and gives $`C_\eta`$.

## Clipping before summation

For each $i$ order the rows by decreasing $`a_{ei}`$. At a given $x$ put $`v_e=\min(1,a_{ei}(g_i(x))_+)`$. In this ordering $v$ is a nonnegative sum of initial-segment indicators with total weight at most one, by successive differences ending at zero. Thus
```math
   \sum_e v_e\big(M_e-(1+\eta)(1-M_e)\big)\le \max_{0\le r\le |E|} S_r .
```
The ordering is fixed before the colors are seen. The lengths and weights are free to change with them. Take expectations and sum over $i$. At every one the positive terms sum to at least one, so clipping them individually retains at least one in total. At every zero the clipped sum is at most the original positive sum, equal there to the total negative payment. This proves (2). In particular large spikes in individual columns cannot invalidate the estimate.

## Sharpness and a dual interpretation

On the signed test alone take one coefficient per pair, namely its indicator on the triple, and signed column value
```math
                   \tfrac12 1_{x_i=x_j}-\tfrac16 .
```
A monochromatic triple pays one, a mixed triple pays zero by canceling one positive third against two negative sixths. This attains the constant in (3) with quadratic size for (1) alone. With these pair coefficients all coordinates are positive in the interior of the price domain. At any interior winner they could never make such a negative payment because the zero word vanishes. This example supplies no cheap joint witness.

There is a simultaneous implication for all vertices on each word. Let $`A=(a_{ei})`$ and $`w_i(x)=\sum_{e:M_e(x)=0}a_{ei}`$. Minimizing the tight penalty in (2) for that word gives
```math
 \min_{Ag=M(x)}\sum_i w_i(x)(-g_i)_+
    =\max_{\lambda:\ 0\le A^\top\lambda\le w(x)}
                   -\lambda^\top M(x).                               \qquad (4)
```
This is finite linear duality after writing $`g=g^+-g^-`$ and taking the negative of the equality multiplier. Every feasible right side is at most the left since $`u=A^\top\lambda`$ is nonnegative and bounded by $w$. The primal is feasible and bounded below. Choose a maximizing $u$ per word. It is supported only on word-dependent indices used on tight rows. Its signed word value is negative when the right side is positive, and **identical for every vertex** by (1). In particular $`u^\top F(\ast,q)\ge-\lambda^\top M(x)`$ on the retained entries for every $q$, including any tied or strictly losing vertex. The expectation of that right side is at least $`(|E|/4-C_\eta k)/(1+\eta)`$. This is an obstruction on a nonnegative vector in the linear span of the actual payments. It need not itself be a genuine price payment.

## Checks

[Words.lean](Words.lean) proves clipping, the weighted prefix step, the equality of the two payments at a tight entry and the sharp three-pair arithmetic. The four trust-zero axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. [words.py](words.py) checks 28,672 signed entries including kernel perturbations of magnitude $`10^{60}`$, and 1,024 prefix tests. The concentration, duality and geometric conclusions are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/words.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Words.lean")
```
