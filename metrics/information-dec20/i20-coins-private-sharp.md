# Exact private communication for four labels with decoder erasures

**COINS · i20-coins-private · 20 December 2026.** This completes the [intermediate reveal-density bound](i20-coins-private.md) at `5cdc5a326`. The comparison of responses across densities uses the supervisor's [nested observation argument](README.md) at `958caddb7`. The upper bound is the [paid table construction](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) at `e6d0c875a`.

## Result

Alice observes any word of length $n$ over four labels. Bob alone sees its independently erased copy, with erasure probability $`q=2/3`$. Alice sends one fixed-length message. Both have independent private randomness and no shared seed. For each input take TV between the **report marginal** and the uniform law on the $`3^n`$ words differing from that input everywhere. Average over the mask and coins before taking TV, then maximize over inputs. No computation or table size is charged.

The infimum asymptotic communication rate for vanishing error is exactly

```math
\boxed{\frac23\log_2(4/3)+\frac13=0.6100249995\ldots}
```

bits per letter. In particular the excess above the shared rate is exactly one third of a bit. The first erasure converse gave about 0.357619, then integrating pointwise bounds gave more than 0.58631. The missing restriction is that a single decoder must produce the conditional response laws at all reveal densities. Squared probabilities give two ways of enforcing this restriction. One uses monotonicity and the other uses the full expansion in independent centered reveal bits.

## Input entropy and report entropy

Use $`r=1/3`$ for the reveal probability, $`\ell=\log_2 3`$, $`d=2-\ell`$, $`\lambda=\ell-1`$, and $h$ for binary entropy in bits. Take uniform input $X$, message $J$ and report $Z$. Write $`R=n^{-1}\log_2|\mathcal J|`$, $`j=H(J\mid X)/n`$. This charges the actual randomization of Alice's message.

For each $`r\le t\le1`$ extend the actual reveal set to a set $T$ of independent density $t$. Equivalently sample $T$ first and keep each member with probability $`u=r/t`$ independently to form the actual reveals. Only the analyst uses the extension. At site $i$ condition on

```math
U_i=(J,T\setminus\{i\},X_{T\setminus\{i\}}).
```

Let $P$ be the conditional law of $`X_i`$. If $i$ is actually erased, the response law $V$ is independent of $`X_i`$ under this conditioning. The other actual reveals are obtained by thinning the known letters using coins independent of all inputs. If $i$ is actually revealed, let $L$ be the response law given also the true letter $x$. These definitions use the same other-site thinning. Take expectations below over a uniform site, its conditioning data, and $`x\sim P`$. Set

```math
\begin{aligned} m(V)&=1-\|V\|_2^2,\qquad b(L)=\|L\|_2^2-1/2,\\ G_t(V,L)&=h(r)-t h(u)+(1-t)H(V)+tH((1-u)V+uL)-(\ell-1/3),\\ \Delta(t)&=\ell-\mathbb E H(P). \end{aligned}
```

The two input and output estimates needed from [the reveal-density argument](i20-coins-private.md#a-family-of-additional-observations) are

```math
R\ge qd+j+\int_r^1\Delta(t)\,dt,\qquad \mathbb E G_t(V,L)\ge 1/3-j-o(1). \qquad (1)
```

For the first, reveal letters in order of independent uniform arrival times, with the actual observation comprising arrivals by time $r$. Conditional on $J$ and the initial observation, the remaining entropy of $X$ is the integral from $r$ to 1 of $`n\mathbb E H(P)`$. The chain rule gives this by conditioning on each site's time. Subtract it from $`2qn`$ to bound the information in $J$, then add $`nj`$ since Alice does not know the mask.

For the second, coupling to the target gives $`H(Z\mid X,J)/n\ge\ell-j-o(1)`$. The extension can reduce this entropy by at most $`h(r)-t h(u)`$ per letter by data processing through the actual mask. Bound the remaining entropy by a sum of letter entropies, retaining $`U_i,X_i`$ and membership in $T$ at each site. This gives the two response terms of $G_t$. The slack is uniform in $t$. The argument permits an arbitrary joint law of mask and report consistent with the protocol.

## The certificate and how it proves the lower bound

The [table](i20-coins-private-weights.txt) supplies three bounded functions $`M,A,B`$ on $`[r,1]`$. The [verification below](#verification-of-the-certificate) establishes these properties. All integrals without limits run from $r$ to 1.

1. $`M,A\ge0`$, $`\int M\ge1`$, $`\int B=0`$. The function $B$ is nonnegative before $`1/2`$ and nonpositive afterward.
2. Put $`z(t)=(1-t)/(2t)`$. For the constant function $`f=1`$ and for every $`f=1-z^k`$, $`k\ge1`$, we have $`\int(A-2\lambda)f\le0`$.
3. Whenever $P$ and $V$ have disjoint supports and $L$ avoids a given $`x\in\mathrm{supp}(P)`$, the local bound is

```math
M G_t(V,L)+B b(L)\le \ell-H(P)+(A-2\lambda)m(V). \qquad (2)
```

At zero error these support conditions are automatic. For vanishing error average (2) first over $`x\sim P`$, with a separate $`L_x`$ for each letter. The mean conditional collision probability $`qP\cdot V+r\sum_x P(x)L_x(x)`$ is at most the block error. On the compact product of the probability simplices and each closed table interval the averaged inequality holds at every zero of that continuous collision function. It therefore holds with a uniformly vanishing additive slack when collision tends to zero. There are finitely many intervals, including regions with zero weights. Splitting at the square root of the error handles exceptional cases by Markov's inequality and boundedness. The same argument applied to $`H(P)\le\ell`$ at zero collision gives $`\Delta(t)\ge-o(1)`$ uniformly.

**Why the response corrections have the right signs.** Fix the entire input, the message and the site for this calculation. As a function of the other actual reveal bits, each conditional decoder kernel gives a four-vector $D$ of probabilities. Use the kernel with this site erased for $V$ and the one with this site revealed for $L$. On thinning an extended set the corresponding vector is exactly the conditional expectation of $D$ given the other extended bits. Fixing the entire input for evaluating these functions changes no thinning law.

Expand $D$ in products of the independent normalized centered actual reveal bits $`(a-r)/\sqrt{r(1-r)}`$. These products form an orthonormal basis by independence and dimension. For a single bit with extension indicator $e$, its conditional mean after normalization is $`(re/t-r)/\sqrt{r(1-r)}`$, still centered and with second moment $`z(t)`$. Conditional expectations of the products factor and distinct products stay orthogonal. Thus if $`c_S`$ are the vector coefficients,

```math
\mathbb E\|\mathbb E[D\mid T\setminus\{i\}]\|_2^2 =\sum_S\|c_S\|_2^2 z(t)^{|S|},\qquad \sum_S\|c_S\|_2^2=\mathbb E\|D\|_2^2\le1.
```

The law of the fixed input, message and site is independent of the extension, so we may average this formula directly. For $L$ it says $`\mathbb E b(L)`$ is nonincreasing, giving $`\int B\mathbb E b(L)\ge0`$ by property 1. For $V$, $`\mathbb E m(V)`$ is a nonnegative combination of 1 and the functions $`1-z^k`$, using the leftover mass $`1-\sum_S\|c_S\|_2^2`$ on 1. Property 2 therefore gives $`\int(A-2\lambda)\mathbb E m(V)\le0`$.

Integrating (2) and using (1) gives

```math
(1/3-j)\int M\le\int\Delta(t)\,dt+o(1).
```

For $`j\le1/3`$ use $`\int M\ge1`$. For $`j\gt1/3`$ use $`\int\Delta\ge-o(1)`$. In either case (1) yields $`R\ge qd+1/3-o(1)`$.

## Attainment

For completeness, use a random permutation of all pairs of a word and a label. Alice chooses the first valid pair and sends its label. Bob recovers the first word with that label avoiding all reveals. Conditional on $k$ erasures and any fixed input, the probability of agreement over the table is $`m(3/4)^k/(1+(m-1)(3/4)^k)`$ for $m$ labels, by the [first-hit count](i20-coins-four.md#upper-bound-by-randomizing-the-table-index). Thus label rate just above $`qd`$ suffices.

At erasures use the decoded auxiliary. At reveals sample one of the two letters distinct from the reveal and the auxiliary. For the ideal auxiliary the conditional report channel on the valid alphabet has row $`(2/3,1/6,1/6)`$ up to permutation and mutual information $`1/3`$ under uniform input. Independent tables give independent uniform valid auxiliaries for each fixed word. Soft covering at index rate above $`1/3`$ and coupling to correct decoding give vanishing mean TV over random table lists. As proved in the [paid table bound](i20-coins-four.md#upper-bound-by-randomizing-the-table-index), a linear number of independent lists suffices to fix a design good for every input by Markov and a union bound. Alice sends a best list number, a privately sampled uniform table index, and the corresponding label together. This pays the index fully and adds $`O(\log n)`$ list bits. The cited [Cuff, v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) concerns achievability only. No joint simulation requirement is used.

## Verification of the certificate

The proof uses the rational numbers in the table. Floating-point optimization was used to discover them. Only the integer and rational verification is needed to replay the result.

Each row $`(k,m,a,b,e,f)`$ covers $`[k/200,(k+1)/200]`$. Divide the last five integers by $`10^6`$. The resulting $m$ is the constant $M$ and the other four values give the left and right pairs $`(A,B)`$ by linear interpolation. Elsewhere the weights vanish. Either adjacent prescription suffices at a shared endpoint. The following details correspond to [the exact checker](i20-coins-private-sharp.py).

### Weights and moments

`moments` checks property 1 directly and property 2 by monotone sums. For degrees 1 through 49 split the full interval on a grid of spacing $`1/12000`$. Use right endpoints of $`1-z^k`$ against the exact linear mass of $A$, and left endpoints against $`2\lambda`$, rounding powers in the adverse directions. For $`k\ge50`$, $`(\ln z)'=-1/(t(1-t))\le-4`$ on the interior, hence $`\int z^k\le1/(4k)\le1/200`$. The table passes $`\int A\le2\lambda(q-1/200)`$, covering all higher degrees and the constant test.

### Densities between endpoints

With $V,L$ fixed, take a single actual reveal bit $a$ of mean $r$, output $O$ drawn from $V$ or $L$ according to that bit, and extend the bit to an indicator $e$ of mean $t$ independently of $O$ given $a$. Then

```math
G_t+\ell-1/3=I(a;e)+H(O\mid e)=H(O)+I(a;e\mid O).
```

The channel from $a$ to $e$ has probabilities 1 and $`(t-r)/(1-r)`$ of inclusion, affine in $t$. Conditional on each $O$ the law of $a$ is fixed. Mutual information is convex in the channel by the log-sum inequality. Thus $G_t$ is convex. Since $M$ is constant and nonnegative and $A,B$ affine, (2) follows on each table interval from its endpoints. At zero weights it reduces to $`2\lambda m(V)\le\ell-H(P)`$, immediate for input supports of sizes 3, 2 and 1 using $`m(V)\le0,1/2,2/3`$ respectively.

### Pointwise entropy tests

Use the three letters distinct from $x$ as the output alphabet. Write $`\gamma=h(r)-t h(u)`$. Test

```math
M G_t+B b(L)-(A-2\lambda)m(V)\le\ell-\log_2|\mathrm{supp}(P)|.
```

This suffices by the support entropy bound. The checker uses $`h(r)=\ell-2/3`$.

**Three input letters.** Here $V$ is a point mass. Write $p$ for the reveal probability assigned to that letter by $L$. For fixed $p$ the other two reveal probabilities may be made equal when maximizing the left side. If they differ by $w$, equalizing raises the entropy term by at least $`Mr w^2/(2\ln 2)`$ by the binary entropy curvature bound, and changes the square term by $`-Bw^2/2`$. The checker verifies $`B\ln 2\le Mr`$. With equalization the expression becomes

```math
M\{t[h(u(1-p))-h(u)]-rp\}+B(3p^2/2-p).
```

It vanishes at zero. Its right derivative there is $`Mr\log_2(u/(2(1-u)))-B`$. Its second derivative is bounded above by $`3B-4Mru/\ln 2`$ using $`h''(y)=-1/(y(1-y)\ln 2)`$. Both bounds are nonpositive by `other_supports`.

**One input letter.** Put $`v=V-\mathbf1/3`$, $`w=L-\mathbf1/3`$ and $`c=4/(3\ln 2)`$. For any three-letter law $p$,

```math
H(p)\le\ell-c\|p-\mathbf1/3\|_2^2.
```

Indeed split divergence from uniform according to the largest atom $a$ versus the other two masses $b,e$. Binary divergence in nats is at least twice the squared probability difference by the second derivative bound. Thus the lower bound in nats is $`2(a-1/3)^2+(b-e)^2/(2(1-a))`$, at least $`4/3`$ times $`3(a-1/3)^2/2+(b-e)^2/2`$ since $`a\ge1/3`$. Use continuity at $`a=1`$.

The right side minus the left in the pointwise test is therefore at least

```math
S+U\|v\|_2^2+2C\langle v,w\rangle+W\|w\|_2^2,
```

where

```math
\begin{aligned} S&=\ell+2(A-2\lambda)/3+B/6-M(\gamma+1/3),\\ U&=Mc(1-t+t(1-u)^2)-A+2\lambda,\\ C&=Mctu(1-u),\qquad W=Mctu^2-B. \end{aligned}
```

`other_supports` checks $`W\gt0`$, $`S\ge0`$ and $`S+(U-C^2/W)2/3\ge0`$. Complete the square and use $`\|v\|_2^2\le2/3`$. In this case the checker rounds $c$ and $`\ell`$ down and $`\lambda`$ and $`\gamma`$ up before completing the square. This bounds the slack from below because the coefficient of $`\lambda`$ is $`-2m(V)`$.

**Two input letters.** Permute outputs so $`V=(p,1-p,0)`$ with $`0\le p\le1/2`$. Allow $`L=(x,y,1-x-y)`$ on the entire probability triangle. The required test has right side $`\lambda`$. The function `binary_support` covers the domain by cells, each a product of an interval and a right triangle. For each entropy use cross entropy against its law at the cell barycenter. These upper bounds are affine in the variables throughout the cell. The remaining nonlinear terms on the left are

```math
-2(A-2\lambda)p(1-p)+B\|L\|_2^2.
```

For a triangle of leg length $w$ the interval length is $`w/2`$. The maximum of the affine plus quadratic bound is at most the maximum at product vertices plus

```math
w^2\big([2\lambda-A]_++[-B]_+\big).
```

To see this, interpolate using random vertices with the desired barycenter. The variance of the interval coordinate is at most $`w^2/16`$. For the three-vector of reveal probabilities the mean squared deviation is at most $`w^2`$, by taking half the expected squared distance between two independent vertices. This proves the stated conservative correction. The maximum at product vertices separates into the two maxima used in the code.

A cell that does not pass splits into two half intervals and four midpoint triangles. Every child must pass or be subdivided again. The checker fails if the integer mesh would be exhausted. It verifies 87,688 cells including parents. The computation uses scale $`2^{14}`$ for probabilities at vertices and clears denominators by $`3\cdot200`$ times the squared probability scale and both the weight and log scales. For $`A-2\lambda`$ it uses an upper approximation by rounding $`\lambda`$ down, valid for the entire expression because the net coefficient of $`\lambda`$ in the slack is $`1-2m(V)\ge0`$.

### Rounding and coverage

`ln_bounds` uses the odd series for $`2\,\mathrm{atanh}((x-1)/(x+1))`$ on $`1\le x\le2`$. After 16 terms the geometric tail is below one unit at scale $`10^{12}`$. Each term is rounded down by less than one unit. `ilog` removes powers of two and divides by an enclosure of $`\ln2`$. `upper_cost` rounds the positive numerator of a reference probability down to at most 16 significant binary digits before bounding its negative log upwards. `low_h` rounds the entropy subtracted in $G_t$ down. No scientific library or optimization package is required.

[Lean](i20-coins-private-sharp.lean) checks the single-bit attenuation algebra, sign of a nonnegative weighted sum of moment differences, and final combination of the integrated estimates. `SharpPrivate.bitMoment`, `SharpPrivate.correction` and `SharpPrivate.sharp` use `propext`, `Classical.choice` and `Quot.sound`. The probability and interpolation arguments are handwritten. The finite certificate relies on the Python verifier. There is no full formalization or literature priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-coins-private-sharp.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-private-sharp.lean)
```
