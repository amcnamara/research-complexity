# Combining lists by their last answers and net rank change

**Candidate all-laws test for reuse.** On [the fixed family and full closures](charge.md), first apply any fixed sequence of sound preliminary removals at the price below. Write $X',Y'$ for the remaining parts of the reviewed disagreement. Empty sides admit constant answers there. I give a sufficient test on the full remaining signs, a converse with preprocessing, and an adverse law at the inherited scale. The missing input is the all-laws inequality at a growing saving.

The [mixed-price argument](https://github.com/amcnamara/research-complexity/blob/2b0c31bcc67911d01dc44a33ca699753f8fdcf50/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-023129-mixed.md#one-sufficient-inequality) already handles a weak signed decision of bounded comparison length by two positive counts. Applying it to **whole** last-label lists also works. Here the new charge uses the net motion between *two more inputs*, with no advance bound on the relevant length of the combined list. Large costs of index movement can cancel between trials. Neither formulation needs pointwise success of any individual trial.

## Which errors count

Fix a positive DAG common to the trials and the removals, of size $`s_0=o(P^8)`$ including the two wrapper bits. For example the [unknown layouts of width three](https://github.com/amcnamara/research-complexity/blob/3323e7a5f4c44813460a99d81af6191a8234a2bd/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-orders/removal.md) cost $`O(P^7)`$ on their stated socket family, including the additional path in the affirmative test. One can also include $`P^\lambda`$ prescribed layouts of width $`c\ell`$ at fixed alphabet $`D_0`$ there when $`\lambda+c\log_2 D_0\lt 7`$, with the stated decompositions. This leaves arbitrary other masks in the test.

A trial supplies positive unary cuts of an integer $`2b_i+f_i`$ of range zero to $`2r_i+1`$, with $`f_i`$ its low bit. Only $`f_i`$ votes. A trial may start with its own score and its own ordered positive labels. Give every position a sign including the default, with mistakes allowed. At the true score read from the **last** label backwards and stop at the first true signal. An erroneous final hit is charged even when every preceding activated label was right. Earlier errors cost no vote if overruled. If a proposed label fails on a word and never affects this first hit, its producer still counts in the trial price. Selections or vetoes based on other labels must be actually implemented within the declared cuts.

Concretely use the [suffix conversion](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/escape.md#a-sufficient-condition-allowing-false-hits). For each ordered score cell start from rank zero, increment when entering a positive run and again on leaving one. This encodes its answer by parity, including a positive default. Each cut is a suffix OR. At the true score use these cuts, below it output zero for them and above it output one, by AND and OR with the positive score cuts. Offset consecutive score cells by $`2(c_j+1)`$ for $`c_j`$ falls in that cell. Missing thresholds at the upper end of a cell are just passed at the next cell. This gives $`r_i=H_i-1+\sum c_j`$ or less. Positions irrelevant on the remaining promise can be omitted, assigning the extension on all other inputs by the same rule. The extra gates for all cuts are linear in the number of positions plus scores, including the terminal comparison. The low bit itself need never be computed. Denote the whole additional positive price of the trial by $`s_i`$.

Put $`Q=P^2`$, fix $`1\le M\le P`$ and a common $`1\le J=o(P^7)`$. For

```math
 z=(x,y,u,v,t)\in X'\times Y'\times X'\times Y'\times\{0,1\}
```

use the signed number

```math
 U_i(z)= f_i(x)-f_i(y)+\frac{t}{M}\big(b_i(u)-b_i(v)\big).          \qquad (9)
```

The law on these five entries is arbitrary, with **no independence requirement**. For every law ask for one trial and a positive integer repetition weight $`h_i`$ such that

```math
 J\,\mathbb E\left[1-\exp\left(-\frac{h_i}{Q} U_i(z)\right)\right]
       \ge s_i+\lceil\ell\rceil^2 h_i(r_i+1)=p_i .                   \qquad (10)
```

Only the difference of **actual** second-pair ranks occurs. If the upper and lower ends of their relevant range are far apart, (10) allows the adverse law to select them regardless of where the trial tends to be wrong. Taking just $t=0$ would miss this. The exponential is an analytic weighting rule. There are no real gates.

## One predetermined list on every word

Start the weights of all $z$ at one. Use their current normalized law in (10), multiplying each weight by $`\exp(-h_i U_i(z)/Q)`$ after choosing the trial. Stop when their sum is below one. Each step multiplies the sum by at most $`1-p_i/J\le\exp(-p_i/J)`$. Since there are at most $`2^{4P+1}`$ entries and $`1\le p_i\lt J`$, this stops with total price at most $(4P+2)J$. This is a finite nonuniform choice of circuits and repetitions before the unknown input. No law or success flag is provided to the decision. In particular the identities of the winning trials and their internal scores may vary arbitrarily on the inputs.

Define

```math
 B=\sum_i h_i b_i,\qquad A=\sum_i h_i (b_i+f_i),\qquad F=A-B .
```

The even and odd cuts of each trial provide the two unary lists for $B,A$ respectively. The bit $`f_i`$ has never been decoded separately. On termination $`\sum_i h_i U_i(z)\gt 0`$ for every $z$. Therefore with $`\alpha=\min_{X'}F`$, $`\beta=\max_{Y'}F`$, $`D=\alpha-\beta`$, $`p=\min_{X'}B`$, $`n=\max_{Y'}B`$,

```math
                   D\ge1,\qquad n-p\lt MD .                             \qquad (11)
```

The first assertion uses $t=0$ and integrality. The second chooses both extremal pairs with $t=1$. A large common offset, even one obtained by averaging opposing rank motions on incomparable words, is free in (11). It was still paid for in (10).

Sort each concatenated list of at most $`V_0=\sum_i h_i(r_i+1)`$ bits. This uses $`O(V_0\log_2^2(2V_0))`$ binary gates by comparator sorting, with each comparator an AND and an OR. For example pad to a power of two with zeros. Merge two sorted halves by recursively merging their odd and even subsequences and then comparing the adjacent pairs starting at the second position. In descending order the odd subsequence has between zero and two more ones than the even subsequence, so these pairs finish the merge. This gives linear times logarithmic merge cost and one more logarithm for sorting. Thus the sorting cost is $O(PJ)$ by the repetition charge, as $`V_0`$ is polynomially bounded. Copying a bit position takes fan-out. All trial producers together use at most $`s_0+(4P+2)J`$ gates even if there is no further sharing.

## Exact compression and fusion

If $`n\lt p`$, use $`[B\ge p]`$ as a positive answer. Otherwise set $`m=1+\lfloor(n-p)/D\rfloor\le M`$, and $`l_j=p+jD`$ for $`0\le j\le m`$. Within each bin use

```math
 E_j=[B\ge l_{j+1}]\lor
             \big([B\ge l_j]\land[A\ge l_j+\alpha]\big)
                     \quad(0\le j\lt m).                                \qquad (12)
```

The even cuts $`[B\ge l_j]`$ for $`1\le j\lt m`$ and odd cuts $`E_j`$ alternate in decreasing truth value as the threshold increases. Hence they are the cuts of one $2r+G$, $`0\le r\lt m`$. In the bin containing a positive, $`A\ge l_j+\alpha`$ holds. In a bin containing a negative, $`A\le l_{j+1}-1+\beta\lt l_j+\alpha`$. Below $p$ there is no positive and above the last bin no negative. The two exterior guards handle these cases, even at $m=1$. This yields a **single** score of at most $M$ values, with a negative default and one positive test per cell. In particular there are zero falls within any cell. It is immaterial how many votes each constituent list got wrong before its own last true hit. Cuts beyond a count range are constants.

To restore all earlier removals use the two positive wrapper outputs $`A_*,B_*`$ obtained at suffix values zero and one. The wrapper is increasing in the supplied bit and equals $`A_*\lor(B_*\land G)`$ by checking the two possible values. Take $m=1$ for a constant or positive answer. For the reviewed logarithmic regional width $`w_0`$, $`R_0=\lfloor |x|/w_0\rfloor`$, $`m_0=1+\lfloor P/w_0\rfloor=\Theta(P/\ell)`$ and $`k_0=\lceil\log_2 m_0\rceil`$, use [the reviewed cuts](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) and [one fusion](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/order.md#full-decision-at-the-literal-price). Form cuts for $`2r+A_*,2r+B_*`$ by inserting each bit at the even boundaries. Take min and max on corresponding cuts. For sums of two integers OR the ANDs of all threshold splits. This produces the unary thresholds of

```math
       2(R_0+r)+\big(F_-\lor(F_+\land(A_*\lor(B_*\land G)))\big).
```

The selector uses even cuts to choose one bin by a padded binary tree. At each depth combine the gated midpoint tests into the current branch bit and use one physical NOT to supply its other polarity. Gate the two child flags and finally select the odd cut at the chosen leaf. This computes one answer on $U,V$. The full cost including all trials, output, shared producers and physical NOTs is

```math
 \begin{aligned}
 K&=\lceil\log_2(m_0+m-1)\rceil
       \le\lceil\log_2(2^{k_0}+M-1)\rceil,\\[0pt]
 s&\le s_0+O(PJ+P^{7/2}+(m_0+M)^2+2^K)=o(P^8).                    \qquad (13)
 \end{aligned}
```

The cap therefore holds for all sufficiently large orders with the specified little-oh bounds. No additive $`k_0`$ is lost. Taking $M=O(P/g)$ for $`1\ll g\le\ell`$ gives $`\ell-\log_2g+O(1)`$ as an upper bound. This includes the upper midpoint at $`g=\sqrt\ell`$, the endpoint at $`g=\ell`$ and, for instance, saving $`\log_2 L-O(1)`$ at $g=L$. At another fixed degree $`a\gt 7/2`$ the construction works with $`s_0=o(P^a)`$ and $`J=o(P^{a-1})`$, including the repetition charge. A hypothesis supplied only on a subsequence gives only that subsequence.

## Sufficiency and the converse cost

For a concrete sufficient regime suppose on each law a trial has $`\mathbb E U_i\ge\delta`$, $`1/P\le\delta\le1`$, $`|U_i|\le2`$ and $`r_i=O(P)`$, with $`s_i=o(P^7\delta^2)`$ uniformly. For instance $`r_i\le M`$ ensures the absolute bound. Use $`h_i=\lfloor Q\delta/8\rfloor`$. Then $`a=h_i/Q`$ lies between $`\delta/16`$ and $`\delta/8`$ eventually. As $`\exp(-z)\le 1-z+z^2`$ for $`|z|\le1`$, the mean in (10) is at least $`a\delta-4a^2\ge\delta^2/32`$. Also $`\lceil\ell\rceil^2 h_i(r_i+1)=o(P^7\delta^2)`$ uniformly. Choose a single $`J=o(P^7)`$ dominating all corresponding price ratios. At $`\delta=\Omega(1/M)`$ even $`O(P^5)`$ additional gates suffice whenever $M=o(P)$. For longer lists use (10) itself or the same calculation with an appropriate scale for the second moment.

Conversely a correctly compiled single list with $`r_i\le M-1`$ has $`U_i\ge1/M`$ on every entry. Use $`h_i=QM`$. The mean in (10) is at least $`1-\exp(-1)`$ and the repetition charge is $`O(P^4\ell^2)`$. A list already of joint price $`o(P^7)`$ thus suffices without common preprocessing. For a list at $`o(P^8)`$ one may include all its unary comparisons in the permitted shared DAG. **With the shared DAG existential, (10) is equivalent to existence of the target last-label representation at little-oh cost**, for this fixed remainder and budget $M$. For necessity take the representation itself as preprocessing. For sufficiency (12) supplies the new list, with $`H+C\le M`$. This direction of necessity explains why the all-laws assertion is still hard. It does not convert an arbitrary price-$`P^8`$ decision to cheap trials.

The mean form alone has a simpler antecedent. Write $`a_i=b_i+f_i`$ as the count of odd cuts and $`b_i`$ as the count of even cuts. Then $`U_i`$ is the sum of $`\Delta T=T(x)-T(y)`$ over odd cuts and $`-\Delta T+t(T(u)-T(v))/M`$ over even cuts. Thus a mean advantage can also be witnessed by an individual oriented threshold with the corresponding length loss. The exponential loss in (10) applies **after** these terms are added. It charges the actual last answer and measured net rank shift. It grants no separate correctness from a cheap matching-index comparison.

[Margin.lean](Margin.lean) checks the two inequalities behind the clipping rule, each bin decision and the integer identity behind the wrapper and fusion. [margin.py](margin.py) exercises the physical comparator and selector construction. [The product test](product.md) gives both a dual law and the first failure of extending a successful restricted construction.

## A cancellation control with no correct individual list

Let a tag $j=0,1,2$ and the true bit $a$ each use one-hot inputs. In trial $i=0,1,2$ use $`b_i=k((j+i)\bmod 3)`$ and let the last vote be wrong exactly at $j=i$. These are positive implementations on this small promise. The rank thresholds are ORs of tag bits. Correct earlier yes and no votes on the respective input rails can be followed by two overrides activated by the tag and the opposite rail. Equivalently the final yes bit here is the OR of the tag mismatch AND the yes rail with the matching tag AND the no rail. All explanations are conditional on the one-hot promise.

For every challenge at $M=1$ the three values in (9) sum to one, since the ranks sum to $3k$ on every word. Thus some trial has mean at least $1/3$ on each law, even though each trial has a misclassification and a rank range $2k$. Take $`k=\lfloor P/32\rfloor`$ and $`h_i=\lfloor Q/(16(1+2k)^2)\rfloor`$. The gain in (10) for that trial is at least $`h_i/(4Q)`$ by the same exponential inequality. Its price is $`O(P\ell^2)`$ and $`J=P^4`$ suffices. The three trials together have $D=1$, $p=n=3k$ and one bin. The tests also add an independent common base $s$ to all ranks, allowing $B=3s+3k$ and testing the actual multiple bins and regional selector. The code uses a separate signed gate that can ignore the scores. This control isolates the difference between charging absolute trial lengths and the net motion. On these illustrative inputs a single raw rail already gives the answer. It establishes no improvement on the host.
