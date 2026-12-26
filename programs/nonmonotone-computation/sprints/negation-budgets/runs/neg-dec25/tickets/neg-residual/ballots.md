# When can one common input defeat both hard residuals?

**One-coordinate test.** Consider the OR of two total monotone ballots, with private bits $`X,Y`$ and one common bit $w$. Use the [single-output DAG model](faces.md). At size budget $S$, write $M$ for monotone gate complexity and call a slice hard if $`M\gt S`$. Suppose each ballot separately has size at most $S$ with at most one NOT.

* If some fixed value of $w$ makes **both** slices hard, the joint OR needs at least two NOTs at size $S$.
* Otherwise a circuit of size at most $4S+8$ using at most one NOT exists for the whole OR. The constant slack is explicit. There is also a family of examples below where the two outcomes differ at **the same** size budget, changing only which input is shared.

This concerns a common coordinate of general ballots. The [matching-square result](matching.md) concerns ordinary edge panels without modifying their decision rule.

## Why the location matters

[Fathi, working paper of 23 December 2026](https://zenodo.org/records/25582128), Lemmas 7–8 and Theorem 9, pp. 8–10, charges the sum of the minimum rank widths of disjoint endpoint-preserving ballots for any quota, at the same budget per cut. A circuit of size at most $S$ supplies all cuts of twice the rank of its attained NOT-input transcript plus the output, each at monotone cost at most $S$. A hard ballot needs positive width. For a common hard slice, fixing $w$ leaves independent nonconstant monotone ballots, so both preserve endpoints. The OR needs at least three transcripts, exceeding what one NOT supplies. The same reasoning applies to repeated copies of a ballot sharing the same port whenever either slice is hard. Indeed if both slices had monotone size at most $S$, one ballot would have monotone size at most $2S+2$ by positive interpolation in $w$.

Here is the two-ballot step directly. Restrict to the common setting and suppose there are at most two transcripts. Let $`r=0,1`$ be their ordered ranks (just zero for one word). The two monotone cuts $`[2r+T\ge1]`$ and $`[2r+T\ge3]`$ cost at most $S$ each by the backward sweep of Lemma 7. With the second block zero, some first-block no input has rank one, or the first cut computes the first hard ballot. Keeping that input and increasing the second block preserves rank one by monotonicity. The second cut then computes the other hard ballot. Both alternatives contradict the cap.

For comparison, Fathi's p. 11 repeated-ballot example uses majority of three copies of $`x\land(\neg y\lor z)`$ on identical inputs. All three collapse to that nonmonotone function. His Proposition 11 supplies a common **upper** construction even on overlapping inputs. Neither the collapse nor the upper construction proves the one-coordinate test.

To prove the second case, first handle a ballot with two easy slices by positive interpolation, using the other ballot as supplied. Otherwise each ballot has a hard slice, necessarily at opposite settings. Exchange labels as needed. The two ballots at $w=0$ are $`G(X),V(Y)`$, and at $w=1$ are $`U(X),H(Y)`$, respectively. Thus $`G\le U`$, $`V\le H`$, and $`U,V`$ have monotone size at most $S$. Take the restricted circuits for $`G,H`$. If both have a NOT, let their monotone inputs be $`a,b`$. Supply both consumers, including **all** fan-out, with the same bit

```math
z=\neg\big((U\land a)\lor(w\land b)\big).
```

Denote the simulated results by $`\widehat G,\widehat H`$. Output

```math
V\lor(U\land\widehat G)\lor(w\land\widehat H)\lor(U\land w).
```

For $`(U,w)=(1,0)`$ the first simulation is correct and only it is needed alongside $V$. For $`(0,1)`$ the second is correct and dominates $V$. At $`(0,0)`$ the answer is $V$ since $`G\le U`$, and at $`(1,1)`$ it is one. Replacing two NOTs by three binary gates and one NOT costs two additional gates. The output uses six. With at most one NOT in the two circuits combined, just retain it. More generally one can pair the NOTs in their respective topological orders, keeping any surplus unpaired. At each step the two cases requiring a simulation receive the correct next answer by induction. The NOT count is the maximum of the two, with two additional gates per pair and six output gates beyond the four supplied circuits.

## A sharp change at a fixed polynomial cap

For every fixed $`D\gt1`$, at unbounded lengths $N$ there are **identical** monotone ballots on $`(N+1)/2`$ inputs sharing exactly one input. Every bit is essential in the joint function. With cap $`S=N^D`$ the following two wirings have different minimum NOT counts and transcript counts. Let

```math
h(a,b,X)=b\land(a\lor F(X)),\qquad
\begin{aligned}
T_{\rm same}&=h(w,b,X)\lor h(w,c,Y),\\[0pt]
T_{\rm cross}&=h(w,b,X)\lor h(c,w,Y).
\end{aligned}
```

Here $F$ preserves endpoints, $`M(F)\gt S`$, and $F$ has a one-NOT circuit of size $L$ with $`2L+20\le S`$. Its construction follows below. Both joint functions and each ballot restrict to $F$. At $w=0$ and $b=c=1$ the first wiring gives the OR of independent copies of $F$. The second wiring exposes $`F(X)`$ at $`w=0,b=1`$ and $`F(Y)`$ at $`w=1,b=c=0`$. These settings also witness dependence on all data bits when $F$ is essential in each bit. In the first wiring set $w=1$ to see $`b\lor c`$, or take $`b=1,c=0,X=0`$ to see $w$. In the second set $`w=0,X=1`$ to see $b$, or $`b=0,Y=0`$ to see $`w\land c`$.

* **Same port.** Exactly two NOTs and three transcripts suffice and are necessary. Necessity is the common-slice argument. For the upper bound, given the two original NOT inputs $`a_1,a_2`$, invert $`a_1\lor a_2`$ and $`a_1\land a_2`$, obtaining $`l,d`$. Recover $`\neg a_1=l\lor(a_2\land d)`$ and symmetrically $`\neg a_2`$. There are at most three ordered input words. The two copies of $F$ without their NOT gates, eight gates to obtain the complements and five outer gates cost at most $2L+11$.
* **Opposite ports.** Exactly one NOT and two transcripts suffice and are necessary. Use the single signal $`g=(b\land a_1)\lor(w\land a_2)`$ and feed its complement to both copies. Output $`(b\land\widehat F(X))\lor(w\land(c\lor\widehat F(Y)))\lor(b\land w)`$. This is the preceding four-case calculation. The cost is at most $2L+8$. A constant transcript would make a monotone implementation possible by substitution, contradicting the restriction to $F$.

Thus **every** face fixing this explicit first signal in the second wiring has monotone size at most $2L+7$ after substitution. Even choosing the residual adaptively cannot retain a function harder than the cap. This answers the completion objection to the weight-only adversary for this ballot family. It says nothing comparable about a one-NOT completion for unmodified perfect matching.

## Supplying the gap without assuming cheap optimal cuts

Use the bisection in [Fathi, Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21). The underlying published input is [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1, v2, 6 November 2025](https://arxiv.org/pdf/2507.16105v2#page=1), [STOC 2026](https://doi.org/10.1145/3798129.3800824), giving monotone size at least $`2^{m^{1/6-o(1)}}`$ on $m$ square adjacency bits. This comparison needs no sparse-host assumption.

For matching truncated to a weight interval $I$ (zero below, one above), write $`F_I`$ for the result and $`C(I)=m^2+M(F_I)`$. Bisect the full interval and descend through the costlier half to a singleton, where cost is polynomial by the missing-literal trick in [faces.md](faces.md) and ordinary polynomial-size matching. Along $`O(\log m)`$ splits the ratios telescope. At some split into lower and upper intervals $`I_-,I_+`$,

```math
K=\max(C(I_-),C(I_+)),\qquad C(I)/K\ge 2^{m^{1/6-o(1)}}.
```

Use $`r=[|X|\ge\min I_+]`$. Then $`F_I=F_{I_+}\lor(F_{I_-}\land\neg r)`$ uses at most $5K$ gates for large $m$, including the quadratic threshold table. Both endpoints of $`F_I`$ are correct, and transitivity under row and column permutations makes every bit essential. $K$ itself might be superpolynomial in $m$.

Choose the least odd $`N\ge\max(2m+3,(32K)^{1/D})`$. Conjoin $`F_I`$ with $`(N-3)/2-m`$ new private bits to obtain $F$. These bits are essential and all can be fixed high to recover $`F_I`$. For sufficiently large $m$, $`2L+20\le 10K+N+20\le N^D`$ since $`D\gt1`$. Conversely $`N^D=O_D(m^D+K)`$, so $`M(F)\ge C(I)-m^2\gt N^D`$. This is a nonuniform **fixed-cap** separation along unbounded lengths. It gives neither efficient selection of the interval nor a separation against every polynomial for a single padded family.

## Verification and attribution

[Ballots.lean](Ballots.lean) checks the active simulated answer, the four cases with arbitrary response functions, and the two-complement identities. [Replay](verify_lean.py) uses Lean 4.19.0 at trust zero. `Ballots.active` and `Ballots.joint` report only `propext`. `Ballots.aligned` has no axioms. The size accounting, passage to ordered DAGs, transcript lower bound and padding are hand arguments. Compare the [separate selector work](https://github.com/amcnamara/research-complexity/blob/b1047840ffb043a7c64ef96872635beac7dcfee4/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share/proof.md) on recovering vectors. This example fixes a scalar OR and changes one identified input.

The local comparison at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1` used the [source ledger](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/2026-12-25-circuits/README.md), the relevant passages in the Fathi, Kardeş, Thompson and Nunley texts, the program index and searches for first inversion, shared inversion, repeated ballots and negation bounds. The pinned Fathi PDF matched the ledger hash. S2AG CS v2 (10 November 2026) and arXiv updates through 23 December had incomplete citation links, particularly for the two Zenodo deposits. The citation check included the Rao title, the matching arXiv and published identifiers, and Kardeş's arXiv and DOI records. Several local semantic shards had stale vectors. Live searches returned Kardeş v1 and the September Rao manuscript, but the two Zenodo records and Cruz's ECCC text were unavailable in that pass. Later revisions, parallel proofs and priority remain unresolved. No independent review is claimed.
