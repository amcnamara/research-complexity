# If reference cuts also have bins

This comparison strengthens the [step bin rule](records.md). Label cut $t$ by $`\lfloor t/L\rfloor`$, with cut zero before step zero. A control witness now also needs the bin of its replay cut. For consecutive visits at steps $`i\lt j`$, a cell witness now needs a bin in the closed interval

```math
\left[\left\lfloor\frac{i+1}{L}\right\rfloor,
\left\lfloor\frac{j}{L}\right\rfloor\right].
```

Keep all cursor conditions and the exceptions for consecutive actual occurrences. The condition for ordinary step donors still uses step bins. At $`L=1`$ this coincides with exact step and cut timing for the synchronized paths here. [The three-bit examples](examples.md) separate this model from exact step times alone.

## Lower bound with binned references

The support argument remains valid with a small refinement. Add both endpoint cut bins to the record. Given the step bin, the following cut bin has only two possibilities, including at the end of a path. Thus the row count is at most $`2C(N+1)H(1+\lfloor T/L\rfloor)`$ with the constants of [the record proof](records.md). This avoids assuming that an occurrence in the correct bin necessarily has its *following* cut in the correct bin.

If at most $r$ other words cover this refined support, use each covering occurrence both for the step and for the immediately following witness. That cut has the correct bin and port for control and is in the first allowed bin for the outgoing cell transfer. The replacement proof forces an $r$-disjunct matrix on **all** columns. The two independent covers in the step-only proof no longer suffice. Outside the same exceptional fraction and with $`G=\min\{J,\sqrt{JL}\}`$,

```math
H(1+T/L)=\Omega(J/(N+1)),\qquad
T+1=\Omega\left(\min\left\{\frac{J}{N+1},
\sqrt{\frac{JL}{N+1}}\right\}\right).
```

This is a lower bound of $G$ up to polynomials in $s$ when $`h=\lfloor\sqrt N\rfloor`$. The proof includes unequal lengths of the supplied histories. It applies even when only one of the link types has the extra timing condition.

## Converting timed trials

Suppose the tests for one fixed pair have public trial indices $`0,\ldots,P-1`$. Each pair $x$ associates an integer address $`A_x(i)\in[0,Q)`$ to each trial $i$. Assume every pair and pool of at most $r$ different other pairs have a trial with the target address distinct from all pool addresses. All trials can be computed locally with polynomial time in $s$ per trial and $O(s)$ bits, with common durations. There are movement allowances, computable from the public counters within the same resource bounds, $`d_i`$ for the successive changes of address, covering every path. Include the initial departure from zero and final return in their sum $D$. All indices and allowances fit in $O(s)$ bits.

Take $`g=\lceil\sqrt L\rceil`$ for $`L\le J`$. At trial $i$ move the measuring interval to left endpoint

```math
(B+2)\big(g A_x(i)+(i\bmod g)\big), \qquad (1)
```

with $B$ the common logical width. Use the active scan and marked list of [the serial proof](slots.md) at each destination. Every trial is active at its own position. Insert at least $g$ guard steps before each list, outside the interval of protected states and nonzero marks. All loops including movement and guards have data-independent durations, so the schedule of lists is common on every path.

A move with allowance $`d_i`$ now takes at most $`(B+2)g(d_i+1)`$ single-cell shifts. Pay the full allowance, padding by stationary iterations. The same estimate works at the endpoints by assigning residual coordinate zero to the origin. The interval carries the trial counter, remainder, position and all movement counters, each of $O(s)$ bits. Compute the remainder by a counter modulo $g$ and the products by fixed-length shift and add sweeps. The displacement scales the total number of shift iterations to $`O(Bg(D+P))`$. Executing those shifts, evaluating the trials, emitting each list and paying for the guards costs $`\mathrm{poly}(s)\,g(D+P)`$ steps per batch on $`O(B(1+gQ))`$ cells. The padding and return are included. There is no measurement of absolute time by the head.

Fix a separating trial in a replay. A different trial either uses a different residual coordinate in (1) or is at least $g$ trials away. In the first case the physical scan intervals are disjoint because they occupy distinct slots of stride $`B+2`$. In the second case at least $g$ guards separate the two lists, even between the last protected cut of one and the first of the other. Their times differ by at least $`g^2\ge L`$, so their bin ranges do not meet. Include setting and clearing steps inside each list. This argument also excludes a mark at any intermediate allowed bin of a vertical transfer within the list. It does not require a bin edge to align with the beginning of a trial.

In the separating trial itself every reference is displaced to a disjoint slot. Thus no reference supports the internal control switches or the vertical transfers of one. Nor can an ordinary donor provide a protected scan start or opening mark from a different trial, by exactly the same spatial and bin separation. A protected control segment consists of consecutive actual steps beginning at a scan start, and a vertical segment consists of consecutive visits anchored at the opening write. The [two witness arguments](slots.md) recover the whole pair. Each proof uses bins only for the link type under consideration, besides the stipulated step bins.

## Result of the conversion

Use the [timed nested construction](../tape-window-nested/route.md) at `512365693fc151b81bc54b54c7fb029b0f5923b8` for $`r\le\sqrt M`$. It can retain its original blocks. Each block has positive length and a distinct protected cursor, including the last. With its radix $q_0$ and depth $k$, the address range and trial count are $`Q=P=q_0^k`$, and total allowance $`D=(2+k(q_0-1))P`$. A carry through $i$ digits pays the whole suffix range $`q_0^i`$. In that proof (5) gives

```math
D+P\le r\,s^{O(1)}\,2^{O(\sqrt{\log_2(r+1)\log_2(2s)})}.
```

For $`r\ge\sqrt M`$ and $`L\le J=M`$ simply use the [step-only branch](slots.md) taking $`O(Ns^3\sqrt{ML})`$ steps. If $`L\gt J`$, the untimed serial construction suffices in all cases and the possibly enormous width need never be stored. Overall the upper bound with $O(s)$ common bits is

```math
N\,\mathrm{poly}_\epsilon(s)\, r^\epsilon G
\quad\text{for every fixed }\epsilon\gt0.
```

One can always take the better of this bound and [the step-only estimate](slots.md). The additional factor at intermediate caps comes from the timed parent. A polynomial-factor match for **this stronger convention** at all caps would also solve the outstanding $`L=1`$ case of the parent. Conversely a polynomial-factor timed construction satisfying the movement and trial hypotheses would give that match here. For example the [binary tree comparison](../tape-window-nested/tree.md) there has $`D+P=r\,\mathrm{poly}(s)`$, but costs $`O(s+s\log_2 r/\log_2(2s))`$ preparation. Allowing that increase gives the polynomial-factor match because this is still $`o(N)`$ at the sparse scale and (2) of [the record proof](records.md) still vanishes.

For an explicit contrast take $`h=\lfloor\sqrt N\rfloor`$, $`r=2^{\lfloor h/5\rfloor}`$, $`L=1`$. Timing donor steps alone forces $`\Omega(r^2/(N+1))`$ universally. Timing the relevant reference cuts as well permits $`N\,\mathrm{poly}(s)r^{3/2}`$ and even $`N\,\mathrm{poly}_\epsilon(s)r^{1+\epsilon}`$. Thus the two conventions differ by more than any polynomial in $s$ on this schedule.
