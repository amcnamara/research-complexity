# The physical charge with larger field chunks and on the two tags

**MOTION · transfer under [update](../../../../../../OBLIGATIONS.md).** Two applications clarify which resource these arguments use. At a fixed positive threshold exponent both physical tests tolerate $`\Theta(\sqrt{S\log S})`$ moves per input bit with a small enough constant. On the supervisor's two tags, the stopped argument can locate the same paid cells on a positive and many negatives. The negatives retain both tags. This does not certify expensive rejection on the equality promise.

## A larger read allowance at fixed exponents

Take $`S=\lfloor N^\mu\rfloor`$ for fixed rational $`0\lt\mu\lt1`$ and $`L=\lceil\log_2 S\rceil`$. For this application replace only the projection in [source.md](source.md#a-projection-source). Use the field construction in the [opening report](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md#building-the-words), with the packed table size used also by [SOURCE](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md). Choose

```math
Q=2^{\lfloor(\log_2(SL))/2\rfloor-8},\qquad d_0=\lceil4/\mu\rceil,\qquad
t=Q,\qquad k=\lfloor Q/d_0\rfloor,\qquad K=\lfloor k/16\rfloor,\qquad h=Kt/2 .
```

The high address word gives padded polynomial coefficients over the field of order $Q$. Write $x$ for the low $`\log_2 Q`$ bits. Use independent fair $`U_{x,y}`$ and output $`U_{x,p(x)}`$ for that polynomial $p$. The degree is at most $`d_0`$ eventually, since $`\log_2 Q\sim\mu n/2`$. Distinct high words give distinct polynomials. Within a chunk of $Q$ addresses all seed coordinates are distinct. Any two chunks share at most $`d_0\le t/k`$ by the root bound. This gives both the full and partial projections in the earlier arguments. For gate costs, evaluation takes $`O_\mu(n^2)=o(S)`$. Write $l$ for the largest power of two at most $`L/2`$. The [subset lookup](source.md#gate-budget) costs at most

```math
4Q^2/l+2l+2^l+O(L)\le S/4096+o(S)
```

since $`Q^2\le SL/2^{16}`$ and $`l\gt L/4`$. In particular the source still fits with room for the exact-cost substitutions, or for a prefix with inexpensive zero extension. It is a different fixed law from the small-threshold one.

The claims of [access.md](access.md#statement) and [opposite.md](opposite.md#a-conditional-theorem-with-a-uniform-alternative) hold for this choice of parameters. The read cap in the former and the read stop in the latter can now be set at a small constant times $`N\sqrt{SL}`$ and $`B\sqrt{SL}`$, respectively. The exceptional mass remains $`2^{-\Omega(SL)}`$, with constants allowed to depend on $`\mu`$. Here are the needed budget checks.

* We have $`h=\Theta_\mu(SL)`$ and $`H=\Theta_{\mu,\varepsilon}(SL)`$ with $H$ as in the partial test. Both ratios to the chunk length are of order $k$. Thus the same crossing averages discard sufficiently few split chunks when $c$ is small. The ratios $`nk/h`$ and $`nk/H`$ tend to zero, so all ordinary visit and tile headers fit. For fixed $D$, $`DA=o(H)`$ under $`A\le 1+ck`$. At the smaller suffix length $`B\ge 2^{14}Z`$ there are still enough whole chunks and groups. In the return test the list and sparse-difference bounds are unchanged.
* In the [rare-edge test](access.md#four-ways-to-select-blocks) the two fringes per tile now cost at most $`O_{M,\mu,\varepsilon}(NDA^2/H)`$. This need not be little-oh of $N$ for fixed constants. First take $`c\le1`$ small enough to control split chunks even in the three-term shift average. The mask, gap, quiet and threshold estimates give a fixed deficit $`\delta N`$ independent of any further decrease in $c$. Fix $D$ large for those estimates. Decrease $c$ once more so the fringe cost is below $`\delta N/3`$ for large $n$, using $`A^2/H=O_{\mu,\varepsilon}(c^2)+o(1)`$. Take $`\eta`$ sufficiently small for the visit price. No other term requires $`k^2=o(H)`$.

In particular the unconditional alternative in the second test now forces $`\Omega(B\sqrt{SL})`$ moves on both decisions from the free starting configuration. Indeed at the maximum cheap reading load the stated per-cell argument by itself gives only $`\Omega(B\sqrt{SL}/\log(2SL))`$. The next argument supplies the missing factor.

## Charge both the retained cells and the old span on the same mixtures

Here is a strengthening of [opposite.md](https://github.com/amcnamara/research-complexity/blob/c3d7149bb75bc159b316d5b0d1400e402fd13e09/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md) for **both** projection choices. Keep the common free configuration after $F$, the entire read stop case, and the same order of quantifiers. In the cheap reading case there is a set of nearby NO words as in that result, satisfying **also** the next bound on every run including the YES. For $V$ the work span during the reading phase from that cut, and $`c_e`$ the number of post-marker crossings of an edge,

```math
\sum_{e\text{ internal to }V}\min(h,c_e)=\Omega_M(Bh).
```

Even the span is common. One can select a common list of ordered local departures witnessing this bound, using an edge at most $h$ times in the list. Order here means within each kept tile, with no requirement on absolute step numbers. This and the retained-site bill are separate lower bounds. They may count some of the very same transitions.

**Wait for both targets.** Keep the retained-site threshold $r$, at $u$ crossings on each incident edge. For the second target take $`T=\lceil \lambda Bh\rceil`$ for a small constant $`\lambda\gt0`$. Count post-marker crossings on edges internal to $V$, clipping at $h$ per edge. Stop when both targets have been reached, or earlier at acceptance. In each reading visit give its minimum and maximum position in addition to its move count. This costs $`O(n)`$ bits and preserves $V$ exactly. All exchanges preserve these extrema visit by visit.

At the actual observation endpoint at least one of the two statistics has a small record. Use a tag to distinguish the following rules. At an early accepting halt use any rule for a missed target.

* If the site threshold is last, the number paid is at most $`r+1`$. Use the sparse differences and interior visits from [the stopped proof](opposite.md#only-encode-changes-outside-two-low-edges), regardless of the clipped sum.
* If the clipped threshold is last, the sum $X$ through the observation endpoint is at most $T$. Use the [clipped edge record](access.md#aggregate-cost-on-the-previously-visited-span) instead, regardless of the number paid. In detail, choose a shift making both $`WC\le2p`$ for reading crossings and the sum of clipped post-marker counts at tile boundaries internal to $V$ at most $`2X/W`$. Average the two quantities divided by their respective means, omitting zeros. Reduce the constant in the read cap at the outset to accommodate this factor of two. Send the exact marker contents of at most two extreme tiles. For other tiles meeting $V$, send the exact contents if either bounding edge has more than $h$ crossings. Otherwise send the whole tile's ordered post-marker visits just up to the observation endpoint. Each boundary crossing writes on departure. An endpoint inside a tile is recorded as in the stopped proof. If a whole tile arrives at the marker with the reference symbols, the reference visits there work without a list.

For the second rule the extra cost over the reading records is at most

```math
2gW+O_M(AB/h+X/W)=2gW+o(B)+O_M(\lambda B).
```

Both incident lists can charge a clipped edge, and an edge clipped at $h$ more than covers a raw tile. Since $`Gh\ge B/8`$ and $`2gW\le h/64`$, the two snapshot costs, for the marks and for the extreme tiles, sum to at most $`Gh/32`$. Choose $`\lambda`$ sufficiently small. The total bound $`Gh/8`$ therefore holds under either rule. Include both tags in the prefix code before excluding bad seeds. At an early halt the same contradiction with the YES catalogue applies.

**Preserve both targets.** On a remaining reference keep the first $r$ paid sites, breaking ties by position, and the first $T$ eligible clipped moves. Assign each site to its tile and each move to its departure tile. As before use the owner of a tile's last portion, if any. Of the $G$ groups exclude those with record length above $`h/2`$, consumption above $`8B/G`$, assigned sites above $`8r/G`$ or assigned moves above $`8T/G`$. At most a fraction $`1/4+3/8=5/8`$ are excluded. Take $`m=\lceil 8Z/h\rceil`$ of the others. Since $`m/G\lt1/64`$, varying just these retains at least $`7/8`$ of each list in tiles whose final portions are kept. All their post-marker local departures are replayed, with the original direction and site. This includes crossings out to a replaced tile. The clipped-sum lower bound follows by counting just these moves, which were selected with at most $h$ per edge already. A mixture need not hit the observer's targets in the same order. Its actual execution contains the required sublists.

There are again at least $`2^{2Z}`$ NO variants on $`O(SL)`$ mutable coordinates. In particular the second case forces $`\Omega(BSL)`$ old-span moves on every one of those executions even at the full read cap. This proves the unconditional alternative above by taking the smaller of the two case bounds.

## Transfer to the supervisor's prepared prefix and two tags

The [supervisor's stopped exchange](https://github.com/amcnamara/research-complexity/blob/5ca7ff84271b80e1587f4ffd45a74407260a0b46/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-151842-rejection.md) already proves slow nearby and distant NO instances on $`GaX'a`$ by preserving both move totals. The stop, the short group product and the counting of nearby rejections are shared ingredients. Here is the extra **location** conclusion on those same inputs. This application uses the supervisor's original parameters, without requiring the larger projection above.

Keep that report's $`0\lt\mu\lt1/8`$, $`q=\Theta(\sqrt S)`$, $`R=N/2^{\lfloor(\lfloor\log_2 S\rfloor)/4\rfloor}`$ data positions, field law on $X$, and final fixed tag $a$ of length $`m_0=\Theta(SL)`$. Fix each $G,a$ and start just after $Ga$. All matching inputs $`GaXa`$ are YES by the cited circuit proof. The fresh seed is independent of this initial configuration. The coarse catalogue $`Z=O(SL)`$ from [source.md](source.md#reaching-the-exact-threshold) suffices. With $`B=R`$, chunk length $q$, $`d=\lceil4/\mu\rceil`$, $`K=\lfloor q/(4d)\rfloor`$ and $`h=\lfloor Kq/2\rfloor`$, the full projection guarantee holds by the degree bound. In particular $`h=\Theta_\mu(S)`$, $`nq/h=o(1)`$, $`Z=o(R)`$, $`nm_0=o(R)`$ and $`m/G_{\rm groups}=O(Z/R)`$ when $`m=\lceil8Z/h\rceil`$. No small upper bound on the *number* of varied groups is required.

First use the report's cut after $X$, before the trailing $a$. Let $P$ count work moves during $X$. Outside fresh seed mass $`2^{-\Omega(S)}`$, if $`P\le cRq`$ for sufficiently small $c$, put $`A=1+\lfloor P/R\rfloor`$. Then there are $`2^{\Omega(SL)}`$ nearby NO choices $`X'`$ differing on $`O(SL)`$ positions, leaving both tags intact. On $`GaXa`$ and every such $`GaX'a`$, the same $P$ is paid during the data. After the data there are $`\Omega(R/\log(2A))`$ common retained differences, relative to the starting tape, each with $`\Omega(S/A)`$ departures, and $`\Omega(RS)`$ subsequent moves on the common data span clipped at $h$ per edge. These conclusions count work while reading the tag as well as after it. For a larger $P$, the matching and nearby rejecting runs each make at least $`\lfloor cRq\rfloor+1`$ moves during the data.

To justify the post-data replay, give the exposed symbol at entry and exit of each recorded later visit. A flag distinguishes visits with any input advance. Only the latter need their two absolute input cursors, at cost $`O(n)`$ each. Across disjoint interiors, or across whole tiles, at most $`m_0`$ visits advance the input. A zero-advance visit tests just the held letter and can be replayed at another occurrence of the same letter. On an advancing visit its entry cursor matches by induction, since every preceding advance count matched. The remaining string is fixed, so the entire visit is applicable, including the permanent marker. Thus an additional $`O_M(nm_0)=o(R)`$ bits suffice overall beyond the record bounds. For integer precision one may set the read stop at $`\lfloor cRq\rfloor+1`$ throughout this application.

Alternatively cut at the marker and include the fixed tag in the reading phase. The same claim holds with $P$, the span and the surviving changes measured through that longer phase, and only post-marker motion charged afterward. In the read-stop proof a stop inside the tag already has all data available. When selecting short groups count the $R$ data positions only, since the tag never changes. These are two alternative applications with potentially different NO sets. Neither forces a slow wrong-tag test with $X$ unchanged.
