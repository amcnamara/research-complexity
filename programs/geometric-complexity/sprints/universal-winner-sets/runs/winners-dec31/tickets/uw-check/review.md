# Independent check of the winner sets

**Confirmed for the stated tests.** One polynomial-bit rational pair per length passes all the prescribed neighborhoods. The size comparisons hold with real lifts. I reviewed the pre-launch [TRANSFER.md](https://github.com/amcnamara/research-complexity/blob/ef29954dbaffc8a15e5f32c394872f33c1d9a726/programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md) linked via `uw-transfer` at `ef29954dbaffc8a15e5f32c394872f33c1d9a726`. This verdict covers the statement on `uw-check` only. I had no prior exposure to the proof. Before opening the brief or evidence I froze tests for prefix ties, shared face restrictions, collision errors and opposing boundary perturbations. The pin covers no subsequent work on the parent ticket.

## Exposure and coordinate count

Write $`L=n^2+1`$ and $`M=\sum_{i=1}^L p_i`$. For fixed $x$, each other word $y$ rules out at most $n-1$ primes by collisions. The product of those primes divides $`\lvert j(x)-j(y)\rvert`$, a positive integer below $`2^n`$. Consequently an outsider has at least $`L-n(n-1)=n+1`$ indicators missing from the union. All those entries cost one and no coordinate earns anything. Every selected word earns zero. Against the other selected words the same argument gives each member a private indicator. Restricting to these indicators gives the identity matrix on the list, proving independence and hence the simplex claim even for the one-word case.

The length is $`D_n=n(n+1)/2+(n+1)M`$. For completeness, in $`\binom{2q}{q}`$ the exponent of a prime $p$ is a sum over powers $`p^i\le 2q`$ of differences $`\lfloor 2q/p^i\rfloor-2\lfloor q/p^i\rfloor`$, each at most one. Thus

```math
2^q\le\prod_{i=1}^q (1+q/i)=\binom{2q}{q}\le(2q)^{\pi(2q)}.
```

Taking $`q=\lceil 4L\log_2(2L)\rceil`$ gives $`\pi(2q)\ge L`$ for large $L$. Hence $`M\le Lp_L=O(L^2\log L)`$ and $`D_n=O(n^5\log(n+1))`$. The phrase “actual dimension” in line 23 is accurate only for the ambient space. The affine dimension is strictly smaller, since the indicators for each prime sum to one.

## Three size comparisons

For $`n\ge2`$ set $`r=\lfloor\log_2 n\rfloor`$ and $`k=2^r`$. Count inequalities in real lifts, with equations and affine maps free. For $W(n)$ minimize the sum of the two costs over fixed nonempty polytopes $R,Q$ satisfying $`R^w=U_n^w+Q^w`$ at every price with exactly $k$ winning words. For $V(K)$ require the full identity $R=K+Q$. These minima exist by the trivial zero summand and well-ordering of finite row counts.

1. **$`V(C_{n-r})\le W(n)`$.** Project by $P$ onto the singles and pairs of the first $`d=n-r`$ labels, so $`PU_n=C_d`$. At any price $v$ on this projection, pick a winning prefix $y$. Perturb only the single prices by $`\epsilon(2y_i-1)`$ for $`\epsilon\gt0`$. Each other prefix loses an additional $`\epsilon`$ times its Hamming distance to $y$. Thus $`P^\top v_\epsilon`$ has exactly $`2^r`$ winners, the completions of $y$. Evaluating face equality there gives

```math
h_{PR}(v_\epsilon)=h_{C_d}(v_\epsilon)+h_{PQ}(v_\epsilon).
```

Let $`\epsilon`$ decrease to zero. Continuity holds for each fixed polytope, so the identity extends to every price and separation gives $`PR=C_d+PQ`$. For $n=2$ the zero prefix price ties both prefixes. Approaching it from either sign uses two winners each time, without imposing a condition on the four-way tie. Composing projections adds no rows.

2. **$`W(n)\le V(U_n)`$.** For $`R=U_n+Q`$, equality in the sum of the two objective upper bounds holds exactly when both components maximize. This proves both face inclusions for all prices.

3. **$`V(U_n)\le V(C_{m(n)})`$.** The tag circuit of lines 39–45 has polynomially many wires. All moduli are polynomially bounded, and per prime even retaining all residue flags at each bit position takes polynomial size, with the next residue determined by that bit and the previous residue. The AND penalty at output zero is $ab$ and at output one takes values $3,1,1,0$ on $00,01,10,11$. The NOT square and the two constant penalties have the stated zero sets. Squares reduce to singles on binary points. The negative total penalty up to a constant therefore exposes exactly the convex hull of consistent transcripts, one per input. Keeping the required coordinates gives $`U_n=P C_m^u`$ for this exposing price $u$ and a coordinate map $P$, with $m$ the input and gate count.

For any auxiliary polytope $A$, take the **same** price $u$ on $A$ and $`C_m+A`$. The projected positive face is $`U_n+P A^u`$. In either lift with affine output $F$, imposing $`u\cdot F(z)=h_{F(\mathrm{lift})}(u)`$ keeps the whole preimage by a free equation. Unbounded fibers and nonunique optimizers do not affect attainment in the image. Each projected face costs at most the original rows. This argument only compares real sizes.

## One pair on all the closed balls

For every nonempty list $S$ of at most $n$ distinct words take the zero and minus-one price $`w_S`$ in line 27. Let $`\rho=1/(8D_n)`$. For any selected $x$ and outsider $y$ the exact minimum of their score difference over the closed ball is

```math
\langle w_S,f(x)-f(y)\rangle-\rho\lVert f(x)-f(y)\rVert_1\ \ge\ 1-D_n\rho=7/8.
```

The adverse signs are attainable coordinate by coordinate. Since an outsider exists, an unused indicator exists. Thus $`T=\lVert w\rVert_\infty`$ lies between $`1-\rho`$ and $`1+\rho`$. On a used tag $z$ one has $`2T+4z-T\ge 1-5\rho\gt0`$. On an unused tag $`2T+4z\le -2+6\rho\lt0`$. The clipped mask is exact including both endpoints, even when a different coordinate realizes $T$.

**Collision test.** Take $n=3$ with indices $2,4$. The common bucket modulo two reports the bits of $6$, whose indicator modulo five is absent. More generally, every false payload fails the indicator containment test above, while private buckets supply every true word. Occupancy distinguishes an empty bucket from a private bucket for the zero word. At either radius, moving every coordinate down by that radius makes both listed scores equal and strictly negative. An invalid slot scored as zero would win. Line 57 instead fills invalid slots with a valid word. This preserves the exact set of scores, including ties.

All $M$ slots can be retained. The first-valid selectors use Boolean gates on $0,T$ with a fixed bit pattern for the no-valid case. Outside the tested region one simply evaluates the same signed gates, with no discontinuous branch. For a feature value zero the price clip is zero, and for $T$ it is the full price including either endpoint. These checks give the support on every large ball with the same graph. Prime generation, tag evaluation, selectors and $M$ copies of a $`D_n`$-coordinate score all have polynomial construction cost in $n$.

**Lift audit.** For a maximum the difference $`\max(A+E,C+B)-(B+E)`$ equals $`\max(A-B,C-E)`$. The addition and subtraction identities are immediate. Reusing both components at each wire costs constant extra gates per binary operation. Integer multiples in the mask cost a constant number of additions. Make one flow system per output. Give each gate its total incoming mass, counting both occurrences of a repeated child separately. A sum passes this mass down each arc. A maximum assigns nonnegative parts summing to that mass. With a unit output supply, all masses are nonnegative by induction.

For a fixed price multiply each gate value by its mass. At a sum this equals the total sent value, and at a maximum it dominates that total. Summing cancels every nonleaf contribution and bounds every projected leaf score by the output. Sending all mass to any maximizing child at each maximum gives equality, including at shared gates. Thus both supports are attained. In a graph of $G$ gates the mass across the processing frontier at most doubles per processed binary gate, so it stays bounded by $`2^G`$. The flow systems are nonempty and bounded. Their equations, two nonnegativities per split and leaf projections use polynomially many entries with constant-size integer coefficients when arcs are explicit. This verifies uniform rational bit cost with all sharing charged, independently of any external compilation result.

**Full faces.** For $w$ in the closed half-radius ball and any direction $s$, the supports of $R$ and $`U_n+Q`$ agree at $w$ and along sufficiently small positive steps in direction $s$. Take finite generating lists for both bodies. A point tied at $w$ on one side must be matched in $s$-score or exceeded by a tied point on the other. Otherwise every point opposite it either loses strictly at $w$ or loses on the tie by slope. Finiteness makes those strict losses simultaneous for all sufficiently small positive steps, contradicting equality of support. Exchange sides and apply separation to the two convex maximizing faces. This proves $`R^w=(U_n+Q)^w=U_n^w+Q^w`$. This use of an open neighborhood remains valid on the entire smaller boundary.

## What was verified

[Ray.lean](Ray.lean) proves the finite matching and directional equality steps for arbitrary lists, allowing a different comparison point at every step. Instantiate `Ray` with scores $`B(x)=w\cdot x`$, $`S(x)=s\cdot x`$, $`P_j(x)=B(x)+S(x)/(j+1)`$. A strict base gap persists eventually and a tied gap with larger slope is strict immediately. `Covered` in both directions follows by attaining the equal nearby support values. `Top` specifies the common base maximum and attained directional maxima on each tied list. These geometric premises, scalar order laws, separation, the circuit and the size comparisons are hand arguments. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for both checked declarations.

[replay.py](replay.py) independently enumerates the binary feature supports and aggregated payloads. It checks the penalty truth tables, band extrema, private indicators, false candidates, exact worst-case margins and prefix multiplicities at all ternary prefix prices for these lengths. It does not build the lifts.

| $n$ | $`D_n`$ | Lists | Member–outsider comparisons | False payloads rejected | Unique / tied best prefix |
|---|---|---|---|---|---|
| 2 | 87 | 10 | 36 | 0 | 2 / 1 |
| 3 | 522 | 92 | 1,232 | 35 | 14 / 13 |
| 4 | 2,210 | 2,516 | 112,800 | 4,238 | 14 / 13 |

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-check
python3 -B "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ray.lean")
node graph/github_math.cjs "$d/review.md"
```

## Attribution and scope

* [Eppstein, Goodrich and Hirschberg, Lemma 1, pp. 1362–1363](https://ics.uci.edu/~dhirschb/pubs/cgta.pdf#page=3) gives the disjunct residue tests. Here $`N=2^n`$ and the sparsity is at most $n$, with product of moduli exceeding $`N^n`$.
* The accompanying bit rows and rejection of false candidates have a direct precedent in [Cheraghchi and Ribeiro, v3, pp. 15–17, Lemmas 20–21 and Algorithm 3](https://arxiv.org/pdf/1901.02852v3#page=15) ([journal](https://doi.org/10.1137/21M1465354)). Their group-testing proof uses a disjunct matrix together with its bit masks. The pinned argument pays $`(n+1)M`$ coordinates with its specific residue matrix. The geometric checks here include real input bands and cancellation.
* [Maksimenko, original abstract and 2014 translation record](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) gives Boolean power polytope neighborliness and an embedding with label count of order $`\binom{n}{m}`$ for degree $2m$. Its fixed-order consequence alone does not give the present growing list bound and virtual costs.
* [Hertrich and Loho, v4, Proposition 4.2 and Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) already compare signed networks and virtual formulations. The [earlier mixed-face study](https://github.com/amcnamara/research-complexity/blob/ef29954dbaffc8a15e5f32c394872f33c1d9a726/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-bridge/proof.md) also separates agreement on neighborhoods from global correctness.

These are comparisons. No external compilation theorem enters this verdict. I checked the programs and historical indexes, public semantic search and partial academic links (S2AG CS 2026-11-10, Crossref July 2026, arXiv changes through 2026-12-29). The historical shard flagged staleness. The local graph lacks some journal links, including the Maksimenko citation node and the full Cheraghchi–Ribeiro journal record. Priority of the combination remains open.

**Remaining decision.** The local pair answers all canonical boxes simultaneously. The definition of $W(n)$ quantifies over every eligible price. No implication supplies the local pair on that larger set. A further test should fix a winning list and suppress its tag prices wherever eligibility survives. The unrestricted cost, class consequences and any later parent claims lie outside this verdict.
