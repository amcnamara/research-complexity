# What can be saved by repairing one copy?

Use the [intact core test (18)](../tape2-prefix-intact/slices.md#a-simultaneous-test-on-the-unmasked-core) at `f686193b90852f9fd9f14168ce74eeaa9a299947`, with the [guarded core](../tape2-prefix-guards/guards.md#parameters-and-exact-core) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf`. All logarithms are binary. Fix $`0\lt\mu\lt1/8`$ rational, $`0\lt\epsilon\lt1/2`$ and $b\gt0$. For all large $n$ put

```math
\begin{aligned}
 N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,\quad
 t=2\lfloor L/16\rfloor,\quad K=2^{t/2},\quad R=32K^4,\\[0pt]
 m&=\lfloor(1-\epsilon)B\rfloor,\quad a=\lceil\log m\rceil,\quad
 d=n-a-2t-6,\quad c=S-t-3,\\[0pt]
 w&=\lfloor(\log(\epsilon B/8))/2\rfloor,\quad q=2^w .
\end{aligned}
```

The input to the core is $`(Z,y,r_1,r_2,p)`$ of widths $d,1,1,1,a$. The full original core $G$ has minimum circuit size **exactly** $c$. Work with binary AND and OR, unary NOT, free sharing, input and output selection. Nonconstant functions admit elimination of constant gates. We grant free constants, also for lower bounds under the unit-cost convention.

The field has leading $Z$ bit zero. Call the slice there with $y=0$ live. Its original bit is $`U_{x,P_D(x)}`$, where $x$ consists of the low $w$ bits of $p$, and $D$ consists of the data bits in the remaining $p$ and the remaining $d-1$ bits of $Z$. The latter are called high bits. The first $w$ data bits give the constant coefficient $s$. The data encode the coefficients linearly and injectively over the binary field in the prescribed polynomial basis. The formal degree is at most $`d_{\rm pol}=\lceil4/\mu\rceil`$. The live answer ignores the two scratch inputs $`(r_1,r_2)`$. The field with $y=1$ is zero. Preserve the entire prescribed nonfield function, including **all** adjustment, marker, payload and terminal answers.

## One-copy theorem

Take any two functions $H,H'$ each within $16bB$ bit changes of $G$, with the prescribed nonfield data. We allow $G$ itself on either side. Suppose a circuit computes $H'$ with one use of the entire function $H$ and at most $T-1$ other gates, for an integer $`t\le T\le 2t`$. The use has one output and can have arbitrary fan-out. Gates may be shared between computing its inputs and using its answer. No access to internal wires of the copy is allowed.

Except on seed mass at most $`2^{-\Omega_{\mu,\epsilon}(q^2/2^{2T})}`$, **every** such computation on the live field

1. calls $H$ on that same live field, with exactly the same $x$ and $D$,
2. can choose the two scratch inputs freely subject to the gate budget, and
3. must output the answer of that call unchanged.

In point 3 the assertion concerns the Boolean dependence on a formal answer bit with the ordinary inputs fixed. The result is uniform over payload, experiment, both adversarial changes, all choices of unmasked setting, all columns, and all circuits. The exceptional exponent is of order $`B/2^{2T}`$. No assumption about the level test or computable construction of the original core is required.

### Uniform tests of the seed

A cell in the live field fixes some of $x,D,r_1,r_2$ to constants. Use cells with at most $2T+4$ fixed coordinates. The following tests hold simultaneously off the stated exceptional mass.

* On each cell both seed answers occur, and each occurs on more than $32bB$ addresses. The same is true of finding unequal pairs along each free high input, with more than $32bB$ disjoint pairs.
* On a cell fixing at most $2T$ coordinates, map the input back into the live field by a projection (individual coordinates or constants), with resulting seed index $`(x',P_{D'}(x'))`$. If the maps on $x,D$ are not the identity **on the cell**, then neither the original nor the complemented projected seed answer agrees with the original on all attainable ordered pairs of seed indices.

For the first test, if $i$ argument bits and $j$ constant-coefficient bits are fixed, at least $`q/2^i`$ arguments and at least $`q/2^j`$ second indices per argument occur. Toggling a free high bit adds a nonzero monomial to the second index. At each nonzero $x$ it pairs the available indices without fixed points. Since $`i+j\le2T+4`$ and $`w-2T\to\infty`$, there are $`\Omega(q^2/2^{2T})`$ independent pairs of seed entries. Failure to obtain unequal answers on any pair, or failure to obtain both values among all the indices, has probability exponentially small in this number. Fixing a witnessed address outside the high bits and preserving its second index still gives at least

```math
 2^{d-1-(2T+4)-w}\gg 32bB
```

addresses by linearity in the high bits. For unequal pairs, starts along that fiber are disjoint from their translates. This proves the first assertion by union over cells and directions. The extreme value $T=2t$ works because $`w-4t=(\log L)/2+O_\epsilon(1)`$.

For the second test, call a source index bad if **some** address giving it maps to a different index. A nonidentity map on $x,D$ has at least $`\Omega(q^2/2^{2T})`$ bad sources.

* If $x'\ne x$ somewhere, fix at most two further coordinates to keep one unequal bit. Every source there is bad by the index count just given.
* Otherwise $x'=x$. Consider the formal polynomial of differences with data $`D'\oplus D`$. If some free data or scratch coordinate has a nonzero vector of coefficients in this linear difference map, flipping it adds a fixed nonzero formal polynomial, independent of $x$. Discard its at most $`d_{\rm pol}`$ roots. At each other available $x$, pair addresses by flipping the chosen coordinate. At least half the addresses have nonzero evaluated difference. All attainable original second indices at this $x$ have equal numbers of preimages since the original map is affine on a subcube. At least half of them are therefore bad.
* In the remaining case every free data bit must be copied into its own slot and no other, and there is no surviving scratch dependence. Only the slots of fixed data bits can have nonzero differences. For each such slot whose source is a free argument bit, freeze that bit as in a witness to nonidentity. This keeps a fixed nonzero formal difference polynomial. If the cell originally fixed $i$ argument bits and $j'$ data bits, at least $`q/2^{i+j'}`$ arguments remain. Discarding $`d_{\rm pol}`$ roots still leaves a constant fraction. For each such argument, at least $`q/2^j`$ original second indices occur, where $j$ counts the fixed constant-coefficient bits.

The last count by itself can lose a second factor $`2^j`$. Here is the sharper count. In this last case let $u'$ be the number of **different free argument bits** appearing in fixed data slots. Sample those bits uniformly. The difference vector is a nonzero affine map or a nonzero constant, so it is nonzero on at least half the settings. For each good setting the remaining argument count $`q/2^{i+u'}`$ tends to infinity uniformly because $`i+u'\le 2T`$. Only a vanishing fraction are roots. Thus a constant fraction of the **original** $`q/2^i`$ arguments work. This gives the claimed bound since $`i+j\le2T`$.

Choose one off-diagonal target per bad source independently of the seed. For either fixed choice of output polarity, agreement imposes an equality or inequality of two seed bits along each resulting edge. The undirected graph on incident seed indices has no singleton component. On a component of size $l$ there are at most two possible assignments, so the joint probability is at most $`2^{-\#\mathrm{bad}/2}`$. This also handles many-to-one targets and reversed edges. There are at most $`2^{O(n\log n)}`$ choices of cells and projections, absorbed in the exponent. This proves the tests. In the identity case the complemented answer is trivially impossible on clean entries.

### From actual gates to a projection

Fix all ordinary primary inputs used **directly** by any gate outside the call. Ignore pins of the call itself in making this list. There are at most $2T-2$ such inputs. An output consisting of a raw primary or constant alone is impossible by the first test, fixing at most one additional coordinate. On each resulting live cell, call inputs are coordinate copies or constants, and the output is a unary function of the call answer. A constant unary function is impossible by the first test and the radius on $H'$. Thus it is identity or negation. Every free high bit must occur in the projected call, since otherwise disjoint unequal pairs in the first test would require too many edits in $H'$.

The call cannot enter the nonfield even on part of the cell. If it does, fix at most one further bit to put it there throughout a subcell. On these addresses $H=G$. The nonfield formula depends on the $a$ low input bits, scratch bits, $y$, five low $Z$ bits and constantly many tag bits, together with a bounded number of conjunctions of literals. These conjunctions test the terminal row, the reserved rows, and the [initial segment rule](../tape2-prefix-guards/control.md#which-words-are-positive).

Fix $y$ of the query and the second and third $Z$ bits if needed. In a terminal or inactive region only the last-row test is long. In the adjustment region fix the reserved-row test and then the initial-segment test. An unfixed conjunction can be made constant by fixing one more free input to falsify a factor. This uses at most $1+3+2=6$ additional coordinates, within $2T+4$ in total. The output now depends on at most $a+O(1)$ original inputs. Some free high bit is missed, contradicting the first test. This argument uses exact agreement off the field.

If the query lies in the field with its $y$ bit one anywhere, restrict that way with at most one more fixing. The nominal query answer is zero. With all inputs except high bits fixed, the call is injective on the remaining high bits because each is copied. Thus in any such fiber at most $16bB$ addresses can read changed entries of $H$. The first test supplies either needed value on more than $32bB$ addresses **in one fiber** by its construction. The chosen polarity cannot give $H'$ there.

Finally the call is live everywhere. For each attainable pair of seed indices fix a realizing assignment except for the free high bits. Preserve $x'$ by at most $w$ further equations, and both second indices by at most $2w$ equations, all affine after fixing the arguments. At least

```math
 2^{d-1-2T-3w}\gg 32bB
```

addresses remain, with distinct call addresses. Some address avoids the edits to both words. The same polarity therefore relates the seed bits on **every** attainable pair. The second test forces the identity on both $x,D$ and the polarity. This proves the theorem.
