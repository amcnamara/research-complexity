# Reserving slack makes a true-set test sufficient

The quantifier over **wrong guesses on positives** in [the direct scheme](branches.md#quantifiers-for-a-sufficient-construction) can be eliminated. We use a finer interval to name candidates, then change the count vector to an actual live vector of the original interval. No raw bit is changed. The method works even when the wrong guess misses many tight groups at once.

## The sufficient hypothesis

Let $`u\to\infty`$, $`2u\le c_C\ell`$ for a sufficiently small fixed $`c_C`$. For each integer $`W\in[u,2u]`$ use exactly the [original prescription](branches.md#live-inputs-and-their-physical-cost) at width $W$, so the weight rank is $`\lfloor|z|/W\rfloor`$ and $`g=CW`$. Choose balanced groups of consecutive ports in vertex order. Thus each group contains at least $`n_i/16-2`$ whole vertices. Use any one valid coloring at this width. Allow the earlier selectors and positive auxiliary wires described there.

Require positive continuations $`Q^W_{\lambda,T}`$ only in the following case on the actual residual $`Z^\dagger`$. Here $`c'`$ is the actual vector at the live color $`\lambda`$, and $`\sigma'=c'-m`$.

```math
\begin{aligned}
 &T=S_{c'},\qquad |T|=\lfloor W/8\rfloor,\qquad
 W/3\le\sum_i\sigma'_i\le 3W/5,\\[0pt]
 &\sigma'_i\ge2\quad(i\in T),\qquad n_i-c'_i\ge n_i/32\quad(\text{all }i).
\end{aligned}                                                     \qquad (11)
```

On this promise require acceptance of all positives and rejection of all negatives with exact exterior signs. An AND of tests at this one pair may serve, with every test accepting the positives and some test rejecting each negative. No requirement at a wrong guess is made, even for positives. The live vector need never be given as advice.

**Implication.** The tests together with $`O_C(P^7)`$ further gates and $`\ell-\log_2 u+O_C(1)`$ NOTs suffice for the full decision. This includes forming their inputs, the branch selection and splicing the two old answers. Thus an $`O(P^{8-\epsilon})`$ size bound per pair suffices within $`P^8`$ at both upper targets, choosing the linear multiplier sufficiently small. When gates are shared, it suffices that their physical union plus the further charge fit. The positive continuations in (11) remain a hypothesis.

## Cover the weights by actual intervals

Call a weight $w$ good for $W$ if its remainder $a$ modulo $W$ lies in $`[W/3,W/2]`$. All but $`O(P/u)`$ weights have a good width. To see this choose $w$ uniformly from zero through $P$, and count the good widths. The mean is $`\Theta(u)`$. For two widths $`W,V`$ put $`D=\gcd(W,V)`$. Over a full common period the residues are independent given the common residue modulo $D$. This follows by counting one representative for each compatible pair. For either width the conditional probability of a good residue differs from its uniform mean by at most $`D/W`$ or $`D/V`$, by counting an interval in each residue class. Thus absolute covariance over the period is at most $`D^2/(WV)`$. Returning to the finite range adds $`O(u^2/P)`$ per pair, by dropping one incomplete period and comparing means. The variance of the count is bounded by

```math
 \frac1{u^2}\sum_{j=1}^{2u} j^2\lfloor 2u/j\rfloor^2+O(u^4/P)
 =O(u),
```

since the squared greatest common divisor is at most the sum of the squares of common divisors. The claimed exception bound follows from Chebyshev.

Scan upward from zero. At a good start $w$ choose one such $W$ and take a block of $`d=\lfloor u/16\rfloor`$ weights, shortened only at the end. A bad start gets a singleton. There are $`O(P/u)`$ blocks. Throughout a good block the original width-$W$ rank is fixed, and the total coarse slack ranges from $a$ through at most $`a+d-1\lt3W/5`$. Use the block index, an increasing function of raw weight, instead of $r$ in the [summed selector](branches.md#count-the-selectors-together). Flags for a chosen width, coarse rank, initial remainder and fine total $`P-w`$ are ORs of block flags. No other width needs to be selected on that block.

On exceptional singletons, omitted counts at the exact raw weight give every input complement. One copy of the [signed affine test](../l3-review-projections/review.md#paying-for-the-two-outputs-together) on the whole graph suffices in $`O(P^3)`$ gates with both rails. Explicitly use one column per enabled star $s$ at vertex $i$,

```math
 b_i e_*+\sum_{e\ni i} e_{e,s_e},\qquad\text{target }e_* ,        \qquad (12)
```

where $`b_i`$ is the fixed singleton charge. Every coherent row sums to the target. Common covering tables supply a functional taking value one on $`e_*`$ and zero on each enabled column. Thus the decision by membership is sound on both closures. These arguments include words at the very bottom and very top of the cube.

## Reassign slack without moving a port

At a good block compute, by the same tables and **same** color weights, also the live vectors $c$ at the finer total $`P-w`$. Write $`\xi=c-m`$. Hence $`0\le\sum_i\xi_i=|z|-w\le d-1`$. Test positively that every physical vertex has at least one star. This holds throughout $U$ and can be required by an outer AND. If it holds, then for **every** such fine vector,

```math
 n_i-c_i\ \ge\ n_i/16-2-d \quad(\text{all }i).
```

This amount exceeds $`n_i/32+2u`$ eventually. The use of whole vertices matters for this particular step. Simple balance of arbitrary port groups would not imply the inequality.

For each guess $T$ of size $`j=\lfloor W/8\rfloor`$ distribute $a$ units as evenly as possible on $T$ in fixed order, obtaining $`\delta`$ supported there with all its positive entries at least two. This is a fixed choice given $`W,a,T`$. Set

```math
 c'=c+\delta,\qquad
 \lambda'=\lambda+\sum_i w_i\delta_i\bmod J,                      \qquad (13)
```

where $`\lambda`$ is the **fine** color and $`w_i`$ are the fixed coloring weights. In (13) the whole sum is reduced modulo $J$. There is enough room by the preceding inequality. The new total is $`P-w+a=P-W\lfloor|z|/W\rfloor`$, so this is a genuine live coarse vector. Uniqueness in that color supplies all its actual group choices. Its slack is $`\xi+\delta`$.

Discard a guess by the positive test $`E_T=\bigvee_{i\notin T}[\xi_i\ge1]`$. A guess survives exactly when the fine support is contained in $T$. At least one survives since $`d-1\lt j`$. **Every** survivor now has $`S_{c'}=T`$ and satisfies (11), even when originally every group was tight. The coarse omitted-count wires outside $T$ give the true signs. This supplies the missing positive guarantee for simultaneous mismatches. It also gives a true-set rejection for each live fine color on negatives. In particular one can take the following expression on the good block

```math
 \bigvee_{\lambda}
 \left(L^{\rm fine}_\lambda\land
 \bigwedge_{|T|=j}
       ( E_T\lor Q^W_{\lambda',T} )\right).                       \qquad (14)
```

Here $`E_T`$ uses the current fine color. All tests are evaluated on the same original word with the coarse tables as inputs. For a positive satisfying the residual, every live term accepts. For a negative satisfying the residual, every live term has a surviving conjunct and every surviving conjunct rejects. Combine with the vertex guard and the selected singleton case, then use the splicing in (6). This proves the implication.

## Physical union and one-width variant

Use one network for each coarse pair, fanning its output to the appropriate slots in (14) for each $a$. Original coarse ranks, liveness, all group indicators and omitted signs are computed only for their own width, gated at the output by the selected width. An unselected computation can have arbitrary values. Even duplicating tables for all $`O(u)`$ widths and for both totals costs $`O_C(P^6)`$ gates. The $`O(u)`$ choices for $a$ and $`O(u)`$ widths times $`J2^{CW}`$ slots with polynomial work in $u$ per slot also fit, for sufficiently small $`c_C`$. Use only $`O(P)`$ flags for the block starts. The same selected component and feature flags supply the earlier work once. There is no multiplied raw circuit cost per start. Thus the stated additive price holds at every sufficiently large order. Other fixed exponents above $`\max(7,\text{supplying degree})`$ work with the corresponding small multiplier. On a subsequence the implication holds there if the indicated range of widths is covered there.

If tests are available only at **one** growing width $u$ per order, a broader true-set promise still gives a saving. Require all nonempty support sizes below $u$ and arbitrary total slack in the original interval, dropping the lower bound two. In each bucket handle remainder zero alone. Split positive remainders into $`[1,1],[2,3],[4,7],\ldots`$ truncated at the top. For a block starting at $`a\ge1`$ of length $`d'\le a`$, use guesses of size $`d'`$ and add $a$ units there, at least one per group. Then (13)–(14) still work with $`\sum_i\xi_i\le d'-1`$. This costs $`O(P\log_2 u/u)`$ ranks and hence at most $`\ell-\log_2 u+\log_2\log_2 u+O_C(1)`$ NOTs at the same degree. The saving still diverges even on a single supplying subsequence. No such logarithmic loss occurs under (11).
