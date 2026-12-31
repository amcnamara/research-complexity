# Which signed changes survive on one pair?

**SYNTH · [slack](../../../../../../OBLIGATIONS.md) · author finding.** The [cubic decision](../../../../SPRINT.md) remains **open**. The profitable price splits can miss every signed change needed on the positive side of a minimum. This persists even if one pays to restore **all** prescribed prices. On the joint minimum there is a sharper failure. On any one retained face, every tight multiplier obtained by the operations below vanishes also on the opposite list. The union of all such supports fits inside the record allowance. A charge from genuinely one-sided changes would need other evidence.

The proof below uses **one joint record sequence** throughout. [The separate-cost test](tight.md) uses its own record sequence. No conclusion here requires their sizes, pairs, factor choices or lists of signed changes to agree.

## 1. One record sequence, one common array

Write $C=C_n$ for the binary singles and pair hull, $D=n(n+1)/2$, $R=Q+C$ and $V(n)$ for the least combined cost of two real lifts. Retain free equations, arbitrary coefficients, affine outputs, unbounded fibers and complete replacement before each challenge. Let $j(n)$ minimize the full joint nonnegative rank. If the cubic bound fails, $`j(n)\le V(n)\le2j(n)`$ permits record lows of $j(n)/n^3$ tending to zero. Put $`s=j(n)=o(D^{3/2})`$.

Use the [joint record argument](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6` and [NORMALIZE, Sections 2–4](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1`. The joint class at cap $s$ is nonempty by definition. Compactness uses the cap on each body. Take that class's minimum of $J(Q)$ with the stated tie rule. Pick **any** one full factorization $`U[V_Q\mid V_R]`$ of width $s$. The physical costs $a,b$ satisfy $a,b\le s$ and $a+b\le 2s$. We make no assertion that $a+b=s$.

Use one finite row set $W$ containing all required facet rows, the prices and means of the minimum, all panels and their opposite prices. As in the [joint report](../../reports/2026-12-31-070739-joint.md), any further row extends by a common combination of tight normals of $R$. Impose affine hulls. Keep every vertex of both bodies and all cross sums. For any other point $y\in X$, $X=Q,R$, choose a common right column $Z_X(y)$ by convex combination. Thus

```math
 UZ_X(y)=S^X_y:=h_X-Wy,\qquad S^R_{q+c}=S^Q_q+S^C_c.
```

In particular any coefficient $v=U^\top f$ reads the same value at every preimage of a given slack column. NORMALIZE predicts signed differences with opposite termwise signs. On the positive side one needs $`W^\top d_i^R=0`$, $`(d_i^R)^\top h_R=0`$ and $`\sum_i(d_i^R)^\top h_C=-J(Q)\lt0`$. This conclusion is being used conditionally on the cited arguments.

## 2. Even paying for the exceptions leaves slack

Use the panel and slice notation of [the split argument, Sections 2–5](tight.md) at `675437f9ade3204a533ca4629c49e735fe4ccb65`. Its proofs of (16)–(20) use only the given width bound and slack identities. They work here with $U_Q=U_R=U$, counting its $s$ columns just once. Use $r=s+1$ readings including one. Extra readings can be fixed before choosing the split, charging their full number. For example the original joint array, the two arrays of [the paid comparison (10)](small-sets.md), coupled padding arrays and one have

```math
 r\le s+(2a+b+D+3+2g)+(a+2b)+1\le7s+D+4+2g=o(D^{3/2}).
```

Here $`g=O(D^{11/8}\log^2D)`$. Only the original array invokes the joint minimum. The triple products are analytical tests. Set $T=r^3$. The conditional split has exceptional fraction at most $TD^{-6}$, and for each piece $F$ including every adaptive refinement by nonnegative combinations of pairs of readings,

```math
 U^\top F\ge0,\qquad
 \|F_-\|_1\le1000\,F^\top S^X_y\quad(X=Q,R,\ y\in X).               \qquad (23)
```

Its negative entries are confined to forward panel rows. These properties are closed under conic combinations, nonnegative additions and limits on $W$.

**All prices, with the altered input totals.** Apply [NORMALIZE's restoration (10)](../sf-normalize/valuation.md) at `77820d999a1d9b22c89a977c11c90fa0aef377dc` to this split. With $`d_0=1+m+\binom m2`$, $t=6/5$, $`\kappa=(1+(1+2t)/k)^{-1}`$, set $`\mu=\kappa(1+2t)d_0 D^{-6}`$ and $`\eta=\mu T`$. The input on $w_A,-w_A$ becomes $`(1+\eta)\pi(A),\eta\pi(A)`$. The output prices are $`(\kappa/N)P_B^*`$ for **every** $B$ and $`(1-\kappa)\bar w`$ for the pool, where $N=\binom mk$ and $`\bar w=\mathbb E_\pi w_A`$.

Indeed each missing price uses nonnegative weights on the two signs bounded on each sign by $`\kappa(1+2t)d_0\pi(A)/N`$, by the degree-two kernel in the cited proof. The count of missing prices pays for this from $\eta\pi(A)$ on each sign. The pool takes the old exceptions, origin and unused weights. Therefore (23) survives for every output, including that pool. For a product refinement of the pool, apply the same product to every old signed piece on the forward rows. The remaining new pieces stay nonnegative under any nonnegative subdivision. The original conservation law in [prices.md](prices.md) has changed here. The exact support cost of the new input includes

```math
 \mu T M(X),\qquad M(X)=\mathbb E_\pi[h_X(w_A)+h_X(-w_A)] .
```

Small mass alone does not bound this term.

**Total slack at the original allowance.** There is a separate consequence even at $T=s$, without requiring refinements. Use [BALANCE, price proof Sections 2–3](../sf-balance/prices.md) at `8ea99ba25464ee6f14095bccf0e16c163ddc768d` directly on the $s$ columns of $U$. This is a fresh split on the same pair, with failure fraction at most $sD^{-6}$. No extra order is needed. For each good $B$ and $y\in R$, (19) of [tight.md](tight.md) puts only $o(D^{-8})$ of the raw conditional hits at slack at most $1/10$. The corrected hit density is at most $1+1/k$ and integrates to one. Its mean slack is at least $1/20$ eventually. The prefix reserve (20) on each original column therefore gives

```math
 f_B^\top h_R-h_R(W^\top f_B)\ge \frac{\kappa}{400N}.
```

Use the restoring weights now at $T=s$, leaving these good labels unchanged. The remaining labels have nonnegative gaps. Summing proves

```math
 \begin{aligned}
 L_s(R)&:=\mu s M(R)+\mathbb E_\pi h_R(w_A)
      -\kappa\mathbb E_\sigma h_R(P_B^*)-(1-\kappa)h_R(\bar w)\\[0pt]
 &\ge \frac{\kappa}{400}(1-sD^{-6}).                             \qquad (24)
 \end{aligned}
```

The left side is determined by the input totals and the output prices alone. Thus **every** allocation with these data has this total gap, although individual gaps can move. This rules out a near-zero total at the minimum as a way to force tightness. It does not imply that every possible allocation avoids all tight pieces. The sharper allowance in (24) applies to this aggregate calculation. It does not give the extra refinement tests at the same allowance.

## 3. A common restriction forces two-sided zeros for these payments

Follow one sequence of common exposures and common linear images retaining $C_{n-d}$ up to translation, $1\le d\lt n$. Use the full retained faces in the **original** spaces before the final map. Denote them by $Q_0,C_0,R_0$. Then $R_0=Q_0+C_0$. Indeed, at each step compose the linear maps and pull an exposing price back to the current original faces. Equality in the support sum requires equality in both parts. Keep all generators of $Q_0,C_0$ and use their cross sums as the list $\mathcal R$ generating $R_0$. Their images generate the final bodies. Retain all these right columns even if redundant after projection.

Take any $F$ covered by (23) and a point $`r_0=q_0+c_0\in R_0`$ with $`q_0\in Q_0,c_0\in C_0`$. Allow an arbitrary signed $a'$ supported on the rows incident to this **one** point. Require only $`v=U^\top(F+a')\ge0`$. Write $`P_X(y)=v^\top Z_X(y)`$. At $r_0$ both $S^R_{r_0}$ and $S^C_{c_0}$ vanish on the incident rows. At any row where $F$ is negative, $`0\le S^C_{c_0}\le m^2`$ by the score formula on words and convexity. Hence for every $q\in Q_0$,

```math
 \begin{aligned}
 P_Q(q)&=P_R(q+c_0)-F^\top S^C_{c_0}\\[0pt]
       &\le P_R(q+c_0)+m^2\|F_-\|_1\\[0pt]
       &\le P_R(q+c_0)+1000m^2 P_R(r_0)\\[0pt]
       &\le (1+1000m^2)\sum_{r\in\mathcal R}P_R(r).                 \qquad (25)
 \end{aligned}
```

The last line uses nonnegativity and affinity of the readings on the original face. The right side is linear in $v$ and independent of $r_0$. Consequently (25) holds also for the **closed cone of physical coefficients** generated by these tests. Each summand may use a different incident point of the retained face. One need not assume convergence of signed witnesses themselves.

Suppose such a $v$ vanishes on the retained $R$ list. It must vanish on every retained $Q$ column. Nonnegativity gives coordinatewise vanishing of both lists throughout the support of $v$. Take the union $I$ of the supports of **all** such tests on this one restriction. By the joint report's (1) the opposite rank is zero and

```math
 |I|\le s-j(n-d)\le3ds/n=o(dn^2).                                \qquad (26)
```

At a single vertex take $q=q_0$ in the first three lines of (25). A zero payment on $R$ forces zero payment on its paired $Q$ point there too. Thus a difference of zero price tight at its own vertex cannot give the negative $h_C$ contribution needed in Section 1. This test needs the physical coefficients of each term. Knowing only the sum across different vertices would lose the individual tightness hypotheses. In the actual differences one may subtract an incident comparison **after** obtaining a nonnegative tight multiplier. It vanishes on both slacks at that vertex, so the statement there does not require nonnegativity of the difference.

For unrestricted signed multipliers tight only on the retained $R$ list, the report instead requires $`\mathrm{rank}_+((Z_Q)_{I,*})\ge |I|-3ds/n`$. To force the cubic bound one would need a set with $`|I|-\mathrm{rank}_+((Z_Q)_{I,*})\ge c d n^2`$ at some such restriction, with absolute $c\gt0$, or another argument. Equations (23)–(26) explain why simply collecting the displayed price allocations cannot supply a large one-sided family. The unrestricted changes of NORMALIZE need not come from these cones and need not share a face. There is no sum of unions over incompatible retained columns.

## 4. Receiving arguments and dispositions

These tests use $a,b\le s$ from Section 1 whenever a starting pair is needed. A change of bodies or presentation below is a comparison at its full cost. No extra presentation inherits the joint minimum.

* **MATRIX, BALANCE and TRANSPORT.** The initial concern was loss of common witnesses, including mass outside a panel. For any fixed portfolio of combined width $L$ with $`L+1\lt D^{3/2}`$, [prices.md](prices.md) at `72334fc7699e5816daaaae853f14c071a04ad56e` gives a common panel-supported violation of the uniform test. But even with unchanged primal preimages and total $a+3b\le4s$, optimal multiplier choices on triplicated rows defeat any price tuple fixed across choices. A physical test for $h$ designated words costs at most $2a+b+h+3\le3s+h+3$. The challenged inference fails. BALANCE needs no fixed positive ray. TRANSPORT chooses a whole small portfolio first and changes the split across portfolios. Both quantifiers survive.
* **KERNEL, EXTRACT and TRANSPORT.** The test was whether incompatibility on pairs of prices in a supplied cone must persist after a paid redesign that retains all translated columns. [Small sets](small-sets.md) at `fbc6f18fc2a3dd9f57fb6b88c322f3b53d7e3224` defeats that inference for every set of at most $`\lfloor D^{1/8}\rfloor`$ selector prices, at total at most $`3s+D+3+2g`$ on the original pair. Even following the separate RED and KERNEL comparisons starting at total $a+b$, the composed cost in (15) is at most $`26(a+b)+8n+D+3+2g\le52s+8n+D+3+2g`$. [KERNEL](../sf-kernel/sensitivity.md) at `80e2c36d5a50636b1e2acca72e38c1c1200b0dc4` treats the one-dimensional change on fixed lifts. Its claim is unaffected.
* [EXTRACT](../sf-extract/contact.md) at `072fb74f37549e972ff327fe511b08f95e73f0e1` and [TRANSPORT on arbitrary subdivisions](../sf-transport/decision.md) at `fa12816836e5b78858fbfdd3d97063059ebd7134` require uniform or capped laws supported on at least $N_0/D$ rows with $N_0=2^m-1$. Neither relies on sparse failure. Even the forward price slice here has $`\binom mu\lt N_0/D`$ rows eventually. From $u=\lceil5k/4\rceil$ through $\lfloor3k/2\rfloor$ the binomial ratios are at least $3/2$, giving a factor $`(3/2)^{k/4-O(1)}\gt2D`$. Section 2 uses the earlier pair-product refinement rule on this slice. Arbitrary fractional replies and a rank bound on a convex average of replies cannot be imported there.
* **Record charge and NORMALIZE.** The proposed net face charge at comparable cost encounters [RED](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8`. Starting even at total $a+b\le2s$ its comparison costs at most $13(a+b)\le26s$ and retains at least $2^{a+b}$ vertices per final body on the stated selector restrictions. That comparison leaves the record bounds at the minima intact. The launch inequality used in [tight.md](tight.md) is shared input only. NORMALIZE required exact tightness and allowed different prices on the two sides. The joint report tests whether the opposite list can still have large nonnegative rank. Sections 2–3 show a failure of extracting the required one-sided changes from the stated split guarantees. No receiving result asserts that extraction.
* **ENTROPY and CERT.** The predicted implication for a universal information test does compose. At the same sizes a lower bound of $h$ bits for **all** decompositions of the full coupled matrix at padding parameter one gives test value at least $2^h$ by [ENTROPY](../sf-entropy/capacity.md) at `aaad3ebaa2093434e2de64d256f37c24597ee20d`. [CERT (2)](../sf-cert/pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232` then gives $`b\ge2^h-a/2`$ by taking suprema. The padded charge is at most $a+2b\le3s$. Hence $`h\ge(3/2)\log_2 D-O(1)`$ there would contradict the records. No such information bound was supplied. For a width cap the universal premise need not apply. [ENTROPY's own comparison (11)](../sf-entropy/loads.md) at `2790d1393b88c181d7bdf79361b2606c36823508` already covers the fixed-list question. No extra information from movement of preimages is counted.

## Evidence and scope

The [opening matrix claim](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and [scoped review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85` supply the common slack comparison. [The grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) and its rank input are detailed in [tight.md](tight.md#evidence). Other compositions here are conditional on the cited author evidence. There is no independent verdict on this handback. The [source comparisons](prices.md#evidence) and [paid comparison](small-sets.md#evidence-and-attribution) record the search scope. Priority stays open. No unconditional increase in the unrestricted lower bound is established.

[Joint.lean](Joint.lean) checks the signed sum inequality and uniform bound in (25), the coordinate implication for a nonnegative pairing, and the scalar label estimate in (24). Its four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. [Prices.lean](Prices.lean), [SmallSets.lean](SmallSets.lean) and [Tight.lean](Tight.lean) have their respective scopes in the linked proofs. The limits, choices of faces and lists, restoration argument, rank inequalities and applications to minima remain hand arguments.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 for name in Prices SmallSets Tight Joint; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$name.lean" || exit 1
 done)
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```
