# Signed losses can be inflated after combining all uses of each gate

**Supervisor countertest for [signed reuse](../../../../../OBLIGATIONS.md).** The two signed losses in [SUBTRACT's balanced test](../tickets/ac-subtract/layers.md#3-the-two-signs-after-removing-arbitrary-predecessors) survive its common hinge. They can both be made arbitrarily large by a different common summand, even after exact cancellation by physical label. I use **one** auxiliary graph shared across all comparisons. This limits an upper bound on the supplied graph. It is consistent with SUBTRACT's lower estimates and leaves a bound after a paid redesign open.

## Statement on one graph

Use the [sprint model](../../../SPRINT.md) at `039415ad3efb8bbfbba007871c6793593f21e009`. From any supplied graph of $s$ physical maxima and additions in total, with $k\ge4$, and integer $j\ge0$, the following redesign costs $`O(s+k^2+j)`$. It preserves every original comparison gap as a function of **all** signed prices, up to orienting the two inputs the same way. Extra comparisons are horizontal, with no height dependence. Full generic coverage is preserved in both directions. In a full cover $`2s\ge 1+k(k+1)/2`$, since every coordinate must occur in a gate input to allow all required jump directions. Thus the overhead at $j=0$ is at most a constant factor.

Take $`n=4\lfloor k/4\rfloor=4r`$. For balanced subsets $A,X$ of the first $n$ positions, each of size $2r$, mark $`|A\cap X|=r`$. Keep spare bits zero. Use the [canonical prices](../tickets/ac-subtract/endpoints.md#limiting-prices-without-any-fixed-margin) $`w_A=u+\tau v_A`$ with $u$ penalizing spare singles only, $`\tau>0`$ sufficiently small, and $v_A$ having height $`r^2`$, singles $`2r-1`$ on $A$, pairs $-2$ inside $A$, other entries zero. Apex gaps for free words are $`\tau(|A\cap X|-r)^2`$. In particular every mark is approached by generic simple contacts for $X$.

At such a contact sufficiently close to $w_A$, take **any** comparison tying on two different singleton slopes. Its oriented input difference has gradient $`\lambda H_X`$, where $`H_X=e-c_X`$ and $`0\lt\lambda\le 2^s`$. This comparison is a copy of an old one, so the height bound follows from doubling at most $s$ times in the old graph. Fix any coherent trace of earlier maxima, one attaining input per physical gate. As in [the net identity](../tickets/ac-subtract/signs.md#net-loads-on-physical-slots), combine all signed uses before routing each load through the chosen slot. Write $`\theta_\alpha`$ for the resulting signed slot load and $`\delta_\alpha`$ for parent support minus that input support. At a different balanced row $B$, form the two nonnegative sums

```math
 U(B)=\frac{\sum_\alpha(-\theta_\alpha)_+\delta_\alpha(w_B)}{\tau\lambda},
 \qquad
 V(B)=\frac{\sum_\alpha(\theta_\alpha)_+\delta_\alpha(w_B)}{\tau\lambda}.
```

**For every $`B\ne A`$, each sign has at least $`|A\setminus B|^2`$ distinct earlier physical maxima contributing at least $`2^j`$ apiece.** All these slots are tight at $w_A$ and strictly slack at $w_B$. If $B$ is also marked for $X$ and the oriented gap is zero at $w_B$, then $`U(B)=V(B)`$ as required by the signed identity.

## Same function with different physical comparisons

On every unordered pair of free singleton prices $x,y$, in index order, take five maxima

```math
 P=\max(x,y),\quad Q=\max(3x,5y),\quad
 D=\max(4x,6y),\quad E=\max(x+5y,3x+y),\quad M=\max(D,E).
```

Distributing the sum gives $`P+Q=M`$. Sum the $P,Q$ terms over all pairs to make $L$ and sum the $M$ terms to make $R$. Thus $L=R$ as functions. Keep the two distinct additive expressions. There is no common maximum label among the immediate summands. The four linear gaps in each group are pairwise nonproportional, and the gap $D-E$ is nonlinear. The equality is a genuine common Minkowski summand which a geometric simplification is free to remove.

Use pairs of positive graph wires with their difference denoting the old function. Inputs use zero for the second wire. Enumerate the old physical operations in topological order starting at $i=1$. Write $`T_i=2^{s+j}4^i`$. Make $`T_iL,T_iR`$ by shared doublings. Add pairs componentwise. At maximum $i$ with pairs $`(x,f),(y,g)`$ use

```math
  \left(\max(x+g+T_iL,\ y+f+T_iR),\ f+g+T_iR\right).
```

All operations are binary sums and maxima with the original coordinates and zero. The second wires depend only on horizontal prices. The comparison gap is the old one exactly and the positive component adds a horizontal summand to the old support. On the common dense generic part of a simple wall such summands have point faces, since a nonzero horizontal difference cannot be parallel to $H_X$. Thus the nonpoint maxima match. A miss is relatively open before the finite generic exclusions, by persistence of point faces. This proves the equivalence even with differing lists of excluded hyperplanes, multiple witnesses, discarded wires or one last supplying maximum. Arbitrarily small margins and irrelevant breaks are allowed. Approximate coverage cannot become exact this way.

## Why signed cancellation leaves the extra payment

Freeze earlier copied comparisons according to the trace. Temporarily regard $L,R$ as distinct formal inputs. Each previous pair difference has auxiliary part $`\gamma(L-R)`$. At a sum the two coefficients add. At a maximum, selecting its first slot gives $`\gamma_{\rm left}+T_i`$, selecting its second gives $`\gamma_{\rm right}`$. By induction the new coefficient belongs to $`[0,2T_i]`$, since the child coefficients lie in $`[0,T_i/2]`$ with inputs starting at zero. Thus the current left-minus-right gap has auxiliary part

```math
   (T_i+\gamma_{\rm left}-\gamma_{\rm right})(L-R)
    =c(L-R),\qquad c\ge T_i/2 .
```

The coefficients after forward substitution equal the reverse net loads by distributing through the additions and the fixed choices. In particular every $P,Q$ carries $c$ and every $M$ carries $-c$ before routing further, up to reversing all signs. No earlier copy or repeated use was counted separately.

For $`i'\in A\setminus B`$ and $`h'\in B\setminus A`$ the two singleton prices exchange $`(a,0)`$ and $`(0,a)`$, where $`a=\tau(2r-1)>0`$. At the first row $P$ makes a strict choice and $M$ strictly chooses $D$, also strict inside. Those choices persist near $w_A$. At the other row the chosen slot of $P$ has slack $a$, and the chosen slot of $D$ has slack $4a$ or $6a$. They carry opposite net signs. Since $`c\ge 2^{s+j}`$ and $`\lambda\le2^s`$, both normalized contributions are at least $`2^j`$. Distinct exchanges use distinct unordered pairs and $`|A\setminus B|=|B\setminus A|`$. This proves the assertion for all traces.

## Conditioning and what remains

For fixed $X$ the number of marked rows is $`N=\binom{2r}r^2\ge2^n/(2r+1)^2`$. Any set of these rows containing $A$ with uniform mean of **either** loss strictly below $`2^{j-1}`$ must be the singleton $`\{A\}`$. Thus a list of $H$ sets per column serves at most $`H/N`$ of its marks at this threshold, even allowing the choice of comparison, trace and sign after seeing the mark. This holds for sets of rows themselves, or their intersections with the column's marked rows. Count the effective sets after any additional filtering.

In particular the [removal test](../tickets/ac-subtract/layers.md#3-the-two-signs-after-removing-arbitrary-predecessors) conditions on the oriented comparison being tied and at most $q$ chosen slots being tight. Those slots then contribute zero. For $g$ maxima in the new graph, the possible sets number at most $`2g(2g+1)^q`$ by listing the orientation and padding a slot list. So for polynomial $g$ and $`q\log n=o(n)`$, the low-mean fraction is exponentially small. Even without filtering, at the complementary marked row $`B=[n]\setminus A`$ each sign has $`4r^2`$ large contributions. Simply omitting fewer than that many gates leaves one of each sign.

These are presentation effects. Removing the displayed common summand returns to the supplied graph at its original cost. There is no estimate on a size minimum or on all paid presentations of the same contacts, and no unrestricted bound on $L(k)$. The result limits the use of small lists **before** simplification. It does not challenge SUBTRACT's lower estimates, require an output or imply a class conclusion.

**Attribution and verification.** The direct hinge control, net identity, canonical rows and conditioning are from SUBTRACT. [GLUE](../tickets/ac-glue/links.md#rate-and-exact-limitation) distinguishes physical cancellation from factoring hidden summands. Here the extra test uses one pair of shared expressions and scale separation at every comparison. [NetPadding.lean](NetPadding.lean) checks the support identity, local coefficient induction step, both directions of an exchange and normalization. The five Lean 4.19 reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](net_padding.py) cover 2,401 signed scalar pairs, 4,936 balanced row pairs, and 320 oriented gap tests on a reconvergent graph including repeated inputs. The structural proof, counting and application to all graphs are written arguments. Independent review and priority are open.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/net_padding.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/NetPadding.lean")
```
