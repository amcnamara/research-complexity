# Private message length at a fixed blank count

**COINS · i20-coins-shell · seat 2 · 20 December 2026.** This changes the mask law in the [fixed-error problem](i20-coins-remainder.md) at `940260863`. The new converse below uses adjacent subset sizes, a finite version of the [private entropy certificate](i20-coins-private-sharp.md) at `2cb7811c8`, and a loss in entropy from the count of nonmatches inside the extension.

## Results

Alice knows the entire input word $`x\in[4]^n`$. Bob alone knows a uniformly random subset of $`m=n-k`$ revealed sites and their input letters, with all other sites blank. The mask is independent of the input and coins. One fixed-length message, independent private coins, no shared seed. Average the report over the mask and coins, then take worst-input TV to the uniform law on words differing everywhere from $x$. Fix $`0\lt\epsilon\lt1`$. Let $`k=2n/3+O(\sqrt n)`$, $`d=\log_2(4/3)`$, $`\ell=\log_2 3`$ and put

```math
D=n\ell-\log_2\binom nm-m,\qquad S=kd+D=(2+d)k-n+\tfrac12\log_2 n+O(1).
```

Indeed for $`p_k=\binom nk 2^k/3^n`$ one has $`D=2k-n-\log_2 p_k`$ exactly. The fixed-error private minimum satisfies

```math
S-O((\log n)^3)\le B_{\min}\le S+O(1).
```

The lower bound improves to $`S-O(1)`$ for first-hit tables and for bounded lists of matching words as below. A different sufficient condition for the **full shell correction** is that a retained sublaw of constant mass preserves uniform masks given input and message, with disjoint conditional supports on blanks. This allows spread over arbitrary numbers of words. We give a quantitative version allowing leakage. The unrestricted logarithmic correction remains open. Fixed marginal accuracy alone does not give the two conditional hypotheses.

## Fixed-count construction and unrestricted comparison

In the [first-hit construction](i20-coins-critical.md#joint-retention-for-achievability) use $`2^{\lceil kd\rceil+c}`$ labels and $`N=2^{\lceil D\rceil+c}`$ independent tables with a privately sampled uniform table index sent in full. A fixed positive integer $c$ will suffice. Bob reports the reconstructed word on blanks and one of the two other valid letters uniformly on each reveal. Wrong reconstruction has probability at most $`2^{-c}`$ averaged over random tables for each input, by the finite first-hit count. For the ideal first word $U$, any compatible report has exactly $k$ matches. The matches specify the mask, so the ideal conditional report density relative to target equals $`2^D`$ on that shell and zero elsewhere. At every valid report the random-table mean density is one by uniformity of $U$ over valid words. The second moment is $`2^D`$.

Averaging $N$ tables, the expected TV is thus at most $`2^{-c}+2^{-c/2}/2`$ by coupling and Cauchy–Schwarz. Take $c$ to make this less than $`\epsilon/2`$. Changing a table changes TV by at most $`1/N`$. Bounded differences and a union bound over $`4^n`$ inputs fix a successful list since $N$ grows exponentially. The only message fields are label and index.

Use uniform input for the converse. A lift of the common input-report mass is dominated on the full record by the protocol and on the pair by the target with uniform input. Let $`\beta`$ denote its mass. In the [two domination count](i20-coins-remainder.md#counting-reports-on-each-blank-count), the actual probability of this blank count is now one, but a single matching shell still has target probability $`2^{-D}`$. Thus for message length $B$,

```math
\beta^2\le 2^{-D}2^{B-dk}=2^{B-S}
```

if every valid report has exactly $k$ matches with a specified valid word given the input and message. This applies to first-hit tables because a wrong candidate necessarily collides on a blank. More generally allow bounded lists and at least $`k-O(1)`$ matches with one listed word. The target probability increases by at most a constant factor by the geometric shell ratios. This proves the claimed bounded loss for that class.

For arbitrary decoders, multiply the lifted common mass by $`p_k`$ and use the same protocol under i.i.d. masks with blank probability $`2/3`$. Bob can give any report on other counts. Full domination under this new law and pair domination by the ideal law both hold. Now [inequality (7)](i20-coins-remainder.md#applying-the-bound-and-measuring-the-loss) has mass $`p_k\beta`$, with $`\beta\ge1-\epsilon`$. It gives $`B\ge(2+d)k-n-O((\log n)^3)`$. This is only the coarse lower estimate stated above.

## When the retained mask stays uniform

The following converse works directly on the shell. Use any law of input $X$, message $J$, mask $A$ and report $Z$ with at most $`2^B`$ messages and valid reports almost surely. Assume $A$ uniform over $m$-subsets given $`X,J`$. Let

```math
L_X=2n-H(X),\quad L_Z=n\ell-H(Z\mid X),\quad L=L_X+L_Z,\quad I=I(X;Z\mid J,A,X_A).
```

Define $`f_n(s)=s\log_2(en/s)`$ on $`0\le s\le n`$, with value zero at zero. We prove

```math
\boxed{B\ge S-L-O(1+f_n(\min\{I,n\})).} \qquad (1)
```

The information term may be replaced by $`f_n(C)`$ for the total product collision $C$ defined below. For example, it vanishes under disjoint conditional supports. A normalized submeasure of the lifted common mass of probability $`\beta`$ has $`L\le-\log_2\beta`$ by pair domination, and $`I\le-\log_2\beta`$ by full domination and the original decoder law. For the bounded remainder, a constant mass suffices if the conditional uniformity holds and $`C=O(1/\log n)`$. The law in (1) may otherwise depend on hidden letters arbitrarily.

### Adjacent subset sizes

Put $`a=m/n`$. For $`m\le j\le n-1`$ choose a uniform site $i$ and a uniform $j$-set $T$ of other sites independently of $`X,J`$. Let $P$ be the law of $`X_i`$ given $`J,T,X_T,i`$. For fixed $`X,J,i,T`$, define $V$ by averaging the response at $i$ over uniform $m$-subsets of $T$ as masks. Define $W$ by averaging with $i$ revealed and the remaining $`m-1`$ reveals uniform in $T$. All are laws of single letters. Write

```math
t=(j+1)/n,\quad O=(1-a/t)V+(a/t)W,\quad F=\sum_j(\ell-\mathbb E H(P)),\quad C=\sum_j\mathbb E(P\cdot V).
```

Disjoint supports means $`P\cdot V=0`$ almost surely at every level. Chain the hidden letters in random order after the actual reveals. When there are $j$ previous sites, their set has law $T$ given the current $i$, with the actual mask a uniform $m$-subset. Conditional on their identities, letters and $J$, the actual mask and order are independent of remaining inputs. Thus $`H(X\mid J,A,X_A)=k\ell-F`$. Bounding the revealed letters by $`2m`$ bits gives

```math
B\ge kd+H(J\mid X)+F-L_X . \qquad (2)
```

The same chain for $I$, keeping only the current response and forgetting the mask inside $T$, gives $`C\le I`$. Indeed the conditional input and response never coincide. Divergence to their product is at least minus the log of the product probability of avoiding coincidence, which dominates the product collision in bits.

For each $j$ extend $A$ uniformly to $`T'`$ of size $`j+1`$. Given $`X,J,T'`$ the sites inside have marginal laws $O$ above, with $`T=T'\setminus\{i\}`$. Outside they have law $V$ at the **next** level, where the other set has size $`j+1`$. Write $`E_j`$ for the expected divergence of the conditional report law given $`X,J,T'`$ from the product of its marginals. Then on the active levels $`t\ge2/5`$,

```math
H(Z\mid X,J)\le \log_2\binom nm-\log_2\binom{j+1}m+ (n-j-1)\mathbb E H(V_{j+1})+(j+1)\mathbb E H(O_j)-E_j .
```

The outside term vanishes at the last level. This uses data processing through $A$ and conditional subadditivity with its exact deficit. The binomial difference is $`n(h(a)-t h(a/t))+O(1)`$ by Stirling, uniformly on these levels, with binary entropy $h$.

Use the [weight table](i20-coins-private-weights.txt) as in the [private certificate](i20-coins-private-sharp.md#the-certificate-and-how-it-proves-the-lower-bound), evaluated at $t$ with the prescription from the left. Write its three weights as $`M_j,A_j,B_j`$ and $`\bar M=n^{-1}\sum_j M_j`$. For large $n$, $`\bar M\gt1`$. Weight the last inequality by $`M_j/n`$ and sum. Replacing the outside entropy at level $`j+1`$ by the one at $j$ costs $`O(1)`$ in total by shifting the summation index, since the weights have bounded variation. Define

```math
G_t^a=(1-t)H(V)+tH(O)-t h(a/t)-a,\qquad D_0=n(\ell-h(a)-a).
```

Using $`H(Z\mid X,J)\ge n\ell-L_Z-H(J\mid X)`$ yields

```math
\bar M(D_0-L_Z-H(J\mid X))+\frac1n\sum_j M_j E_j \le\sum_j M_j\mathbb E G_t^a+O(1). \qquad (3)
```

### Finite inclusion spectrum

Fix $`X,J,i`$ and consider an erased response as a vector-valued function of the $m$-subset among $`N=n-1`$ other sites. Orthogonally decompose it on the slice into homogeneous harmonic multilinear polynomials. The representation and orthogonality used here are [Filmus and Mossel, arXiv:1507.02713v5, Theorems 3.6 and 3.10](https://arxiv.org/pdf/1507.02713v5#page=8). These are slice identities, with no degree approximation. For degree $s$, averaging over a uniform $m$-subset of a $j$-set multiplies each monomial on the larger set by $`(m)_s/(j)_s`$, in falling factorials. The squared norm of the polynomial itself at level $j$ is proportional to $`(j)_s(N-j)_s`$, by the same orthogonality theorem applied to the product of squared pair differences. Thus the squared norm after averaging, relative to the initial one, is

```math
\rho_s(j)=\frac{(m)_s(N-j)_s}{(j)_s(N-m)_s}\le \left(\frac{m(N-j)}{j(N-m)}\right)^s .
```

Here $`\rho_0=1`$. The bound follows factor by factor, with zero if $`N-j\lt s`$. This is why a fixed-count thinning still permits the moment test.

Put $`v(V)=1-\|V\|_2^2`$, $`b(W)=\|W\|_2^2-1/2`$, $`\lambda=\ell-1`$, and $`U=\sum_j\mathbb E v(V)`$. The profile $`\mathbb E v(V)`$ is a nonnegative combination of the constant one and $`1-\rho_s`$ for positive degrees. The coefficient of one is the unused squared norm at level $m$. For all sufficiently large $n$ the [strict moment margin](i20-check-private.md) implies, for a constant $`c_0\gt0`$,

```math
\sum_j(2\lambda-A_j)\mathbb E v(V)\ge c_0 U,\qquad \sum_j B_j\mathbb E b(W)\ge-O(1). \qquad (4)
```

Indeed for fixed $s$ the normalized weighted sums for $`1-\rho_s`$ converge to the certificate integrals with $`1-((1-t)/(2t))^s`$. Along degrees diverging to infinity the limiting test is the constant one, by the displayed bound away from $`t=1/3`$ and boundedness in its neighborhood. These two alternatives on subsequences give a uniform positive margin in the normalized sums, and each basis function is bounded by one. For $W$ apply the same spectrum starting from size $`m-1`$. The mean square decreases with $j$, while $`B_j`$ changes sign from positive to negative and sums to $`O(1)`$ by bounded variation and zero integral.

### Local control

Use the original density $`r=1/3`$ in the pointwise slack. In $`G_t^r`$ evaluate the inside mixture with $r$ replacing $a$. Define the entire weighted term as zero on inactive levels, including any $`t\lt r`$. Put

```math
s_0=\ell-H(P)+(A_j-2\lambda)v(V)-M_j G_t^r-B_j b(W),\qquad Y=\sum_j\mathbb E(s_0)_+ .
```

The [small collision argument](i20-coins-exponent.md#stability-of-the-local-inequality) gives $`(s_0)_-\le C_1 f_1(P\cdot V)`$ and the same bound for $`(H(P)-\ell)_+`$. Consequently $`F\ge-O(f_n(C))`$, and the summed mean negative slack is $`O(f_n(C))`$. Call a level active if $`M_j\gt0`$. Select any modal erased letter $y$ and let $`W^*`$ be uniform on the two valid letters other than $y$. On active levels we also have

```math
W(y)+\|W-W^*\|_2^2 \le C_2\big(v(V)+(s_0)_++f_1(P\cdot V)\big). \qquad (5)
```

To verify it, at $`V=e_y`$ and $P$ uniform off $y$ the [strict three-letter test](i20-coins-remainder.md#a-finite-signed-shift-bound-for-arbitrary-decoders) bounds the left side by a constant times the slack. This uses the strict right derivative for $`W(y)`$ and quadratic loss for unequal remaining weights. In a fixed neighborhood of these $`P,V`$, every other input probability is at least $`1/6`$. Thus $`1-V(y)\le6P\cdot V`$. Replacing $V$ by $`e_y`$ costs $`O(f_1(P\cdot V))`$ by entropy continuity, and replacing $P$ by uniform off $y$ increases slack by at most this much. Outside that neighborhood the right parenthesis is bounded below by compactness over the finite closed intervals. Indeed its vanishing forces a point mass $V$, disjoint $P$ and zero slack, hence $P$ uniform on the complement by the same three-letter test. Ties for the mode present no problem.

The change in $`G_t^a`$ from $`G_t^r`$ is bounded on active levels by a constant times

```math
|a-r|\big(\|V-e_y\|_1+\|W-W^*\|_2\big).
```

At the specified profile $`G_t^a=0`$ for all nearby $a$. Near this profile the three inside probabilities stay positive and the derivative in $a$ is Lipschitz in the laws. Elsewhere the derivative is bounded because the mixing weights are bounded away from zero and one, so each coordinate derivative is bounded by a constant times its mixture probability. Zero coordinates contribute zero. Use $`\|V-e_y\|_1\le2v(V)`$, (5) and Cauchy–Schwarz. Since $`n(a-r)^2=O(1)`$, the total weighted difference is at most $`\delta(U+Y)+O_\delta(1+f_n(C))`$ for any fixed $`\delta\gt0`$. Combining (3), (4) and the slack identity gives

```math
\bar M(D_0-L_Z-H(J\mid X))+\frac1n\sum_j M_j E_j+c_3(U+Y) \le F+O(1+f_n(C)) \qquad (6)
```

for some fixed $`c_3\gt0`$.

### The entropy of the count inside the extension

For fixed active $j$ and $`X,J,T'`$, use at each inside site the modal letter from the other $j$ sites. Let $R$ count inside reports different from those modal letters. Let $b$ be the conditional expected number of sites where this difference indicator fails to equal the actual reveal indicator. Since the number of reveals is exactly $m$,

```math
\mathbb E[|R-m|\mid X,J,T']\le b,\qquad b=\sum_{i\in T'}\big((1-a/t)(1-V_i(y_i))+(a/t)W_i(y_i)\big).
```

Under the product of conditional marginals the count is a sum of independent Bernoulli variables. If $`b\le c_4 n`$ for a sufficiently small constant $`c_4\gt0`$, at least a constant fraction of the sites have difference probabilities bounded away from zero and one. This follows by comparing each probability to $`a/t`$, itself bounded away from both endpoints, with total absolute discrepancy at most $b$. Hence each count atom under the product is at most $`C_5/\sqrt n`$. For example, Fourier inversion bounds this maximum by integrating the absolute characteristic function on $`[-\pi,\pi]`$. Each of the indicated factors has squared modulus $`1-4p(1-p)\sin^2(\theta/2)`$, giving a Gaussian integral bound.

Under the true conditional law, $`H(R)\le\log_2(1+b)+O(1)`$, by coding the sign of $`R-m`$ and comparing its magnitude with a geometric distribution of mean $b$. Data processing for divergence to the product thus gives a conditional lower bound $`\tfrac12\log_2 n-\log_2(1+b)-O(1)`$. For larger $b$ this bound holds by nonnegativity. By (5) and $`1-V(y)\le v(V)`$,

```math
\frac1n\sum_j M_j\mathbb E b\le O(U+Y+f_n(C)).
```

Average the count bound and use $`\log_2(1+b)\le\delta b+O_\delta(1)`$ with sufficiently small fixed $`\delta`$. We get

```math
\frac1n\sum_j M_j E_j\ge \frac{\bar M}2\log_2 n-\frac{c_3}2(U+Y)-O(1+f_n(C)).
```

Stirling gives $`D=D_0+\tfrac12\log_2 n+O(1)`$. Thus (6) yields $`\bar M(D-L_Z-H(J\mid X))\le F+O(1+f_n(C))`$. If the parenthesis is nonnegative, use $`\bar M\gt1`$, otherwise use $`F\ge-O(f_n(C))`$. Combining with (2) proves (1).

## Returning to independent masks

For the original i.i.d. model, let $`\beta_k`$ be the mass of any portion of the lifted overlap restricted to count $k$. Normalize this portion and suppose it satisfies the conditional uniformity in (1), with $`f_n(C)=O(1)`$. Pair domination gives $`L\le-\log_2\beta_k`$. The exact coefficient one on $L$ in (1) is important. For total private message budget $B$ we obtain

```math
\beta_k\le O(1)2^{B-S}=O(1)p_k\,2^{B+n-(2+d)k}.
```

This also applies when the shared seed is sent as part of $B$. For budgets within $`O(\sqrt n)`$ of $`n(2d/3+1/3)`$, the contributing central counts above $`(n+B)/(2+d)`$ then cost only $`O(n^{-1/2})`$ in overlap by a geometric sum. Counts above this cutoff by more than a large constant times $`(\log n)^3`$ cost at most $`1/n`$ unconditionally by the [earlier tail bound](i20-coins-remainder.md#applying-the-bound-and-measuring-the-loss). Hence a bounded i.i.d. remainder would follow if the indicated portions cover the central excess counts except for $`O(n^{-1/2})`$ total residual mass. Requiring conditional report TV on each count would change the problem.

**A failure of uniformity.** Take three sites, one reveal, lexicographic candidate order starting with $000$ and one label. For inputs with exactly one zero, the globally first valid word is decoded correctly exactly when that zero is revealed. Otherwise the first word $000$ passes the reveal test but collides on a blank. Positive lifted overlap on those inputs forces a particular reveal, even though every input originally sees a uniform mask. One can put this table on a branch chosen with small fixed probability and send the input on the other branch to obtain arbitrarily small fixed error with the same obstruction conditional on the table message. This example does not imply savings. It rules out applying the subset theorem directly to the normalized lifted law without an additional argument. More generally a tilt can also create conditional dependence on the hidden letters, leaving a positive product collision.

The next missing step is a replacement for the uniform thinning spectrum and the disjoint-support comparison on retained laws at bounded divergence cost. A bound absorbing both changes into $`U+Y`$ with a bounded additive error in (6) would preserve the count correction, provided the count comparison and input chain have the same precision. The unconditional i.i.d. comparison by itself loses the shell term.

## Checks and dependencies

[Lean](i20-coins-shell.lean) checks `FixedShell.factor`, `adjacent` and `charge` with `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-coins-shell.py) checks 480 exact harmonic thinning cases, 528 independent count examples and 81 first-hit mask cases. The finite identities use the slice theorems above. The private certificate has [independent review](i20-check-private.md) at `5855c47fb`. The new entropy argument, its extension to positive collision and the asymptotic bounds are handwritten, with no independent review or priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-coins-shell.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-shell.lean)
```
