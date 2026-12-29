# Realizing the gap with three inputs per output bit

**Result.** At fixed $`K=3`$ there is a family of subcubes of complete binary descriptions, all source-valid, with both promise sides and with mixed rows. On these subcubes the ratio of optimal Boolean to optimal interval mass is $`2^{\Theta(N)}`$ along an infinite sequence of printed lengths. A second choice of parameters keeps the interval cost bounded and gives a ratio $`2^{\Omega(N/\log N)}`$. In both cases a single Boolean completion may correlate all mixed answers arbitrarily.

Use the [mass definition, bounds and quantifiers](gap.md) on the selected subdomain and the [forced endpoint conventions](../../../../../../CONTROL.md). A subcube here fixes whole fields and some individual address bits. It has no inferred promises beyond the actual endpoint colours.

## One varying name per block

Fix $`q=2^k`$ with $`k\ge1`$, $`r\ge1`$, $`n=2q-1`$ and $`p=4^r`$. Interpret each of the $n$ raw blocks of $`2r`$ bits as the unsigned binary name suffix $`x_i`$ in $`0,\ldots,p-1`$. Let $`A(j)`$ be one if the two bits differ in each consecutive pair in the $`2r`$-bit expansion of $j$, and zero otherwise. Put $`s=\sum_i A(x_i)`$.

Number vertex coordinates starting at zero. They comprise the following fields, in order.

* Position zero is colour $c$ and position one is a tag $u$. Use constant zero padding through position $`p-1`$.
* At positions $`p+j`$ for $`0\le j\lt p`$ place bank bits $`B_j`$ with intended values $`A(j)`$.
* Place $g$ data bits for a topologically ordered list of gates. Gate $i$ is at position $`2p+i-1`$ for $`1\le i\le g`$.
* End with $`g+2`$ clock bits $`t_0,\ldots,t_{g+1}`$.

The first $n$ gates copy $`B_{x_i}`$, each by one printed input name. Add these bits and one zero to get $s$. Use the following explicit count circuit so its size, including gates for carries, is fixed.

Start with $`2q`$ words of one bit, using $`B_0`$ for the extra zero. At level $`j=1,\ldots,k+1`$, merge pairs of $j$-bit words into $`(j+1)`$-bit sums. Process from low to high, starting with carry zero from padding position two. At operands $`a,b`$ and incoming carry $e$, form

```math
 v=a\oplus b,\qquad \text{sum bit}=v\oplus e,\qquad
 \text{next carry}=(a\land b)\lor(v\land e).
```

Exactly five gates suffice per bit. The output bit plus twice the new carry equals $`a+b+e`$, so induction on bits and levels gives the claimed count. Its top bit at index $`k+1`$ vanishes since $`s\lt 2q`$. OR the low $k$ bits with $`k-1`$ gates. Let $b$ be bit $k$ AND the negation of that OR, and $w$ be bit $k$ OR that OR. The first operation uses one two-input table. Hence $`b=[s=q]`$ and $`w=[s\ne0]`$. The last two gates form $`u\land w`$ and then

```math
 d=b\oplus(u\land w).
```

Write $`z_i`$ for a gate coordinate and $`\phi_i`$ for its data rule. Rules read only earlier gate bits, tag, bank or constant padding. The gate count and vertex length are

```math
\begin{aligned}
 g&=2q-1+5\sum_{j=1}^{k+1}j\,\frac{2q}{2^j}+k+3
    =22q-4k-13,\\[0pt]
 m&=2p+2g+2 .
\end{aligned}
```

## Local proposals

Both maps copy the tag and set the padding to zero. For the successor use

```math
\begin{aligned}
 t'_0&=1,\qquad t'_1=u\lor t_0,\qquad
 t'_{j+1}=u\lor(t_j\land t_{j-1})\quad(1\le j\le g),\\[0pt]
 B'_j&=A(j),\qquad z'_i=t_{i-1}\land\phi_i,\qquad c'=t_g\land z_g.
\end{aligned}
```

For the predecessor, with a hat for its output, use

```math
\begin{aligned}
 \widehat t_j&=\begin{cases}t_j&u=1,\\[0pt]t_{j+1}&u=0\end{cases}
      \quad(0\le j\le g),\qquad \widehat t_{g+1}=u\land t_{g+1},\\[0pt]
 \widehat B_j&=(u\lor t_1)\land B_j,\qquad
 \widehat z_i=(u\lor t_{i+1})\land z_i,\qquad \widehat c=0 .
\end{aligned}
```

Each output sees at most three vertex coordinates. In particular $`\phi_i`$ is evaluated as part of a single local truth table on its inputs and the enabling bit. Values of earlier gates are proposed vertex coordinates, never gratis functions of the description.

## Every mutual edge

Tag and padding cannot hide other components. Tags are preserved. Both ends of a mutual pair must have zero padding. Treat the bank as stage zero, gate $i$ as stage $i$, and the colour copy as stage $`g+1`$.

**Tag zero.** For $`0\le l\le g+2`$ define $`v_l`$ by the prefix clock $`t_j=[j\lt l]`$, intended data at stages below $l$, and zeros in every later stage. Intended means evaluation of the specified bank and gate list with the tag fixed. The successor advances from $`v_l`$ to $`v_{l+1}`$ for $`l\le g+1`$, because all needed parents are present. The predecessor retreats and masks off the new stage. In particular $`v_0`$ is the known source, the predecessor fixes it, and its first successor is nonzero.

Conversely every mutual tail must satisfy $`P(S(v))=v`$. The clock equations force the last bit zero and $`t_j=t_j\land t_{j-1}`$ for $`1\le j\le g`$. The clock is therefore a prefix of length at most $`g+1`$. Inactive stages vanish by the masks. Each active stage equals its recomputation, so the bank and then induction on gate order force all data. These are exactly the tails already exhibited. The sole non-source endpoint in this component is the terminal with colour $b$.

**Tag one.** The successor forces the entire clock to one and the predecessor copies that clock. Thus a mutual tail must have the full clock, colour zero and all non-colour data equal to their recomputations. Induction gives exactly one tail. Its head has the same data and colour $`d=b\oplus w`$. Conversely this pair is mutual since the predecessor clears the colour. When $`s=0`$ or $`s=q`$ this is one loop. Otherwise it is one edge from blue to red. Every possible incoming edge has been covered by classifying all tails.

It follows that $`s=0`$ gives blue, $`s=q`$ gives red, and every remaining description is mixed. In particular the detached edge is indispensable for the free rows.

## What the description costs

Use three ordered zero-based names of $`\ell=\lceil\log_2 m\rceil`$ bits and eight lexicographic truth-table bits per output. Pad short lists with distinct unused names independent of the row, and ignore those inputs. For a read gate, use its clock first and the bank name second. Name zero is available as fixed padding. There are no other fields since length determines $m$. Thus

```math
 N=2m(3\ell+8).
```

The only varying bits are the low $`2r`$ bits of the $n$ names $`p+x_i`$. All higher bits, all truth tables and all other wiring are constant. Every raw bit appears once. The construction is explicit, with $`O(p+q)`$ fixed-size gates and clock positions and $`O(pr)`$ bit inspections sufficient for the bank constants. Nothing about the count or its result is supplied as an extra input.

Consequently a printed conjunction restricts to zero, a constant or a raw conjunction. Conversely any raw conjunction can be printed at unit price using the name bits. Conflicts, merging and constants can only lower the transferred mass. The two optima on this selected subdomain are therefore **identical** to their respective optima in [the paired-bit construction](gap.md#the-family).

* Set $`q=4^r`$. Then $`m/q\to46`$, $`\ell=2r+O(1)`$ and $`N/(qr)\to552`$. By (3) in [the gap proof](gap.md#growth-and-adverse-tests), the lower bound on $`\log_2(B/H)`$ divided by $N$ tends to $`1/552`$. The upper bound $`B/H\le2^{2r(2q-1)}`$ gives the claimed exponential order. The interval optimum is $`O(q)`$.
* Keep $`r=3`$ and let $q$ grow through powers of two. Then $`H\le288`$, $`B/H\gt2^{q-9}`$ and $`N=\Theta(q\log q)`$. At $`q=64`$ both parameter choices coincide. The maps use $`m=2872`$ bits per vertex, $`N=252736`$ bits per description, and the ratio exceeds $`2^{55}`$.

A lower bound on $B$ also applies to the unrestricted collection of descriptions at those lengths by restriction. The cheap interval function respects the two promised sides **in this family**. It need not respect promised descriptions outside this family, so a ratio on the full promise is open. In particular one cannot divide two lower bounds to obtain such a ratio. Even on this family a Boolean circuit can evaluate the block tests and the count with $`O(qr)`$ gates. The separation concerns the price of exact signed representations.

## Replay and verification boundary

Run from the repository root with the same Lean and Mathlib setup as [the gap proof](gap.md#verification-and-prior-comparisons).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-rounding-gap
python3 -B "$ticket/faces.py"
python3 -B "$ticket/description.py"
sh "$ticket/check.sh"
```

[The description replay](description.py) serializes and decodes the maps. It tests every single address-bit change at $`(q,r)=(2,1),(4,2)`$. It checks the whole intended path and tag-one edge on all 64 address settings at the first size and all 128 pass patterns at the second, with one address tuple per pattern. At $`(64,3)`$ it checks path ends and the detached component for counts $`0,63,64,127`$. The replay does not enumerate all vertices.

[The Lean check](check.sh) compiles [the pinned earlier clock](https://github.com/amcnamara/research-complexity/blob/f9c7593b67faacd18dd9c38bc887abf8d06cfa9c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/Clock.lean) and the following three files.

* [Tagged.lean](Tagged.lean) proves `Tagged.path` and `Tagged.extra` under the ordered evaluation condition. Each stage must give its intended value whenever all earlier stages are correct. The cleared colour has maximal stage. The proofs classify every mutual pair on the two tag values separately. Padding is suppressed in the formal statement since both maps force it to zero.
* [FaceMass.lean](FaceMass.lean) checks the arithmetic and mass implications described in [the first proof](gap.md#verification-and-prior-comparisons).
* [PairBudget.lean](PairBudget.lean) proves the one-pair count, factorization for a fixed active set and the bound for adaptive selection. In `adaptive` take $J$ to index all raw pairs, $A$ the possible active block sets, and each selected pair set to have size $`rq`$. These declarations and the new graph lemmas print only `propext`, `Classical.choice` and `Quot.sound`.

The arithmetic circuit, binary naming, interpretation of signs and face incidences, and assembly of these lemmas are hand proofs. The earlier [parity restriction](https://github.com/amcnamara/research-complexity/blob/f9c7593b67faacd18dd9c38bc887abf8d06cfa9c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/wiring.md) supplied a way to expose independent name bits. It priced all extensions together. The detached component here creates the required free rows, and the integer argument uses those rows in a way unavailable to a single completion-independent test. Prior comparisons are recorded in [the gap proof](gap.md#verification-and-prior-comparisons). Independent review and priority are open.
