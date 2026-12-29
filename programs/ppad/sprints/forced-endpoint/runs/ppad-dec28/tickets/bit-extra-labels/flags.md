# What changes if inconsistent words are free?

The [ticket predicate](padding.md) rejects **every** word outside the specified image of the answers. Dropping just the rejection requirement outside the image of the zero slice changes the conclusion. There is one zero- and colour-preserving, three-local involution on three times as many bits for which the following hold on the unary family.

* On the image of the zero slice a completion is correct with at most **eight states in every order**.
* On the whole enlarged cube the exact predicate has the superpolynomial width lower bound in **every** order.

This distinction is about two specifications on the **same** enlarged graph. The cheap completion is an adverse test. It does not compute the requested predicate.

## Construction for any fixed proposal locality

Write $`g=PS`$ and $`f=SP`$, with $m$ original bits including colour. For either composition $u$ let

```math
d_u(x)=u(x)\oplus x,\qquad e_u(x)=d_u(x)\oplus d_u(0).
```

Add two $m$-bit helper registers $z,t$. Use

```math
H(x,z,t)=(x,z\oplus e_g(x),t\oplus e_f(x)).
```

The original word is untouched and doing this twice restores every word. Centering both discrepancy vectors fixes the all-zero word even though $`SP(0)\ne0`$ for a valid source. For original proposal locality $K$, each flag uses at most $`K^2+1`$ old bits, so the change has locality at most $`K^2+2`$ in each direction.

On a new word $`(x,y,v)`$, maintain three individual truth values as bits arrive. They record whether $x$ has any one, whether $y$ matches $`d_g(0)`$, and whether $v$ matches $`d_f(0)`$, each on the portion read. The output requires the first and the exclusive OR of the other two. This is an eight-state deterministic layered scan even with arbitrary interleaving. On the zero-slice image, $`y=e_g(x)`$ and $`v=e_f(x)`$, so the last two tests are exactly $`g(x)=x`$ and $`f(x)=x`$. This works on all components, with both signs, also in mixed instances. The exact allowed predicate additionally requires the two displayed flag identities.

For either old proposal $A$, clear the suffix as in the [padding construction](padding.md#realization-and-print-on-the-enlarged-cube). On every word the conjugated proposal is

```math
(x,y,v)\ \mapsto\ (A(x), e_g(A(x)), e_f(A(x))) .
```

It has locality at most $`K(K^2+1)`$, which is two for the unary inputs. With $`d=3m`$, $`p=\lceil\log_2(d+1)\rceil`$, print two directions at cap $`K^2+2`$ and two proposal tables at cap $`K(K^2+1)`$, each cap $r$ costing $`d(rp+2^r)`$ per map plus headers. Computing the two reference strings and tabulating the compositions by enumerating those named inputs takes polynomial time at fixed $K$. An order needs at most $`dp`$ further bits. For the unary pair the two directions together cost at most $`2d(3p+8)`$ bits and the proposals $`2d(2p+4)`$ besides headers.

## Failure and its scale

On the overlapping examples take the nonzero common word $`x=S(0)`$. At its correct encoding both tests hold. Flip a single bit of the second flag register. The scan now accepts a nonimage word. The old data still identify an internal vertex. In fact there are $`2(2^m-1)^2`$ accepted words in total for this scan. For each nonzero $x$ choose which register matches and give the other any nonmatching value. Only $`2^{n+1}-5`$ of these words are genuine answers in the family.

There is also a direct robustness consequence of the [cut rank theorem](rank.md). For this same enlarged instance, let a deterministic width-$w$ scan in any order disagree with the exact allowed predicate at $r$ individual words. At any cut, the approximation has matrix rank at most $w$ over the rationals since it has at most $w$ different rows. Each erroneous word changes a single entry, of rank cost at most one. Apply the rank theorem to the path layout with the chosen order. The two end cuts may be realized at leaf edges. It gives

```math
w+r\ge 2^{\Omega(B_0)} .
```

In particular polynomially many exceptions in absolute count cannot suffice. This is a statement about counts. An all-rejecting scan already has very small error under the uniform distribution on the enlarged cube because answers are sparse.

[Flags.lean](Flags.lean) proves flag matching, involutivity, zero preservation, the scan equivalence on consistent words, the exact extra checks, and the corrupted-word counterexample given a mismatching second register. Lean 4.19.0 reports `propext` and `Quot.sound` for each printed theorem. The locality, state and quantitative counts and the rank argument are by hand.
