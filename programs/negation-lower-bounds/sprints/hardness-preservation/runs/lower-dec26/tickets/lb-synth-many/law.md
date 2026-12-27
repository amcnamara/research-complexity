# Many regional reports on one planted winner

SYNTH · [family](../../../../../../OBLIGATIONS.md) · candidate. The [winner law](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#a-small-live-reserve-inside-the-larger-pool) retains enough randomness **after the pool determines the pivots** to compare many simultaneous reports with independent inputs. The bound below pays for the event missed by a whole list. It does not require a fresh plant for each region, a predetermined choice of pivots, or a bound on the number of possible minimal witnesses.

## The comparison

Use [the parameters and success estimate](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md#the-part-of-the-planting-law-used-here). In particular, with base-two logarithms,
```math
L=\log_2 n,\quad \ell=\log_2 L,\quad m=\Theta(L^2\ell^3),\quad
k=\Theta(\sqrt m),\quad c=\Theta(k/\log_2 m),\quad
\beta=(p-k)/(m-k)\in[1/64,1/8].
```
Use the prescribed partition into $`g=O(\ell^5)`$ regions $H$ of size at most $`b=O(L^2/\ell^2)`$. In each region let $`Y_H`$ be **any** function into at most $`2^h`$ values with $`h\le L\ell^{O(1)}`$. Fix the partition and functions before the draw. Let $Y$ collect these reports. Write $`\mu`$ for the successful winner law and $`\Pr_\beta`$ for independent bits. Uniformly for every event $E$ of the reports,
```math
 \mu(Y\in E)
 \le 2^{-\omega(L)}+
 2^{o(L)}\Pr_\beta(Y\in E)^{1/2}. \qquad (1)
```
The estimates are uniform given fixed constants in the bounds. In particular, an event can compare reports from all regions in an arbitrary way. For $`N\le L\ell^{3/2}`$ mixed clauses use at most $`2N`$ bits per region. Record the regional predicates based there and one bit per clause giving the disjunction of its raw literals in that region. These bits include the contributions to raw disjunctions of unrestricted width, sign and repetition. An empty contribution is false. Extra conjuncts can be ignored when bounding missed accepting mass.

A direct application of [the support bound (17)](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#price-of-moving-to-the-planted-law) would require the total support under observation to be $`O(mL/k)`$. Here that support can be all $m$ positions. Conversely (1) would not justify observing the whole input bit by bit, since $`gh=o(m)`$.

## Leave the last thinning random

Before imposing success let $C$ be the independent ordered reserve of size $k$, $S$ the polynomial image and $`U=C\cup S`$. We use
```math
 \Pr(I\subseteq U)\le(2k/m)^{|I|}\quad (|I|\le c), \qquad
 \Pr(\text{some } H\text{ has }|H\cap U|\gt c/2)=2^{-\omega(L)}. \qquad (2)
```
For the first use [interpolation and sampling](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md#the-part-of-the-planting-law-used-here). For the second take $`j=\lfloor c/2\rfloor`$ and sum $`\binom bj(2k/m)^j\le (2\mathrm e bk/(jm))^j`$ over the regions. Here $`bk/(jm)=O(\ell^{-4})`$ and $`c/L=\Theta(\sqrt\ell)`$.

Draw an independent product vector $V$ of bias $`\theta=\beta+(1-\beta)m^{-1/8}`$, using fictitious bits on $C$. The pool is $`P=C\cup V`$. Given $`S,C,V`$, before success the background off $C$ is obtained by retaining each one of $V$ independently with probability
```math
 \rho=\beta/\theta,\qquad
 1-\rho=\Theta(m^{-1/8}).
```
This is precisely the conditional law given the union of the background and the **unthinned** mask. The auxiliary live mask used for switching never enters the definition of the winner. The pivot set $`K\subseteq S\setminus P`$ and the witness are chosen by fixed rules of $`P,S`$. Extend undefined choices off the required events by using $`K=\varnothing`$. The prefix $`C'`$ is known once these data are fixed.

Overwrite $V$ to get $`V'`$ by putting ones on $K$ and $`C'`$, zeros on the remaining positions in $C$, leaving everything else alone. Thin $`V'`$ with the same retention probability on all its ones. Conditional on retaining all forced ones, the result has the law of $`B\cup K\cup C'`$ before imposing success. The probability of this retention is at least $`\rho^{2k}=2^{-o(L)}`$. Dropping all the success conditions in the numerator and paying $`1/\Pr(\mathcal S)=2^{o(L)}`$ gives an upper comparison with the output of this thinning at total multiplier $`2^{o(L)}`$. The overwrites may depend on **all** of $V$ but are confined to $U$, which is independent of $V$.

## A bound on the derivatives of a report

Work in one region. For each value $y$ let $`f_y`$ indicate that report value. Put $`g_y(v)=\mathbb E[f_y(X)\mid V=v]`$ for the thinning of the **unmodified** product vector and $`q_y=\mathbb E g_y(V)=\Pr_\beta(Y_H=y)`$. Ignore empty fibers. For a set $I$ let $`\partial_I`$ apply the coordinate differences, value at one minus value at zero. Define
```math
 a_I(y)=\mathbb E_V |\partial_I g_y(V)|,\qquad
 d_I=\left(\sum_y a_I(y)^2/q_y\right)^{1/2}.
```
Thus $`a_\varnothing(y)=q_y`$ and $`d_\varnothing=1`$. With an absolute constant $D$ and $`1\le j\le c`$ we claim
```math
 \left(\sum_{|I|=j}d_I^2\right)^{1/2}
 \le \left(Dm^{1/8}\sqrt{1+h/j}\right)^j . \qquad (3)
```

For $`I\subseteq v`$ (identifying a bit vector with its ones) one has the exact identity
```math
 \partial_I g_y(v)=\mathbb E\left[f_y(X)
       \prod_{i\in I}\frac{X_i-\rho}{1-\rho}\ \middle|\ V=v\right]. \qquad (4)
```
Indeed for one coordinate both sides give $`\rho`$ times the difference of the two values after averaging the others. Iterate. The difference is independent of $`v_I`$. Consequently $`a_I(y)=\theta^{-j}\mathbb E[1_{I\subseteq V}|\partial_I g_y(V)|]`$.

Take a unit vector $`(w_I)_{|I|=j}`$ with nonnegative entries. In the sum with weights $`w_I`$ move the absolute values inside by choosing signs for each $v$ **before** thinning. Given $v$, (4) uses a multilinear polynomial of degree $j$ on independent centered scores bounded by $`D_0m^{1/8}`$. The coefficient vector has Euclidean norm at most one, since only $`I\subseteq v`$ are used. For every integer $`t\ge1`$ the conditional $`2t`$-norm of this polynomial is at most $`(2D_0m^{1/8}\sqrt{2t})^j`$. To see this, subtract independent copies of the scores. Jensen's inequality applies because conditional expectation over the copies restores each multilinear monomial. The differences are independent symmetric variables. After fixing their magnitudes, apply [the Boolean hypercontractive bound, O'Donnell, Theorem 9.21](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=262) to their independent signs, using orthogonality for the second norm.

Apply Hölder to the indicator and the polynomial under the joint law. By duality, absorbing $`\theta^{-1}`$ into the constant,
```math
 \left(\sum_{|I|=j}a_I(y)^2\right)^{1/2}
 \le q_y^{1-1/(2t)}(D_1m^{1/8}\sqrt{t})^j .
```
Square, divide by $`q_y`$ and sum. Since $`\sum_y q_y^{1-1/t}\le 2^{h/t}`$, taking $`t=\max(1,\lceil h/j\rceil)`$ proves (3). In particular, the price depends on the number of **bits** in the report, even for very uneven fiber masses.

## Combine the regions within the interpolation order

For fixed $`S,C`$ allow every setting of the overwritten bits inside $`U\cap H`$. For a fixed $v$, expand $`g_y`$ by the multilinear difference formula around $v$. Every product of increments has absolute value at most one. The conditional probability of $y$ at any modified input is bounded by $`\sum_{I\subseteq U\cap H}|\partial_I g_y(v)|`$. For a specified vector of reports multiply these bounds over the regions and then average over $V$. This factorizes since each bound now depends only on its own part of $V$. Thus for each region the dominating mass function is
```math
 u_H(y)=\sum_{I\subseteq U\cap H}a_I(y),\qquad
 \|u_H/q\|_{2,q}\le\sum_{j\ge0}T_{H,j},\qquad
 T_{H,j}=\sum_{\substack{I\subseteq U\cap H\\ |I|=j}}d_I. \qquad (5)
```
It is permissible for the mass function to have total mass greater than one. By Cauchy–Schwarz on the joint report space, the probability of $E$ after overwriting and thinning at this plant is at most
```math
 \Pr_\beta(Y\in E)^{1/2}\prod_H\left(\sum_j T_{H,j}\right). \qquad (6)
```
The moment bounds used next concern the independent draw of $`S,C`$, without conditioning on any of the good events.

For one nonnegative integer $`j_H`$ per region with $`r=\sum_H j_H\le c`$, expand the product. All selected indices are distinct across regions, so (2), Cauchy–Schwarz in the subsets of each region and (3) give
```math
 \mathbb E\prod_H T_{H,j_H}
 \le \prod_{H:j_H\gt0}
 \left(\frac{2k}{m}\right)^{j_H}
 \binom{|H|}{j_H}^{1/2}
 \left(Dm^{1/8}\sqrt{1+h/j_H}\right)^{j_H}
 \le \prod_{H:j_H\gt0}(W/j_H)^{j_H}, \qquad (7)
```
where $`W=D_2m^{1/8}\sqrt{h+c}\le L^{3/4+o(1)}`$. We used $`k=O(\sqrt m)`$ and even $`|H|\le m`$ in this last step. A zero order gives the factor one.

Here is why truncating the available moments suffices. When $`c/2\le r\le c`$, convexity gives an upper bound $`(gW/r)^r=2^{-\Omega(c\ell)}`$ in (7). Except on mass $`2^{-\omega(L)}`$, **no** such product is at least one. Use Markov and a union bound over at most $`(c+1)^g=2^{o(L)}`$ order vectors. Also discard the exceptional plants in (2). In each region take the maximizing order, breaking ties towards zero. Every maximum is at least one and each order at most $`c/2`$. If their sum reached $`c/2`$, the first prefix reaching it would have order in $`[c/2,c]`$ and product at least one, a contradiction. Thus on the remaining plants (6) costs at most $`(c+1)^g`$ times the sum of all products of total order below $`c/2`$.

Average this last bound **before** conditioning on success. Its multiplier has expectation at most
```math
 (c+1)^g\left(\sum_{j=0}^\infty W^j/j!\right)^g
 = (c+1)^g\exp(gW)=2^{o(L)},
```
using $`j!\le j^j`$. Charge probability at most one on the exceptional plants. This proves (1) with the earlier retention and conditioning factors. The use of a prefix in this argument avoids any estimate on prescribed inclusions beyond order $c$.

This is a hand proof. It uses the specified choice from the pool, the success lower bound and the stated inclusion estimate. In particular it does not give (1) for arbitrary edits of the background chosen **after** observing the last thinning. No soundness hypothesis occurs here.
