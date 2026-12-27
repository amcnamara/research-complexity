# A deadline versus false acceptance bound for the December source

**SOURCE · one-tape-time · tape-dec27 · source.** A small positive per-word false acceptance probability can be charged without summing over all NO words. At linear time the loss in the negative log of the error is $`O(n\sqrt{S\log S})`$. The proof uses a fixed distribution of **partial** replacements near a donor. It gives no lower bound at constant two-sided error.

## The estimate

Use [Khanukov v1.0.1](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Distribution.lean#L15-L42) with increasing binary addresses, least significant wire first, and the table alone as input. Fix integers

```math
N=2^n,\qquad n\ge 8,\qquad 2^{21}n^3\le S,\qquad 64nS\le N .
```

The catalogue $Y$ contains all tables computed with at most $S$ binary AND or OR and unary NOT gates. Constants, input wires, fanout and choosing an existing output are free. Use the [same map and image law as before](../tape-source/source.md#which-outputs-are-uniform). Fix a power basis once. Put

```math
f=\lfloor\log_2 S\rfloor,\quad r=\left\lfloor\frac{S}{64n^2}\right\rfloor,\quad
g=\lfloor\log_2 r\rfloor,\quad K=gr,\quad P=2^{\lfloor\log_2 n\rfloor},
\quad k=16\lfloor KP/32\rfloor .
```

The donor $X$ uses $K$ uniform independent coefficients over $`\mathbb F_{2^n}`$. Evaluate the polynomial at the successive binary row addresses expressed in the basis and emit its first $P$ coordinates. The map lands in $Y$. Its row marginal property and its distribution are fixed before choosing the machine, error or deadline. Uniform distinct image words give the same law.

The machine has at most $N$ states, the [local tape model](local.md#finite-claim), fresh independent local randomness and a single final acceptance. Write $`p_y`$ for the probability of accepting $y$ by step $L$ inclusive, $`\alpha=\mathbb E_X p_X`$ and assume $`p_y\le\rho`$ for **each** $`y\notin Y`$. Later behavior is unrestricted. Use any nonnegative integer deadline with

```math
65536\,nL\le Nk .
\qquad (4)
```

In particular this includes $`L_0=\lfloor NSf/(2^{28}n^2)\rfloor`$, the published deadline. Define

```math
H=(2f+6)S+f+2,\quad
e=\left\lfloor\sqrt{\frac{n(L+N)k}{N}}\right\rfloor+1,\quad
b=11e,\qquad d=128n .
```

Use $B$ equal to the left budget in [(1)](local.md#finite-claim) with $`W=3n`$ and let $C,t$ be as in (2) there. Define $`E=C+(n+1)t`$.

**Result.** For this one source and each machine and deadline separately,

```math
\boxed{\alpha\le 2^{-128n}+2^{2+E}\rho},\qquad
Ek\le 83e(H+k),\qquad 180e\le k .
\qquad (5)
```

In particular, for any $`a\gt0`$, at most a fraction $`(2^{-128n}+2^{2+E}\rho)/a`$ of distinct image tables can have $`p_y\ge a`$. A bound on the running time needed to achieve a specified completeness by the deadline follows even if rejecting and nonterminating paths have no time limit.

## Why the schedules have the right probability

For each step before $L$, independently draw a complete response table for the finitely many possible triples of state, input symbol and work bit. Use the prescribed transition kernel at each triple, including any halting or missing transition. A common fresh coin at that step can determine the whole table. Alternatively draw independent entries within each table. On a fixed input the queried triple is determined by earlier draws. Its conditional response therefore has exactly the original law. Arbitrary real probabilities give a finite mixture because the responses have finite range.

A draw $`\omega`$ fixes the entire schedule for **all** words. Store the time in the auxiliary control $`Q\times\{0,\ldots,L\}`$. At time $i$ use table $i$ and increment the clock. Stop steps at $L$ and keep the old final predicate. This has $`|Q|(L+1)`$ states. The set $`A_\omega`$ accepted at any time by this component equals its fast language. Each member admits a path by $L$, and any spliced accepting path, after removing the drain, is in this language. A layer can even be a local relation if acceptance for that component means existence of a path, and the cap is on the mass of components admitting a path.

No multiplication of marginal probabilities of different visits is needed. For any fixed word, the schedules causing acceptance form an event of total mass $`p_y`$. Many paths or many compatible choices inside one schedule still contribute its weight only once. The [local proof](local.md#timing-and-the-current-input-symbol) splices within that schedule using absolute times and post-switch symbols. A response depending on hidden past information would need an explicit simulation or a larger state bound.

## The quantifier on the false positive

For fixed $`\omega`$, apply (3) to $`A_\omega`$. Call a donor near if at least one mask in the library has the density (3) at that donor. Thus

```math
\Pr_{X,\omega}[X\in A_\omega\ \text{and not near}]\le 2^{-d}.
```

For fixed $x,J$, the expected number of accepted NO words in $`Z(x,J)`$ is at most $`2^{|J|}\rho`$ by summing the individual caps. Hence the probability over schedules that $J$ witnesses (3) is at most $`2^{C+1}\rho`$. Union over the fixed library and then average over the original donors. This gives

```math
\alpha\le 2^{-d}+2^{C+1}|\mathcal J|\rho
\le 2^{-d}+2^{C+2}(N+1)^t\rho .
\qquad (6)
```

An equivalent experiment draws $X$, a uniform mask from $`\mathcal J`$ and independent fair replacement bits on that mask. Its output $Z$ is independent of the schedule. On each near pair at least one mask works, so

```math
\Pr[Z\notin Y,\ Z\in A_\omega]
\ \ge\ \frac{\alpha-2^{-d}}{2^{C+1}|\mathcal J|}.
\qquad (7)
```

When the right side is positive there is **one fixed NO word** with at least that much fast acceptance probability. The distribution can produce YES words too. Choosing a different successful NO word after seeing each schedule alone would not give (7). The law of the replacements can depend on the parameters and deadline, independently of the tested machine. This is an existence and error statement. It supplies no efficient deterministic selection of the adverse word.

## Constants and the time implication

[The gate catalogue](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Circuit.lean#L135-L141) has at most $`(1+3R^2)^S R`$ descriptions for $`R=n+S+2\le 2S\le2^{f+2}`$. Hence $`|Y|\le2^H`$ and $`H\le3nS\le3N/64`$. The [row parameters](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Strong.lean#L11-L53) give $`65536n\le k\le16S\le N/32`$, $`2k\le KP`$ and $`Sg\lt1024nk`$. Together with $`f\le4g`$ this proves (4) at $`L_0`$. Also $`k\le Sf/(128n)`$ by $`g\le f`$, $`P\le n`$ and the definition of $r$.

The definition of $e$ yields $`n(L+N)k\le e^2N`$. By (4) and the lower bound on $k$, $`32768n(L+N)\le Nk`$. Hence $`181(e-1)\le k`$, which gives $`180e\le k`$ since $`k\ge65536n`$. Thus $`b\le k`$. The clock and $`L+N+1`$ fit $`2^{3n}`$ since $`65536 L\le N^2`$.

With the floors in (1), $`11nUk\le eN`$, $`Vk\le N`$ and $`180n\le e`$. For the last inequality use $`nk\le e^2`$ and $`180e\le k`$. Consequently

```math
B=146n+322nU+328nV+22eV,\qquad
Bk\le \left(\frac{474}{180}+\frac{322}{11}+22\right)eN\le54eN .
```

In particular $`10B\le3N`$ and (1) holds. Since $`40(n+1)t\le3C`$, we have $`40E\le43C`$. Use $`C(N-B)\le B(H+k)`$ to get $`7Ck\le540e(H+k)`$. These inequalities prove (5) from (6) using $`N+1\le2^{n+1}`$.

**Inverting the estimate.** Suppose $`\alpha\ge1/2`$, and let $`\ell=\max(0,\log_2(1/\rho)-4)`$ for $`\rho\gt0`$. For deadlines satisfying (4), (5) implies $`\ell\le E`$. Since $`e\le2\sqrt{n(L+N)k/N}`$, squaring and including deadlines beyond (4) gives the following bound for any $L$ achieving this completeness.

```math
L+N\ \ge\ \frac{Nk}{n}
\min\left\{\frac{1}{65536},\left(\frac{\ell}{166(H+k)}\right)^2\right\}.
\qquad (8)
```

For zero false acceptance, (5) forces $`L\gt Nk/(65536n)`$ at that completeness. For positive error, $`k=\Theta(Sf/n)`$ and $`H=\Theta(Sf)`$ give two useful regimes.

* For $`\rho\le2^{-S}`$, (8) gives $`L=\Omega(NS/(n^2 f))`$. Even for $`S=\Theta(n^3)`$ in the allowed window this is $`\Omega(Nn/\log n)`$. Subtracting $N$ preserves the order because $`S/(n^2 f)`$ tends to infinity throughout the window, by monotonicity of $`S/\log S`$.
* For $`\log_2(1/\rho)=\Omega(Sf)`$, the conclusion reaches $`\Omega(NSf/n^2)`$. At the other end, a linear deadline has $`E=O(n\sqrt{Sf})`$. A fixed or inverse-polynomial false acceptance cap does not yield a superlinear bound here.

## Compared with charging all NO words

* A union bound discards every schedule accepting any NO word. The remaining schedules are sound, giving $`\alpha\le2^{-d}+2^N\rho`$.
* The [original global tail](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/RowTail.lean#L33-L52) already improves this. Any schedule accepting donor mass above $`2^{-d}`$ must accept at least $`2^{N-B}`$ words, including at least $`2^{N-B-1}`$ NO words. Their expected number is at most $`2^N\rho`$, so $`\alpha\le2^{-d}+2^{B+1}\rho`$.
* The partial product charges only enough colors to exceed $Y$. At the same parameters $`E\le(43/40)B(H+k)/(N-B)\le B/8`$ since $`H+k\le5N/64`$. If $`S\log S=o(N)`$, then $`E=o(B)`$. This is how a nonzero cap can matter at small thresholds.
* At $`\rho=0`$ the probability conclusion recovers $`2^{-128n}`$. For fresh local choices there is a stronger [support statement](../tape-source/paths.md#where-to-put-the-random-choices). Every supported finite path has positive probability, so one deadline-sound support relation excludes **all** fast paths on all but the exceptional donor fraction. Any positive cap can admit an unconditional early acceptance branch. It gives no such exclusion.

## What Lean checks

[Mixture.lean](Mixture.lean) proves the real-weight count for a fixed mask and the union over masks. [ErrorBound.lean](ErrorBound.lean) gives (6) for arbitrary finite mixtures. [Balance.lean](Balance.lean) checks the integer optimization. [Specialize.lean](Specialize.lean) checks the catalogue, the published deadline and the conversion of the library factor to a power of two. [Donor.lean](Donor.lean) combines these with the actual row map. `Transport.donorError` takes a power basis, clock-sized component machines, their fast languages with both inclusions, nonnegative real weights summing to one and the pointwise NO cap. It proves membership, the bound on $`Ek`$ and (5) multiplied through by the seed count and $`2^{128n}`$. `Transport.scaleFits` proves the rounding bound.

Use the [local replay](local.md#formal-coverage-and-replay) with upstream dependencies built through `Distribution`. In the same scratch directory run

```sh
for module in Mixture ErrorBound Balance Specialize Donor
do
  lean -t0 -j2 -DwarningAsError=true -o "$module.olean" "$module.lean" || exit 1
done
```

All queried axioms are `propext`, `Classical.choice` and `Quot.sound`. The local kernel interpretation, experiment (7), inversion (8), asymptotic deductions, controls and baseline comparisons are hand arguments. The splicing step allows a nondeterministic circuit guess. The result charges no additional deterministic update and gives no class separation.
