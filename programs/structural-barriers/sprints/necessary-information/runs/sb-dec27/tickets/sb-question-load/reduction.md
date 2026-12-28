# What remains equivalent at the exact first budget

Use [the finite exact model](controls.md), $`p(w)=\lfloor w^{3/4}\rfloor`$ and $`q_T(p)`$ for the best report length on a task $T$ with the indicated first budget. Put

```math
\tau(T)=W_2(T)/w,\qquad \rho(T)=q_T(p(w))/w^{1/4}.
```

Both quantities are finite. One rectangle per question suffices at load one, and sending the labels of greedy supplier representatives costs at most $w$ bits.

**Equivalence.** The following uniform assertions stand or fall together.

1. $`\rho=O(1)`$ when $`\tau\le2`$.
2. $`\rho=O(\tau)`$ on all tasks, with no load assumption.
3. There is no sequence with $`\rho\to\infty`$ and $`\tau\to1`$ meeting **all** the adverse tests below.

The adverse tests in the third statement are as follows, where $w$ denotes the weight of the tasks being tested.

* Every cover of weight at most $`2w`$ has load at least $`2-O(1/w)`$ somewhere and some supplier seeing weight $`\Omega(p(w))`$.
* For every fixed $`\delta\in(0,1]`$, every such cover and every supplier order have [exception weight](exceptions.md) $`L=\Omega(w)`$.
* Even after one enlargement preserving disjoint supports the [mixed cost](protected.md) is $`\Omega(w^{12/11})`$. In particular the integer count divided by $w$ diverges on the original relation.

This gives a reduction at the boundary of the restriction. The second statement still allows a growing factor $`\tau`$. It is weaker in its conclusion than the unrestricted target $`\rho=O(1)`$.

## Construction from a putative divergence

The second assertion implies the first. The first excludes the sequence in the third since eventually $`\tau\le2`$. Suppose now that the second fails. Take a sequence with $`\rho/\tau\to\infty`$, suppressing task subscripts. Necessarily $`w\to\infty`$ since $`1\le\tau`$ and $`\rho\le w^{3/4}`$.

Choose a power of two $b$ between $`\sqrt{\rho\tau}`$ and twice that value. Use

```math
r=2^{16} b^3,\qquad B=rbw.
```

Thus $`\tau/b\to0`$, $`\rho/b\to\infty`$ and $`\log r=O(\log w)`$.

Make a single task with the following supplier coordinates, each admitting a new dummy value that answers no questions. A supplier word may take independent values on all coordinates. The observer specifies a coordinate and an observer input there. The reader specifies a coordinate and a question there. Require agreement of coordinates in the observer promise and use the indicated component relation at that coordinate on the supplier side. All answers and separate maps on legal inputs use the indicated coordinate's task. In particular the separate bit can be evaluated using the observer's coordinate, with a default for a dummy.

* Use $r$ copies of the original task.
* Use a coordinate with $`H=\lfloor B\rfloor`$ suppliers. Questions are all individual suppliers and all pairs, admitting just those named. Its weight is $H$ by the singletons. One rectangle per supplier has load at most two. Use a constant answer and an observer permitting all its questions.
* Use the [protected relation](protected.md#a-relation-with-protected-pair-questions) alone, with $g$ the largest even integer such that $`g^{11/2}\le B/2`$. Use a constant answer and allow every question at this coordinate. Its weight is asymptotic to $`B/2`$, and its load-two cover costs that weight plus $`o(B)`$.
* Use [ordinary indexing](controls.md#load-one) with $h$ the largest even integer at most $`B^{1/4}`$, and $`h^3`$ rows. It has weight $`h^4`$ at load one.

These are simultaneous supplier coordinates, with the requested coordinate unknown when choosing the first message. Weight adds exactly. Extend each rectangle as a cylinder for the upper bound. For the lower bound restrict to the suppliers with exactly one nondummy coordinate. A rectangle meeting these rows cannot serve two coordinates on them. This argument applies also to the capped weight. Thus the new weight $W$ satisfies

```math
B/2\le W\le 4B,\qquad W_2(\mathrm{new})-W
\le rW_2(T)+o(B)=o(B).
```

All bounds here and below are for sufficiently large members of the sequence.

## Preserving the optimized cost

We prove the following direction for the first and second maps optimized together.

```math
q_T(p(w))\le q_{\mathrm{new}}(p(W))+\log_2 r. \qquad (6)
```

This adapts the [coordinate projection argument](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/transfer.md#repetition-with-the-observer-choosing-a-row) to an unbounded ratio of weights. Fix any protocol at $`p'=p(W)`$. Set all three added coordinates to their dummy and restrict the other coordinates to $`X^r`$. For each first cell $`F_t`$ and each original coordinate $j$, the rule sending the new report on $`(t,(j,y))`$ and reading it on $`(j,z)`$ is correct on the projection of $`F_t`$ to $j$. Enlarge the projection to all original suppliers on which that rule is correct. The resulting $`C_{tj}`$ is an intersection of complements of original supports. Specifically exclude each question support where some permitting $y$ makes the rule disagree with $`D_1(y,z)`$.

For every probability $`\pi`$ on $X$, some $`F_t`$ has $`\pi^{\otimes r}`$ mass at least $`2^{-p'}`$. The product of the masses of its enlarged projections is at least that large. Hence some $`C_{tj}`$ has mass at least $`2^{-p'/r}`$. Finite minimax gives a law on such pairs $`(t,j)`$ covering every supplier to at least this probability.

The ranges of pairs containing a supplier have VC dimension at most $w$. If a family of pairs is shattered, choose a supplier excluded from just each respective class. A question witnessing this exclusion is missed by all the other chosen suppliers, so the isolated incidences require disjoint units of weight. [The earlier Lean verification](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/Projection.lean) applies to this projection and dimension step. By [finite sampling](https://github.com/amcnamara/research-complexity/blob/7136a487f10e3d50753f4182551f74229aacc842/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact) with half the covering probability as additive error one needs at most

```math
O\big((w+1)(1+p'/r)2^{2p'/r}\big)\le2^{p(w)}
```

pairs in a public covering list. Indeed $`2p'/r\le 2\cdot4^{3/4}b^{3/4}r^{-1/4} w^{3/4}\lt w^{3/4}/2`$. The constants in sampling are absolute. The supplier sends the first containing list index. The observer obtains $t$ and $j$, and sends the new report and the coordinate in $`\log_2 r`$ fixed bits. The reader needs no other information. This proves (6).

It follows that

```math
\frac{q_{\mathrm{new}}(p(W))}{W^{1/4}}
\ge \frac{\rho w^{1/4}-\log_2 r}{(4rbw)^{1/4}}
\longrightarrow\infty,
```

since the denominator is an absolute constant times $`bw^{1/4}`$. This step would not follow from an example exhibiting an expensive particular map.

## Checking all adverse tests

Fix any cover of weight at most $`2W`$. For each pair question in the coordinate with $H$ suppliers let its crossing weight be the weight of terms mentioning that question whose left side has both endpoint values in that coordinate. Each such term can cross for just one pair, so the sum of crossing weights is at most $`2W`$.

For any two suppliers projecting to opposite endpoints of a pair, covering both incidences to unit weight requires load at least two minus the crossing weight. Some pair has crossing weight $`O(1/W)`$. Moreover for fixed $`\delta\gt0`$ only $`O(W/\delta)`$ pairs have crossing weight at least $`\delta`$. No matter which order chooses the first supplier, every other pair has an exceptional incidence at the opposite endpoint. Each rectangle inside the relation touches at most $`H-1`$ pair questions of this coordinate. Covering one exceptional incidence per such pair requires $`\Omega(H)=\Omega(W)`$ weight even if the rectangle cover is unconstrained elsewhere. This proves the assertion about $L$ for all orders and all the indicated covers.

For the supplier load, restrict to ordinary indexing words with other coordinates dummy. Take the uniform law on the $`h^{h^3}`$ words with all rows nondummy. Each word has $`h^3`$ incidences. A term with $s$ indexing questions that meets this slice fixes $s$ distinct rows. Its expected incidence contribution per unit of weight is at most $`s h^{-s}`$. For $`s\ge2`$ this is at most $`2/h^2`$. All such terms together contribute at most $`4W/h^2=O(h^2)`$. Thus on some supplier the weight seen from terms with a single indexing question is $`\Omega(h^3)=\Omega(p(W))`$.

Finally, within the protected coordinate all originally disjoint question supports there stay disjoint in the product. The group and membership questions still prevent each excluded principal incidence on the corresponding slice after any allowed enlargement. Restricting a proposed mixed cover to that slice therefore leaves the [simultaneous omission lower bound](protected.md#lower-bound-for-all-mixed-representations) intact. It costs $`\Omega(g^6)=\Omega(W^{12/11})`$. The same proof works even if a block meets several coordinates, since only its questions in the protected coordinate are used.

This constructs the sequence forbidden by the third assertion and completes the equivalence. The added tests can coexist with any putative divergence of $`\rho/\tau`$. Hence meeting those tests alone would not explain a divergence.

## Which cover is tested by a fixed partition?

The [earlier sharpness example for condition (8)](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/transfer.md#sharpness-of-8-with-every-term-small) already meets this ticket's promise, even with a fixed margin at the right. To check this, keep its exact task, first partition, optimizing **unconstrained** representation, laws and parameters. We only exhibit a second representation witnessing the cap.

Before the color product the two components have weights $`w_0=N+gl+2`$ and $`w_1=64g^4`$ with $`N\sim64g^4`$. By [the list of questions](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/tight.md#completing-the-incidence-matrix-and-proving-optimality) the number of uncolored questions is

```math
Z_0=w_0+w_1+gm+2gm(m-1)=(1+o(1))(w_0+w_1),
```

where $`m=g^{o(1)}`$ is the number of codewords. Start with one full support rectangle per uncolored question. For each independently sampled subset of colors, include a supplier color in the left side if it is sampled and include a question color in the right side if it is absent. Use independent inclusion probability $`3/4`$ per color and weight the cut distribution by $`16/3`$. Omit empty rectangles. Each legal pair of colors has coverage one and each question has load at most $`4/3`$. For the even color counts $`n\to\infty`$ in that example,

```math
(16/3) Z_0\lt 2W,\qquad W=4(1-1/n)(w_0+w_1)
```

eventually. Thus a partition passing (8) on the earlier optimum may still cost $`\Theta(W^{1/4}\ln\ln W)`$ with a private first message, even though another representation allows the [overlap argument](exceptions.md) and optimized cost $`\Theta(W^{1/4})`$. This does not say that (8) holds for the same partition on the new representation.

[Exact finite checks](reduction.py) test the scaling constants on 128 choices of $b$, the crossing charge for every nonempty left side with a second binary coordinate, the indexing expectation on three rows and the biased color construction. The [previous replay](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/transfer.py) tests the projection step on finite binary maps. The asymptotic reduction uses the arguments above.
