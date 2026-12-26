# Dense weight intervals from short positive witnesses

**Claim.** Let $f$ be an increasing Boolean function on $m$ bits of ordinary circuit size $s$. Suppose each yes input contains a yes subset of size at most $k$, with $`1\le k\le m`$. For every integer $`d\ge0`$ there is one positive DAG with a separate output for each interval $`[a,a+d]`$ of integer weights, truncated at $m$. That output agrees with $f$ on the interval, vanishes below and is one above. In the [binary gate model](../../../../../../../negation-bounds.md) the total gate count is at most

```math
O\left((m+1)^5(J+1)(s+1)\sum_{j=0}^{\min(d,J)}\binom Jj\right),
\qquad J=\lceil \mathrm e(k+1)\ln(2m)\rceil .
\qquad (1)
```

Here positive means AND and OR with constants, with no negations on the data. Gates can have arbitrary fan-out. The DAG is nonuniform and exact. The witness need never be found. In particular $a$ can be a constant fraction of $m$ even if $k$ is much smaller.

## Choosing masks once

Identify words with subsets of $`[m]`$. A dictionary lists $J$ subsets $`U_j`$ of positions, called masks. Say it separates $S$ if for every $`i\notin S`$ there is a mask containing $i$ and disjoint from $S$. We fix $m+1$ dictionaries so that every $S$ of size at most $k$ has **one dictionary separating it from all outsiders**.

Indeed, for each mask independently include each position with probability $`1/(k+1)`$. For a fixed $`S,i`$ as above the probability of a suitable mask in one trial is at least

```math
\frac{1}{k+1}\left(1-\frac1{k+1}\right)^k
\ge\frac1{\mathrm e(k+1)} .
```

Thus the failure probability for one dictionary and fixed $S$ is at most $`m/(2m)=1/2`$ by a union bound on $i$. Failure for some $S$ with $m+1$ independent dictionaries has probability at most $`2^m2^{-m-1}`$. Hardwire a successful family and pay for every dictionary. There is no common random string at evaluation time.

## Charging only the erased positions that were present

By propagating both signs through the ordinary DAG, obtain a positive circuit $P$ on two lists of inputs, with $`P(z,\bar z)=f(z)`$. Negations interchange wires, AND and OR each need at most two gates by duality. We impose no further truth table on inconsistent signs.

Fix a dictionary. For $`I\subseteq[J]`$ with $`|I|\le d`$ and $`0\le p\le m`$ make a test $`A_{I,p}`$. At this node use

```math
W_I=\bigcup_{j\in I}U_j,\quad z=x\setminus W_I,\quad r=d-|I|.
```

A position outside $`W_I`$ is called live. We require the following two properties of the same test.

* If $`|z|=p`$ and $z$ contains a yes subset $S$ of size at most $k$ separated by this dictionary, accept.
* If $`|z|\le p+r`$ and $`f(z)=0`$, reject. This holds for **every** dictionary, including ones with no suitable witness.

Use $`A_{I,p}=[|z|\ge p]\land P(z,N)`$. In $z$ all cleared positions are constants, so their negative inputs are constant one. At $r=0$ use $`N_i=[|z\setminus\{i\}|\ge p]`$ for live $i$. At weight $p$ these are exact. At weights at most $p$ each is bounded by the correct negative bit. This proves the base case.

At $`r\gt0`$, use the following expression for a live position $i$, with an empty OR equal to zero.

```math
N_i=\bigvee_{\substack{j\notin I,\ i\in U_j\\[0pt]0\le t\le p}}
\left([\,|z\cap(U_j\setminus\{i\})|\ge t\,]\land
A_{I\cup\{j\},p-t}\right).
\qquad (2)
```

To prove acceptance, take the witness $S$. For each absent live $i$, choose a mask through $i$ avoiding $S$. Since $i$ is live the mask is unused. Take $`t=|z\cap U_j|`$. The threshold passes and the child still contains $S$, with weight exactly $p-t$. Induction makes the child accept. Hence $`N\ge\bar z`$ coordinatewise. Positivity of $P$ proves acceptance.

For rejection, consider a present $i$. Every passing threshold in (2) erases at least $t+1$ ones from $z$, counting $i$ itself. The child has weight at most $`(p-t)+(r-1)`$ and is still false by monotonicity of $f$. Induction makes that child reject. Now $`N\le\bar z`$ and $P$ rejects. Overlaps between masks cause no error because the threshold counts only positions still in $z$.

This proves the two properties by induction. For each $a$, OR the empty-set tests from **all** dictionaries for every $`a\le p\le\min(a+d,m)`$. A true input in the interval is handled at its actual weight in a separating dictionary. Every false input in the interval has weight at most $p+d$ in every tested copy. OR in $`[|x|\gt a+d]`$ and use the lower guard $`[|x|\ge a]`$ to obtain the promised clipped output.

## Size and dependencies

A state is determined by the dictionary, $I$ and $p$. Neither the order of past masks nor the counts subtracted on the way to $p$ are additional indices. Children have strictly larger $I$. Even if $d$ exceeds $J$, a node with no usable masks and no absent live positions can accept using the actual positive inputs. An absent live position outside a separated witness always has an unused mask.

Per dictionary and $I$, buy $m+1$ copies of $P$. Threshold tables for $z$, all base omissions and all pairs $`(i,U_j)`$ cost $`O((J+1)(m+1)^3)`$ gates by the prefix counting recurrence. Each table on at most $m$ bits computes every threshold in $`O((m+1)^2)`$ gates. The ANDs and binary ORs in (2) over all $p,i,j,t$ also cost $`O((J+1)(m+1)^3)`$. There are at most the sum in (1) choices of $I$. Accounting for the dictionaries, the guards and even separate unions for all starts gives (1) with room to spare. Each copy has fixed wires. The test makes no input-dependent selection of a new DAG.

## Comparison

[Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) supplies the sign substitution on short intervals. The [earlier public-set restart](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/restart.md) uses a disjunct family avoiding a sparse **input** on a specified pool. The [cleared-set count](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md#a-genuine-retained-upper-bound-for-the-control) and [its use on K3](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#proof-of-the-transfer) already share repeated single-coordinate deletions.

Here a mask may erase many ones of the input on either side of the test. We preserve only a short witness on the accepting side. The count $t$ pays for those other ones and leaves a strict loss on the rejecting side. Several independently paid dictionaries permit a union bound for a fixed witness before ranging over witnesses. Sharing by sets of **mask indices** changes the base of the sum in (1) from $m$ to $`O(k\log m)`$ when $k$ is small. These are deductions under the stated hypotheses. Priority is open.

## One degree on the fixed seed

Use the [K3 lengths and ordinary restriction](../sim-root-restrictions/restrictions.md) under $`C(F_n)\le n^A`$ for every sufficiently large $n$ and one fixed $A$. Write $`L=\log_2 n`$, $`\lambda=\log_2 m`$ and $`\tau=\log_2\lambda`$. At the prime $m$ of [Kardeş, Section 3](https://arxiv.org/pdf/2612.00464v1#page=6), a valid polynomial image is a positive witness. We have

```math
m=\Theta(L^2(\log_2 L)^3),\quad
\lambda=\Theta(\log_2 L),\quad
k=\Theta(\sqrt m)=\Theta(L\lambda^{3/2}),\quad
J=O(L\lambda^{5/2}).
```

For any **fixed** $`\alpha\gt0`$ take $`d=\lfloor\alpha L/\tau\rfloor`$ and $D=d+1$. Eventually $`1\le d\lt J/2`$. By the binomial theorem evaluated at $d/J$,

```math
\log_2\sum_{j=0}^d\binom Jj
\le d\log_2(\mathrm e J/d)
\le d\left(\tfrac52\tau+\log_2\tau+O_\alpha(1)\right)
\le (5\alpha/2+o(1))L .
\qquad (3)
```

The restriction at length $n$ gives $`s\le n^A`$, enough for a common polynomial over all starts. Using the ordinary graph restrictions at **smaller lengths** in the [local seed bound](../sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree) gives $`s=O_A(m^{3A})`$ with the original seed parameters held fixed. Thus the whole seed table costs $`n^{5\alpha/2+o(1)}`$ in the eventual setting. All $`B=2(2^j-1)=\Theta(n/m)`$ copies together cost at most $`n^{1+5\alpha/2+o(1)}`$. In particular the choice $`\alpha=1/5`$ gives the exponent $3/2$ up to a vanishing term.

A single rank uses level zero for weight zero and $`\lfloor(|x|-1)/D\rfloor`$ for positive weights. Its maximum is $`\lceil m/D\rceil-1=O(m\tau/L)`$. Even score cuts are weight thresholds. For each odd cut at $2i+1$ use the clipped output at $`a=iD+1`$. At weight zero the first output is correctly zero because the seed rejects the empty word. This uses the same rank for all cuts at the same degree. It leaves a factor of order $`\tau`$ above the requested seed width.

## Verification

From the repository root, with the toolchain pinned by `lean/lean-toolchain`, run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin
python3 -B "$p/bands.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Masks.lean")
```

[Masks.lean](Masks.lean) checks the acceptance and soundness inductions abstracting the geometry by the two count identities, the surviving witness condition, monotonicity and exactness of the signed circuit. Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The combinatorics of the dictionaries, circuit construction and gate estimates are hand proofs.

[The replay](bands.py) covers the 197 increasing Boolean functions in one through four variables, every word, all starts and depths zero through three. It uses both $`f(z)\land\bigwedge_i(z_i\lor N_i)`$ and $`f(z)\lor\bigvee_i(z_i\land N_i)`$ as positive extensions on the signed inputs. These stress missing and conflicting signs. The test dictionaries include empty, overlapping and insufficient ones, with a separating choice available for every witness. There were 11,512 input and depth cases, 7,555,588 state checks and 474,128 successful terms over the two extensions with positive debit. This finite check tests the recurrence, with no claim about large seed instances or independent review.
