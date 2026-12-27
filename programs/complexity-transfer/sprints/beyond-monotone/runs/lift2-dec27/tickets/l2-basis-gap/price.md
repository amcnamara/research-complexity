# Sharing the first failing prefix across every window

**SUPPORT · circuit · hand proof.** Here is a lower overhead for using the [fixed scalar comparison](exchanges.md#exact-model). With $`n=P`$ ports and gap $g$ the price beyond threshold selection is

```math
 O\left(2^g P^2 (g+\log_2 P)
 \left(B(P,g)+g+\log_2 P\right)+P^3\right).
```

In particular $`B(P,\lceil\log_2\log_2 P\rceil)=O(P^{6-\epsilon})`$ for **any** fixed $`\epsilon\gt0`$ would suffice for a growing saving at $`P^8`$. This is an implication. The [upper test on short relations](local.md) and [obstruction to rank tests](remove.md) leave its hypothesis open. The three savings in the reduction are to test the first failing prefix, to enforce simultaneous correctness once, and to vary the number of active rows by setting identity bits of **one shared instance**.

## Fixed comparison

Use the simultaneous four-regular [construction at `3b08d31999346ead42f6f26b64432e6cfdf6d510`](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). Fix one admissible choice of $`\Delta,h,\rho`$, $`q=2^{32784}`$, $`L_0=\max(4,\Delta+1)`$, $`A=(4L_0+2)q^3`$, and the cycle completion with $`J_0=1000\Delta`$. Use the [ordered convention of ESCAPE](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#model-constants-and-dependencies). Order guest groups by skeleton vertex, assigning link tree interiors to the smaller endpoint, then filler, then core in skeleton and cycle order. Fix local ties in advance. Use the lexicographically first valid labelled construction by ordered adjacency lists, incidences and labels at each sufficiently large order $v$, charging just the first core vertex. Fix it before choosing any budget. The implication above works with every choice of construction and odd charge.

For $`P=16v`$ require acceptance above each indicator word of one common edge address assignment. Reject below each word of tuples whose addressed table bits sum to the charge at the vertex, with one common two-entry bit table per edge. Use both full closures, zero error, and arbitrary other answers. Charge every physical binary AND and OR and unary NOT, including input negations and all producers, once. Inputs, wires, constants, reuse and depth are free. $`K_a(P)`$ is the least NOT count at total size at most $`P^a`$, infinity when infeasible. Write $`\lg=\log_2`$.

At $`a=8`$ on all sufficiently large orders the existing comparison for these labels is

```math
 \lg P-\lg\lg P-O(1)\ \le\ K_8(P)\ \le\ \lceil\lg P\rceil-11 .
```

The [upper construction](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md) gives six for arbitrary request matching at the same constants, with [five for general connected four-regular graphs](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md). These are separate existing upper bounds. The lower side retains [CHECK's premises](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication).

1. The [simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) at every integer scale from the rounded-up logarithm to the full order in one bounded-degree graph.
2. McGuire's [fixed-alphabet Index lifting to rational polynomial calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) with the indicated alphabet.
3. The [rational Tseitin degree bound for connected graphs](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83).

With $`C_k`$ the least size allowing $k$ NOTs, the checked inequality $`\lg(2C_k+1)\ge c(\lg v+v/2^k)`$ gives $`2^{K_a(P)}\ge cv/(a\lg P+2)`$ and hence the same lower bound with $`O_a(1)`$ at each fixed $`a\gt0`$. The new transfer itself is unconditional.

## Finite budget

For any binary list of $n$ columns and target, consider target membership on windows of $`g+1`$ consecutive weights. Allow the supplying scalar task to have index $`n_0\ge n`$ and gap $`g\le G\lt n_0`$, where $`1\le g\lt n`$. Write $`B=B(n_0,G)`$. Use

```math
\begin{aligned}
w&=\lceil n/(g+1)\rceil,& k&=\lceil\lg w\rceil,\\[0pt]
L&=16,& U&=8\cdot2^{g+1},& R&=nL(U+2),\\[0pt]
D&=2^{16}\lceil\lg(16R)\rceil,& S&=4(n+1).
\end{aligned}
```

For one fixed window a monotone circuit suffices. For the **whole** membership predicate, including selection among all windows, at most $k$ NOTs suffice with total gate count at most

```math
\begin{aligned}
 &n(n+1)+4(2^k-1)+4n+S(S+1)+1\\[0pt]
 &\quad + S\left[R\big(DB+D(D+1)+4\big)+2(n+1)w\right]. \qquad (1)
\end{aligned}
```

The fixed-window version omits the selector and can set $`w=1`$ in this price. A window starting at zero can use the window starting at one and a nonempty-input guard. Enlarge shorter windows if needed. Handle a zero target or one outside the total span by a constant. Below assume a nonzero target $`\tau`$ in the total span $V$ of dimension $m$. The rank probabilities refer to choices of **fixed** matrices for the circuit. After choosing the tables, every output on every required word is deterministic and correct.

## One ordered list in one window

Write $`[a,a+g]`$ for the interval, $`1\le a\le n-g`$. Fix an ordered list of rows of length $n$ (each row has $n$ entries). We want a prefix signal for each $`p\le a`$ giving independence of the first $p$ rows on the enabled positions $X$. Take $D$ trials at each prefix. Append $g$ zero columns to the $p$ rows. Append $`a-p`$ independent uniform random rows of length $`n+g`$ below them and finally $`G-g`$ more zero columns throughout. The $G$ extra inputs are all constantly zero in the circuit. Use a separator on this matrix at basis size $a$, gap $G$, target the coordinate of **row** $p$. Its realization by $B$ is given below.

* For an independent prefix there is a subset of $a$ enabled positions on which it remains independent. On this subset the completion to full row rank succeeds with probability at least
  $`\prod_{i\ge1}(1-2^{-i})\ge(1/2)(3/4)(7/8)(7/8)=147/512\gt9/32`$,
  by successive exposure and the sum bound on the tail. A successful trial accepts by monotonicity.
* At the **first dependent prefix**, the rank on $X$ is exactly $`p-1`$. The dependence of the rows has coefficient one at row $p$, so their columns miss the indicated coordinate. Extend $X$ to weight $`a+g`$ using the first $g$ spare positions. The chance of dependence among the completion rows modulo the old rows is at most
  $`\sum_{i=0}^{a-p-1}2^{i-(a+g-p+1)}\le2^{-g-1}\le1/4`$.
  Outside this event the new rank is $`a-1`$ and the original dependence still certifies missing the target. Extend further by the final $`G-g`$ zero positions. Rejection is now required and descends to the actual input by monotonicity.

Threshold the $D$ answers at $`17D/64`$. For the two indicated events, a deviation of at most $`1/128`$ in the trial fraction suffices. The one-sided failure probability is at most $`\exp(-D/2^{16})\le1/(16R)`$. Indeed for a Bernoulli variable $Z$ and $`|s|\le1`$, the exponential series gives $`\mathbb E e^{s(Z-\mathbb EZ)}\le1+s^2\le e^{s^2}`$. Multiply the bounds and take $`s=\pm1/256`$ in Markov's inequality. It suffices to concentrate the certified rank events, regardless of the separator's off-promise answers.

Take cumulative ANDs of the resulting prefix signals. Every prefix through the independent ones must pass. The first failure kills **all** later ones. Thus only the two cases above require control. This replaces the separate search over every possible deficient rank and every possible missing coordinate in the [older reduction](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md#2-only-bases-versus-hyperplanes).

## Shared lists, guards and errors

On one word write $`W\le V`$ for its enabled span, $`r=\dim W`$ and $`\nu=|X|-r`$. For $`1\le p\le a`$ use the guard from the [target reduction](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md#1-from-the-target-to-full-row-rank). Use true for $`p=a`$ or $`m\le p+g`$. Otherwise require $`\nu\ge a-p`$. When $`r\ge1`$ the guard at $`p=\min(r,a)`$ passes. Every passing guard implies $`r\le p+g`$.

Let $C$ have as rows a basis of the relations on the full list. Restricted to the complementary input its rank is $`r'=n-m-\nu`$. A nontrivial guard asks for the complement of rank at least

```math
 j=n-m-a+p+1\le b,\qquad b=n-a-g .
```

When $`j\le0`$ use a false guard. If $`b=0`$ there are no other nontrivial cases. Draw $L$ independent ordered lists each of $n$ independent uniform draws from the row space of $C$. On a fixed complementary word, with probability at least $`1-(3/4)^L`$ some list is independent through $`\min(r',b)`$. Thus the OR over the lists of the cumulative prefix answers gives all required rank thresholds on that word, subject to the separate prefix error bound. No list can be independent above $`r'`$. Run these prefix constructions with interval bottom $b$ on the complementary input, **dualizing** the entire circuit by swapping AND and OR and interchanging constants. This gives all guards on the actual bits with no NOTs. Only the index $j$ depends on $p$ and the chosen window.

For the target side draw $L$ lists of $n$ linear forms on $V$. In each list take $`f_1`$ uniform subject to $`f_1(\tau)=1`$ and every subsequent $`f_i`$ uniform subject to $`f_i(\tau)=0`$, independently. For each list also draw $U$ independent uniform forms $`\phi`$ vanishing on $`\tau`$. Make $U$ additional lists by replacing just $`f_1`$ by $`f_1+\phi`$, leaving the rest unchanged. Use the rows evaluating the forms on all the original columns.

For each $p$ require one list whose original and **all** modified prefixes of length $p$ pass, AND with the guard, then OR over $p$. Here is the analysis on one fixed word assuming the necessary prefix events.

* If $`\tau\in W`$, put $`p_0=\min(r,a)`$. The forms after the first are uniform on the annihilator of $`\tau`$ in $`W^*`$. They are independent through index $`p_0`$ with probability at least $`147/512`$. The first form has value one at the target even after any modification. Thus the chance that no list works is at most $`(3/4)^L`$.
* If $`\tau\notin W`$, all surviving $p$ are at least $`p_1=\max(1,r-g)`$. If $`p_1\gt a`$ no guard passes. Otherwise consider one original list at $`p_1`$. If already dependent it cannot pass at any larger prefix. If independent, the restriction of $`\phi`$ to $W$ is uniform on $`W^*`$. The modified first form belongs to the span of the following $`p_1-1`$ with probability $`2^{p_1-1-r}\ge 2^{-g-1}`$. Failure at this **single** prefix kills all larger ones for that list. The probability of any escaping list is at most $`L e^{-8}`$. This covers $`r=0`$ as well, when the first row is already dependent.

There are at most $R$ prefix tests even when building through index $n$ on both sides. Conditional on all the list choices, the probability of any relevant prefix error for the selected window is at most $`1/16`$ by union bound. Hence the whole trial errs on this word with probability at most

```math
 1/16+2(3/4)^L+Le^{-8}\lt1/8 .
```

For $S$ independent complete trials, threshold at $`S/2`$. The probability of at least half failing is at most $`2^S(1/8)^{S/2}=2^{-S/2}`$. Union bound over $`2^n`$ words gives a choice correct on all of them. No simultaneous correctness of a trial on all words, or on all unused window choices, was needed.

## One implementation of all window choices

Partition weights one through $n$ into $w$ consecutive pieces of length at most $`g+1`$. For the last short piece use the full window ending at $n$ for the computation, leaving the **selection** unchanged. Include weight zero with the first piece and suppress it by one final AND with nonemptiness. A prefix threshold table costs at most $`n(n+1)`$ gates. Pad to $`2^k`$ pieces with false split comparisons after the end. With one flag initially high, at each depth OR the active flags ANDed with their midpoint comparisons, negate the single result, and form the two child flags by conjunction with the respective sign. One flag stays high. For $j$ nodes at a depth this uses $`j+(j-1)+1+2j=4j`$ gates including the NOT. Thus the total is $`4(2^k-1)`$, of which $k$ are NOTs. This is the shared comparison selection used in the [previous interval constructions](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md).

For a prefix of length $p$ and one completion draw, program the [fixed matrix](exchanges.md#transferring-an-auxiliary-matrix-to-the-actual-inputs) once with $n$ rows and $`n+G`$ columns. These both fit under $`2n_0`$. The first $p$ rows are the ordered list prefix with zero extensions. Fill through row $n$ with uniform entries on the first $`n+g`$ positions and zeros after. Permute row $p$ to the first outgoing root, remembering each original row number. The column indicators go to incoming roots, with every spare set low. In the primal circuit set the outgoing identity of original row $i$ to $`[i\gt a]`$. All original rows up to $a$ are therefore absent as identities, and the rest are contracted out. For $`p\le a`$ this gives **precisely** the matrix of the corresponding trial with $a$ rows. The target has not been contracted. Indeed the programmed internal columns and enabled constant identities are independent of size $`M(n_0)-a`$, leaving the first $a$ rows in the quotient. The random prefix of the completion rows has the correct distribution at every chosen $a$. The same proof on the complementary word uses $b$ in place of $a$, with dualized identity flags $`[i\le b]`$ in the actual implementation. Prefixes too long for that word are ignored. Internal constants and labels never depend on the interval choice.

Since the bottoms are ordered, all the required row flags can be produced by prefix and suffix ORs of the piece flags, costing at most $`4n`$ gates shared across every trial and both sides. In particular dualization uses **no** free complemented input or unspecified control wire. All AND/OR gates inside a supplied copy are paid whether used as given or dualized.

Each of the $R$ prefix tests costs $`DB+D(D+1)`$ including the triangular threshold table. Per trial at most $`4R`$ further gates suffice for cumulative ANDs, the conjunction over modifications, the OR over lists and the dual combinations. Their outputs for each prefix are shared. Only the final alignment of $p$ with the guard at $j$ needs a separate choice per piece. For each piece AND the $p$ answers with their guards and OR them. Select by the piece flags and OR, costing at most $`2(n+1)w`$ per trial. The final threshold costs $`S(S+1)`$. This proves (1), including the storage, all producers, auxiliary computations and complements.

## Consequences for the common family

Use $`n=P`$. On a port $`(x,z)`$ at vertex $x$ with address tuple $z$ use the single column $`c_x e_*+\sum_{e\ni x} e_{e,z_e}`$ and target $`e_*`$, as in the [binary span extension](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Circuit.lean#L83-L168). For every coherent assignment the selected columns sum to the target by odd charge and double counting. Every table covering a negative word defines a functional equal to one at the target and equal to the addressed table bits on the remaining coordinates. This functional vanishes on every enabled column. These arguments include all enlargements of coherent words and all deletions of covered words. The construction computes one particular total extension.

At $`G=g=\lceil\lg\lg P\rceil`$ the price (1) is $`O(P^2(\lg P)^2(B+\lg P)+P^3)`$. At cap $`P^8`$ the sufficient bound in the opening therefore gives

```math
 K_8(P)\le \left\lceil\lg\left\lceil P/(g+1)\right\rceil\right\rceil
 \le\lceil\lg P\rceil-\lfloor\lg(g+1)\rfloor.
```

The saving diverges slowly. This conditional statement holds at all sufficiently large orders if the scalar bound does. A larger supplying gap $`G(P)`$ works with the same price at the smaller $g$ by the final zero columns in the construction.

For a general fixed $`\beta\ge0`$, if $`B(P,G(P))\le P^\beta`$ with $`G(P)\to\infty`$, use $`g=\min(G(P),\lceil\lg\lg P\rceil)`$. The same saving holds at **every fixed** $`a\gt\max(3,\beta+2)`$, for example $`a=\max(4,\lceil\beta\rceil+3)`$. Alternatively for $`g\le G(P)`$ and $`g\le c_0\lg P`$ use any fixed $`a\gt\max(3,\beta+2+c_0)`$. This includes a saving of $`\lg\lg P-O(1)`$ when $`g=\Theta(\lg P)`$. These exponent changes are sufficient, with no converse asserted at the same cap. For a supply only on an unbounded subsequence of indices $`n_0`$, take $`P=16\lfloor n_0/16\rfloor`$ and the same choices truncated to $`g\lt P`$. Formula (1) uses that supplier directly and $`n_0/P\to1`$. Only the corresponding subsequence follows. The unconditional price (2) in [the direct test](local.md#direct-price-without-the-extra-hypothesis) does not meet the growing-gap hypothesis.
