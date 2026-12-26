# Buying all choices when the request list is short

There is a direct circuit consequence of small negative proofs. Use the [same seed, signed gates and notation](requests.md#setup-and-exact-scope). Let $p$ be any integer in $`[2am,3am]`$ for the same sufficiently small constant $a$. Take a paid list of signed sources $`P_i`$ of total size $s$ including one unit per entry. Assume that **each** yes word $z$ of weight $p$ admits some $i$ and $`T\subseteq[m]\setminus z`$ with $`|T|\le t`$ and $`P_i(z,T)=1`$. The implementation and proof can vary with $z$. Here $`0\le t\le k`$.

For every fixed set $F$ of $p$ coordinates there is a positive circuit on the remaining inputs of size at most

```math
(s+1)m^{O(1)}\,2^{O(t\log(1+k/t))} .
\qquad (1)
```

Take the exponent to be zero for $t=0$. It accepts every $x$ with $`h(F\cup x)=1`$. Under [signed soundness (3)](requests.md#setup-and-exact-scope) for $`B=[m]`$ it rejects every $x$ with $`|x|\ge m/3`$ and $`h(F\cup x)=0`$. With signed rejection on all seed negatives it computes the **entire** restriction $`h(F\cup x)`$. No conditions on the substituted positive simulator outside its own endpoints are used.

## Relation to negation width

[Jukna and Lingas, STACS 2019, Lemmas 2.2, 2.3 and 3.1, Theorem 1.6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=6) already extract positive circuits by setting random variables to zero, killing remaining negative literals and ORing paid copies. Their hypothesis bounds the number of negated variables in a term witnessing each prime implicant. See also the [journal version](https://doi.org/10.1016/j.jcss.2022.05.003). The numbering here refers to the conference version.

For exact implementations the connection is direct. Form a signed circuit for $`h(F\cup x)`$ by ORing all sources on $`(F\setminus D)\cup x`$ with complementary signs, for all the paid $D$ below. This includes $`D=\varnothing`$ and every other copy computes a minorant. For a minimal true free support $U$, one witness in $`F\cup U`$ uses exactly $U$ outside $F$ by minimality. Remove $`|U|`$ pins avoiding that witness to get a word of weight $p$. Its short proof gives a term on the free bits with at most $t$ negated variables. Its positive support must be all of $U$, since otherwise the same proof succeeds on a proper subset. Thus the dense assumption induces bounded negation width on this restriction. The direct calculation below also handles high-no soundness, keeps the masks small and tunes their density to $t$ and $k$. The basic restriction and OR step is prior work.

## Two mask families

For each integer $`0\le j\le k`$ buy $O_a(m)$ sets $`D\subseteq F`$ of size $j$ so every subset of $F$ of size at most $k$ is avoided by some such $D$. A uniform $j$-set avoids any specific one with probability at least $`(1-k/(p-j+1))^j=\Omega_a(1)`$ since $`k^2/p=O_a(1)`$. Independent repetitions and a union bound over $`2^m`$ sets suffice.

On the free positions buy a family of masks $Z$ of size at most $m/4$ **per mask**. For each disjoint pair $U,V$ there with $`|U|\le k`$, $`|V|\le t`$, some mask avoids $U$ and contains $V$. If $t=0$ use just the empty mask. Otherwise include each position independently with probability $`\theta=t/(8(k+t))`$. The desired inclusions and exclusions have probability at least

```math
\theta^t(1-\theta)^k\ge 2^{-O(t\log(1+k/t))}.
```

Conditional on those events the expected size is at most $`t+m/16`$, so at least half the successes obey the size cap eventually. A union bound over at most $`4^m`$ pairs gives a family of size at most $`O(m)2^{O(t\log(1+k/t))}`$. Both families are fixed before seeing $x$.

## The actual positive circuit

For every triple $i,D,Z$ from the paid lists build a copy

```math
P_i\big((F\setminus D)\cup(x\setminus Z),\ D\cup Z\big)
\qquad (2)
```

and OR the results. These are positive restrictions of the signed DAGs with **constant** negative inputs. The binary ORs and all copies fit (1). No oracle for the proof, its list length or any witness is wired in.

If $`h(F\cup x)=1`$, choose one witnessing image $S$. Put $`U=S\setminus F`$, $`j=|U|`$ and take $D$ of size $j$ avoiding $`S\cap F`$. The word $`z=(F\setminus D)\cup U`$ has weight exactly $p$ and contains $S$. Choose any promised short proof there. All its requested negatives in $F$ belong to $D$. A mask $Z$ can avoid $U$ and contain all requests outside $F$. Both lists of inputs in (2) therefore dominate the ones in that proof.

If $`h(F\cup x)=0`$, the positive word in every copy is still a no. The constant negatives in (2) are bounded by the true complementary bits of that word. Thus full signed rejection suffices. For $`|x|\ge m/3`$ its weight is at least $`m/3-m/4=m/12`$, so the high-no version also suffices. This proves the claim.

## Why some such restriction is hard

A dense set of one pins could itself contain a whole image. We need existence of a hard choice of $F$. A uniform $F$ of size $p$ and an independent uniform ambient word $N$ satisfy

```math
\Pr[h(N\cup F)=1]\le m^c\left(\frac{1+p/m}{2}\right)^{k/2}
=2^{-\Omega(k)} .
\qquad (3)
```

For a fixed support $S$ expand $`\mathbb E 2^{|F\cap S|}`$ as a sum over subsets of $S$, each included with probability at most $`(p/m)^{|T|}`$ for the corresponding subset $T$. This gives (3) by the seed margin. Fix an $F$ meeting that average bound. A proposed positive separator, read on the whole cube ignoring $F$, accepts the random polynomial image with probability $`1-o(1)`$. It accepts $N$ with probability $`2^{-\Omega(k)}`$ since $`|N\setminus F|\lt m/3`$ is exponentially unlikely. The [CKR closure estimates at the original seed parameters](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md#the-external-approximation-input) force size $`2^{\Omega(c)}`$. Indeed, for size at most $`2^{u/4}`$ the approximant has vanishing positive loss and uniform acceptance below $`2^{-u/2}`$, hence has no minterms. Here $`u=\Theta(c)`$ is the even trimming cutoff there. This uses no independence after fixing the pins.

Consequently $`\log(s+1)+t\log(1+k/t)=\Omega(c)`$. At $`s\le n^C`$ for any fixed $C$, this forces $`t=\Omega(c/\log\log m)`$ since $`k/c=\Theta(\log m)`$ and $`t\log(1+k/t)`$ is increasing. In particular $t=O(L)$ already contradicts the bound, as $`L\log\log m=o(c)`$. This direct compilation is weaker numerically than the [disclosed-pool argument](requests.md), but exhibits the cheap circuit that would be obtained from short proofs. The existential dense pinning here differs from the [arbitrary sparse pins](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md). [HOST's filler calculation](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/barrier.md#a-clipped-boundary-limits-what-one-wire-can-forget) uses the same averaging operation at a different pin count.

**Finite check.** [pins.py](pins.py) takes all increasing functions on one through four bits. Its signed test has one term per true word requesting its positive bits and the first $t$ absent bits, or all if fewer. On disjoint signs, if the term for a smaller word fires, those first absent bits persist, so the term for the supplied positive word fires too. The script buys every relevant deletion and zero mask at these small lengths. Run `python3 -B pins.py` here. It checks 952 parameter cases, 12,129 restricted words and 115,684 copy evaluations. The sampling bounds in (1) and (3) remain hand proofs.
