# Permutations from a binary seed

For every $u\ge2$ and seed length $q\ge0$ we give an indexed multiset of $2^q$ permutations of $u$ labels. For any action of the symmetric group on a finite set, restrict its permutation operators to vectors having mean zero on each orbit. The norm of the average operator is at most a computable rational $e_q\le1$, uniformly bounded by

```math
e_q\le 2^{-q/2+O((q+1)^{2/3}\log^{1/3}(q+2))}. \qquad (4)
```

For $q$ at least the number of bits in the initial alphabet, $e_q\lt1$. One seed decodes in time polynomial in $u+q$. All logarithms in this construction have base two.

**Comparison.** The exponent is based on [Jeronimo, Mittal, Roy and Wigderson, v2, Theorem 1.2](https://arxiv.org/pdf/2209.07024v2#page=5) and [Theorem 4.13](https://arxiv.org/pdf/2209.07024v2#page=26), using the wide replacement product introduced by Ta-Shma. See also the [journal version](https://doi.org/10.1137/22M1538739). Their result already gives nearly quadratic degree in the inverse norm for arbitrary expanding groups. Here we only need a bounded initial alphabet. We can afford independent **powered** letters on a short stretch and reuse the storage cyclically, without a separate outer graph. We give the argument to specify a finite bit budget, handle repeated labels and avoid having to infer which sizes occur in an asymptotic degree bound.

## Starting from the prior comparisons

Use [the indexed lists](../logic-path-density/generators.md) at `c19951696a22f903c88b2ed672190cfbea6974ee`. Let $d$ be the actual length of the list $L_u$, $c$ its binary bit length and $A=2^c$. Use the $d$ listed permutations followed by $A-d$ identities. Thus $`d\lt A\le2d`$. The prior proof supplies absolute bounds on $d$ and the following $B$. For every indicator, the sum of orbit minorities is at most $B$ times the sum over the list of the numbers of changed entries. At $`u\lt u_0=(2^{45}-1)^6`$ we can use $B=u^3$ by the word lengths for adjacent sorting in that proof. Above this use $B=2u_0^3$. These inputs include the stated [Kassabov estimates](../logic-path-density/generators.md#source-and-what-is-being-imported).

Let $P$ be the average over the padded list. On the space of zero orbit means we have

```math
\|P\|\le 1-1/J,\qquad J=8dA^2 B^2. \qquad (5)
```

Here is a direct verification. With counting norm, take a nonnegative vector $w$ supported on at most half of each orbit. Integrate the indicator estimate on the level sets of $w^2$ over positive levels. By Cauchy–Schwarz this gives

```math
\|w\|^2\le B\sum_{\sigma\in L_u,z}|w(z)^2-w(\sigma z)^2|
 \le 2B\sqrt d\,\|w\|\left(\sum_{\sigma\in L_u}\|w-U_\sigma w\|^2\right)^{1/2},
```

where $U_\sigma$ acts by permuting coordinates. For a real vector $v$ of zero orbit means, subtract its median on each orbit and split into positive and negative parts. Both meet the support condition. Their squared norms sum to at least $`\|v\|^2`$ because the mean minimizes squared distance to a constant. The two squared differences at any edge sum to at most the original squared difference. Consequently $`\sum_\sigma\|v-U_\sigma v\|^2\ge\|v\|^2/(4dB^2)`$. The complex case follows by real and imaginary parts. Writing $U_i$ for the padded letters,

```math
\|v\|^2-\|Pv\|^2
 =A^{-2}\sum_{i\lt j}\|U_i v-U_j v\|^2
 \ge \frac{\|v\|^2}{4dA^2B^2},
```

by keeping the pairs with one designated identity. Taking square roots gives (5). No symmetry of the list is required.

A first option for $q$ bits is $\lfloor q/c\rfloor$ independent letters. Ignoring stray high bits repeats that whole list equally. Its norm bound is $`e_q^{(0)}=(1-1/J)^{\lfloor q/c\rfloor}`$. This already gives a polynomial rate with a small exponent. We next approach the exponent in [the lower bound](lower.md).

## A short cycle of independent coordinates

Choose $s\ge2$, a power of two $h\ge1$ and a number $n$ of rounds. One coordinate stores $Jh$ independent letters in $m=cJh$ bits. Its operator $F$ is their product with each new factor on the left. Its uniform mean $P^{Jh}$ has norm at most $`\exp(-h)\le2^{-h}`$ by (5).

Begin with $s$ independent uniform coordinates, in a state $y$ of $L=sm$ bits. In each round read coordinates $1,\ldots,s$ in order. Reading coordinate $i$ applies $F(y_i)$ to the running product. After **each** read add an independent small-bias string to the whole state by XOR, using $2h$ seed bits for the update. This consumes $L+2hsn$ bits. The last translation can be ignored after application.

**Translations.** We use [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf), starting at exponent zero. Take two uniform elements $a,b$ of the field of $2^h$ elements and emit the $L$ binary dot products of $b$ with the coordinate vectors of $a^j$, $0\le j\lt L$. A nonempty parity has mean sign zero over $b$ unless the corresponding nonzero binary polynomial vanishes at $a$. Its degree is at most $L-1$. Thus the absolute mean sign is at most $`\lambda=L2^{-h}`$. The parity signs form an orthogonal basis on states, each an eigenvector of the average translation $T$. If $Q$ projects onto uniform states, $`T=Q+R`$ with $`\|R\|\le\lambda`$. We can take the trivial bound one if $\lambda\ge1$.

For explicit field arithmetic start over the binary field with trace-one element 1. From a field of degree $j$ with trace-one element $b_j$, adjoin a root $z$ of $`z^2+z=b_j`$. This is an irreducible quadratic because every $x^2+x$ has absolute trace zero. The conjugates of $z$ add to one, so the absolute trace of $b_j z$ is one by trace composition. Place the old field in the low bits and the coefficient of $z$ in the high bits. The new trace-one element is again the highest basis bit. The recursion uses four half-size multiplications and linear bit operations at each step, polynomial in $h$. It requires no stored irreducible polynomials.

## Norm of one round

On the tensor product of state space and the zero-mean representation let $D_i$ apply $F(y_i)$ conditional on $y$, fixing the state. Lift $T,Q,R$ by the identity on the representation. Each $D_i$ has norm one. One round has operator

```math
W=T D_s\cdots T D_1.
```

If $H$ tensors a vector with the normalized uniform state, the mean product of all emitted letters is $`H^*W^nH`$. Indeed each transition averages a permutation of the state, and the two uniform factors implement the uniform initial choice and summation over the final state. For any $1\le i\lt j\le s$ we have the crucial middle bound

```math
\|Q D_j T D_{j-1}\cdots T D_{i+1} Q\|
     \le 2^{-h(j-i)} .
```

There are $j-i$ reads and only $j-i-1$ translations inside the two projections. Fix their translation masks. Starting from uniform state, the coordinates read are distinct, and each is modified by a fixed shift. The resulting labels are independent uniform even after this conditioning. The average product is precisely the ordered product of their averages. This argument needs no commutation.

Group the expansion of $W$ using $T=Q+R$ by the first and last occurrence of $Q$ in chronological order.

* No occurrence costs at most $\lambda^s$ in norm.
* One occurrence costs at most $\lambda^{s-1}$ at each of $s$ positions.
* For first and last positions $i\lt j$, **sum the interior choices** back to $T$. The middle bound supplies a factor at most $\lambda^{j-i}$. The exterior has $i-1+s-j$ copies of $R$.

The triangle inequality gives

```math
\|W\|\le\lambda^s+\left(s+\binom{s}{2}\right)\lambda^{s-1}
\le \left(1+s+\binom{s}{2}\right)\lambda^{s-1}
```

when $\lambda\lt1$. Therefore $e_q^{(1)}$ can be taken as this last bound to the power $n$, capped at one. There is no independence claim across complete rounds. Submultiplicativity of operator norm handles the reused state.

## Using any bit budget

Put $C=cJ$, an absolutely bounded integer. For $s\ge2$ choose $h(s)$ as the least power of two at least $`s\lceil\log(s+1)\rceil`$. Take the largest $s$ with

```math
(C+2s)sh(s)\le q,\qquad
h=h(s),\qquad n=\left\lfloor \frac{q-Csh}{2hs}\right\rfloor \ge s .
```

If no $s$ fits, use direct powers. Otherwise choose the better of the direct and round bounds, defaulting to direct on a tie. This defines $e_q$. In either case ignore extra high bits, giving equal multiplicities. All decisions use integer or rational arithmetic.

As $q$ tends to infinity the admissible $s$ tends to infinity uniformly in $u$. We have $`h=\Theta(s\log s)`$ and $`q=\Theta(s^3\log s)`$ by maximality, using the budget for $s+1$ as an upper bound. Hence $n=O(s)$, $`\log L=O(\log s)`$ and eventually $\lambda\lt1$. The round estimate gives

```math
\begin{aligned}
\log e_q
 &\le n\left(2\log(s+1)+(s-1)(\log L-h)\right)\\[0pt]
 &\le -nsh+O(ns\log s)\\[0pt]
 &\le -q/2+O(s^2\log s),
\end{aligned}
```

since $0\le q-2nsh\lt(C+2)sh$. This proves (4) with a uniform implicit constant. For a finite instance `schedule` computes the explicit rational bound, without using this constant or real logarithms. The onset of the asymptotic regime can be extremely late.

[amplify.py](amplify.py) computes only the product selected by the seed. A fitting schedule has $L\le q$ and at most $q$ translations. It emits $nsJh=O(q)$ base letters since $J$ is bounded independently of $u$. Their images use [the prior generator implementation](../logic-path-density/generators.py) at the revision above. The time is polynomial in $u+q$, including products of permutations, exact comparisons of the two bounds and generation of the field shifts. The large constants in the proof are fixed integers computed from the published formulas. No orbit listing, spectral computation or advice is needed.

**Checks.** Run `python3 -B walk_checks.py`. [The controls](walk_checks.py) exercise field degrees 1, 2, 4 and 8, 164 nontrivial Walsh bounds, and all 4,096 fixed pairs of translations on three two-bit coordinates. A noncommuting example computes the full two-step matrix on 16 states with signed coordinate swaps, checking the bound $1/16$ by its absolute row and column sums. A separate two-round exhaustion checks the order of seed bits and exhibits dependence across rounds. A synthetic starting gap tests schedule selection with $q=8192$. These are checks of the ingredients. The actual small path instances use direct powers or exact blocks.
