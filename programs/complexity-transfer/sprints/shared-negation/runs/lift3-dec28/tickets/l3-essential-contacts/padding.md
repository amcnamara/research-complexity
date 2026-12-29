# One positive padding circuit for a whole comparison

**SPREAD · deduction for reuse.** The [new independent result](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` on [joined weights](../l3-joined-weights/packing.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938` changes the scope of the question. It gives the full upper endpoint already. This note uses that result as a premise. The earlier [obstruction](bands.md), [fixed points](path.md), [terminal comparison](terminal.md), [common lower tests](tour.md) and [network result](networks.md) are independent of it. Keep [all the same physical conventions](bands.md#decision-and-intervals).

The following consequence concerns **any** pair $A\subseteq U,C\subseteq V$, in particular the two tails of a proposed hard interval in **any** actual order. One may demand simultaneous large differences in many specified counts on a hard subpair. The cost of the joined-weight decision is paid once, even across many candidate profiles. For orders including an additive raw count the earlier packing obstruction now applies with **no** support restriction.

## A positive test with variable extra permissions

Use $g=\lfloor c\ell\rfloor$ for a sufficiently small fixed $c\gt0$, for example $1/128$. Let $Z(x)$ be a positive substitution with $P$ outputs preserving $U,V$, at charged cost $s_Z$. Identity costs zero. Common deletion and slope enlargement in either prescribed order are examples. Put $`n=|Z(x)|`$. On the [raw host matrix](../l3-joined-weights/transfer.md#one-raw-decision) append $P$ independent identity columns in new coordinates, with zero target there. Use the actual permissions $Z(x)$ and a prefix of $j$ of those columns. We need one **positive** circuit $B$ of cost

```math
 S_g=P^5 2^{37g+O(\sqrt\ell)}/g^2+O(P^3)                          \qquad (23)
```

for the two full signs when $P\le n+j\lt P+g$, with the prefix supplied as separate wires. Here and below the bound allows absolute multiplicative constants.

To obtain this version retain the mask computation **after** the selector in [the reviewed grids](../l3-review-middle/review.md#the-two-grids). The review's $n$ there denotes the order $P$ here. Their proof uses the enabled size in this interval, the complementary size in $[P-g+1,P]$, and ranks and nullities of this padded matrix. All these hypotheses hold for every such prefix. The identity variables cannot affect the answer. The complementary guard was dualized before feeding the mask. For precision about simultaneous correctness, repeat the reviewed fixing of the joint trials with $8(1+\lfloor P/g\rfloor)+1$ draws per index. Use all $2^{2P}$ masks of the enlarged matrix in the potential, with bad events only on required cases. For a fixed index the per-mask error on a required case is at most $4\cdot 2^{-g}$. Weighting failures by $2^{g-2}$ gives final potential at most $2^{2P+N}$ for $N$ draws. A half-failed mask would exceed it since $(g-4)N\gt4P$ eventually. The cost differs by only a constant factor. This justifies (23) even for an input-dependent padding unrelated to the reviewed selector. No additional randomness is used.

Supply any positive array of $P$ prefix bits giving length $j(x)$. Then

```math
 \begin{aligned}
 x\in U,\quad n+j\ge P &\ \Longrightarrow\ B=1,\\[0pt]
 x\in V,\quad n+j\lt P+g &\ \Longrightarrow\ B=0.                   \qquad (24)
 \end{aligned}
```

Indeed at a fixed raw word decrease the padding to $P-n$ for the first assertion. Increase it to $\max(j,P-n)$ for the second. Both are legitimate prefix lengths reaching the required band. Use positivity in the padding positions. A negative at equality with the **upper** endpoint is outside the guarantee.

## Testing an entire positive computation with a weight shift

Let $H$ be a positive circuit with positive raw inputs and additional predicates

```math
             [n+b_i(x)\ge t_i]
```

where the $b_i$ are integer counts with paid positive cuts. They may differ arbitrarily and share gates. Suppose the circuit accepts $A$ and rejects $C$ when, for rejection only, every $t_i$ is **raised** to $t_i+g$. Denote the number of gates and predicate positions in the combining circuit by $s$, and the shared price of its raw inputs and count cuts by $s_0$. Then

```math
        \mu(A,C)\le S_g+s_Z+s_0+O(Ps).                              \qquad (25)
```

For each $1\le q\le P$ take the same circuit with the predicates replaced by $[P+b_i(x)\ge t_i+q]$. The outputs form a positive prefix by monotonicity. Its length is the padding. On a positive the bit at $q=P-n$ is one, except that length at least zero is automatic. On a negative the bit at $q=P+g-n$ is zero, except when this exceeds $P$ and the needed strict inequality is automatic. Apply (24). In (25) arbitrary shared positive subcircuits independent of $q$ can be moved to $s_0$.

This also holds without the new premise on any covered pair of [the network theorem](networks.md#a-network-condition) at its width $w$ in place of $g$, with $Z$ identity. Use the padding as the bypass $e=j(x)$ in (18) and take start $P$. The required upper and lower evaluations then follow by that proof at $O(P^7)$ plus the padding cost. This argument does not assume the network answers correctly on masks representing unrelated interior solutions.

## Simultaneous gaps on the same two families

Take $m$ such counts $z_i=n+b_i$. Cover $A$ by a finite collection of $r$ sets $A_a$ with corresponding vectors $\alpha_a$ such that $z_i(x)\ge \alpha_{ai}$ for $x\in A_a$. One can use the exact score vectors, with arbitrary correlations between scores. For each $a$ put

```math
      C_a=\{y\in C:\ \forall i,\ z_i(y)\ge\alpha_{ai}+g\}.
```

Take a positive circuit $T_a$ separating $A_a,C_a$. Use (25) on

```math
            \bigvee_a T_a(x)\land\bigwedge_i[z_i(x)\ge\alpha_{ai}].
```

A positive has a covering term. A negative passing every raised comparison of a term belongs to $C_a$ and fails its gate. It follows, allowing joint price $s_T$ for the $T_a$, that

```math
       \mu(A,C)\le S_g+s_Z+s_0+s_T+O(Pr(m+1)).                       \qquad (26)
```

In particular take a hard interval, $A=X_{p\ge l},C=Y_{p\le h}$, and the exact vectors on $A$. If $s_Z+s_0+Pr(m+1)=o(P^8)$ then for some **one** vector

```math
        \mu(A_a,C_a)\gt (1-o(1))P^8/r .
```

Every negative there exceeds every positive by at least $g$ in **every** specified score on the same pair. One raw score alone costs at most $P+1$ profiles. For two arbitrary counts of range $O(P)$ one obtains $\Omega(P^6)$ separation cost. A polynomial number of profiles can encode far more coordinates. More generally (25) can test exponentially many alternatives when their joint condition has a small positive circuit. It would be invalid to require $P^8$ hardness for each of the smaller tests, or to charge the padding supplier separately for each profile and deduce (26).

## Consequences for actual orders

For any given interval consider even a single positive count with paid cuts satisfying

```math
 n+b(x)\ge dl\quad(x\in A),\qquad
 n+b(y)\le dh+\lambda\quad(y\in C).                                 \qquad (27)
```

Here $d\ge1,\lambda\ge0$ are integers. For $d(h-l)+\lambda\lt g$, (25) rules out hardness whenever the price fits, in particular at $s_Z+s_0=O(P^7)$. Thus for (2) the restriction on comparisons disappears completely. All hard intervals have length at least $g$ on the **original** residual and even the full signs. Take $Z$ identity, $b=e$, $d=1$, $\lambda=0$. The disjoint packing is exactly $\Theta(P/\ell)$ on this full order by [the tour lower bound](tour.md#statement). The same holds after the fixed polynomial side exclusions there, on simultaneous $H,Q$ fixed points. The stricter $\Theta(1)$ conclusion on [one specially weighted common test](terminal.md#tight-packing-on-one-order-and-bounded-packing-after-redesign) concerns a restriction. For arbitrary orders with capacity $O(P/\ell)$ the cardinality bound alone and (16) already give $\Theta(P/\ell)$ at fixed polynomial price. For a larger arbitrary order, (27) needs a paid witness or a different reason. Bare strict increase of the word does not supply a cheap circuit for the difference from raw weight.

Conversely the freedom in the order is real even at the endpoint. Given $b\in[0,O(P)]$ with positive cuts, let $p=n+b$. For any $1\le w\le g$ implement the binary index $a=\lfloor p/w\rfloor$ as the actual NOT-input word by the physical selector of (2). At each true leaf use the single common positive mask computation (23) with padding length

```math
               j=\min(P,\max(0,P-wa+b)).
```

For its $q$-th bit OR over leaf flags AND $[P+b\ge wa+q]$. At the true leaf $wa\le n+b\lt wa+w$, so the uncapped length is nonnegative and the resulting total is in $[P,P+w)$. Even clipping an excess to $P$ preserves the lower bound. This costs $S_g+s_Z+s_0+O(P^2)$ in total and $\ell-\log_2 w+O(1)$ NOTs using the stated range. One may keep a full strict raw counter with $w=1$, or keep arbitrary paid extra cuts in the endpoint decision with $w=g$. These are different physical implementations. The gate bound holds at degree eight for $s_Z+s_0=O(P^7)$ and on all sufficiently large orders. For any fixed degree $a_0\gt5$ use $37c\lt a_0-5$ and $s_Z+s_0=o(P^{a_0})$.

Finally [the full observation (20)](networks.md#an-observation-constant-on-the-exterior) can now use the **reviewed** joined-weight full circuit as its signed source with $c=1/128$. It has size $P^{5+37/128+o(1)}$ or less and $N_0=O(P/\ell)$. At bounded network parameters, (21) is $o(P^8)$, and the grid, raw height and positive height are $O(P/\ell)$ **globally**. Selecting the integer half gives the endpoint NOT count on both closures, ignoring every exterior switch in the covered down-set. At fixed constants on the single traversal the positive cost is even $O(P^7)$. Thus the earlier limitation to linear ceilings with the seven-rank source has been removed by an external input. Each new order here is set once on the entire promise.

## Checks and dependency

[Padding.lean](Padding.lean) checks the two monotonicity implications, threshold shift, profile veto and numerical interval condition. [padding.py](padding.py) tests 19,272 tail cases with 165 failures at the excluded right endpoint and 38,016 profile cases with 934 examples losing the margin at the next threshold. These do not test the positive span computation. Its use, the change of fixing domain, joint circuit charges and implications are hand arguments relying on [the assessed construction](../l3-review-middle/review.md). No independent review was performed here. The [separate full-width result](../l3-nullity-guards/transfer.md) at `cb93c1fc03eb26e267d7410b0ead264c0819664a` is unnecessary for these deductions.
