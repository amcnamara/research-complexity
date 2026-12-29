# Keeping the original number of positions

**GUARD · reuse · candidate.** For every full source at the literal cap, the [initial-order choice in the repeated test](../l3-guard-packing/repeat.md#the-allowed-operation) at `15ae81d7a75257b01307858aa99af2de594986f4` admits a growing gain in the stated deep range. Use a CERT shift on the selected product. We can keep **exactly** the original number of positions. An arbitrary nonnegative number of correction rounds is allowed, and one suffices. The cuts come from the given source on that product. The starting order matters here. This statement permits the named initial shift and does not imply a collapse starting at a prescribed unshifted transcript.

## Quantifiers

Use [the model and two placements](bands.md#setting-and-quantifiers) at `b96d91dc0c49234afdd9fa0c4a58030d47cc6e66`, with the fixed ordered split family and first-core singleton charge at the [brief pin](../../../../SPRINT.md) `c060812c806717c8acbca153a2de1d39121b3dfc`. Start with **any** exact full-closure decision of size $`s\le P^8`$ and $k$ NOTs. Count each physical binary AND, OR or unary NOT once, including complements. Fix any topological NOT order, and put $`N=2^k=o(P)`$, $`\ell=\log_2 P`$. Consider any sequence of orders on which $`N\ell/P\to\infty`$.

Choose the product after seeing the separator. For the unpruned wire map, use $`M=4P^9`$ as the monotone single-block budget. For the pruned variant add the preprocessing and guard charge $L$ to this budget. The three Lift2 premises give the needed block hardness by increasing the constant $K$ in the piece size $`\lceil K\ell\rceil`$, before fixing $H$ and $`d=\lfloor\delta\ell\rfloor`$ in [the local rule](bands.md#the-local-rule). Use a linear-width interior band and the corresponding installation hypothesis. The pruned variant is separate from the proof using wires only.

We obtain one product of $`m=\Theta(P/\ell)`$ blocks and one initial order of length $`Q_0=N`$. On it, **for every** $`j\le k`$ with $`n=2^j=\omega(P/\ell)`$, the operation (6) with cells of length $`B=N/n`$ has a choice of ranges and positive flags giving

```math
 S=O\left(\frac{P}{\ell}\frac{N}{n}\right),\qquad
 m+1\le S,\qquad
 \frac{(m+1)N}{S}=\Theta(n). \qquad (6)
```

All flags and comparisons for one such choice fit the stated **joint** block budget. The same product can serve all depths by using just the full-depth solution if finer cells are allowed. The certified descent changes ranges at every step. The gain factor is $`\Theta(n\ell/P)`$. In particular at $`j=k`$ this reaches a constant fraction of the entire starting length. It is a relative count on the assumed sequence. It does not force $`N\ell/P\to\infty`$.

## The first producer provides the space

Start with twice as many available blocks, adjusting constants. Use [the halving step](../l3-product/product.md#what-the-first-cuts-can-keep) at `86682b0a0c758623998ecc4f32f4378a58c4789a` once. The first producer $g$ is positive, including any monotone preprocessing. Split blocks equally. If some positive setting on the left with right at top gives zero, pin that left setting. Then $`g=0`$ on all remaining words. Otherwise pin the right at top. Then $`g=1`$ on all successes. In the latter case **do not** assume this for failures. The constants are fixed for all future comparisons on all remaining blocks.

Write $`p\in[0,N-1]`$ for the original actual NOT-input word and $y$ for the original answer. Put $`D=N/2`$. Use these increasing tables, with $`z=2p+y`$.

| Case | Position $`I(p)`$ | Signed position $`V(z)`$ |
|---|---|---|
| Zero | $`\min(p,D-1)`$ | $`\min(z,2D-1)`$ |
| One | $`\max(0,p-D)`$ | $`\max(0,z-2D)`$ |

On every demanded input with $`G=1`$, $`V(z)=2I(p)+y`$. In the one case, every lower-half word present on this demand has $`y=0`$. Clamping its tag to zero is exact even when upper-half positives occur at position zero. This is the only use of the first-producer agreement on positives. The tables are increasing on **all** formal arguments, including unattained ones.

Apply [CERT's ordered segments](../l3-cert/shift.md#the-ordered-segments-and-the-price) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c` with those $D$ segments on the product. With $v'$ the actual physical population after placement, set

```math
 w=\lfloor P/(D+1)\rfloor+1,\qquad
 q=\lfloor v'/w\rfloor,\qquad T_0=I(p)+q . \qquad (7)
```

It is increasing, $`0\le q\le D`$, and $`T_0\le N-1`$. An odd cut at position $l$ is the comparison $`V(z)+2q\ge2l+1`$ on guarded inputs. At a fixed old tag it is one positive threshold or a constant. Thus [the one-pass tag calculation](../l3-guard-packing/cost.md#one-traversal-for-all-the-flags) supplies each cut with at most $`s+P(P+1)+2(N-1)+4k+8N`$ gates, plus the common placement, guard and a final AND. In particular no bit of $p$, $`T_0`$ or the population is free. The order and the cuts are defined on one simultaneous product, before selecting a depth or a descent.

This is a proof on the given physical source even at $`s=P^8`$. The allowance to start with a shifted order is essential to the argument. If actual NOT digits for (7) are desired on the **placed problem**, CERT (9) with $`t=r=k`$ and the displayed segments suffices at cost

```math
 s+kb_*+2P^2+(k+1)(6Nk+4(N-1)+4k)
```

plus preprocessing, guard and a final AND if needed. Here $`b_*`$ counts distinct old binary gates between NOTs. At saturation this can require a changed degree. The segments are only valid on that product. A physical redesign for the **whole host** instead has the [separate shift or grid price](bands.md#literal-cap-on-the-separator) and may use another NOT.

## A comparison using only a proper prefix of the old producers

Take $`Z'=v'+df`$ from [the unary construction](bands.md#a-cheaper-flag-for-the-shift). On the pruned placement include **all original pieces**, even those now pinned, as guards against a lost permission after preprocessing. On $`G=1`$, $f$ equals the decision on demanded inputs. Its own bit is not made available. Every unary threshold of $`Z'`$ together costs $`O(P^3)`$ positive gates.

Group $c$ consecutive $j$-bit cells per range with possibly fewer in the last one, where

```math
 c=\left\lfloor\frac{d}{2wB}\right\rfloor,\qquad
 r=\lceil n/c\rceil .
```

Since $`w=\Theta(P/N)`$, $`c=\Theta(dn/P)\to\infty`$ and $`r=\Theta(P/\ell)`$. Arbitrary shorter unequal ranges work as well with their own count. Choose $`t=\lfloor\log_2(cB)\rfloor`$, $`e=2^t-1`$ and

```math
 u=I\left(2^t\lfloor p/2^t\rfloor\right).
```

The two tables for $I$ are increasing with increments at most one, so $`u\le I(p)\le u+e`$. The approximation omits $`t=\log_2(N\ell/P)+O(1)`$ final producers. This grows without bound. In particular, $`t\lt k`$ eventually since $`d=o(P)`$.

For a range $`[a,b]`$ use the single output

```math
 F_{a,b}=G\land[Z'+wu\ge w(b+1)] . \qquad (8)
```

Indeed $`w(b+1-a+e)\le2wcB\le d`$. On a positive of label at least $a$ we have $`v'+wI(p)\ge wa`$, whence $`Z'+wu\ge wa+d-we\ge w(b+1)`$. On a guarded failure of label at most $b$, $`Z'+wu\le v'+wI(p)\lt w(b+1)`$. The guard handles other failures. Therefore (8) serves every nonlast flag in the range and also serves the new cut obligation at **any** output position of that range. A last cell has constant flag one. On a slice at its current top's range, (8) rejects every failure. Hardness forces a missed positive in a strictly smaller range. This proves all the changes on one trajectory. By the offset rule $`S=rB`$, proving (6).

### Joint price and a request input

Write $`U_*`$ for the size of the **union** of original binary ancestors of the first $`k-t`$ producers. Only this prefix enters (8). At a fixed prefix the threshold $`w(b+1)-wu`$ is hardwired, with constants beyond the ends of the unary table. Its result increases in the prefix. Use [CERT's prefix traversal](../l3-cert/shift.md#building-the-digits-and-the-final-guard). For each old cut position AND its live parent flags with the appropriate last-left-prefix lookup, OR to supply the complement at every use, then AND both rails into child flags. The first equal pair decides by the reverse sweep. In the absence of a collision the last lookup gives the answer. This charges at most $`4(2^{k-t}-1)+4(k-t)`$ beyond the ancestors. With the guard the **whole vector** of flags and comparison outputs costs at most

```math
 L+O(P^3)+r\left(U_*+4(2^{k-t}-1)+4(k-t)+1\right)
 \le L+4P^9 . \qquad (9)
```

The final inequality holds eventually. It even permits an additional ordinary comparison (7) per range if required, with room in the same final bound since $`r=o(P)`$. No joint savings across different old traversals are assumed. This is an upper bound on the minimum joint price.

If just an OR of the requested outputs is needed, take an extra positive request wire per range, independent of this pass. At every lookup prefix use the OR of the requested table entries, each ANDed with its request. It is still increasing in prefix for fixed requests. Thus one traversal of those ancestors suffices for this **single output**, for $`L+U_*+O(P^3)`$ including request routing. The vector price (9) is what permits arbitrary taps on individual outputs. The two interfaces should not be identified. At the literal $`P^8`$ per proof test the additive overhead must actually fit. The original separator stays at its given cap throughout. This distinction also holds if all the saved old ancestors lie late, or if a single expensive early ancestor supplies every producer.

## First failed premise for a stronger reading

Neither replacing (7) with $p$ nor demanding (7) on the entire physical cube is justified by the halving step. It fixes a high digit on **positive completions of one product**. It does not show that an old positive of rank $a$ gains $`b-a`$ old positions when $d$ absent ports are enabled. Here is a full-closure control of this particular inference.

Fix a core placement from [the first proof](bands.md#two-residual-placements) with an all-positive word $x$ using a coherent tuple row per piece. In one piece more than $`d+1`$ permissions are absent for the chosen small $`\delta`$, by the full alphabet and logarithmic size. Let $R$ be the conjunction of a coherent **physical** row contained in $x$. Pick a physical vertex $u_0$ away from the piece and set $J$ to the AND of all ports outside that vertex. Put $E$ equal to the OR of the sixteen ports there. On $`J=1`$ the full answer is exactly $E$. A single allowed star extends with all other lists full, and an empty list excludes a row and is covered by moving the charge to this vertex by edge offsets. On $`R=1`$ the answer is one and $`E=1`$.

Start from any hypothetical deep source and OR $`R\lor J`$ into every NOT input, preserving bypass uses. Call the resulting output $`C'`$. Return $`E\land(R\lor J\lor C')`$. When neither test holds the old decision is intact, with $E$ necessary for every positive. Append a last NOT on a missing permission $z$ of the chosen piece. To keep its output used one may AND the result with $`z\lor\neg z`$. This adds $`O(P+k)`$ physical gates and one NOT, so the literal cap needs this much slack and otherwise the degree allowance changes. At $x$ the new actual label is $`2N-2`$. Enabling any $d$ missing permissions avoiding $z$ leaves that label fixed. The host negative with all lists full except the empty one at $`u_0`$ has label $`2N-1`$. Thus full correctness by itself does not give (1) in [the local proof](bands.md#the-local-rule) for the two terminal labels. This control targets one placement and a sufficient condition only. Its last NOT can be deleted and the exhibited positive has a cheap certificate. It does not obstruct alternative flags or placement optimization.

The universal conclusion here concerns initial orders permitted to depend on the product and use the CERT shift. An assertion solely about applying (6) to a given **raw** transcript needs a separate argument. The count in (6) alone is also insufficient to remove the deep-range assumption, since the count factor already uses $`N\ell/P`$. Neither case infers an upper bound for the entire residual promise from correctness on one side.

## Verification

[Headroom.lean](Headroom.lean) checks the range of (7), exact clipped tag identity, monotonicity of the table and the flag inequality including prefix error. Lean 4.19.0 with trust zero reports `propext` and `Quot.sound` on all four, and `Classical.choice` also on `agrees`. [requests.py](requests.py) exhausts 20,960 signed states including 4,192 low negatives in the high case, 128,000 range tests and 1,556,480 subsets of requests counted with multiplicity. It uses four finite parameter choices with zero to three omitted digits. It checks the lookup algebra. The original physical traversal is separately exercised by [the earlier circuit test](../l3-guard-packing/traverse.py). The halving, wire installations, asymptotic costs and global descent argument remain hand deductions.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Headroom.lean")
python3 -B "$d/requests.py"
python3 -B "$d/../l3-guard-packing/traverse.py"
node graph/github_math.cjs "$d/order.md"
```
