# A guard may read all but a fixed fraction of the inputs

**Universal comparison.** Fix *any* $`0\lt\delta\lt1`$. The [middle-layer assertion](middle.md) is equivalent to the following guarantee. Use [the source and cost conventions](universal.md#decision).

> For one fixed $`a\gt1`$ and integer $`k\ge0`$, at every sufficiently large $N$, each increasing all-essential target of size at most $`N^a`$ with at most $L-k$ NOTs has an external one-NOT law of polynomial mean size and pointwise signed advantage at least $`\lambda\log_2 N/N`$, with a common $`\lambda\gt0`$. In every draw the **Boolean input to the NOT** has deterministic decision-tree depth at most $`(1-\delta)N`$.

The tree measures adaptive queries to input coordinates, with no requirement to realize it as a formula in the circuit. The circuit cost remains charged, and the guard can have many more relevant variables than its tree depth. Take guard zero for a positive draw. There is **no read restriction on the two frozen branches**. Equivalence persists if the depth condition is replaced by dependence on at most $`(1-\delta)N`$ distinct bits per guard, or if all ordinary sources of one fixed degree above one are tested. The hypothesis cannot restrict the guard to an uncharged oracle.

**Comparison and prediction.** The [supervisor's fifth-hour result](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md) uses paired controls and cyclic shifts to average a bounded mean number of complementary literals. I had already recorded the [mean-guard test](middle.md) and its adverse example before seeing that result. After seeing the shifts I predicted a statement for an unrestricted data guard observing only some controls. Here the amount of control access can approach the full input count by **any fixed fraction**. The construction goes straight to a positive band on a different length. It does not convert prescribed laws into literal-only laws on the same bit.

## From the middle to the guards

Use [the sliding votes](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md#from-bands-to-votes). For any fixed $`C\gt0`$ and $`d=\lfloor C\log_2 N\rfloor`$, padding gives one positive circuit per interval of $d$ weights, clipped outside. Take endpoints $`0\le i\lt N+d`$ and intervals $[i-d+1,i]$, intersected with the possible weights. On weight $w$ exactly $w$ votes are above their own interval and $d$ votes equal the answer. Add the $N$ individual negative literals. The $2N+d$ votes have $N+df(x)$ ones. This proves the guarantee, even with one data variable per guard, at any fixed requested coefficient by increasing $C$. The converse below uses one fixed coefficient only.

## A small family of routing circuits

Take $m$ a multiple of four and $n=4m$. Pad the desired increasing linear-size bit on $m$ variables to a bit $f$ on $n$ variables by ignoring the rest. Choose fixed integers

```math
C\ge\max(64/\delta,2^{k+2}),\qquad
d\text{ even},\quad \log_2(d+1)\le\delta d/8.
```

Use $`u=d\lfloor Cn/d\rfloor`$ control bits in blocks of length $d$. Call a word valid if each block has weight $d/2$. Write $V$ for the set of valid words. Since the central binomial coefficient is at least $`2^d/(d+1)`$,

```math
|V|\ge 2^{(1-\delta/8)u}.
```

Use length $N=(1+C)n+2$ with up to $16(1+C)-1$ further spare bits allowed. Thus $`N=n+u+O_{\delta,k}(1)`$ for fixed choices. These lengths with the spare options cover every sufficiently large integer.

**Routing claim.** There are permutations $`\pi_s`$ of the $n$ positions, indexed by $`s\in V`$, with the following property. For every restriction $R$ of the control bits by fixed coordinates, put $`B=V\cap R`$. For any $B$ of size at least $`2^{8n}`$ and any two binary words $x,y$ of length $n$,

```math
\left|\Pr_{s\text{ uniform on }B}[\pi_s x=y]-\mu_x(y)\right|\le2^{-2n}. \qquad (12)
```

Here $`\mu_x`$ differs from the uniform law on the weight layer of $x$ by at most $`n^{-5}`$ in total variation. A positive circuit on data and controls applies the **inverse** permutation on every valid control word. For every fixed $`\epsilon\gt0`$ its size is $`O_{\epsilon,\delta,k}(n^{1+\epsilon})`$. A nonuniform choice of the routing circuit suffices. It is made before choosing the receiving law. A construction follows below.

## The single routed target

On data $y$ and valid controls $s$ take $`f(\pi_s^{-1}y)`$. On every control word use the output of the same positive routing gates followed by $f$, so this defines a total increasing function. Make all $N$ inputs essential by [the same guard as in the copy transfer](universal.md#transferring-the-advantage-directly). OR the answer with the AND of a fresh bit and the OR of all other bits. At least one spare bit is available besides this guard. When all data and controls are zero, routing only switches, combines or masks data and gives the zero word. Take $f$ nonconstant, so it vanishes there.

The bit fits the promised source. To invert all $n$ routed signals with $`\lceil\log_2(n+1)\rceil`$ NOTs, [sort](https://doi.org/10.1145/1468075.1468121) the signals and bisect the weight using its positive cuts. The exact weight flags give complements of the sorted wires by prefix ORs. Reverse the comparator network. For a comparator on $x,y$ with $`\min(x,y)=l`$, $`\max(x,y)=h`$, recover $`\neg x=\neg h\lor(y\land\neg l)`$ and symmetrically $`\neg y`$. This is simultaneous inversion as in [Fischer](https://doi.org/10.1007/3-540-07407-4_9). Padding by fixed zeros for sorting is harmless. Propagate both signs through the original circuit. The extra size is $`O(n\log^2(2n)+N)`$. Our choice of $C$ ensures $`\lceil\log_2(n+1)\rceil\le L-k`$. Choose $`0\lt\epsilon\lt a-1`$ in the routing claim. All charges together then fit $`N^a`$ eventually.

## Why the guard cannot follow the routing

Apply the hypothesized law **once** to this whole target. Draw a valid $s$ uniformly, independently of the circuit. Fix the essentiality guard and spares low, set the control constants to $s$, and feed $`y=\pi_s x`$ to the data positions by free wires. This new external law retains the signed advantage $`\gamma=\lambda\log_2 N/N`$ for $f(x)$ and polynomial mean size. For a fixed draw let $g(y,s)$ denote its guard with the spare constants fixed.

Fix $y$ first. The guard as a function of $s$ has a decision tree with at most $`2^{(1-\delta)N}`$ leaves. The valid controls in each leaf form one of the sets $B$ in (12). The total conditional mass, under uniform valid controls for this fixed $y$, of leaves smaller than $`2^{8n}`$ is at most

```math
2^{(1-\delta)N+8n-(1-\delta/8)u}
\ \le\ 2^{-3n}. \qquad (13)
```

Indeed the exponent is at most $`9n-7\delta u/8+O_{\delta,k}(1)`$ and $u=Cn-O(d)$. The tree can be different for **every** draw and every $y$.

For each large accepting leaf of this tree multiply (12) by $`|B|/|V|`$ and sum. Charge all small accepting leaves by (13). This gives

```math
\left|
\Pr_s[\pi_s x=y,\ g(y,s)=1]
-\mu_x(y)\Pr_s[g(y,s)=1]
\right|\le 2^{-2n}+2^{-3n}.
```

Sum over all $`2^n`$ choices of $y$, replace $`\mu_x`$ by the uniform layer law, then average over draws. The new mean guard at $x$ is within

```math
2^{-n}+2^{-2n}+n^{-5}
```

of a number depending only on the weight of $x$. In the comparison term the control word is independent of the uniformly chosen data word. In the original term these words were coupled. Conditioning only on a fixed set of guard probes without accounting for the data-dependent leaf would not justify the replacement.

The bound is $`o(\gamma)`$ since $`N=\Theta_{\delta,k}(n)`$. The layer spread of the new mean guard is at most $`\gamma/2`$ eventually. By [(8) and comparison extraction](middle.md#extracting-one-positive-comparison), a positive circuit of polynomial size agrees throughout some span of $`\Omega_{\lambda,\delta,k}(\log n)`$ central weights. To transfer a span starting at $j$ back to the original $m$ bits, fix $j-m/2$ padding bits high and the others low. This is feasible since $`3n/8\le j\le5n/8`$ and $n=4m$. Thus we get the desired middle agreement. For each fixed polynomial mean bound the list cost and the final positive size are polynomial with a common exponent.

In fact one may allow exceptional draws of total probability at most $`\gamma/4`$, with no query restriction on their guards. They increase the within-layer spread by at most $`\gamma/4`$ since guards are bits. One may also assume only that for every fixed $y$ the **accepting** controls are partitioned into at most $`2^{(1-\delta)N}`$ disjoint subcubes intersected with $V$. Neither extension limits the size or structure of the continuation beyond the mean charge.

**Consequence of failure.** If universal logarithmic middle agreement fails, then for each choice of these constants and a fixed degree, at infinitely many lengths some such source forces every successful law within the size bound to put more than $`\gamma/4`$ mass on guards of query depth exceeding $`(1-\delta)N`$, or there is no such law. This follows by applying the construction at failing middle lengths with the output degree fixed first. Eventual domination of all powers on the middle problem would transfer at every large length using the spare options. No unconditional lower bound on the unrestricted laws follows.

## Constructing the permutations

All randomness in the next argument chooses one fixed routing DAG by existence. In the reduction above only the independent draw of $s$ is used for routing.

**Sort independent keys.** Take $`b=\lceil8\log_2 n\rceil`$ and $M=nb$. Sort the positions by their $b$-bit keys, breaking ties by position. With $M$ independent uniform bits, conditional on no tie the permutation is uniform. The chance of any tie is at most $`\binom n2 2^{-b}\le n^{-5}`$. Take $`\mu_x`$ to be the law of this permutation applied to $x$.

**Limited independence across control words.** Fix an integer $`t\gt C+1`$. We will supply uniform $M$-bit strings for all control words with joint independence on any $2t$ distinct words. For a fixed choice of $B,x,y$ as in (12), the centered indicators that $`\pi_s x=y`$ have absolute value at most one. The $2t$-th moment of their sum over $B$ is at most $`c_t|B|^t`$ for a constant $`c_t`$. In the expansion every term with a singleton index vanishes. The rest use at most $t$ distinct indices, with at most $`(2t)^{2t}`$ equality patterns. Hence the probability of deviation of the average by more than $`2^{-2n}`$ is at most

```math
c_t\,2^{4nt}|B|^{-t}\le c_t\,2^{-4nt}.
```

There are at most $`3^u`$ subcubes and $`4^n`$ word pairs. Since $`u\le Cn`$, the union bound is below one eventually. This is why a constant moment order, depending on the fixed omitted fraction, suffices. The permutations need to randomize each binary word to its layer, with no requirement to sample uniformly from all permutations using only $u$ bits.

**A circuit for the random tables.** Work with ordinary binary polynomials over $`\mathbb F_2`$, using the variable $X$. Identify $s$ with its polynomial of degree below $u$. Write $D=(2t-1)(u-1)$. Choose independent polynomials $`A_0,\ldots,A_{2t-1}`$ with independent fair coefficients in positions zero through $D+M-1$. Use the coefficients in positions $`D,\ldots,D+M-1`$ of

```math
\sum_{j=0}^{2t-1} A_j(X)s(X)^j
```

for the keys. To check independence for $`l\le2t`$ distinct control words $`s_i`$, suppose a linear relation uses coefficients $`\lambda_{ib}`$ for output index $`0\le b\lt M`$ on word $i$. Form $`B_i(X)=\sum_b\lambda_{ib}X^{M-1-b}`$. The multiplier of input coefficient $`[X^h]A_j`$ in the relation is

```math
[X^{D+M-1-h}]\sum_{i=1}^l B_i(X)s_i(X)^j .
```

These coefficients cover the entire polynomial of degree at most $M-1+D$. All vanish in a relation. For $`0\le j\lt l`$ the resulting Vandermonde matrix is invertible over the rational function field since the $`s_i`$ are distinct. Thus all $`B_i`$ vanish. The linear map to the $lM$ bits has full row rank, giving the required joint uniformity. No polynomial division is needed in the key circuit.

**Price.** After fixing the $`A_j`$, use constantly many polynomial multiplications of length $`O(n\log n)`$. Here are details to account for the basis. Lift binary coefficients to integers, multiply, and take parity of each coefficient. For an integer product use [fixed-arity Toom multiplication, Theorem 2.5](https://thibautverron.github.io/enseignement/2018-CompAlg2-notes.pdf#page=6). Split each input into $h$ equal coefficient blocks after padding, for a sufficiently large fixed $h$. Regarding the blocks as coefficients of a degree below $h$ polynomial in a second variable, evaluate at $2h-1$ fixed distinct integers, multiply corresponding shorter polynomials recursively, interpolate and reassemble by shifts and additions. Interpolation uses a fixed rational matrix. Clear its denominators and divide exactly by a fixed positive integer. At each descent the absolute input coefficients grow by at most a constant factor depending on $h$, so even at depth $`O(\log n)`$ they have $`O_h(\log n)`$ bits. Products, sums and fixed linear combinations also have this bit length. Integer arithmetic and exact division by a fixed integer therefore cost a power of $`\log n`$ per coefficient using elementary binary circuits. For length $z$ the recurrence is at most $2h-1$ subproblems of length $`\lceil z/h\rceil`$ plus $`O_h(z\,\mathrm{polylog}(n))`$ gates. Choose $`\log_h(2h-1)\lt1+\epsilon/2`$. Including the logarithms and padding still costs $`O(n^{1+\epsilon})`$.

Sort the keys with indices using $`O(n\log^2(2n))`$ binary comparators on $`O(\log n)`$-bit words, retaining the switch directions. Reversing the switches on the data applies the inverse permutation. A comparison network padded to a power of two uses dummy keys with a leading high bit. Pad data in their final positions and discard dummy positions after reversal. On valid control words a missing control literal is computed by testing at least $d/2$ other ones in its block. Compute both signs of every intermediate control by dual gates. Switching the data uses these two positive directions and never complements data. Thus on **all** inputs the router is a positive DAG, and on valid inputs it performs the stated inverse. This finishes (12) with a length linear in the original data count.
