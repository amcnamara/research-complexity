# How many bits must a full scan pass to the partner circuits?

Here is a stronger result for actual matching than for the scalar tests of [the first argument](transport.md). The decisive extra condition is **nonemptiness with wrong advice**. Fix any two proposal functions on the bank, on any source-valid print. Even if some inputs to both circuits are set to arbitrary values, checking roles and reciprocity gives a partial matching. There must still be an unmatched name. The other guarantees can fail completely on such artificial evaluations.

## Statement

Use the [product prints](prints.md), with $r=4^t$ slots, and the [bank](gates.md#the-fixed-task). Give away $x$. A precomputation may read the **entire** description and return any $b$ bits common to all local evaluations. Allow arbitrary computation on this message. For a given tagged name, testing whether it is unmatched can additionally use $h$ product queries and $d$ adaptive raw bit probes in total. Include the two roles, both proposals, all local helpers, forming labels, and any decoding. In particular $h=2,d=0$ suffices when both proposal maps use just the message, the local name and $x$. Proposals can be redesigned separately at every input by the fixed computation. Require at most $R$ unmatched names, all with genuine projections. Take $R\ge1$.

For the observation model allow arbitrary old-answer Boolean questions with the [common completion](transport.md#common-answers). The proof only needs replies determined by the label and fixed data on the comparisons being made. Calls with other direct access to the print count in the respective budgets. The gate conclusion below allows arbitrary physically implemented helpers.

Write $p$ for success probability on [the product law](distribution.md), where each slot is independently a star with probability $1/2$ and each nonstar has probability $1/6$. The conditional addresses are uniform in their parity classes. The result holds for any fixed $x$ or any independent law on $x$. Allow unrestricted failures and mixtures chosen independently of the input. For integers $1\le j\le s\le r/8$, put $B=1+h+d/t$. Then

```math
p\le\frac4r+2^b\left(\frac{4Bs}{r}\right)^j
     +R\,2^j(5/6)^s .
\qquad (10)
```

In particular, for success bounded below by any fixed positive constant,

```math
r=O\big((1+h+d/t)(b+\log_2(R+1))\big).
\qquad (11)
```

Thus when $h+d/t=O(1)$ even allowing $R=2^{o(r)}$ requires $\Omega(r)$ bits from the full scan. Logarithmic residual cap is included. A matching with a **single** genuine survivor uses $r$ bits, as shown below. This answers the question of the necessary message size up to constant factors in this regime. It also gives a separation from verifying a singled-out answer with the same role access.

## One transcript on each artificial print

Fix deterministic proposal computations. On a local view inconsistent with its alleged precomputation, use the same circuits anyway. In a probe formulation impose the budgets on the two procedures individually, truncating with disabled proposals if necessary. For example, $p_0$ raw probes and $h_0$ product probes per proposal give $d=2p_0$ and $h=2+2h_0$. Any permitted additional local computation has to define total proposals for the hypothetical evaluations. An extra validity promise off the true summary is unnecessary.

Consider any current print and any supplied $b$-bit string. Select one unmatched name in a fixed order, solely in the proof. Follow its actual transcript with that string. Also test the old answer status of its projection, using at most one further product query by (1). This last test is included even if that output would be invalid. The current name and the decisions just made replay on any further erasure that does not disturb the following observations.

1. For each negative product reply, retain one offending slot. Positive replies survive all erasures.
2. Retain each raw address bit inspected, including bits appearing as repeated literals. All $x$-only and fixed observations stay fixed.

If none of the offending slots is erased and none of the retained bits changes, induction on the adaptive transcript proves replay. In particular validity or invalidity of that projection is preserved. There are at most $h+1$ offending positions and $d$ bits to protect. No list of $R+1$ transcripts is needed even when the current print has arbitrarily many unmatched names.

## Sampling the comparison backward

Draw the eventual input $Y$ on which success is to be measured. If its star count lies outside $[r/4,3r/4]$, charge at most $4/r$ in probability by the variance $r/4$. Otherwise choose $s$ of its star positions uniformly as $S$ and restore an independent uniform nonstar at each. Restore the address by selecting one uniform bit of each group and flipping it when its parity needs to change. Denote the restored starting print by $Z$.

Given $Y,S$, the restored states on $S$ are independent uniforms. Conversely, given $Z$ in this experiment, $S$ is a uniform $s$-subset of the $n\ge r/4$ nonstars of $Z$. To see this, the final star count is determined by the starting count and $s$. Conditional on the final count the star positions were uniform. After the restoration the new nonstars have the very same law as the old ones. For each fixed state and each choice of the two bit indices the address change is a bijection of the two parity classes involved. Thus even given all raw bits of $Z$, the forward moves on $S$ erase the states with independent uniform choices of one bit index per group, flipping just the required parities. The indices can be sampled even for groups not changed.

## Two ways a comparison can end

Fix $Z$ and one proposed summary value. Build a tree down to depth $j$. At its root run the one-transcript test on $Z$. At each node the current print is $Z$ with just the erasures along the path, including their specified bit changes. Run the test again with the **same proposed summary**. Branch only on still nonstar slots, as follows.

* For an offending slot allow every pair of bit indices describing its erasure.
* For an inspected raw bit allow erasing its slot with that index in its group and any index in the other group. This can overcount even when that bit would not flip.

Use each possible edge at most once, or count duplicates for an upper bound. There are at most $(h+1)t^2+dt=Bt^2$ children. An edge is available in the actual experiment if the indicated slot is in $S$ and the two indices agree with the actual choices. Each path uses distinct slots. A specified path of length $j$ is available with probability at most

```math
\prod_{i=0}^{j-1}\frac{s-i}{n-i}\cdot t^{-2j}
\le \left(\frac{s}{nt^2}\right)^j .
```

Hence the probability of **any** available path of length $j$ for **any** proposed summary is at most $2^b(Bs/n)^j$. This union bound is taken before asking which summary is true on $Y$.

Now suppose $Y$ succeeds and no such path exists. Follow available edges using the true summary of $Y$ throughout. At depth less than $j$ we must reach a node with no available edge. None of that test's protected observations can change under the remaining erasures to $Y$. The selected name is therefore unmatched at $Y$. Its projection must have been valid already at that node, because otherwise the same invalidity would persist at $Y$.

In particular **some** word on the successful list of $Y$ is free on all but at most $j$ of the restored positions of $Z$ within $S$. This condition has eliminated the intermediate path, its artificial advice evaluations and its dependence on $Z$. Condition on $Y,S$ now, using an empty list if $Y$ fails. For each of at most $R$ words chosen from $Y$ alone, let $H$ count violations among the $s$ restored positions. Each digit is forbidden independently with probability at least $1/3$. Consequently

```math
\Pr[H\le j\mid Y,S]
\le 2^j\,\mathbb E[2^{-H}\mid Y,S]\le 2^j(5/6)^s .
```

A union bound proves (10). In particular there is no factor for choosing the locations of the first $j$ erasures. The same proof conditional on an independent seed and then averaged allows randomization.

Take $s=\lfloor r/(8B)\rfloor$ and $j=\lfloor s/8\rfloor$ when $s\ge8$. The middle term of (10) is at most $2^{b-j}$ and the last one is at most $R(2^{1/8}5/6)^s$ with base strictly below one. For any fixed positive success, either $s$ is bounded, $s=O(b+1)$, or $s=O(\log_2(R+1))$. This proves (11), including the small cases by increasing the constant.

## Fixed wires and physical gates

Let $u$ count slots with a bit absent from the fixed raw support in **both** groups. Apply (10) to just these slots with $r$ replaced by $u$ and $d=0$. Freeze all other slots. Within the $u$ slots fix all but one such unused bit per group. Under the original law, conditional on all frozen bits, the states still have their original independent law, since every state has exactly one completion per slot. For this comparison the two selected bits per slot are the only ones used to change parity. The branching count is $h+1$ and the bit-index factor is one. Nothing observable on the fixed wires changes, and no cost for reading them need be included in $h$.

For any deterministic design with at least one success and $R\lt2^{m-1}$, use the [bank output count](gates.md#counting-physical-gates-including-the-direct-output-wires). For $g$ physical gates outside the summary we have $t(r-u)\le2g+2c$. Ordinary role tests need only $h=2$. Hence fixed positive success implies

```math
2g+2c\ge t\big(r-O(b+\log_2(R+1))\big).
\qquad (12)
```

The constant can depend on the desired success probability. This also holds for mixtures with the same size bound since some deterministic design attains at least the average success. In particular $b=o(r)$ and $\log(R+1)=o(r)$ suffice for a linear physical lower bound. This strengthens (6) and (8) in summary range. If all gates of the scan and all helpers are counted, simply use $b=0$.

For the [single marked separator](hidden.md), use the same argument on $U\cap J$ there. If the fixed support misses a positive fraction of slots in both groups, the number of distinct hidden slots missed is $\Omega(\ell)$ with probability tending to one. On those slots the reply rule is fixed given the label. Equations (10) and (11) then give vanishing success for $b+\log(R+1)=o(\ell)$, even with the [short index list](evidence.md#a-larger-ratio-with-a-genuinely-varying-bit). All raw label splices remain charged. These observations apply only on the indicated tagged calls. Equation (12) for ordinary circuits has no such restriction.

## Two controls

**One output bit per slot suffices.** For each address compute just the parity of its high group. It distinguishes states $0,1$ from $`2,*`$. In the first class leave $P_2$ and use pairs $P_1,N_1$ and $P_0,N_0$. In the second leave $P_0$ and use pairs $P_1,N_1$ and $P_2,N_0$. In every case the actual free digits are the named survivor and either one or both whole pairs. Thus on any genuine word one can switch the first paired position with this information alone. There is exactly one unpaired word and it is positive. As in [the full construction](gates.md#attaining-the-order-by-changing-pairs), the all-star template produces the mate's entire name, and the bank pairs return to themselves. Proposals on invalid old arguments are immaterial because roles are checked. This costs $O(r)$ local gates given the $r$ bits and $x$, and $O(rt)$ including the parity computations. For $b\le r$ supplied high parities one can compute the rest with $t(r-b)$ raw address bits.

**A logarithmic message singles out an answer for testing.** Instead supply the number of state-zero slots. Accept only words of $P_0,P_1$ digits with exactly this many $P_1$ digits, and test product membership once. A state-zero slot forces $P_1$. Every other slot allows $P_0$. There is exactly one accepted word and it is positive. The canonical name and its role follow from (1). This uses $\lceil\log_2(r+1)\rceil$ bits and one product test. On a print with more state-zero slots than reported, the test can accept nothing. This is precisely the failure excluded by reciprocal matching and explains why the proof of (10) cannot be applied to general scalar tests. Even transmitting the four exact state counts does not suffice for partners under the same bounded role access, by (11).

A complete scan can afford the linear message and the construction above. The bound concerns how much can be discarded **after** reading the verifier. It leaves open production with polynomial size on general prints.
