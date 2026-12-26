# One adversarial subfamily forces many witnesses at the upper layer

Keep [the exact filling and parameters](reserve.md), including $`d=D/2`$. A very small **decision** circuit works on the subfamily below. What fails is a broad kind of conversion that also preserves a short list of possible witnesses when positive positions are added. No bound on positive depth or access to the count family is used.

## The low law

Fix $`n=k+g`$ old vertices $H$. Let $`m=\binom n2`$. For each matching $L$ of $g$ disjoint edges inside $H$, take the old graph

```math
x_L=\binom H2\setminus L,\qquad a=m-g .
\qquad (5)
```

All other old edges are absent. For sufficiently large orders $`2g\le n\lt v`$. The $k$-cliques omit precisely one endpoint of each missing edge, and contain every unmatched vertex of $H$. Use the uniform law on this subfamily and the prescribed independent lifts. All these graphs use the *same* outside as before, even for different $L$. The matching $L$ in (5) is in the old graph. The physical price matching of (1) stays fixed.

Fix one upper-sound signed entry. On any event $A$ of probability $`\rho\gt0`$ on these low lifts, choose one accepting proof from the actual lift. Let $T$ be its distinct requested negative labels on the physical matching and $`t=|T|`$. The event and proof are fixed before sampling any additions. They can use all information in the lift. Put $`\bar t=\mathbb E[t\mid A]`$.

Even when $`t\le gd`$ instead of the prescribed $`b=o(d)`$, the forced word $`z(P)`$ of (4) contains a $k$-clique here. For the trimming argument refill in data groups corresponding to old edges **entirely outside** $H$. Their number is

```math
m_0=\binom{v-n}2=\Theta(r).
```

There are $`m_0 d`$ zeros there. After avoiding $T$ there is room for every deletion and $g$ more, since $`m_0d-gd\ge r+g`$ eventually. The other component has fewer than $k$ vertices and there are no cross edges. This gives the same contradiction at $q$ if the forced word has no clique.

## What a short witness list means

At each physical upper graph $Y$ used below, allow any list of subsets of $H$, each of size at most $s$, with $`g\le s\le n`$. Call such a subset a **pool** of possible omissions. For every selected proof with $`t\le gd`$ that survives on $Y$, require that some pool contain $`H\setminus Q`$ for some $k$-clique $Q$ in that proof's forced word. Both the pool and $Q$ may be different for different proofs. The list itself may use every bit of $Y$, but must be the same for every origin leading to that $Y$. No requirements are imposed on proofs outside the selected event.

At $`s=g`$ this is a list of actual clique choices. A larger pool can stand for all $`\binom{s}{g}`$ choices within it. Any upper bound on the number of distinct surviving proofs is also a list bound, since one can take a clique separately from each forced word. More generally **any** list whose pools contain the omissions of a clique of the originating $`x_L`$ for each surviving origin suffices for the lower bound, even without using (4). This covers a positive transfer of a clique certificate with a signed guard when all of the guard's own requests are included in $T$. It does not require an arbitrary decision circuit to have such a short list.

## Hide only part of the matching

Choose $`1\le h\le g`$. Give $L$ a uniform random ordering and for now fix a particular set of $h$ indices. Raise one uniformly chosen zero in the data group of each corresponding missing edge. Also raise $`g-h`$ uniformly sampled distinct zeros among the $`m_0d`$ outside-component zeros. All these choices are mutually independent apart from the indicated sampling without replacement. This is a genuine graph of weight **exactly** $q$. It is true, which is permitted. Only the proof of (4) used upper rejection.

Given the $`g-h`$ unraised edges, the hidden $h$ form a uniform matching on the remaining

```math
n'=n-2(g-h)
```

vertices. They are **independent of the entire presented upper graph** under this conditioning. A uniform $d$-set plus a uniform extra position is a uniform $`(d+1)`$-set, exactly as in a group already high. All other positions, including the filler, have a distribution independent of the hidden matching. Do not condition on $A$ in this assertion.

Every pool capable of witnessing an origin spends at least $`g-h`$ positions on the unraised edges. On the remaining vertices it must contain a transversal taking one endpoint of every hidden edge. If each endpoint choice is given by a fixed binary vector after random ordering and orientation, the resulting $h$-set is uniform. Union over the $`2^h`$ choices gives the bound

```math
\pi_h(s)=\min\left(1,\ 2^h
\frac{\binom{s-g+h}{h}}{\binom{n-2(g-h)}h}\right).
\qquad (6)
```

In particular at $`s=g`$ this is exact for an eligible pool using one endpoint on each unraised edge. Thus for this set of indices the unconditional probability of any represented origin is at most $`J\pi_h(s)`$, where $J$ bounds the **expected** list length in this experiment. A worst-case bound suffices. The estimate also applies when the list uses independent randomness and representation is required for every random seed.

## Compare with actual negative price conditional on success

Simultaneously sample an independent mark for each of the $g$ missing edges and the same $`g-h`$ fillers for all choices of index set. Given a low lift and selected proof, the expected number of blocked marks on missing edges is at most $`t/d`$. Each requested zero can obstruct just its own group, and there with probability $`1/d`$. Write $`c=g-h+1`$. If at least $c$ marks are blocked, fewer than $h$ remain. Otherwise some $h$ indices are all clear. When $`t\le gd`$ the independent fillers hit $T$ with probability at most $`g^2/m_0=\epsilon`$. Therefore the probability of at least one surviving choice for a selected proof of price at most $`gd`$ is at least

```math
(1-\epsilon)\max(0,1-t/(cd)).
\qquad (7)
```

The right side vanishes at higher prices, where we need no representation. Integrate this lower bound on $A$. Union bound (6) over the $`\binom gh`$ fixed index sets *before* conditioning on success. We obtain

```math
(1-\epsilon)\rho\max\left(0,1-\frac{\bar t}{(g-h+1)d}\right)
\ \le\ \binom gh J\pi_h(s).
\qquad (8)
```

The maximum can be kept by convexity or by the two separate lower bounds zero and the expectation without truncation. For $`h=g`$ take $`\epsilon=0`$. [Hits.lean](Hits.lean) checks the mark-loss inequality, disjoint allotments and list union bound as finite statements.

## Consequences at the prescribed gap

1. With cheap proofs take $`h=g`$. On the **same distribution** of upper lifts of the complete host, any list that represents these successes has

```math
\mathbb E |\mathcal L(Y)|\ge (1-b/d)\rho\frac{\binom n g}{2^g\binom s g}.
\qquad (9)
```

In particular $`s=g`$ and $`\rho\ge N^{-L_0}`$ force $`2^{\Omega((\log N)^{3/2})}`$ simultaneous choices on some genuine upper input. This applies even if one only asks for distinct **forced words**. Choose any clique separately from each forced word to obtain a list. With $J$ polynomial, even $`s\le n^{1-\delta}`$ for fixed $`\delta\gt0`$ is impossible. Indeed $`\binom s g/\binom n g\le(s/n)^g`$.
2. Suppose instead $`s\le n^{1-\delta}`$ and $`J\le N^{C_0}`$ in all the experiments, with $`\rho\ge N^{-L_0}`$. For fixed $h$, (6) is at most $`(4n^{-\delta})^h`$ eventually, and $`\log N/\log n\to 2p`$. Choose a **constant** $h$ with $`\delta h\gt 2p(C_0+L_0)+2`$. Then $`\binom gh J\pi_h(s)/\rho=o(1/g)`$. Equation (8) gives

```math
\bar t\ge (g-O(1))d.
\qquad (10)
```

This is a conditional mean for the actual selected proofs. A polynomial list of different entries can be handled by summing their pool counts and using the chosen proof of the winner. An unbounded implicit choice of proofs in a DAG is not a polynomial list of witnesses.
3. For $`s=g`$, (9) also bounds a proposal to decode an ordinary witness by paid dual output guards that must give at most polynomially many clique choices on the upper lifts. Include the guard leaves in the selected proof. The bound permits arbitrary additional computation depending on the upper graph, even without charging it. A decision with no persistent witness requirement is treated separately below.

## Matching upper controls

Let $`G_e`$ be the data threshold $`[|X_e|\ge d+1]`$ for each old edge $e$ of $H$. First take just

```math
\left[\sum_{e\subset H} G_e\ge m-g\right].
\qquad (11)
```

Here and below the sum ranges over two-element subsets. This circuit wins *every* lift of (5) with zero negative leaves. In fact it is sound on the whole layout, since removing one endpoint of each of at most $g$ missing edges leaves at least $k$ vertices. Count $`O(m D^2+m^2)`$ positive binary gates by prefix thresholds. It also works after the positive decoder on the promised interval. For the following proof-level control one may use the raw positives directly. For preservation of explicit **output** guards the decoder agrees on both tested weights.

For any $`0\le h\le g`$ require, in addition, identification of the first $`u=g-h`$ absent edges of $H$ in fixed order. If $`u=0`$, skip this step. Otherwise OR over the possible last location $j$ with the following guards.

* Location $j$ is absent, using the threshold of $d$ negative leaves in its group.
* Before $j$ at least $`u-1`$ are absent by the same tests, and at least $`j-u`$ are present by the $`G_e`$ tests. Locations start at one.

This fixes the exact prefix through the $u$-th absence. The conjunction with (11) covers every low lift, and a proof costs exactly $`ud`$ negatives using the branching threshold recurrence. Reuse the group tests and pay even $`O(m^3)`$ gates for all prefix tests, including combining every guard. On an accepting upper input its first $u$ missing edges are uniquely determined. Every surviving proof of the specified kind excluded these same $u$ edges from its forced word. The threshold proof in (11) guarantees that at most $h$ further host edges can be missing from that word. In fact the same forced-word guarantee holds after the positive decoder. Trim this low proof as above and refill outside the host. At the resulting upper graph the decoder is exact, so (11) must hold on the trimmed host. Its forced word must contain at least the original number of host edges and is therefore exactly $`x_L`$.

Take a fixed endpoint of each prefix omission. Pad this vertex set to size $u$ by fixed ties. Add a pool from any family of $`(s-u)`$-sets covering all $h$-sets on the host. For each proof some resulting union contains a transversal of all its missing edges. Removing $g$ vertices inside that union, padding when necessary, gives the clique. For $`h=0`$ use one pool. For $`h\gt0`$ a family of size at most

```math
\left\lceil \frac{\binom n h}{\binom{s-u}h}
\left(1+\ln\binom n h\right)\right\rceil
\qquad (12)
```

exists by independent uniform draws and the union bound. When the union has fewer than $s$ distinct vertices, pad it to $s$ first. For $`s=g`$ one can simply use every $h$-set, giving $`\binom n h`$ choices. All pools can be produced from the prefix tests by paired ordinary gates on the prefix signs, with the appropriate last-location guards. Each selected prefix has signs only for its first $u$ absences and the earlier positives. One can take an endpoint per absence and pad by prefix sums on the membership flags. An upper slot list of length $J$ costs at most $`O((J+1)(m+D+1)^5)`$ further gates by duplicating these Boolean operations even for every location and slot. Charge the list if it is produced. The decision circuit (11) itself does not need a list.

Thus $`h=0`$ gives a unique stable clique choice at price $`gd`$. Fixed $h$ saves $`hd`$ at polynomial list price. At price zero, (9) and (12) with $`h=g`$ give the same polynomial feasibility boundary

```math
g\log(n/s)=O(\log N).
\qquad (13)
```

For sufficiency use $`\binom n g/\binom s g\le (en/s)^g`$. The lower bound is a tradeoff for preserving witnesses. It does not obstruct unrestricted use of (11) as a Boolean answer.

[Finite matching, mark and cost checks](hits.py)
