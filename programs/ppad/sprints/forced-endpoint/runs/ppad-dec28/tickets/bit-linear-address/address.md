# Linear tile addresses fail even for a signed threshold

GEOMETRY · Candidate for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

**No.** Let $m$ be the number of vertex bits and $N$ the length of the locality-two description. At each fixed AND and OR depth $`d\ge2`$, with one literal slot per printed bit, length-only wiring and $`W=m\log^{O(1)}m`$ wires, the tile width in the [wider placement](../bit-fixed-depth/expanded.md) must satisfy

```math
\ell=\Omega_d\left(\frac{m\log m}{(\log\log m)^{d-1}}\right)=\omega(m).
```

Constants can depend on the wire budget. There are **two independent requirements** that already force this bound.

1. Even on instances with one sink, the signed sum on the right has to tell the two colours apart. A fixed threshold suffices for the obstruction. Arbitrary cancellation and placement anywhere in the triangle are allowed.
2. Even with colour fixed and a two-edge path, verifying that a **particular** original vertex has a full face projecting to it already needs this many supplied bits at small observation cost. This bound survives without any sign or side condition.

The full request imposes both requirements. They apply to separate subfamilies. The first charges the dividing line alone. The second charges the witness even conditional on the projected endpoint. Both are consequences of [the signed observation bound](budget.md), using the published parity correlation theorem of Impagliazzo, Matthews and Paturi (IMP).

## Model

Use the [program conventions](../../../../../../CONTROL.md) and the [parent print](../bit-short-address/address.md#what-is-supplied-and-what-is-charged). At large $m$ put $`w=\lceil\log_2 m\rceil`$. Each of $`2m`$ records gives two ordered $w$-bit zero-based names and four table bits. Fields are low digit first, with the first pin the low table index bit. Thus $`N=2m(2w+4)`$. Inputs describe proposals $`S,P`$ with $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$. Only pairs $`u\to v`$ with both proposals agreeing count. Loops are incident in both directions. A genuine answer is a nonzero vertex incident in exactly one direction, with sign positive at a sink and negative at a source. Its first bit is its colour.

Put $`M=2^\ell`$ and $`L=64M`$. The [parent grid](../bit-simplex/geometry.md) has integer vertices in $`x,y\ge0`$, $`x+y\le L`$, unit squares cut from northwest to southeast and lower triangles along the hypotenuse. The base has label one through $`x=24M+7`$ and two afterwards. The rest of the exterior has label zero. A face with three distinct labels has sign $`+1`$ in cyclic counterclockwise order $`0,1,2`$ and $`-1`$ in the opposite order. Other faces have sign zero. Put a face on the right when its least horizontal coordinate is at least $`L/2`$. The requested bijection preserves every answer, sign and half on **all** source-valid inputs including mixed instances.

The labeller receives the two coordinates and the $N$ slots. All other bits in the print are fixed by length. Charge every predecessor port with repetition, arbitrary reuse, address arithmetic, auxiliaries and both outputs to $W$. Signed wires are allowed at no extra depth for the lower bound. We permit even nonuniform circuits. At a fixed vertex each binary output specializes to a circuit of depth at most $d$ and at most $W$ AND and OR gates, after constant folding. An imposed exterior may be free. A length-only print is crucial to this specialization.

## Independent digits in a colour

Here is the [three-answer clock](../bit-bad-seeds/cube.md) and its unbroken variant. We spell out the construction because the number of independent digits, the endpoint set and the exterior signs each matter. It uses the [earlier single path](../bit-free-completion/wiring.md) idea. Compare also [the table and wiring projections](../bit-merged-terms/result.md).

For $`m\ge64`$ take

```math
k=\lfloor\log_2(m/w)\rfloor,\quad B=2^k,\quad T=\left\lfloor(m-2B-2w-6)/2\right\rfloor,\quad H=1+\lceil\log_2 T\rceil .
```

Two banks at physical coordinates $`B+j,2B+j`$ hold constants equal to the parity of $j$ for $`0\le j\lt B`$. These form level zero. At level one there are $T$ XORs of pairs chosen with completely independent names $`B+a_i,2B+b_i`$. Higher levels XOR consecutive pairs from the preceding level, copying a last unpaired value. Level $H$ is the single root and occupies coordinate zero, the colour bit. The full evaluation is $V$.

Use clock positions $`t_0,\ldots,t_{H+2}`$ and two auxiliary bits $`a,b`$. The levels above zero have at most $`2T+H-1`$ positions by summing the ceilings. The whole construction fits since $`2B+2T+2H+4\le m`$. The remaining positions write zero in both directions. All pin names other than the specified bank choices are fixed. Both bank bases are aligned to $B$, so only the low $k$ digits of the $`2T`$ varying names change. The total number of independent bits is

```math
n=2Tk=(1/4+o(1))N .
```

Repeated names and unrelated rows are both legal. All truth tables are fixed on each cube. The first-pin convention just exchanges the two middle truth entries relative to the clock printer.

In $S$, update the levels simultaneously from the old positions using the indicated constants, XORs and copies. Write this update as $`U(z)`$ on the data $z$. Set

```math
t'_0=1,\quad t'_1=t_0,\quad t'_{j+1}=t_j t_{j-1}\ (1\le j\le H+1),\quad a'=\lambda t_H(1-t_{H+1}),\quad b'=a(1-b).
```

Here $`\lambda`$ is a fixed truth-table bit for each cube. In $P$, shift the clock back by setting $`\widehat t_j=t_{j+1}`$ and $`\widehat t_{H+2}=0`$. Return each level-$`i`$ datum multiplied by $`t_{i+1}`$ and copy both auxiliary bits. Each output uses at most two pins.

Let $`v_j`$ have the first $j$ clocks set, correct data $V$ on levels strictly below $j$ and all remaining bits zero. For any mutual tail the last clock is zero and each noninitial true clock forces its predecessor true, by $`P(S(x))=x`$. Thus the clock is a prefix of length $`j\le H+2`$. The auxiliary equation $`b=a(1-b)`$ forces both bits zero and the other equation then excludes exactly $`j=H+1`$ when $`\lambda=1`$. Each level-$`i`$ datum must equal $`t_i`$ times its forward update, forcing the data by induction from level zero. Conversely each allowed $`v_j`$ advances to $`v_{j+1}`$ and is recovered by the backward mask. Inactive positive levels receive zeros and write zero. Consequently these are **all** edges. Zero has predecessor zero and the valid first step.

With $`\lambda=0`$ there is one noninitial endpoint $`v_{H+3}`$. With $`\lambda=1`$ there are two sinks $`v_{H+1},v_{H+3}`$ and a detached source $`v_{H+2}`$. All hold the root, which equals parity of the $n$ independent printed bits. Each side of the promise occurs equally often. The signed sum of the genuine endpoints is one in both versions. Stray isolated words contribute nothing.

## What a dividing line must carry

For an oriented edge with labels $`i,j`$ define $`e(i,j)=[(i,j)=(1,2)]-[(i,j)=(2,1)]`$. The three edge values around a counterclockwise face sum to its sign, including zero for repetitions. Shared edges cancel. The line $`x=L/2`$ is a grid line, so the right half is itself a triangle. Its boundary is traversed along the base to the right, up the hypotenuse, and **down** the dividing line. The right base is constant two. Even the corner edge from two to zero on the hypotenuse has weight zero. For $`c_y`$ the label at $`(L/2,y)`$, the signed right sum is therefore

```math
R=-\sum_{y=0}^{L/2-1} e(c_y,c_{y+1}).
```

[Seam.lean](Seam.lean) proves this for arbitrary labels with those two exterior conditions. It explicitly includes both square faces and every last unpaired lower triangle. The whole boundary similarly has total sign one from the sole base transition.

On the clock cubes exact signed correspondence gives $`R=1`$ on odd and $`R=0`$ on even, even with three endpoints. Literal colour agreement of all full faces also suffices on these cubes by the whole boundary identity alone. Relax either requirement to just $R$ above a fixed threshold on odd inputs and at or below it on even ones. Integrality gives a gap of at least one. A reversed convention merely reverses the test.

Take the $`L/2`$ seam edges as sites in [inequality (1)](budget.md#a-counting-bound). Four binary questions read the two endpoint labels and determine one signed contribution. Coordinates at a given site are constants. No circuit for the sum is assumed. Therefore

```math
\ell+5+4\log_2 3\ \ge\ \frac{c_d n}{(1+\log_2(1+4W/n))^{d-1}} . \qquad (2)
```

In fact one need count only edges whose two labels together can depend on **every** one of the $n$ digits. Any missing digit pairs opposite parities with the same edge value. The same proof gives the displayed lower bound up to an additive constant for pointwise approximation to the right sum within any fixed error below one half. The margin is then at least one minus twice that error.

At near-linear wires, $`1+\log_2(1+4W/n)=O(\log\log m)`$. This proves the stated obstruction. With $`O(N)`$ gates the lower bound strengthens to $`\Omega(N)`$ by using the gate count in place of $W$. Conversely, if $`\ell\le C m`$ for a fixed constant $C$, (2) gives

```math
 W\ \ge\ N\,2^{\Omega_{d,C}((\log m)^{1/(d-1)})}.
```

For inversion one may assume $`W\le N^3`$ since larger values already imply the claim with a sufficiently small constant. A polynomial side length would give a logarithmic left side, impossible even with any polynomial number of gates at fixed depth. At succinct side length $`2^{O(m)}`$ even exponentially many edge terms are too few for near-linear gates. This holds for the fixed seam regardless of whether any full face is on a diagonal tile. It permits both signs in each half and uses no endpoint decoder.

## When the colour is public but the projection matters

An independent obstruction comes from the [two-step probe](../bit-short-address/address.md#a-positive-test-for-a-prescribed-target). Put $`s=m-3`$, $`k=\lfloor\log_2 m\rfloor-1`$ and $`B=2^k`$ for $`m\ge8`$. Write vertices as $`(c,H,T,z)`$ with $s$ payload bits. Among physical positions $`3,\ldots,m-1`$ the entire interval $`[B,2B)`$ is available. Fix $X$ with the bit at physical position $`B+j`$ equal to parity of $j$, zero elsewhere in the payload. For each payload row $i$ freely choose a $k$-bit number $`a_i`$. Let $`z[a_i]`$ denote the bit at physical position $`B+a_i`$. Fix the colour $b$ once and use

```math
S(c,H,T,z)=(bH,1-H,H,(\text{if } H\text{ then }z[a_i]\text{ else }X_i)_i),\qquad P(c,H,T,z)=(0,T,0,(T X_i)_i).
```

The conditional reads only $H$ and the selected bit. The $`X_i`$ are fixed table entries. All $`n=sk=\Theta(N)`$ low name digits vary independently. These are constants and literals of the binary description with no offset carries. The backward image consists of zero and $`(0,1,0,X)`$, so the only edges form the path

```math
0\longrightarrow(0,1,0,X)\longrightarrow(b,0,1,(\mathrm{parity}(a_i))_i).
```

Both edges are mutual and the known source is valid. The full endpoint determines global parity of the name digits by XOR of its payload, although its first bit is constant.

Permit a deterministic decoder with a supplied $a$-bit string and up to $q$ adaptive questions for a vertex label or a print bit. Give it unrestricted computation on that information. Require each report sound and all endpoints covered. For a fixed branch the next coordinate is fixed and a print-bit query specializes to a literal or constant. Thus $`r=2q`$ binary questions suffice. Read the global parity from any endpoint report. [Coverage](budget.md#coverage-without-a-signed-identity) gives

```math
a+2q\log_2 3\ \ge\ \frac{c_d n}{(1+\log_2(1+2q W/n))^{d-1}} . \qquad (3)
```

Even give the decoder a **single fixed requested payload** for free and only ask it to attest membership. Exactly $`2^{n-s}`$ inputs give that payload, all on one global parity side, since every row has independent digits and exactly half of its settings give the requested parity. Count the strings returning a positive report on each input. On the opposite side their count is zero, and on the requested side its mean is at least $`2^{1-s}`$. Thus (3) loses only $`s-1`$ bits on the right. The one-string bound also gives conditional min-entropy at least the right side of (3) minus $`2q\log_2 3+s-1`$ for a successful supplied string on uniform inputs with that particular endpoint. This holds for every payload. No balance of projection fibres is needed.

For a diagonal tile take $`a=\ell+9`$ for the tile index, two four-bit offsets and a triangle bit, with $`q=3`$. An arbitrary full face anywhere has $`a=2(\ell+6)+1`$ bits from its square and triangle. Both costs contradict (3) at $`\ell=O(m)`$, even after the fixed-target loss. The same obstruction holds for any polylogarithmic $q$. At linear $a$ and near-linear $W$ one needs $`q\ge 2^{\Omega_d((\log m)^{1/(d-1)})}`$ up to constants depending on the linear budget. Indeed $`q\ge m`$ already suffices for that inequality, and otherwise the denominator in (3), even after the loss, must be $`\Omega(\log m)`$. Polynomial observation budgets can therefore give a different test. In particular reading every printed bit supplies information outside the small-query hypothesis.

## Scope

The first forced increase is already visible at a fixed seam edge summed over its possible locations, or at verification of a supplied projected face. Neither argument pays for finding the witness. The [control and cost record](tight.md) separates observations, physical wires, binary print, boundary data and cancellation, gives the known general upper bound, and checks a shorter construction on the test families. This is a structural obstruction for this representation. It supplies no lower bound for unrestricted decision time. Priority and independent review remain open.
