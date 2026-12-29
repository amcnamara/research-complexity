# What the inverse condition buys

Two controls for the [padding bound](padding.md) distinguish the cost of a prescribed permutation, the cost of describing its action on answers, and the residual width of that action. All functions act on vertex words of one synthetic instance.

## Identical copies, different inverses

Choose one old data coordinate $e$. Write $x$ for the original word including colour and $`z_1,\ldots,z_h`$ for fresh bits. Set $`z_0=0`$. Keep $x$ and replace the fresh bits by $y$ in one of two ways.

| Change | New helper bit $`y_i`$ | Recovery of $`z_i`$ |
|---|---|---|
| Independent | $`z_i\oplus x_e`$ | $`y_i\oplus x_e`$ |
| Successive differences | $`z_i\oplus z_{i-1}\oplus x_e`$ | $`(\bigoplus_{j=1}^i y_j)\oplus (i\bmod 2)x_e`$ |

Both are zero- and colour-preserving bijections, including on inconsistent inputs. The first is two-local in both directions. In the second each of the first $i$ new helper bits is essential for old helper $i$ by flipping that bit alone. Although the forward cap is three, the whole inverse has no constant locality as $h$ grows. The old data decoder on the zero slice is one-local in both examples. A truth table for the last inverse row of the second would require at least $`2^h`$ entries.

Both changes take the zero slice to $`(x,x_e,\ldots,x_e)`$. Even conjugating the padded proposal $`S^+`$ gives exactly the same function on **all** inputs in these examples,

```math
(x,y)\ \longmapsto\ (S(x),S(x)_e,\ldots,S(x)_e) .
```

The same holds for $`P^+`$. Thus the rewritten proposals are unary and need only $`2d(p+2)`$ bits plus headers in the notation of the [print calculation](padding.md#realization-and-print-on-the-enlarged-cube). The first permutation pair fits in $`2d(2p+4)`$ bits besides headers. Cheap rewritten proposals and local decoding on answers by themselves cannot certify that a given whole-cube bijection meets the inverse cap. For an allowed $x$ with even one copy inconsistent, the original data can still decode to $x$. The word must be rejected.

## Exact cost of reading copies at separated cuts

Take any nonempty set of old words and any schedule consisting of one or more occurrences of each old bit. Accept the expanded word precisely when all occurrences agree and the old word belongs to the set. This models duplicate coordinates checked as part of the input. It differs from a machine given a free second read of the same physical bit.

Order the old variables by **first occurrence** in the new order. At an expanded cut let $I$ be those old variables already seen, $C$ those seen with at least one occurrence still to come. Let $`f_p`$ be the old residual for a prefix $p$ on $I$. The expanded nonzero residuals correspond **bijectively** to

```math
\left\{ (f_p,p|_C): f_p\ne 0\right\}.
```

In fact an inconsistent prefix is dead. For a consistent prefix, the remaining copies of $C$ must match its recorded values and copies of any unseen variable must agree with one another. The remaining test is exactly $`f_p`$. Every pair occurs by using the consistent prefix for $p$. Different recorded values give disjoint nonempty suffix sets. If the old residuals differ, a distinguishing old suffix can be expanded consistently for a prefix accepting it and must be rejected for the other. There is one additional zero residual precisely if a dead prefix exists.

Every cut of the first-occurrence order is realized by an expanded cut. Write $`w_{\rm first}`$ for its original width. For $`c_*=\max |C|`$ over the expanded cuts,

```math
w_{\rm first}\le w_{\rm expanded}\le 2^{c_*}w_{\rm first}+1.
```

In particular a single high-use coordinate can straddle arbitrarily many consecutive cuts and costs at most a factor two plus one, including all consistency checks. The number of simultaneous pending copies can matter even when the old set is very simple. For the full old cube, reading $t$ distinct bits then a copy of each costs at least $`2^t`$ at the middle cut. Reading the copies adjacently costs at most three states throughout. The lower bound for copies concerns **every** ordering, since each induces some first-occurrence order. It gives no licence to assume that auxiliary encodings by general local functions are just repetitions.

## Why erasing helpers could cost exponentially more in the induced order

Use the elementary address function as a control independent of the unary graph. Let $`t=2^q`$, let $x$ contain $t$ data bits and let $i$ be a $q$-bit address. The old test is $`x_i=1`$. Make a unique copy $z$ of $i$ by the two-local independent change above on fresh zeros. Require $`z=i`$ as well. Place $z$ first, then $x$, then $i$.

There are at most $`t+1`$ states throughout. Remember the address, reject if its data bit is zero and otherwise check the final address for agreement. The position of the scan determines whether the data bit has been seen. Now erase $z$ existentially, keeping the order of the remaining positions. After $x$ all $`2^t`$ residuals on $i$ are distinct because a data word is the entire truth table of that residual. Even unique extension and a reversible local copy operation do not justify a polynomial deterministic width bound for this projection. The first-occurrence order of the full code reads the address before the data, consistent with the formula above.

## A new permutation realizing a local encoding on answers

Conversely, if the action can be redesigned, local decoding on the answers suffices for a whole-cube realization with additional zero bits. Use the [layer notation](padding.md#input-and-two-local-maps), keeping colour as a separate untouched bit. Assume $`L:\{0,1\}^M\to\{0,1\}^t`$ has locality $a$ and fixes zero, with a $b$-local $D$ satisfying $`D(L(x))=x`$ on $F$. The extension argument for the unary family gives $`D(0)=0`$ at sufficiently large $n$, since the original zero is in the left layer. Undefined table entries may be completed arbitrarily as in that argument.

Use $t$ fresh bits. On arbitrary registers $`(x,z)`$ form

```math
y=z\oplus L(x),\qquad u=x\oplus D(y),\qquad (x,z)\mapsto (u,y).
```

From $`(u,y)`$ recover $`x=u\oplus D(y)`$ then $`z=y\oplus L(x)`$. The two XOR updates are invertible separately, regardless of how the decoder acts off the image. These formulas fix the origin. With positive caps the forward and inverse localities are respectively at most

```math
a'=1+b(1+a),\qquad b'=1+a(1+b).
```

Each direction has $`1+M+t`$ output rows including colour. Use these caps and this enlarged dimension in the [printing formulas](padding.md#realization-and-print-on-the-enlarged-cube), giving conjugate locality at most $`a'b'`$ and total print $`O_{a,b}((M+t)\log(M+t+1))`$. The transformation is uniform by table substitution when the local tables are provided. This is an application of reversible erasure using recovery of the input, as in [Bennett, 1973, Table 2](https://www.dna.caltech.edu/courses/cs191/paperscs191/bennett1973.pdf#page=6), here with explicit simultaneous bit-dependency bounds.

On all the specified answers the new map takes $`(x,0^t)`$ to $`(0^M,L(x))`$. The extra constant positions, including colour, can be checked first for at most one additional rejecting state. Conversely restricting them recovers exactly the old image predicate, with no increase in width in the induced order. This proves equivalence for existence of polynomial-width **image representations** with polynomially many extra positions and arbitrary fixed caps, subject to the zero condition above. It makes no claim of a local inverse for another prescribed extension of the very same action. Exact graph conjugation here uses the newly constructed bijection.
