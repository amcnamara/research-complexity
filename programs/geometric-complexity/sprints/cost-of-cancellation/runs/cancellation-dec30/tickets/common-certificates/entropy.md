# An entropy bound for every grouping and every choice of features

In this file $t,p,q$ count **tested** selectors and ordinary left and right labels inside a common block. They may be smaller than the global sizes in [the model](features.md). Put $h=pq$. Use natural logarithms. No assumptions on the sizes of the fibers of the positive lift, or on an optimizer being constant, will enter.

## Continuous fractional test

Use [the parent's fractional tests (28)](../continuous-walls/patches.md) at `d12d8fa890cf6158ce1ed3726554104d74a76432`. We recall an explicit choice to specify the distribution. Fix a block with one extra left label $x$ and two extra right labels $y,z$, besides the ordinary labels. Keep all crossings from earlier or to later blocks paid to the later block. At each tested selector independently let $A_i$ be $\star$ with probability one half and a uniform subset of the ordinary left labels otherwise. Take $X$ independent of $A$. At the $h$ ordinary pairs use independent uniform weights on $[1-\delta,1+\delta]$ with $0\lt\delta\lt1$, or uniform lists of $L\ge2$ levels within this interval separated by at least $\delta/L$. Other weights are fixed positive here. A common rescaling of the weights and losses is harmless.

* For $A_i\ne\star$ use the ordered blocks $`A_i\cup\{y\}`$, the ordinary right singletons, then the other left labels including $x$ together with $z$. Split the edges within each end block strictly. A fixed small amount to one end suffices. On crossings pay the later block.
* For $\star$ prefer the left endpoint except at edges to $z$, where the right is preferred. Give the other end a strictly positive fixed amount, with their total smaller than half the least possible edge weight, and below $(1-\delta)/2$. In particular all internal edges are split strictly.

Write $R$ for the ordinary right set and $`L_{i,S,j}`$ for the loss on preceding blocks followed by $`S\cup\{y\}\cup(R\setminus\{j\})`$, for ordinary left subsets $S$ and $j\in R$. At $A_i\ne\star$ all the losses for $S=A_i$ vanish. At $\star$ the preferred assignment has crossings paid inside precisely for edges from $S$ to $j$. Consequently
```math
   0\le L_{i,S,j}/p=\bigg(\sum_{a\in S} X_{aj}+c_{i,S,j}\bigg)/p\le2   \qquad (8)
```
there, where the correction is independent of $X$. The same estimates work without guards on repeated whole assignments, taking $\star$ to pay all edges left and the other choices to put $A_i$ before all right labels. In that experiment two sampled symbols can give the same price. This only constrains the representation further.

## Joint cost

For any representation (3) with $r\ge1$ features, define for the chosen label $\Gamma$ the whole binary array
```math
 B_\ell(i,S)={\bf1}\{\max_j G_{\Gamma,\ell}(L_{i,S,j})\gt0\}.
```
Put
```math
 H=\mathcal H(\Gamma\mid A),\qquad\space
 R_0=r+\sum_{\ell=1}^r \mathcal I(A;B_\ell\mid X),\qquad\space
 K=\ln(2^{20}rpL/\delta).
```
We use deterministic labels. Consequently the mutual informations are just conditional entropies of the arrays. Extra distinctions in the labels can be discarded, for example by labeling only with the actual joint dictionary on the tested queries. A weak order with an explicit zero reference, even only on the maxima over $j$, determines the array. Using its conditional entropy instead only increases $R_0$.

**Author bound.** There are absolute positive constants $c,C$ such that on **every** such product of finite lists
```math
 R_0\ge \frac{c\,\delta^2 t h}{K^3}
      \left(e^{-2H/h}-e^{-t/18}-C/L^2\right).                         \qquad (9)
```
This holds even for arbitrary nonnegative features without a physical lift. On the continuous uniform box it holds for **every** choice of the auxiliary integer $L\ge2$, with $H,R_0$ measured under the continuous law. Only the finite labels need to be measurable there. Finite tests need no regularity whatsoever.

For example let $t,p,q$ be proportional to $s$, $r$ polynomial in $s$, and $\delta$ constant or inverse polynomial. Take $L=\lceil s^2\rceil$, or use the continuous box. Then
```math
        \boxed{\displaystyle R_0\,e^{2H/h}
            \ \ge\ c'\delta^2 t h/\log^3 s .}                        \qquad (10)
```
Indeed the additive errors times the prefactor in (9) tend to zero, while $R_0\ge1$. This is one inequality on the **two choices made together**, rather than an upper bound on the number of available patches. At fixed contrast a simultaneous choice with $R_0=O(s^2\log s)$ must use $H\ge h(\frac12\ln s-O(\ln\ln s))$. Conversely $H=O(h)$ forces $R_0=\Omega(s^3/\log^3 s)$. Taking infima is legitimate for the product, or over designs satisfying a constraint on one cost. Multiplying two separate infima would be invalid.

## A cell calculation retaining all column scales

Fix $A$ and a nonempty label cell $E$ among the $L^h$ equally likely matrices. Set $`a_E=\ln(L^h/|E|)/h`$. Let probabilities in this section be uniform on the cell. Say a feature is active if positive somewhere on it. For each $\star$ selector $i$ we claim
```math
 \sum_{\ell\ \mathrm{active}}\Pr_S[B_\ell(i,S)=1]
     \ge c_1\frac{\delta^2 h}{K^3}\left(e^{-2a_E}-C/L^2\right) .       \qquad (11)
```
The subset is uniform. This refines [the parent's estimate (36)](../continuous-walls/levels.md), which selects one scale and a common number of good positions. Here the different scales have to coexist on the same physical feature.

Index the positions by columns then rows, with $Z_u$ the increasing level index and $`d_u=\ln L-\mathcal H(Z_u\mid\text{past})`$. The chain rule gives $\sum_u d_u=h a_E$. Use a median of the index conditional on its past. The vector $\xi$ takes values $-1$ below the median and $1$ above it, with the value on the median chosen to make conditional mean zero. The conditional median calculation [leading to (34)](../continuous-walls/levels.md) gives
```math
  \mathbb E[\xi_u X_u]\ge \frac{\delta}{4\mathrm e}e^{-d_u}
      \quad\text{when } d_u\le\ln L-1,\qquad\space
  \mathbb E[\xi_u X_v]=0\quad(v\text{ earlier than }u).               \qquad (12)
```
For the first estimate the distance in indices from the median contributes at least $\delta/L$ per level after centering. Adding uniform noise on a unit interval to an integer law of mean absolute deviation $s'$ about its median gives the original entropy as differential entropy. Comparing with a Laplace density of scale $s'+1/4$ there gives the upper bound $\ln(2\mathrm e(s'+1/4))$ on that entropy. Average over the past and apply concavity to obtain (12).

Normalize active features $f_\ell$ to maximum one in the cell, rescaling coefficients inversely. Write $m_\ell=\mathbb E f_\ell$ and $v_\ell=\mathbb E[f_\ell\xi]/m_\ell$. Each coefficient for (8) after division by $p$ is at most two by positivity and evaluation at a maximum. The sum of the coefficients times the means is at most two. Also $`\|v_\ell\|^2\le2\ln(1/m_\ell)`$ by [the exponential tilt (23)](../dense-mixtures/contrast.md). Indeed every unit projection of $\xi$ has exponential moment at parameter $u$ at most $\exp(u^2/2)$ by backwards conditioning on centered variables of range length two. Apply Jensen after tilting by $f_\ell/m_\ell$.

Fix a column $j$. Order its deficits as $`d_{(1)}\le\cdots\le d_{(p)}`$, and choose $k$ maximizing
```math
             (k/p)^3 e^{-2d_{(k)}} .
```
This maximum is at least $`\mathrm e^{-3}\exp(-2\bar d_j)`$ where $\bar d_j$ is the column mean, by the geometric mean over ranks and $p!\ge(p/\mathrm e)^p$. If $`d_{(k)}\gt\ln L-1`$ the maximum is at most $\mathrm e^2/L^2$. Skip this column. Otherwise keep its best $k$ positions $U_j$ in their **original** order and set
```math
           \gamma_j=(k/p)\,\delta e^{-d_{(k)}}/(4\mathrm e).
```
Conditional on the bits of $S$ outside $U_j$, correlating (8) with $\xi$ on the selected positions gives a fixed shift plus $\gamma_j/k$ times an upper triangular matrix of diagonal at least one applied to the $k$ remaining bits. This uses (12). We use the following precise consequence of [the recovery count (35)](../continuous-walls/levels.md).

* Call a row heavy if $`m_\ell\ge e^{-K}`$. Call it informative here if also $`\|v_\ell|_{U_j}\|\ge\gamma_j/(65536\sqrt K)`$, using the indicated positions in column $j$. The expected number of contributing informative rows at a uniform $S$ is at least $c_2 k/K$.
* To check the parameters, $K\ge\ln(4096rk/\gamma_j)$. Discarding light rows costs at most $`2r e^{-K}\sqrt k`$ in norm. For $k_0=\lfloor k/(256K)\rfloor$, if at most $k_0$ informative rows contribute, round their masses down to multiples of $`\gamma_j/(4096k^2\sqrt{2K})`$. Approximate twice the remaining convex combination, including zero, by twice a mean of $k_0$ samples. The expected squared error is at most $4\gamma_j^2/(65536^2 K k_0)$ for $k_0\ge1$, and taking zero works for $k_0=0$ since $k\lt256K$. The total norm error is below $\gamma_j/(64\sqrt k)$. There are at most $`e^{6K k_0}`$ possible rounded lists and samples, by the alphabet bounds in that recovery count. Subtract the shift and give the at most $k/256$ positions with error at least $\gamma_j/(4k)$ and their bits. This costs at most $`2^{k/8}`$ choices by $`\sum_{j'\le k/256}\binom{k}{j'}2^{j'}\le256^{k/256}(1+2/256)^k`$. The other bits follow in reverse order. Hence at most $`2^{k/2}`$ of the $2^k$ subsets have such a short list. The same estimate suffices when $k=1$.

For a fixed $S$ charge a contributing informative row **the squared norm on the selected coordinates**. Across columns the charged positions are disjoint, so a row is charged at most $2K$ times its bit $B_\ell(i,S)$. On the other side the expected charge for the column is at least $c_3 k\gamma_j^2/K^2$. The choice of $k$ gives
```math
 \sum_{j\ \mathrm{retained}} k_j\gamma_j^2
 \ge c_4 p\delta^2\left(\sum_j e^{-2\bar d_j}-C q/L^2\right)
 \ge c_4 h\delta^2\left(e^{-2a_E}-C/L^2\right),
```
writing $k_j$ for the chosen $k$. This proves (11), with no assumption that deficit is evenly spread among columns or cells.

## Combining the cells

For each sampled pair replace the array by zero on a feature that is inactive throughout its cell, retaining it otherwise. Denote the resulting array by $B'_\ell$. At every nonstar selector its entry at $S=A_i$ vanishes, by (3) on the whole cell. For any fixed array $B$, put $u(B)=\sum_i\Pr_S[B(i,S)=1]$. Under the prior on $A$ these required zeros have probability at most $`e^{-u(B)/2}`$ by independence. This prior is unchanged given the weights. Conditioning also on $B'_\ell=B$ therefore incurs relative entropy at least $u(B)/2$ from the prior, by comparison with the prior conditioned on the required event. Averaging gives
```math
     \mathbb E u(B'_\ell)/2
       \le\mathcal I(A;B'_\ell\mid X)
       \le\mathcal I(A;B_\ell\mid X)+\ln 2 .
```
Only the activity bit was added. This is the information argument of [the parent (29)](../continuous-walls/patches.md).

The number of stars falls below $t/3$ with probability at most $`e^{-t/18}`$ by the centered exponential moment bound for independent fair bits. On all other tuples sum (11) over at least $t/3$ selectors, using nonnegativity if the bound is negative. The cell containing a sampled point satisfies $\mathbb E a_E=H/h$ by its conditional probability. Jensen gives $`\mathbb E e^{-2a_E}\ge e^{-2H/h}`$, and dropping the exceptional tuples loses at most $`e^{-t/18}`$. Summing the upper information estimates proves (9).

Finally, at continuous uniform weights, condition on the vector of fractional offsets within $L$ equal subintervals of every coordinate. With the offsets disclosed, the grid estimate applies exactly. Its left side averages to $R_0$ because the offsets are functions of $X$. Its conditional label entropies average to at most $H$. Apply Jensen once more. No integration of the multiplier functions or of their activity masks is required.

## Interpretation

For $H=0$ the labels can depend on the tuple alone. For zero conditional support information the patterns can depend on the weights alone. Neither assumption is required by (9). The uniform binary sign version at very small $H$ can also use the stronger finite-alphabet alternative [in (29)](../continuous-walls/patches.md), since the error term in (9) need not be small at $L=2$. For tiny contrast the numerical lower bound incurs the stated quadratic loss. The [tree scheme](trees.md) needs no contrast assumption.
