# Pricing the choice and reading the answer

Use the [exact model](live.md#the-interface). Suppose the increasing target has ordinary size $`s\le n^A`$ eventually, with $A$ fixed. All thresholds, masks and repeated copies below count in a single nonuniform DAG. The answer can be recovered from an arbitrary legal name without a completed word. This resolves the evaluation issue left in [the earlier handback](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/result.md). The remaining premise concerns supplying the name.

## A weight is enough

Write $`w=|x|`$. A legal no name $j$ is the weight of some no superset. A legal yes name is the weight of some yes subset. Hence $`w\le j`$ at a no and $`j\le w`$ at a yes. **Away from equality the direction alone determines the answer.**

Let $`C_j`$ be a positive circuit agreeing with $f$ on weight $j$ only, with arbitrary behavior elsewhere. Use

```math
D_j=[w\ge j+1]\lor([w\ge j]\land C_j),\qquad
f=\bigvee_{j=0}^n (z_j\land D_j). \qquad (4)
```

Here $z$ is the one-hot name. At equality the source supplies the answer, and otherwise the two thresholds enforce the correct direction. In fact (4) works for a set of enabled indices whenever

* on a no, every enabled index $j$ has $`w\le j`$,
* on a yes, some enabled index $j$ has $`j\le w`$.

These conditions are also necessary for (4) with the specified gates. A no input may have an empty set of enabled indices. The rule allows enabled indices whose actual completions need not exist.

All $`C_j`$ together cost at most $`2(n+1)s+O(n^3)`$. For a list of length $a$, form all prefix thresholds for at most $`2a^2`$ gates by the recurrence

```math
T_{i,j}=T_{i-1,j}\lor(T_{i-1,j-1}\land x_i)
```

with the usual constant boundaries. Count the full input and each list omitting one coordinate. At weight $j$, the threshold for at least $j$ ones among all other bits supplies the complement of the omitted bit. All layer copies share these thresholds. Propagate both signs through the ordinary DAG, swapping at NOT and using the dual for the negative gate. Each layer uses at most $`2s`$ gates. This works even at weights zero and $n$. Equation (4) then adds at most $`2(n+1)`$ gates for the clipped layer answers and $`2n+1`$ for the masks and union. Thus **any circuit supplying the legal name on the whole cube gives the scalar bit with the same NOT budget** and one polynomial overhead. The assumption on the source is used only to pay at equality.

## The common rank

For one nondecreasing rank $`0\le R\lt K`$ and every exposed bit $z_j$, the positive cuts on the whole cube are

```math
E_i=[R\ge i],\qquad
H_{i,j}=[R\gt i]\lor([R=i]\land z_j),\quad 0\le i\lt K .
```

Put $`E_K=0`$. Suppose the rank and name cuts jointly cost $S$. Then

```math
H_{i,f}=E_{i+1}\lor\bigvee_{j=0}^n(H_{i,j}\land D_j)
```

is exactly the odd cut for the scalar answer. At rank $i$ this is (4). Above it the leading guard suffices, and below it all terms vanish. This costs at most $`(2n+2)K`$ additional gates over the name cuts and the clipped layer answers. The rank is unchanged. For the scalar bit alone it even suffices to have positive gates $`Z_{i,j}`$ satisfying the two directional conditions **only at rank** $i$. In this case clip the union of $`Z_{i,j}\land D_j`$ between $`E_i`$ and $`E_{i+1}`$ at cost one more gate per rank. Conversely given scalar cuts choose $`Z_{i,0}=H_{i,f}`$ and zero elsewhere. This last equivalence concerns directional covers. It does not supply legal completions.

For completeness, use [the common selector](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/proof.md#what-has-to-share-the-rank). At each depth of a balanced bisection of the $K$ values, OR the midpoint comparisons masked by their node flags, negate once, and split each internal flag with these two signs. Retain finished leaves. At most $`4(K-1)`$ binary gates and $`\lceil\log K\rceil`$ NOTs produce the flags. Recover the answer with $`2K-1`$ gates by a masked union and the name with $`(n+1)(2K-1)`$ more. Alternatively read (4) after selecting the name. Thus $`K=o(n)`$ with polynomial positive cost under one exponent gives a growing scalar saving. The converse rank extraction for any **specified** outputs uses the [transcript sweep](names.md#external-inputs-and-an-exact-count) with the same order for all outputs, at most $`2^q`$ ranks and at most one circuit copy per cut. A scalar-only upper bound need not provide those other outputs.

## Paying only for live tests

Here is the precise sufficient condition for attaching the proposed name to a scalar solution. This separates the raw positive tests from the larger class of common ranks above.

Let $`0,\ldots,P-1`$ be depths with a unique minimum on every interval. On a yes, feasible weights form the interval from the lightest yes subset through $w$, by interpolation. As on a no let $e$ be the first feasible depth. Let $`A_j,B_j`$ be total positive circuits. For $`d=\delta(j)`$ require $`A_j`$ to indicate infeasibility on a no only when $`e\ge d`$, and $`B_j`$ to indicate feasibility on a yes only when $`e\ge d`$. Off those promises values may be arbitrary subject to positivity. Form the positive bits

```math
U_i=\bigwedge_{\delta(j)\le i} A_j,\qquad
V_i=\bigvee_{\delta(j)\le i} B_j,\qquad
0\le i\lt P.
```

On no inputs $`U_i=[e\gt i]`$. On yes inputs $`V_i=[e\le i]`$. The first hit forces the prefix thereafter. At the actual first depth, the unique chosen position has indicator

```math
Q_j=\bigwedge_{\ell\ne j,\ \delta(\ell)=\delta(j)} A_\ell
```

on a no and $`B_j`$ on a yes, provided $`\delta(j)=e`$. This uses only live tests.

Suppose a scalar rank $`0\le r\lt L`$ with positive cuts $`[2r+f\ge t]`$ for $`1\le t\lt2L`$ is also supplied. Denote the combined positive cost of those cuts and the raw live tests by $`S_0`$. Append all $U_i,V_i$ to the unary score cuts to obtain a list of length $`M=2L-1+2P`$. Take $R$ to be its sum, so $`K=M+1=2L+2P`$. At a fixed rank value $a$ the complement of any entry is the threshold for at least $a$ ones on the list omitting it. This holds even when some list entries coincide. Therefore at this rank both signs of the scalar answer are available from the parity of the unary score, using adjacent cuts. The no-depth indicator is $`U_{i-1}\land\neg U_i`$, and the yes-depth indicator is $`V_i\land\neg V_{i-1}`$, with $`U_{-1}=1,V_{-1}=0`$. Gate each by the correct answer sign, combine with $`Q_j,B_j`$ respectively at the designated depth, and take the union for the name. No individual complement of a raw test is needed. Clip each resulting local bit $g$ to $`E_{a+1}\lor(E_a\land g)`$ to obtain its odd cut.

| Positive construction | Binary gates beyond the supplied $`S_0`$ |
|---|---|
| Running prefixes and all same-depth indicators | At most $`2(n+1)+(n+1)^2`$ |
| All sum thresholds and all lists omitting one entry | At most $`2M^2+2M^3`$ |
| Answer signs, depth transitions, masks and odd cuts | $`O(K(L+P+n+1))`$ |
| Bisection and selection of answer and name | At most $`4(K-1)+(n+2)(2K-1)`$ |

There are at most $`\lceil\log K\rceil`$ NOTs. The table gives a single fixed degree if $`S_0`$ has one and $L,P$ are polynomial. In particular if $L,P=o(n)$, attaching the name this way preserves a growing scalar saving. For the lower-median order $`P=\lceil\log(n+2)\rceil`$, but [the live test already fails](live.md#putting-the-comparison-first) on both benchmarks independently of the scalar solution. The table is a conditional construction, with no inference from ordinary size to its extra hypotheses.

**Boundary.** At the other extreme, take $`\delta_0(j)=j`$ on no inputs and $`\delta_1(j)=n-j`$ on yes inputs. The first legal name is always $w$. The corresponding no failure tests $`[w\gt j]`$ and yes success tests $`[w\ge j]`$ work on their live inputs. These are polynomial positive, but the name changes at every step of a full chain. Hence any common rank for its one-hot bits has at least $`n+1`$ values, since at equal rank all those bits are nondecreasing on comparable inputs. This order pays for the weight in ranks. On the hard faces a constant free name suffices. The missing global construction is a name or directional cover with cheap positive cuts at sublinear rank, under the ordinary size hypothesis alone.

[Cuts.lean](Cuts.lean) checks (4), the lift to odd cuts, the live prefix and pivot implications, and two implications used in the stronger bound. The latter take the lock and release implications, or a strict increase per fresh block, as premises. Source circuit realizations and the asymptotic lower bounds are hand arguments with the stated inputs.
