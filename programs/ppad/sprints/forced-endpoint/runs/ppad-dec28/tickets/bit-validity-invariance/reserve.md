# Reintroducing a fixed face under a shared gate budget

**One-slot sufficient condition.** Use the [same verifier and length conventions](sparse.md#model). Let $Z$ be a nonempty invalid list with $v$ varying coordinates, and prescribe both $R$ and $C$ as in [the two-list description](limits.md#full-inputs). Suppose $b=n-v$ fixed coordinates satisfy $`b\ge 2\max(v,2)+3`$. Fix all $b$ positions to their values on $Z$ and call the remaining argument $x$. Write $F(x)=1$ for membership in the restricted list. Write $K(x)$ for the restricted predicate, and let $c$ be the common predicate value on valid names.

Suppose first that $F$ is nonconstant. In the shared binary layout with capacities $g,s$ at this particular length and width, assume one can compute $F$ in a prefix of at most $g-b$ gates and $K$ jointly in at most $g+s-b-1$ gates altogether. The latter computation may reuse the prefix. Then there is a genuine graph print at those very capacities with the required $R,C$. In fact inside the core it suffices to compute $K$ correctly wherever $F=1$.

To see the importance of one slot, any eligible missed print yields a core computation by restriction. Every fixed bit is essential to the verification function because flipping it at a listed point removes membership. For nonconstant $F$ the restriction pays back at least $b$ gates even **in the prefix**. If one further gate can be saved anywhere while retaining these prefix and joint guarantees, the sufficient condition applies. These are counts at the same split and width. No bit-length padding change is used.

## Core and new gates

In applying the [fixed-port count](sparse.md#restricting-the-inputs-of-an-unknown-circuit) when the restricted output becomes constant, syntactically keep the unrestricted inputs as live even if later simplification proves some subfunctions constant. If the original verification root has no live ancestor, all its ancestors were fixed. This can reduce the guaranteed saving by one. The constant case is detailed below.

For $`v\ge2`$, if $F$ is nonconstant then at least two of its coordinates are essential. Otherwise the nonempty restricted invalid list would have another fixed coordinate. Its output polarity may therefore be chosen freely by complementing the last truth table and adjusting later references. A constant result can use a constant reference. Restore the genuine verification output

```math
R(w)=\neg\big(F(x)\land [\text{all }b\text{ fixed bits match}]\big).
```

For $`v\ge2`$ reserve $b$ gates to do this, including a chosen order and grouping of the literal comparisons. Use one last gate to return $c$ if $R=1$ and $K$ otherwise. This is a binary truth table since $c$ is fixed. The last gate can absorb either polarity of the core predicate. The resulting DAG has a prefix computing $R$ within $g$ gates and the total count is at most $g+s$. Put the restored verifier first after its necessary core computations, then the remaining gates in dependency order. If necessary include earlier predicate gates in the prefix and fill any unused slots by dead gates. Only the map references are left to provide.

## The maps

If the fixed positions include both a one and a zero, the [face construction](sparse.md#realizing-a-validity-function-at-no-additional-gate-cost) already suffices, even with the original verification and predicate circuits.

For all fixed bits one, retain the data $x$ in both maps. The successor sets all padding bits to one except one chosen position where it writes $F(x)$. The predecessor preserves the padding except that this position copies another padding coordinate. Now $`P(0)=0\ne S(0)`$. The forward composition sets all padding bits to one, and on that face the reverse composition agrees exactly at $F=1$. This uses the restored core wire with the indicated polarity.

For all fixed bits zero and $R(0)=1$, choose two such bits $u,v'$ and preserve the rest. Use

```math
S(w)_{u,v'}=(R(w),R(w)),\qquad P(w)_{u,v'}=(u,0).
```

Forward equality requires $v'=0$ and $u=R(w)$, so fails at zero. Under $v'=0$ the predecessor fixes $w$ and reverse equality requires both bits equal to $R(w)$. The resulting invalid set is precisely as prescribed. This works even with the original verifier and no extra slot.

It remains to treat all fixed bits zero and $R(0)=0$. This is the case in which the first edge must be reciprocal. Put $T=\neg F$ so $T(0)=0$. For the displayed construction, use at least two data positions and denote their count by $k$. Use two groups $y,z$ of $k$ zero padding bits each, three more zero positions $i,j,h$, then any remaining padding $d$. Choose the aggregation computing $R$ so that $`[z=0]`$ is a gate result. Use

```math
\begin{aligned}
w&=(x,y,z,i,j,h,d),\\[0pt]
S(w)&=(z,x,0,0,i,[z=0],0),\\[0pt]
P(w)&=(y,0,x,T(x),0,0,0).
\end{aligned}
```

The source has $P(0)=0$, $S(0)\ne0$ and $P(S(0))=0$. The compositions are

```math
\begin{aligned}
P(S(w))&=(x,0,z,T(z),0,0,0),\\[0pt]
S(P(w))&=(x,y,0,0,T(x),[x=0],0).
\end{aligned}
```

Joint equality away from the source forces $y=z=0$, then all padding zero and $T(x)=0$. Conversely every nonzero member satisfies both equalities. The reverse failure at zero is exempt. Thus checking the source has cost no gate beyond the restored verifier. The coordinate $`[z=0]`$ serves in the actual verification tree as well as in the successor.

## A constant data indicator

If $F$ is constant, it is one. In this case the verifier costs $b-1$ gates by testing exactly the padding bits. Its output may be a direct reference in the small-width cases only, which the stated bound on $b$ avoids. When $v=0$ and the padding target is zero, use $P$ constantly zero and $S$ constantly any nonzero word. The forward equality holds just at zero. If $v=1$ and all padding targets are zero, the previous shift works with single-bit $x,y,z$ and with the marker testing $z$ and **one extra padding bit** for simultaneous zero. Both maps put zero at that extra position. It is zero on input to the marker in the reverse composition. This marker is again part of the padding test. For $`v\ge2`$ the previous argument uses $T=0$. The all-ones case uses the raw constant one for $F$.

Here the sufficient core condition is $`g\ge b-1`$ and a core predicate of at most $`g+s-b`$ gates, allowing its output polarity to be absorbed as above. This leaves a slot for the final mask. If $K$ is constant the requested output is a constant or $R$ or its complement. In the latter case a separate negation may require a gate when the desired output is $`\neg R`$. Under the one-spare-slot hypothesis the gate is available.

In fact for constant $F$ a spare slot need not be assumed. The verification cone requires at least $b-1$ gates by connectedness. If $K$ is nonconstant, at some data point its value differs from $c$. Hence flipping **any** fixed bit at that point changes $C$. Restricting just the predicate cone saves at least $b$ gates by the port count as the remaining output is nonconstant. A possible negated raw output of the restriction costs nothing inside the new final mask. Thus the restricted predicate fits $`g+s-b`$ gates. For constant $K$, if the desired output is $`\neg R`$, the earlier of the two complementary functions requires at least $b-1$ gates, and the other at least one further gate. Hence $`g+s\ge b`$ in this case too.

## Where one more gate can be saved

For nonconstant $F$, one gate outside the joint cones of $R,C$ suffices by restriction. This includes a gate used only by the given maps. There are additional cases even with every gate used.

* If $C$ is constant or $R$, use the corresponding direct reference on the new graph. For $`C=\neg R`$, take the earlier of the complementary outputs. Its cone belongs to the prefix since $R$ does. After $b$ deletions this gives $F$ in at most $g-b$ gates, leaving one extra gate in the total for the complement.
* If $C$ depends on $R$ through at least one gate in the supplied DAG, first keep the original $R$ computation. In all of its outgoing uses for computing $C$ substitute zero. This is legitimate for the core predicate on $F=1$. At least one immediate consumer is now removable by bypassing a unary or constant gate. This occurs outside the verification ancestors. The $b$ deletions **within** those ancestors by fixing the padding still apply. Thus the sufficient counts hold, including when the last unary polarity must be absorbed into the new final mask.

Here is a further structural sufficient condition for nonconstant $F$. Work in the joint DAG. Assume the fixed bits enter only through their match signal $p$ formed by a tree of $b-1$ gates. Suppose its sole use is a gate $`V=p\land h(x)`$, allowing polarities at this gate and in its uses. Assume $V$ is neither output and has at least two different immediate consumer gates. No idle gate is needed.

Force $V=1$ in the remaining computation. Delete the match tree, the gate for $V$ and at least two now unary or constant consumer gates. Call the two restricted functions $`A_1,K_1`$, taking the verification result in invalid polarity. When $h=0$, changing $p$ from zero to one cannot change the invalid indicator, so $F=0$. When $h=1$, $`A_1=F`$ and $`K_1=K`$. Thus

```math
F=h\land A_1,\qquad F(x)=1\ \Longrightarrow\ K_1(x)=K(x).
```

Retain the computation of $h$ and restore $F$ with one gate. At least one consumer of $V$ was an ancestor of the verification result in the prefix since the fixed bits are essential to it. Hence the core verification count is at most $`g-(b-1)-1-1+1=g-b`$, and the joint count at most $`g+s-(b-1)-1-2+1=g+s-b-1`$. A forced constant or input literal can be absorbed with its required polarity in these new gates. This meets the sufficient condition above.

With just one consumer this saving calculation is short by one. An XOR at the entry can switch its active value with $x$, so constant substitution does not yield the displayed identity in general. No necessity of the structural condition follows.

## Consequence for short certificates

For arbitrary syntax-reading invariant programs, suppose a bad length for a coordinate has a missed implementation with nonempty invalid set, $`g+s\le n+c_0\lceil\log_2(M+2)\rceil`$, and one unused joint gate as above. Assume enough fixed coordinates for this construction, or the face condition in [the earlier bound](limits.md#when-the-budget-alone-supplies-a-certificate). Then that miss has a polynomially checkable certificate with an actual failing print. The same holds with any of the additional cases proved above in place of the unused gate, including constant $F$.

Indeed, guess a replacement print, the exceptional lists and the appropriate map construction. Use the [counting argument](limits.md#when-the-budget-alone-supplies-a-certificate) on its **actual** $R,C$ cones to certify the two lists including exhaustion, using a constant reference for an empty exceptional list. Verify the map wiring and the gate restoring $R$ from the core output and padding tests by syntax. The core output must refer only to data positions and must have the polarity used by the chosen maps. Its restriction on matched padding is certified by the checked value of $R$ there. Check the marker group in the padding tree. For the shift case verify $T(0)=0$. This proves eligibility on every raw name by the inverse identities above. Run the given test on the actual print. Invariance supplies the same mistake. If the predicate is changed to a constant reference, the discarded gates can stay.

By [the variation bound](variation.md), there is a constant $c_1$ depending on $`c_0`$ such that the fixed-coordinate hypothesis follows whenever $`n\ge c_1\log^2(M+2)`$ and the gate and invalid-name bounds hold. For $`n=O(\log M)`$ one can verify all words directly. These conditions do not exhaust intermediate widths or the tight joint case. A deterministic scan for a valid name alone does not certify the advertised verification function on every word.

## Two path tests for the last slot

Here are stronger versions covering many intermediate implementations. Assume $F$ nonconstant, and that $K$ takes both values on $F=1$. Otherwise the predicate is a constant, $R$ or $`\neg R`$ on the full cube and the direct case applies. Fix all but one of the $b$ fixed coordinates to their target values. This already removes at least $b-1$ gates in the prefix by the port argument. Call the remaining bit $p$ in its matching polarity. The two output functions in invalid and exceptional polarity are

```math
A(p,x)=pF(x),\qquad B(p,x)=pG(x),\qquad G(x)\le F(x).
```

The polarity of either gate result can be changed with compensating changes to downstream tables. The two outputs need gates, since $F$ and $G$ are both nonconstant. In this reduced DAG we need save **one** gate in the verification prefix and **two** overall to meet the core bounds. If $p$ directly feeds two different gates, substitute one for $p$, bypassing both, at least one in the prefix. Count a repeated identical operand of a single gate as one consumer and simplify unary steps freely.

### A constant value before the first split

Follow the single-use chain from $p$ to its first wire $V$ with two different consumer gates or a designated output. Suppose the chain uses $m$ gates and $V$ has a constant value $`v_*`$ when $p=1,F(x)=1$. If $V$ is the verification result itself, the earlier direct argument applies. It cannot be the predicate output, since $G$ is nonconstant where $F=1$. Thus assume $V$ branches.

Along the chain every other operand is independent of $p$, since no earlier wire on the chain has a second use. For each gate record when the unary transformation of the incoming bit is invertible. For an XOR or XNOR this holds always. Otherwise it is a constant condition or one literal of the other operand. Let $D$ be the conjunction of these conditions, so $`D(x)=1`$ exactly when the two $p$ settings produce different values of $V$. Force $`V=v_*`$ in the downstream computation to get $`A_*,B_*`$.

```math
F=D\land A_*,\qquad F=1\ \Longrightarrow\ G=B_* .
```

Indeed $F=1$ requires sensitivity and gives both equalities on that set. If $F=0$ and $D=1$, both possible values of $V$ give zero for $A$. When $D=0$ the first equality holds by insensitivity. Delete the $m$ chain gates and bypass at least two immediate consumer gates, one in the verification prefix. Use at most $m$ gates in that prefix to conjoin the conditions with $`A_*`$. Constants and unary polarities are absorbed into the tables, including in the final predicate mask. This gives both savings. The match-signal AND calculation is the elementary instance of this argument after input restriction.

### A single path to verification, with arbitrary reuse for the predicate

Suppose there is just one directed path from $p$ to $A$ in the verification cone, counting a repeated operand after unary simplification only once. This hypothesis allows the path to branch toward $B$ any number of times. It allows arbitrary data-only circuits. Every other input to a gate on the path is independent of $p$, or there would be a second path to $A$.

Now $F$ is exactly the sensitivity of $A$ in $p$ for the given $x$, as the output is zero for $p=0$. Therefore $F$ is the conjunction of the side conditions just described. Let $l$ be the number of nonconstant conditions. A constantly false condition is impossible, and $`l\ge1`$ by nonconstancy of $F$. Restore $F$ using at most $l-1$ gates combining these literals. A single resulting literal can be oriented at its generating gate since $F$ needs at least two inputs.

For predicate computation we only need the path's signals where $F=1,p=1$. All $l$ tested conditions there are true. Replace each corresponding gate by a wire with possible polarity change. Keep XOR or XNOR computations needed for the predicate. Since the path starts at one, the first such computation, if present, has become unary, hence can also be bypassed. This deletes at least $l+1$ gates and adds at most $l-1$. If no such computation occurs, every path signal is constant on these inputs. The predicate must depend on $p$ somewhere since $G$ is nonempty. It must have a consumer of $p$ or of a path signal outside the verification path, because the predicate varies where the path is now constant. At least one such consumer can be bypassed by the same constant substitution. It cannot be a needed side computation for the restored verification since that would give another path to $A$. In this case too the prefix saves at least one and the joint computation at least two.

The resulting DAG is acyclic. Compute the unchanged ancestors of the side operands and $F$ in the prefix, then any remaining predicate computations in their old relative order. A reimplementation in the earlier certificate regime thus needs neither a checked proof of this path analysis nor a test for equivalence on arbitrary graphs. The verifier checks the new normal form directly. Outside these cases a variable value at a shared branch can reach the verification result on several paths. The single-path conjunction formula does not account for reconvergence.
