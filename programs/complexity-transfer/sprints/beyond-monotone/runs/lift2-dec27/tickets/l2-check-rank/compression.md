# Independent check of the strict gate threshold

Use the [two simultaneous code conditions](doubling.md), with $`p=2^{50}wr`$ and independence up to $`404w`$ columns. I derived the following specialization before inspecting the parent proof. It uses two previously published ideas. I first took the bounded-independence comparison below as an external theorem, then [checked the specialization](comparison.md) using the paper's argument. I give the product-sampling and compression estimates here to specify their constants and conditioning.

## Two test laws on the same labelled columns

* Let $X$ be a uniform subset of $`8r`$ of the $p$ labels, conditioned on full row rank. Before conditioning, for any given nonzero functional, the chance of missing its support is at most $`(3/4)^{8r}`$ by sampling without replacement. Rank failure forces one such miss. The union bound costs at most $`2^r(3/4)^{8r}\lt 1/2`$. For any nonempty set $A$, therefore,

```math
 \Pr[A\subseteq X]\le 2(8r/p)^{|A|}
 \le Q^{-|A|},\qquad Q=p/(16r)=2^{46}w .
```

* For $Y$ sample a uniform linear functional on the row coordinate space and enable exactly the columns where it vanishes. Every set of at most $`404w`$ columns is independent, so evaluation there is uniform on the whole binary cube of that size. Thus $Y$ has fair, $`404w`$-wise independent bits. It is rank deficient unless the functional is zero. Keep the zero functional in the law and charge its probability $`2^{-r}`$ as an exception. Conditioning on a nonzero functional could spoil exact independence.

In particular an exact circuit accepts $X$ surely and accepts $Y$ with probability $`2^{-r}`$. These are test distributions only. There is no distributional qualification in the circuit statement.

## The external comparison

Write $`\pi_\theta`$ for independent inclusion at density $\theta$. By [Karthik Sheshadri, arXiv:2608.07611v2, 16 December 2026, Theorem 8, equation (2), pp. 12–13](https://arxiv.org/pdf/2608.07611v2#page=12), for two monotone DNFs $G,F$ of width at most an integer $`b\ge1`$, and a $`202b`$-wise independent law $\nu$ with common marginal $`0\lt q\le1/2`$, the event $`E=\{G=1,F=0\}`$ satisfies

```math
 \nu(E)\le 2^{118b+1}\pi_{q/64}(E)+2^{-370b}.
```

I use precisely $`b=2w`$, $`q=1/2`$, $`\nu=\mathrm{law}(Y)`$. Width counts distinct indicators in a term. The estimate is simultaneous for the event defined by the two entire DNFs, with no factor for the number of terms. A bound just on the probability of missing a **single** fixed set of petals would require another argument. I [checked this instance by hand](comparison.md), using the two cancellations in Section 3 of that preprint.

## A product sample hits a spread family

Adapt [Ying Xie, Section 3, Lemma 7 and Proposition 8, pp. 4–5](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=4). Suppose a probability measure on sets of size at most $`2w`$ gives mass at most $`R^{-|A|}`$ to supersets of each $A$, with $`R=Q/16=2^{42}w`$. I claim a $`\pi_{1/256}`$ sample contains a support set except with probability at most $`2^{-318w}`$.

Start with the measure and an empty pool. Use widths $`k=2w,\lfloor 2w/2\rfloor,\ldots,1`$ by iterated floor halving. Maintain an unnormalized measure on fragments of size at most $k$. The pool together with any supported fragment contains an original set. In a trial sample an independent set $W$ at density $`\delta=2^{14}/R`$. For each current fragment $D$, select a supported fragment $`S\subseteq W\cup D`$ minimizing $`j=|S\setminus W|`$, breaking ties in a fixed order. At least $D$ is eligible. Transfer its mass to $`A=S\setminus W\subseteq D`$ unless $`j\gt\lfloor k/2\rfloor`$, in which case discard that mass. Moving to subsets keeps the spread inequalities. On committing the trial add $W$ to the pool, preserving the containment condition via $S$.

To bound the expected discard, let $`Z=W\cup A`$ and take a canonical supported $`S'\subseteq Z`$ selected from $Z$ alone. Then $`S'\setminus W\subseteq A`$ and $`S'\subseteq W\cup D`$. Minimality gives equality of the remainders. Thus for fixed $`Z,j`$ there are at most $`\binom{k}{j}`$ possibilities for $A$. Each determines $`W=Z\setminus A`$. The sample mass at $W$ is at most $`\delta^{-j}`$ times that at $Z$, and the original fragments contributing for that choice have total current mass at most $`R^{-j}`$. Sum over $Z$ to obtain

```math
 \mathbb E[\text{discard}]\le
 \sum_{j\gt k/2}\binom{k}{j}(\delta R)^{-j}
 \le 2^k(2^{14})^{-k/2}=2^{-6k}.
```

Commit only if the discard is at most $`2^{-k-1}`$. The probability of failure is at most $`2^{1-5k}\le2^{-4k}`$. A failed trial changes nothing. Allow $`\lceil80w/k\rceil`$ independent trials per width. Conditional on earlier successful stages, the probability of losing a stage is at most $`2^{-320w}`$. The committed losses sum to less than one half. After the last success a positive mass remains on the empty fragment, proving a hit.

There are at most $`2w`$ stages, with reciprocal widths summing to less than two by reading backwards. At most $`162w`$ trials can be preallocated independently. The union of **all** their sets is a product sample of density at most $`162w\delta\lt1/256`$. It contains the committed pool even with adaptive stopping. Monotonicity and the union bound $`2w\,2^{-320w}\le2^{-318w}`$ prove the claim. This works without rounding $w$ up to a power of two.

## One approximation per physical gate

Inputs and constants have exact DNFs of width at most one. Use the empty family for zero and the empty term for one. Combine the two child approximations by the actual gate to form a temporary DNF $F$ of width at most $`2w`$. Construct $G$ of width at most $w$ as follows.

1. Let $H$ be the event under $X$ that $F$ accepts and no term inserted so far accepts. If it has zero mass, finish. Otherwise select the first satisfied term $T$ of $F$ under this condition.
2. Choose a largest $S$ with $`\Pr[S\subseteq T\mid H]\ge R^{-|S|}`$. The empty choice qualifies. If $`|S|\gt w`$, stop. Since $`T\subseteq X`$, the mass of $H$ is then at most $`(R/Q)^{|S|}\le 2^{-4w}`$.
3. Otherwise insert $S$ into $G$ and repeat. This removes positive mass on a finite domain. On insertion record the law of $`T\setminus S`$ conditional on $H$ and $`S\subseteq T`$. For any nonempty $A$ disjoint from $S$, maximality applied to $`S\cup A`$ gives conditional containment probability at most $`R^{-|A|}`$ after division by the probability of $`S\subseteq T`$. For $A$ meeting $S$ it is zero. Every supported remainder together with $S$ contains a term of $F$.

This bounds losses $`\{F=1,G=0\}`$ on $X$. For gains $`E=\{G=1,F=0\}`$ first work on a product input $`U\sim\pi_{1/128}`$. Mark each included element red independently with probability one half. Given $U$ in $E$, one fixed satisfied term of $G$ survives intact in red with probability at least $`2^{-w}`$. Conversely, given **only the red set**, if it contains any inserted term, choose the first such term. The remaining positions of $U$ outside red are independent with inclusion probability $`1/255`$. Together with red, $U$ therefore dominates a fresh $`\pi_{1/256}`$ sample. The recorded remainder law for this chosen term was fixed during compression. A hit completes a term of $F$. Hence

```math
 2^{-w}\pi_{1/128}(E)
 \le\Pr[G(\text{red})=1,F(U)=0]
 \le 2^{-318w}.
```

There is no union over inserted terms. Red conditioning takes place **only in the product experiment**. Now use the external comparison once on the whole event to get

```math
 \Pr[Y\in E]\le 2^{236w+1}2^{-317w}+2^{-740w}
 \le 2^{-4w}.
```

If either DNF is a constant, the empty family or empty term conventions give the same comparison, or the gain event is empty.

## Strictness and sharing

Assume at most $`N=2^w`$ physical binary AND or OR gates. For a fixed input with no local losses, each true circuit value implies a true approximation by topological induction. The reverse implication holds if there are no local gains. Thus one union bound per sign counts **gates** even if a gate has many paths to the output. The output approximation accepts with probability at least $`1-N^{-3}\gt0`$ on $X$. It has a term of size at most $w$, hit under $Y$ with probability at least $`1/N`$. On the other hand its acceptance probability there is at most

```math
 2^{-r}+N^{-3}\le N^{-2}+N^{-3}\lt 1/N
 \quad (N\ge2,\ r\ge2w).
```

This rules out equality at the requested gate cap as well. Free input wires, sharing, arbitrary depth, fan-out and constants introduce no extra events. The last implication is checked in [Overlap.lean](Overlap.lean) as `incompatible` with unit total mass. The probability laws, approximations and use of the external theorem are hand reasoning.
