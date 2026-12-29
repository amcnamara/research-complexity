# What could be erased in a worst-case circuit argument?

The [union estimate](count.md) is relative to the uniform measure on distinct promised prints. There are three different scales here.

* A polynomial number of exceptions can be hardwired with polynomial overhead by a nonuniform circuit.
* Hitting every robust face at linear dimension already requires exponentially many exceptions in print length, even though they can have exponentially small **relative** size in print length.
* Even discarding every point on **every** exact high-width face at linear dimension leaves a projection of the whole smaller promised problem. This is a worst-case statement about a particular deletion.

## A projection avoiding the entire union

Fix $`0\lt\rho\lt1`$. At each dimension $m$, remove every promised print lying on any fully promised raw-bit face of dimension $`r\ge\rho m`$ whose answer has **exact** real width at least $`2^{r/960}-1`$. This includes every robust face at these dimensions. For this comparison we may even allow arity bits to vary.

For all sufficiently large $n$, the full promised problem at dimension $n$ projects into the survivors at $m=cn$, for any fixed integer $`c\ge4096/\rho`$. Here a projection prints constants and individual input bits. Keep the first $n$ coordinates, including colour. Widen the old name fields by adding leading zeros and keep the old arities and truth fields. Fill the remaining rows in **both** maps with nullary zeros. Update the unary header. Every pair of maps on a valid print becomes

```math
S'(u,y)=(S(u),0),\qquad P'(u,y)=(P(u),0).
```

A mutual edge is exactly a smaller mutual edge extended by zeros at both ends. Source validity and all endpoint colours are preserved, including on disconnected components. Zero padding never repairs a mixed instance.

**Every face through this image is controlled.** Consider any fully promised face through the padded print. The header is fixed by length. In each additional row no arity bit can vary, since flipping it alone would give a positive arity with a zero name, which is invalid. The unused fields must remain zero. The predecessor's sole entry is fixed at zero by $P'(0)=0$. The successor's sole entry could be free. Write $y$ for all such free entries and $x$ for the free bits in the original $2n$ rows. Thus $y$ specifies the free parts of a constant padding output. The core rows may now read the padding positions, and may have changed names, arities and tables.

If any bit of $y$ is one, no head can be a tail. The padding coordinates of every head have the nonzero constant pattern, while every tail has zero padding. Source validity then makes the first head a sink. Let $p(x)$ be its colour, the first truth entry of the first successor row, a constant or projection even when the arity changes. With $f$ the face answer, the exact identity is

```math
f(x,y)=p(x)+[y=0]\big(f(x,0)-p(x)\big).
```

For $y=0$ there are at most $`4^n`$ possible ordered pairs of core words. Enumerate all such pairs with blank padding and weight the test of each mutual edge by its change in colour. The sum equals $f(x,0)$ by the [signed identity](../../../../../../CONTROL.md#signed-identity), and each test is a product over individual core rows. This argument does not require the core to ignore padding on the face.

Group each core row in a subtree. The indicator $[y=0]$ is a product of individual literals. Any cut respecting the core rows therefore has rank at most $`4^n+2`$. A cut inside a row has one side of size at most $`10+3\lceil\log_2(m+1)\rceil`$ free bits and hence only polynomial rank in $m$. Since $`2n\le r/2048`$, all these bounds are below $`2^{r/960}-1`$ eventually. Thus **no** member of the image lies on a removed face.

This embedding can simultaneously avoid both individual tests of [the face lemma](face.md) at all these dimensions. Increase the fixed padding factor so $`n\lt a\rho m`$ as well. At the image itself $F\le n$ because every added predecessor has no names. Dropping $h$ individual row equations leaves at most $`2^{2n+h}`$ pairs, since each dropped padding equation can free at most one further bit. For $`h\le r/4096`$ this is strictly below $`2^{r/2048}`$. So even deleting that extra explicit set, which takes a positive fraction from every robust face, preserves a full smaller problem.

## Consequences and limits

Let $`C_n`$ be minimum exact Boolean separator size on all promised prints at dimension $n$, with AND, OR, NOT, constants and free fan-out. Write $`C_m^{\mathrm{keep}}`$ for the survivor cost. With the corresponding padding factor,

```math
C_n\le C_{cn}^{\mathrm{keep}}\le C_{cn}.
```

The first inequality is pure substitution into a circuit. The second is domain restriction. The two printed lengths differ by a constant factor asymptotically. A polynomial-time uniform machine on the survivors also suffices on the whole promise by generating the padded string in polynomial time and using a default on malformed inputs. Finite initial lengths may be hardwired. No algorithm needs to decide whether a print belongs to the deletion. Thus for either model **polynomial solvability on these survivors is equivalent to polynomial solvability on the full promise**. This covers deleting only the robust union for any specified linear dimension sequence with positive eventual lower ratio. It gives no separation.

By contrast, removing all second steps leaves the one-bit answer of [the first-step bound](../bit-dense-control/density.md) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. That deletion also hits every high-width face. It has much greater relative size than the linear robust union. Hitting every witness is weaker than making the surviving problem easy.

For any deletion $E$ of promised prints at length $N$, correcting arbitrary errors confined to $E$ costs $`O(N|E|+1)`$ additional nonuniform gates by equality tests against the exceptional words and selection of their hardwired labels. This requires neither a recognition circuit for the promise nor label knowledge on mixed words. Uniformity of the correction would need more information. In particular a polynomial number of exceptions cannot even touch more than a vanishing fraction of the disjoint faces in [the explicit packing](names.md#many-disjoint-copies), which has at least $`2^{(0.18-o(1))N}`$ faces. Yet one small uniform family handles that whole packing.

This distinction matters for [the CIRCUIT directed test](../bit-observable/cover.md#an-observable-on-the-promised-rows) at `63340d947d06dfd1431412b5d22b70798451631e`. A wrong final bit on even one promised row can require a directed change. In the [generated-prefix comparison](../bit-succinct-models/prefix.md#what-a-successful-witness-must-compute) at `fb38b43bb3e34507fe11fd3ff4cc755fd9401aab` the exceptional **count** is bounded by a coding set of size $O(N)$ plus the circuit size, and the addresses are generated by the witness. Its correction exploits their shared prefixes. That result concerns a different locality and encoding. We compare the cost criterion only. A small relative fraction by itself gives neither that absolute bound nor an efficient correction. Our projection transports ordinary circuits and time. No preservation of inexact gate operations or their witnesses is assumed.

[Padding.lean](Padding.lean) proves the embedded endpoint equivalence, the required padding coordinates of the two ends of a mutual edge, and the first-head assertion with arbitrary core dependencies.

## Stress test with three names in every added row

The projection can avoid even the **exact** union with no nullary padding. In fact the complement contains disjoint copies of the smaller full problem whose combined relative size is at least $`2^{-O_\rho(m)}`$. This also shows that allowing independent changes to the extra name fields is a real test of the padding argument.

Let $`\eta=2^{-22}`$, $`n\le\eta\rho m`$ with $n$ a fixed positive fraction of $m$, and $`d=1/\eta`$. Set $`w=\lceil\log_2(m+1)\rceil`$. Choose a fixed integer $p$ large enough that $`2^{1-p}\sum_{j=0}^d{p\choose j}\le\eta\rho`$. For sufficiently large $m$ let $U$ consist of positive names with $p$ leading zero bits. There are $`\Theta_\rho(m)`$ such names. Let $Q$ consist of valid names with at most $d$ ones among their first $p$ bits. It includes the colour coordinate and has size at most $`\eta\rho m`$ since $`2^w\le2m`$. Give every added row any ordered triple of distinct names from $U$ and an all-zero table. This still gives exactly the padded image. The templates are disjoint. By the elementary printed denominator lower bound at dimension $n$ in [the count](count.md), the number of covered prints is at least

```math
((n)_3)^{2n} ((|U|)_3)^{2(m-n)}= A_m 2^{-O_\rho(m)}
```

when, for example, $`n=\lfloor\eta\rho m\rfloor`$. In particular one can use all arity-three core rows in this count.

Consider an entirely promised face through such a print with $`r\ge\rho m`$. Call all core rows and every added row with more than $d$ free name bits heavy, with assignment $x$. Their number $h$ is at most $`2n+r/d\le3\eta r`$. The remaining rows are light, with assignment $y$. All their possible names belong to $Q$. An added row cannot change arity independently, since the newly unused names would be nonzero.

Fix $x$. Let $R$ contain $Q$ and all names actually read by heavy rows, so $`|R|\le |Q|+3h\le10\eta r`$. For each pair of words on $R$, test the mutual equations just on $R$. There is exactly one extension to a mutual edge if these tests hold and none otherwise. Indeed the outside outputs are determined and no row reads outside $R$. The colour is in $R$. Thus the same signed sum on the smaller set computes the answer.

For a fixed pair on $Q$, each light row's output is a single function of its own free bits. Testing a specified value uses this function or one minus it. Expand all such factors in the reduced sum. Even though $R$ can change, every $f(x,\cdot)$ belongs to the span of a **common** list of products, specified by a pair on $Q$ and a subset of at most $`2|R|`$ light rows with free bits. Rows with no free bits only affect coefficients. The list size is at most

```math
D=2^{2|Q|}\sum_{j=0}^{\lfloor20\eta r\rfloor}{r\choose j}
\le 2^{(2\eta+18/65536)r}.
```

Here $`20\eta\le2^{-16}`$ and we used the [same entropy bound](face.md#recombining-the-heavy-and-light-variables). Hence a basis of at most $D$ **actual columns** $f(\cdot,y)$ spans the columns. In any one column, after omitting the heavy equations there are at most $`2^{2|Q|+h}`$ possible pairs. The input values on $Q$ fix all light outputs, leaving just $h$ target bits. Thus each column has rank at most $`2^{2|Q|+h}`$ across cuts grouping whole heavy rows, by the signed formula.

Group light and heavy subtrees as in the face proof, with individual rows kept together. Cuts in the light tree respecting rows have rank at most $D$ by the common product list. Cuts grouping whole heavy rows with all light variables together have rank at most $`D2^{2|Q|+h}`$ by the column basis. Cuts internal to a row have polynomial rank. Since $`7\eta+18/65536\lt1/960`$, every such face has small exact width. A fixed triple from $U$ in each added row gives a uniform projection as well.
