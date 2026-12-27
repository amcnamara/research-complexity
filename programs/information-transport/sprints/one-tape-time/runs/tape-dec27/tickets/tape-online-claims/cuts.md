# How much agreement does a valid mixture require?

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate lemma for the supplied-claims language

Take $n$ ordered pairs of bits, with both bits of each pair in the same input symbol. A valid word has the form $`W(x)=(x,Ax)`$, interleaved by index, where over the binary field

```math
(Ax)_i=\bigoplus_{2^j\le i,\ j\ge0} x_{i-2^j},\qquad 0\le i\lt n .
```

For a cut $S$ of the **indices**, let $D$ be its diagonal indicator matrix. Keep the entries of $A$ going across the cut in either direction, zeroing the others. This gives

```math
B=DA+AD,\qquad r(S)=\mathrm{rank}(B).
```

In particular $`r(S)`$ is the sum of the ranks of the two opposite off-diagonal blocks. A cut may alternate between the two sides arbitrarily and can be chosen after the data are known. In applying the bound, one has to account for how the cut is identified.

## A sharp fixed-cut test

Take all pairs on $S$ from $`W(x)`$ and all others from $`W(y)`$. The data become $`y+D(x+y)`$ and the supplied claims become $`Ay+DA(x+y)`$. Their difference from the correct claims is exactly $`B(x+y)`$. Thus

```math
\text{the mixture is valid}\quad\Longleftrightarrow\quad Bx=By .
\qquad (1)
```

Consequently any family whose members can be mixed pairwise on this cut while preserving acceptance has at most $`2^{n-r(S)}`$ members. Each nonempty fiber of $`x\mapsto Bx`$ attains equality. The mixed word is in the same fiber since $`BD=(I-D)B`$. This accounts for both of the following effects.

* A collection of data changes on one side can cancel in all the opposite labels. There is no separate obligatory test of every changed pair.
* If the signatures differ, the mixture has a wrong claim even though **all** claims in each source word were correct. A machine accepting every such mixture must err.

## Rank at every dyadic scale

Take any aligned interval of $`m=2^p`$ indices. Use the principal submatrix of $B$ there and write $r$ for its rank. Put $u$ equal to the fraction of its indices in $S$. Then

```math
2\big(u(1-u)\big)^2\le p\,(r/m)^2.
\qquad (2)
```

This includes $`p=0`$. Rank on the whole word is at least rank on the interval. A cut splitting a fixed positive fraction to each side on one such interval costs $`\Omega(m/\sqrt p)`$ bits in (1), even if the remaining indices are unrestricted.

**Matrix step.** For $`p\ge1`$ put $`h=m/2`$. In left and right order the matrix before zeroing is

```math
\begin{pmatrix}A_h&0\\[0pt] U&A_h\end{pmatrix},\qquad
U_{ij}={\bf1}\{h+i-j\text{ is a power of two}\},\quad 0\le i,j\lt h .
```

The diagonal of $U$ is one. Strictly below it the lag is between $h$ and $`2h`$ exclusively. Thus $U$ is upper triangular. Write $`r_0,r_1`$ for ranks within the children after zeroing. Identify their two side sets $`S_0,S_1`$ with subsets of the same $h$ local indices. We have both inequalities

```math
r\ge r_0+r_1,\qquad r\ge \lvert S_0\mathbin{\triangle} S_1\rvert .
\qquad (3)
```

For the first, take nonsingular minors of maximum order in the two diagonal blocks. Together they still give a block lower triangular nonsingular minor. For the second, use the rows and columns of $U$ indexed by the symmetric difference. Zeroing same-side entries retains every one on this diagonal. Off-diagonal cancellations or extra taps above the diagonal do not affect the minor.

**Numerical step.** Define $`f(t)=t(1-t)`$. Let $`a,b`$ be the two child fractions and $`z=r/m`$. Put

```math
s=(f(a)+f(b))/2,\qquad d=((a-b)/2)^2 .
```

Then $`f(u)=s+d`$ and $`d\le z^2`$ by the second inequality in (3). By induction and the first inequality,

```math
s\le \sqrt{(p-1)/2}\,\frac{r_0+r_1}{2h}
\le \sqrt{(p-1)/2}\,z .
```

Since $`s+d\le1/4`$,

```math
2f(u)^2=2s^2+2d(2s+d)\le(p-1)z^2+d\le p z^2 .
```

A single index has $`f(u)=0`$, starting the induction. [Density.lean](Density.lean) checks this numerical induction for every tree obeying the normalized inequalities. The translation from (3) is by taking children of density $`a,b`$ and normalized ranks $`r_0/h,r_1/h`$.

**Predecessors.** The induction follows [Cam, Gavoille, Le Borgne and Martiel, v2 of 1 December 2026, Theorem 3, equations (5)–(8)](https://arxiv.org/pdf/2606.07110v2#page=9). They compare a matching across sections to the sum of internal matchings for Cartesian products, then bound the number of opposite pairs. Here the directly comparable objects are two triangular minors of an oriented matrix. Binary carries introduce extra edges. Applying a rank-width bound just to a subgraph of cube edges would need a rank monotonicity that arbitrary extra edges do not give. The convolution kernel and triangular pattern come from [Clifford, Jalsenius and Sach, Theory of Computing 15(2), §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15). Both steps for the matrix used here are proved above.

## Why a uniform linear rank bound fails

Let $`n=2^p`$ and choose an odd $`d=\Theta(p)`$ at most $p$. Take the first $d$ most significant digits of the index, with leading zeroes. Prepend a zero and let $`w(i)`$ count changes between adjacent digits. Equivalently, for that $d$-digit number $b$, take the Hamming weight of $`b\mathbin{\mathrm{xor}}\lfloor b/2\rfloor`$. The changes determine the original digits successively. Thus the weights have the binomial distribution with $d$ fair trials on a uniform index. Set $`S=\{i:w(i)\le (d-1)/2\}`$. Exactly half the indices lie on each side.

Adding a power of two to an index without overflow either leaves its chosen digits alone or adds a power of two to them. The addition flips a contiguous segment consisting of the first zero reached by the carry and the intervening ones. Only two adjacent-digit comparisons at the ends can change. Hence $`|w(i)-w(j)|\le2`$ on every nonzero entry $`A_{ij}`$. For $`t=(d-1)/2`$ every nonzero row of $B$ therefore has a change count between $`t-1`$ and $`t+2`$. The central binomial estimate gives

```math
r(S)\le 4n\,2^{-d}\binom{d}{t}=O(n/\sqrt p).
\qquad (4)
```

This matches (2) in order. Taking $d$ within two of $`p/2`$ gives at most $`2^d=O(\sqrt n)`$ runs of input positions on constant sides. Merely requiring few changes of side in the stream still permits this rank. The estimate limits a **single balanced-cut rank guarantee**. It gives no upper bound on the time needed to realize such a placement.

## Checks

[Finite checks](cuts.py) compute binary matrix ranks for every cut through $`n=16`$ at dyadic lengths, compare zero fibers with a direct shift computation through $`n=8`$, test all pairwise mixtures through $`n=4`$, and check the balanced construction through $`p=14`$. Run `python3 -B cuts.py` here.

The pinned library is Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under Lean 4.19.0. With the repository's sibling Mathlib project installed, run from the repository root.

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-claims/Density.lean"
(cd ../math && LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

`TapeClaims.density` reports `propext`, `Classical.choice` and `Quot.sound`. The matrix inequalities, tape applications and sharpness construction are hand arguments. Independent review and priority remain open.
