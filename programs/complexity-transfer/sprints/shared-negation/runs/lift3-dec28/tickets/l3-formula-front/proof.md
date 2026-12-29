# A short formula prefix costs extra negations

CERT · circuit · candidate under the three [Lift2 lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing)

**Claim.** Use the [fixed experiment](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. At every sufficiently large order take any correct separator with $`s\le P^8`$ physical gates and $k$ NOTs. Write $`P=16v`$ and $`\ell=\log_2 P`$. In one topological order let the input to NOT $i$, after any setting of the earlier NOT outputs, have a monotone AND/OR formula on the ports with at most $`L_i`$ variable leaves, for $`1\le i\le j\le k`$. Allow arbitrary depth, repetition, constants and any finite fan-in. There is no condition on the rest. Then for a fixed family constant $`\gamma\gt0`$,

```math
 2^{k-j}\ \ge\ 1+\gamma P/\ell-2\sum_{i=1}^j\lfloor\sqrt{L_i}\rfloor .
 \qquad (1)
```

In particular $`\sum_i\sqrt{L_i}=o(P/\ell)`$ gives $`k\ge j+\ell-\log_2\ell-O(1)`$. For $`L_i\le P^{2-\epsilon}`$ with any fixed $`\epsilon\gt0`$ take $`j=\lceil\log_2\ell\rceil`$ to obtain $`k\ge\ell-O(1)`$. The uncut case ensures enough NOTs to pose the hypothesis eventually. The same gain of $j$ over the baseline works even for $`j=o(P^{\epsilon/2}/\ell)`$ within the stated range. An assumed prefix longer than the available budget makes that class empty.

**Main point.** Choose just one coherent row per hard block, in addition to its top. One choice certifies many strict transcript drops on **every** face of the resulting Boolean cube, including faces selected after seeing all the rows. The two positive choices alone have no hardness guarantee. We use negatives and the entire row set to prove the simultaneous assertion first.

## One installation and its price

Keep the labelled ordered split graph, matching, constants and first-core singleton charge fixed before the circuit. Require zero error above every coherent binary address row and below every common two-entry table word satisfying the prescribed local parities. Other outputs are free. Charge every binary AND, binary OR and unary NOT, including complements and shared producers, once per physical gate. Depth, inputs, constants, wires and fan-out are free. The formula descriptions select a restriction and need never be built.

Use [PRODUCT's direct map](../l3-product/product.md#the-map-and-constants) and [compatible pins](../l3-product/pins.md) as at `40cdfd0e51d172679391ac8538b1ddabe8a2018e`. Increase the **auxiliary monotone exclusion** to $`P^{14}`$ in both calculations. Here are the parameters with skeleton degree bound $`\Delta`$, packing fraction $`\rho`$ and expansion $h$.

```math
\begin{aligned}
 q&=2^{32784},\quad D=\Delta+1,\quad A=(4D+2)q^3,\quad n=\lfloor v/(10A)\rfloor,\\[0pt]
 \lambda&=h/[3(1+(\Delta+h)/2)],\qquad B=768\lceil\log_2(4P^{14}+2)\rceil,\\[0pt]
 T&=2\max\{4,\lceil\log_2 n\rceil,1+\lfloor B/\lambda\rfloor\},\quad
 Q=\left\lceil\min\{\lambda T/3,(\lambda T-B)/2\}\right\rceil .
\end{aligned}
```

Induced packing gives $`M_0\ge \rho n/T=\Omega(P/\ell)`$ disjoint owner sets of size $T$, eventually in range. On their socket graphs use one permission per incident cell tuple, and equal binary coefficient sums at the two ends of each edge for every cell. One socket has the unit equation. A coherent $q$-address row works by choosing the indicated tuple at every socket. A common $q$-entry table column allowing just the tuples of local parity equal to the prescribed singleton fails by summation. The connected middle boundary exceeds $B$. A monotone circuit separating these rows from these columns at size $`g\le P^{14}`$ would give a full-root Index rectangle DAG with $`S\le2g+1`$ nodes including sinks. Each child cover comes from the true side of an OR or the false side of an AND. An input difference identifies a violation. Fixed-alphabet Index lifting gives rational degree at most $`256\lceil\log_2(2S)\rceil`$, contradicting the connected rational Tseitin degree exclusion by that boundary. These are the same three premises at a different constant in $T$.

Each tuple vertex has its zero port and one permission-controlled port. Existing cell and unit trees impose the equations, with unused incidences zero. The composed map uses constants and uncomplemented wires only. A feasible completion supplies a global row. One infeasible block gives an inconsistent affine system. A sum of equations with zero left side and right side one gives common edge slopes. Offsets on a spanning tree correct the local right sides to the fixed charge since their difference has even total. This supplies one covering table word. The same map works on every completion, even when the observed NOTs disagree with the positive prefix.

Optionally first apply any compatible previous pins, charging each touched socket once as in [CERT (12)](../l3-cert/result.md#scattered-pins-on-that-same-product). If they touch $r$ distinct sockets, discard the blocks with at least $Q$ touches, fixing them to a saved positive completion. PRODUCT recovers $`M\ge M_0-\lfloor r/Q\rfloor`$ hard factors. In a remaining block with $u\lt Q$ touches its large untouched component has middle boundary at least $`\lambda T-2u\gt B`$. Freeze its exterior and use the saved odd cell marginals on crossing edges, copying a permission to tuples with all indicated marginal bits one and using zero elsewhere. Summing out the crossings recovers the new internal equations, and multiplying by those marginal bits extends a solution. Thus there is no gate charge, including repeated wires. Use rows, top and columns of the **new** tasks. The top here means all new permissions one. With no previous pins take $`M=M_0`$, as in (1). Even $`r=o(P)`$ costs only $`o(P/\ell)`$ since $`Q\gt\lambda T/4`$.

## A row rarely misses a drop

Read the $k$ actual NOT **inputs** as a binary integer $p$, most significant first. It is weakly increasing in the ports by inspecting the first unequal bit. For any one factor with any **fixed positive exterior**, let $b$ be the maximum of $p$ on its columns. Cut all NOTs and supply the complements of the bits of $b$ to every corresponding use. Starting with the cut output, walk backwards. OR the current result with the cut producer for a zero bit and AND for a one bit. The [reviewed guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) agrees with the output at equality. The first mismatch forces the correct strict comparison regardless of later readings. All producers share the cut DAG. The cost is at most $`(s-k)+k=s`$ monotone gates.

Consequently this test rejects every column and accepts precisely the coherent rows with $`p\ge b`$. Their uniform fraction is less than $`P^{-4}`$. Otherwise permute each edge's $q$ cells independently and consistently at both endpoints, acting on permission wires by tuple relabelling. This preserves the column family and sends any fixed row to a uniform row. OR together

```math
 N=\left\lceil P^4(1+\ln |R|)\right\rceil
```

independent translates, where $R$ is this factor's row set. The probability of missing some row is at most $`|R|e^{-N/P^4}\lt1`$. A fixed successful list would separate all rows from all columns at $`Ns+N-1\lt P^{14}`$ gates for large $P$, since $`\ln |R|=O(T)=O(\ell)`$. This comparison takes place on the logical factor. Its permutations are free input wirings in that contradiction. The physical separator still costs at most $`P^8`$. Since $b$ cannot exceed the transcript at the factor top, a fresh uniform row gives a strict drop except with probability less than $`P^{-4}`$.

The argument also works without symmetry if one can choose a row law. Start with all rows. Whenever a size-$`P^8`$ monotone test rejecting every column accepts at least a $`P^{-4}`$ fraction of the remaining rows, delete those accepted. Exhaustion within $N$ steps would give the same OR contradiction. More steps are impossible by the same exponential estimate. Use the uniform law on the nonempty remainder. This law works against all exteriors at once.

## All faces of one cube

Independently sample one row per factor. Bit zero in its cube coordinate means that row and bit one means top. Thus each permission is a constant one or that bit. For a face of codimension $c$ specify its fixed positions and their bits. On that face move the free coordinates from top to row one at a time in a fixed public index order.

For a **specified** face first reveal its pinned rows and then each new row just when it is used. Future free coordinates are still top. Conditional on every history, the next failure to drop has probability at most $`P^{-4}`$. The failure events need no independence. Any $d$ specified free steps all fail with probability at most $`P^{-4d}`$ by conditioning in order. Hence the chance of $d$ or more failures is at most $`M^dP^{-4d}\le P^{-3d}`$. There are $`N_c=\binom Mc 2^c`$ faces. Set

```math
 e_c=\left\lfloor\frac{\log_P(2(M+1)N_c)}{3}\right\rfloor .
 \qquad (2)
```

Taking $`d=e_c+1`$ and summing over faces and codimensions gives total probability less than $1/2$. Fix a successful sample. Simultaneously **every** face contains at least $`1+M-c-e_c`$ distinct positive words along its chain, by monotonicity including the ties. Here $`e_c\le c`$ since $`2(M+1)N_c\le P^{2+2c}`$ eventually. Also $`e_c=O(M/\ell)`$ for $`M\ge1`$ by $`N_c\le3^M`$.

In particular if a face uses at most $w$ different $j$-bit prefixes, then

```math
 w\,2^{k-j}\ \ge\ 1+M-c-e_c .
 \qquad (3)
```

This is a simultaneous statement proved before selecting the face. Conditioning a fresh row on a certificate that already inspected it would be unjustified. The words in (3) are certified by actual changes. They need not be the [stipulated minima](../../../../CONTROL.md). No monotone hardness is asserted on a two-point positive choice, and the obstruction for [one particular selector](../l3-prefix/prefix.md) on minima does not supply such a hardness claim.

## Force a positive prefix

On the chosen cube, under any reached restrictions, simplify constants in the next formula. A constant costs nothing. For a nonconstant tree let $a$ be the fewest variables sufficient when set to zero to force zero and $b'$ the analogous number at one. At an AND the first number is at most the smaller child number and the second at most the sum. At an OR exchange the roles. These upper bounds use compatible assignments, including on repeated variables. By induction

```math
 a b'\le L_i ,
 \qquad
 \min\{a,b'\}\le\lfloor\sqrt{L_i}\rfloor .
 \qquad (4)
```

Indeed at an AND multiply the sum by the minimum, bounding it by the sum of child products. OR is dual and a variable starts at one. Binarizing fan-in preserves leaf occurrences. Pin the cheaper side. Either answer is feasible, since zero chooses a whole positive row. On this face every earlier NOT output is its prescribed constant for purposes of the next formula. Iterate only on this reached branch. There is no factor $`2^j`$. The final codimension $c$ is at most the sum in (1), counting each new block once. Apply (3) with $w=1$ and $`e_c\le c`$. This proves (1).

**Depth-free form.** It suffices to bound the cheaper monochromatic face cost after these substitutions and earlier pins, even in the absence of any small description. One can also use the actual number of newly pinned coordinates in (3). The proof charges no formula expansion as a physical lower bound. It establishes a restricted improvement. A universal subquadratic description theorem for the initial producers, or another argument for unrestricted $`K_8`$, remains missing.

## Small controls

Run [faces.py](faces.py) with Python 3. It checks (4) on 6,866 functions of five variables with descriptions up to nine leaves, including 87 tight products. On a monotone toy transcript with history-dependent ties it checks 194,481 sample-face chains and 175 joint failure counts. In 39,366 restrictions of adaptive threshold tests it verifies the reached prefix using explicit DNF leaf budgets and shared inputs. These are finite controls. The large-block exclusion and the simultaneous argument above are mathematical deductions. Independent review and priority are open.
