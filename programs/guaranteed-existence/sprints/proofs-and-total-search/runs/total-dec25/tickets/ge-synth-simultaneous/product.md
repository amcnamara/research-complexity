# Three short refutations and an exponential unary cost

**Candidate for the simulation obligation.** There is one explicit family of CNFs with all three upper bounds below. No degree restriction is imposed on the lower bound. Put $`n\ge32`$, $`q=\lfloor 2n/3\rfloor`$. The main family has $`N=\Theta(n^3)`$ variables, $`\Theta(n^3)`$ clauses and width at most eight.

| Refutation | Degree or width | Cost |
| --- | --- | --- |
| Resolution | At most six | $`O(n^2)`$ steps |
| Unary Sherali–Adams | At most eight | $`O(n^2)`$ units including slack, plus the input if charged |
| Binary integer Nullstellensatz | At most eight | $`O(n^3)`$ terms and $`O(n^4)`$ bits |
| Unary Nullstellensatz | Arbitrary | Minimum size $`2^{\Theta(n)}`$ |

More generally, every real identity on this CNF with $S$ distinct nonzero cubes and absolute coefficient sum $L$ obeys

```math
S\ge(4/3)^q \quad\text{or}\quad L\ge 2^{n-q}/3. \qquad (1)
```

Use one vector of coefficients on the entire Boolean cube. Each cube fixes a clause violation with any additional literals of either polarity. Merge identical cubes, retaining any eligible clause, and drop conflicts. Repetitions and Boolean side equations give no other columns. The target is exactly one, with no proof extensions or dynamic inferences. Unary size pays for every unit. Thus $`L\ge S`$ for integer coefficients. Even a polynomial-support **real** proof must have an exponentially large coefficient. The same lower bound holds if only ordinary positive monomial multipliers are allowed.

This builds on [UNARY's count chain](../ge-unary-diagonal/core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` and the [supervisor's shorter chain](../../reports/2026-12-26-062058-ports.md) at `b3788bc41e1a5b2d212d3f32ed863d4c45555867`. I separately derived the cut calculation at length $n$ with factor six before reading that report. Count the shortening once. What needs proving here is that adding **both** easy alternatives preserves a lower bound on all mixed refinements. We use the actual inclusion moments to bound the cost of a test at either end of a port.

## One formula

The raw formula is $`A\land B\land P`$ on disjoint variables. An answer can use any violated clause of any block. All activity, cut and pebbling bits are ordinary inputs.

**One link.** Give each of two lists of ports an activity $`X_p`$ per port, either one or a bit. Repeated bits designate separate ports. Give each port a private sequence with one slot for each opposite port. With $b$ slots the endpoints are $`y_0=X_p`$ and $`y_b=0`$. At the slot $j$ for $v$ write $`D_{pv}=y_{j-1}(1-y_j)`$ and $`U_{pv}=(1-y_{j-1})y_j`$. Forbid each ascent $`U_{pv}=1`$ and, for every opposite pair, every complete pattern of its four adjacent bits with $`D_{pv}\ne D_{vp}`$. Simplify constants and omit inconsistent patterns. To forbid a cube, add the clause negating it.

The total activity on the left minus that on the right is a signed sum of these violations of width at most four. Indeed $`\sum_v(D_{pv}-U_{pv})=X_p`$. Subtracting the two sides pairs the descents into differences, each given by the mismatch patterns with their respective signs. This costs constantly many terms per pair on **all** inputs, including nonmonotone cuts.

**Block $A$.** Write $`C_i`$ for the sum of $2n$ new activity bits at layer $`1\le i\le n`$, with $`C_0=n+1`$. Addition concatenates lists, numbers denote that many ones and doubling repeats the list. Use the links
```math
(C_{i-1}+n,\ 2C_i)\quad(1\le i\le n),\qquad (C_n,\ n).
```
Fresh cuts are used throughout. This is the shrinking arm alone. Telescoping gives
```math
\sum_{i=1}^n 2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n)=1. \qquad (2)
```
There are $`\Theta(n^3)`$ cut bits and clauses. The proof uses $`O(n^3)`$ occurrences with at most $n+2$ bits per signed coefficient before collection. Collection adds at most $`O(\log n)`$ bits per coefficient. Ignoring the other two blocks gives both the binary upper bound and, by unit expansion, the unary upper bound.

**Block $B$.** Use one link with $n+1$ constant left ports and $n$ right ports with distinct activity bits $`z_v`$. The link identity gives the required unary Sherali–Adams equation
```math
(n+1)-\sum_v z_v=1+J,\qquad J=\sum_v(1-z_v). \qquad (3)
```
The left side has the signed violation expansion above. The slack consists of $n$ unit negative literals, all with positive coefficients. This is a one-sided near-balanced matching. Replacing each $`z_v`$ by one gives a short exact signed identity and destroys the example. More generally a two-sided imbalance would allow division by that imbalance for a short rational proof. Together with (2) this triggers the [two-list rounding bound](../ge-unary-ratio/ceiling.md) at `c1d949ce370e6987fb6877a245aff87ab1a46579`. The optional side is essential.

**Block $P$.** Use the [pyramid](../ge-synth-intersection/matching.md#pebbling) at `2144de66948ba9e075706f8a01a1b182c5ca607b`. Intervals $[i,j]$ in $[n]$ have the two immediate subintervals as predecessors, with no predecessors for singletons. All predecessors true imply the vertex is true. Require the apex false. There are $`n(n+1)/2`$ bits. Resolve in order of increasing length to derive all units and then contradict the apex clause.

**Final CNF.** Replace every raw bit, also in $B$ and $P$, by the XOR of two fresh bits. For a violation fixing $r$ raw bits use all $`2^r`$ clauses forbidding its complete preimages. This spends a factor at most 16 on (2) and (3) and doubles the slack count to $2n$. Literal indices and clause names take $`O(\log n)`$ bits. The input has $`O(n^3\log n)`$ indexed bits. The construction and upper proofs can be printed in polynomial time.

For lifted Resolution, derive the two clauses forbidding the two false patterns of each vertex. The source clauses are already present. For a fixed false pattern of an internal vertex, its two predecessor pairs have 16 assignments. Each gives a leaf extending either an already derived false-pattern prohibition or an input implication violation. Weaken to the six-bit leaves and resolve the four predecessor bits away in a binary tree. At the apex use the four patterns on its pair to derive the empty clause. This takes a constant number of operations per vertex. Weakening can also be removed by keeping subclauses and skipping a resolution when its pivot is absent.

The identity calculations use twins. In formal twin notation expand barred literals as $1-x$, retaining the corresponding complement-axiom multiples. A consistent cube on $r$ distinct bits gives fewer than $`2^r`$ such side occurrences, with degree at most $r$. The resulting ordinary multilinear equality is formal by uniqueness. Keep the conical slack as given, expanding it too for this check. This charges all side terms by a constant factor. In the ordinary convention the original violation remains an axiom, so expanding the multiplier suffices. If one charges all input axioms independently, add the input length.

## Why simultaneous tests stay bounded

We construct three independent signed functionals, each of total mass one. The product will test a proof **after** one common restriction. A signed law on finitely many bits is specified by its inclusion moments, the weights of requiring a set of bits to be one. Inversion gives the weight at exact one-set $R$ by summing the moments for $`S\supseteq R`$ with sign $`(-1)^{|S|-|R|}`$. Consequently zero moments on every superset of a forbidden pattern of ones exclude that pattern from the support.

### The two matching tests

On $A$ give the activity layers independent signed laws. For $`c_i=n+2^{-i}`$, each $r$-set in layer $i$ has moment
```math
m_r=\frac{(c_i)_{\underline r}}{(2n)_{\underline r}},
\qquad
r m_r+(2n-r)m_{r+1}=c_i m_r \quad(r\lt 2n).
```
Here the notation denotes falling factorials. Thus multiplying a positive monomial by the sum of a layer replaces that sum under expectation by $`c_i`$ provided fewer than $2n$ bits there are tested. This works for two copies of a list too.

For every link introduce latent edge bits. Conditioned on the activities use independent signed laws across links. An $s$-edge inclusion moment is zero except for a matching on active ports with $`s\le q+1`$, where it is $`1/(H)_{\underline s}`$. On $A$ use the formal left total $H$ obtained from the $`c_i`$, equal to the right total except at the last link. There $`H=n+2^{-n}`$ and the other total is $n$. On $B$ take $H=n$ and regard **all** ports as available for edge moments. Set each output bit $`z_v`$ to its incident edge sum. Thus it records use of that hole, without requiring every hole to be used. All these laws are supported on partial matchings by inversion.

Map an internal cut bit $`y_j`$ to the sum of incident edges at slots strictly after $j$. Keep the endpoints as specified. Every cut is now nonincreasing. With $`R_p=X_p-\sum_v e_{pv}`$ we have on this support
```math
D_{pv}=e_{pv}+[v\text{ first for }p]R_p. \qquad (4)
```
On the optional right side $`R_p=0`$ pointwise. Write $`\mu`$ for either expectation.

**Adding one edge.** Consider a positive monomial $M$ of at most $q$ latent edges and activity bits, using only edges on $B$. If its moment is nonzero, the required edges form matchings. The conditional moment is the product of the required activities including all endpoints divided by the link falling factorials. Each edge touches **at most one bit per layer**, even on a doubled list. Through $q+1$ factors all moments are nonnegative. Adding a required activity cannot increase them, by the successive ratios $`(c_i-r)/(2n-r)`$.

If $M$ already uses port $p$, multiplying by any subset sum of its edges retains the monomial or kills it. Otherwise let $s$ count the edges in its link. For a chain port let $K$ be the opposite formal total and $`X=X_p`$. For the optional link take $X=1$ and let $K$ be the number of opposite ports. Then
```math
\mu\left[M\sum_v e_{pv}\right]
=\frac{K-s}{H-s}\mu[MX]. \qquad (5)
```
Indeed adding an edge to any unused opposite port multiplies the conditional moment by both endpoint activities divided by $H-s$, using ones on the optional link. The $s$ used opposite ports contribute zero extensions, and are already forced active on the conditional monomial. Their removal subtracts $s$ even when some bits repeat. The layer recurrence evaluates the remaining sum. Conflicting monomials give zero throughout.

On $A$ this yields $`\mu[MR_p]=(H-K)\mu[MX]/(H-s)`$ for a fresh port. The defect for a used port vanishes. Only a **left terminal** port can have a nonzero defect and then $`|\mu[MR_p]|\le 2^{-n}\mu[M]`$. On $B$ the left ports have $K=H$, so their defects also integrate to zero. For a right port $K=n+1$, which gives $`\mu[1-z_v]=-1/n`$. Equation (3) therefore evaluates to zero on both sides. Positivity of the functional on slack would give the wrong conclusion.

**Mixed widths.** Expand a raw cube one literal at a time into latent monomials. Charge a branch with coefficient $a$ and current monomial $M$ by $`|a|\mu[M]`$. A positive activity costs at most the current price. For a fresh port any subset sum of edges costs at most the whole sum since every extended moment is nonnegative. By (5) its factor is at most one on $A$ and at most $`1+1/(n-q)`$ on $B$. This covers $`z_v`$ too. A used port costs at most one. A complement adds at most one further copy. Thus an arbitrary cube of width $w$ with $`w\le q`$ has price at most $`\lambda^w`$, where
```math
\lambda=2+3/n,\qquad \lambda^q\le 2^q e^{3q/(2n)}\le 3\cdot 2^q .
```

For a cube $W$ extending a mismatch, $`W=\pm W(D_{pv}-D_{vp})`$ because the source fixes both directions. Apply (4) and expand just $W$. At most one of the two defects can contribute. Ascents vanish. Hence every $A$ violation refinement of width $w$ has absolute expectation at most $`2^{-n}\lambda^w`$, and every $B$ violation refinement has expectation zero. No guessing of a satisfying assignment to an independent block was used.

### Pebbling and the common restriction

On $P$ give a positive monomial value one if its vertex set is reachable from the empty set by reversible pebbling using at most $q$ pebbles, zero otherwise. Extend linearly after Boolean reduction. A move toggles a vertex with all predecessors present. Each implication violation with any refinement through width $q$ is annihilated. Expanding other literals yields differences of monomials related by that move. Every other cube of width $w$ costs at most $`2^w`$ by expansion. This is the reachability test of [de Rezende et al., Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13).

For completeness, no reachable set contains the apex. Otherwise consider the first configuration meeting every source-to-apex path. The last move must place a source $[i,i]$, since placing an internal vertex would require the paths through it to be already blocked. Choose a previously free path from that source. From each $`[j,j]`$ with $`j\ne i`$ grow towards $i$ while keeping $j$ as outer endpoint until joining the chosen path at its first interval containing $j$, then follow it. Each such path needs a pebble strictly before joining. The unjoined portions on either side have distinct outer endpoints. An intersection across sides at $[j,k]$ would require each of $j,k$ to have entered the chosen path before the other. Thus these portions are disjoint, forcing at least $n$ pebbles including the source. This also kills all refinements of the false-apex requirement.

Take a purported proof on the lifted formula. **After seeing its entire support**, independently choose a free bit in each pair uniformly and set its partner to a fair bit. Relabel the free bit so that the parity equals the corresponding raw bit. A test of one bit in a pair survives with probability $3/4$, a test of both with probability $`1/2\le(3/4)^2`$. A surviving lifted source still fixes the full raw violation. Every term becomes zero or a single raw cube without increased width. If $`S\lt(4/3)^q`$, a union bound gives **one** restriction killing every term wider than $q$.

Apply the product of the three signed laws to this restricted identity. A surviving term testing $a,b,c$ bits on $A,B,P$ respectively has $`a+b+c\le q`$. A source in $B$ or $P$ makes the product zero. For an $A$ source the absolute contribution before its coefficient is bounded by
```math
2^{-n}\lambda^a\lambda^b 2^c\le 3\cdot 2^{q-n}.
```
This includes arbitrary restrictions on the other two blocks. In fact **only coefficients assigned to the terminal link of the shrinking chain** need be charged on this side of (1). The constant evaluates to one, so the triangle inequality gives (1). This obstruction survives the degree increase that gave an exact cheap tag test in [the earlier modular example](../ge-synth/modular.md) at `ed26680a21ba3e934504adf667f4a8c3116521d6`.

### Controls and scope

[Exact tests](blocks.py) expand both upper identities before and after substitution for $n=2,3$ and verify the two-sided shortcut. At $n=3,4,5$ the optional link gives 73, 501 and 4,051 nonzero atoms. The script tests all violations and their single added literals on those atoms, sums the terminal discrepancy directly by sizes and explores the pyramid up to $n-1$ pebbles. These small parameters check ingredients outside the claimed range.

For a nonzero mixed test, require the last left terminal port active, descending at its first slot, without the reciprocal descent. Take natural slot order. The two internal tests are the first internal bit of this left port and the last internal bit of the first right port, both zero. On the signed support this is precisely the event that the left port is active and unmatched. Also require a given optional hole unused and a given source of the pyramid true. The five-bit test has signed value
```math
\frac{2^{-n}}{2n}\cdot\frac{-1}{n}\cdot1=-\frac{2^{-n}}{2n^2}.
```
The first factor follows from (5) or by symmetry of the left terminal ports. At $n=48$ the script checks the value by the one-edge formula and checks all $`4^5`$ restrictions of the ten involved lifted bits. Each retains precisely one lifted copy and recovers the same test. Omitting the absolute value or treating the other blocks as satisfiable would miss the signed contribution.

[Lean](Product.lean) verifies `extend` for (5) given the summed edge relation, `avoid` for the union bound with finite restrictions and `charge` for the product conclusion. In `charge` divide the count factor by $`\lambda^a`$, multiply the optional factor by that same quantity and take $`D=2^{-n}`$ and $`B=\lambda^q`$. All three print only `propext`, `Classical.choice` and `Quot.sound`. The signed laws, pebbling, realization, probability calculations and asymptotics are hand arguments. Replay with Lean 4.19 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous
python3 -B "$d/blocks.py"
file="$PWD/$d/Product.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
```

The product method has an exact field-degree antecedent in [Hubáček, Khaniki and Thapen, Theorem 18](https://doi.org/10.4230/LIPIcs.ITCS.2024.63). Here one law has a nonzero defect, so an annihilator on each added block without control of its other moments would be insufficient. The qualitative unary versus binary separation alone was already reported by [Braulov, Filmus and Smal v1, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13), crediting Cavalar, Göös, Riazanov, Sofronova and Sokolov. No proof from their communication is assumed. Priority for this simultaneous result is unresolved.
