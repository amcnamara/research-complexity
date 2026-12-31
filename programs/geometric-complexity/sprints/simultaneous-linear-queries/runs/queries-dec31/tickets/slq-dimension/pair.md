# A cyclic permutation changes the common list cost

**DIMENSION · author counterexample to using the two factor families separately.** [Model](../../../../SPRINT.md) · [Common equation criterion](compression.md) · [Finite check](check.py)

For all sufficiently large $u$ there are positive vectors $`x_i,y_i\in\mathbb R^u`$ indexed by $`1\le i\le L\le u^3`$, and a single cycle $`\pi`$ on the labels, with the following properties.

* Every $u$ left vectors are independent and every $u$ right vectors are independent. Every nonzero grid vector needs $u$ left vectors in its linear representation.
* The dictionary $`D_i=x_i y_i^\top`$ answers all $`2^u`$ queries from $`\{1,2\}^u`$ with $`O(u^2/\log u)`$ readings each. It also answers $`2^{\lceil u/\lceil u^{2/3}\rceil\rceil}`$ different queries with $`O(u^{4/3})`$ readings each. Both families exceed the precomputation control. Each list is common to all outputs.
* With exactly the same factor families, $`D'_i=x_i y_{\pi(i)}^\top`$ requires more than $`(u-1)^2`$ readings for **every** nonzero real query.
* Both dictionaries span the full matrix space. For each, one nonzero polynomial of degree at most $`u^3`$ annihilates the queries answerable with at most $`\lfloor u/8\rfloor\lfloor u/3\rfloor`$ readings.

All statements concern exact real linear decoding of $`W^\top a`$ for arbitrary $W$. These examples distinguish the costs **at specified queries**. Both worst-case costs on the full grid have quadratic order. Neither provides a new bound on the minimum over dictionaries.

## Tabulate directions without using them as factors

Choose a finite collection of at most $`u^2/3`$ nonzero nonnegative vectors $b$, including the standard basis. Each gets $`3u-1`$ labels. The [rank obstruction](rank.md) uses additional groups within this count. For each label $i$ of $`b_i`$ choose a distinct positive real $`t_i`$. Put

```math
 v(t)=(1,t,\ldots,t^{u-1})^\top,\qquad
 x_i=b_i+t_i^u v(t_i),\qquad y_i=v(t_i).
```

All entries are positive. The matrix polynomial

```math
 (b+t^u v(t))v(t)^\top
```

has degree at most $`3u-2`$. Its coefficients through degree $`u-1`$ are $`be_j^\top`$ in zero-based order. The $`3u-1`$ readings are evaluations after pairing with $W$. Univariate interpolation recovers every desired coefficient. Explicitly the weight on label $i$ for output $j$ is the coefficient of $`t^j`$ in

```math
 \prod_{\ell\ne i:\ b_\ell=b_i}\frac{t-t_\ell}{t_i-t_\ell}.
```

Use one group per distinct vector. Thus for a sum of $r$ tabulated vectors we read the union of their groups and add outputs. This costs at most $`r(3u-1)`$, independently of $W$. The standard basis groups certify full span.

In addition to the basis use these two families of groups.

1. Split rows into consecutive blocks of length $`g=\lfloor(\log_2 u)/2\rfloor`$, shortening the last. Include all patterns of ones and twos on each block, zero outside. This adds at most $`\lceil u/g\rceil 2^g=o(u^2)`$ vectors. Every word needs one group per block. This grouping adapts RECURSE's [sign table after (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md), read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`.
2. Repeat with blocks of length $`\lceil u^{2/3}\rceil`$, including just the two constant patterns per block. The number of blocks has order $`u^{1/3}`$.

These choices leave room for any further $`u^2/4`$ such vectors for large $u$. The coefficient separation uses polynomial interpolation as in coded matrix multiplication. Compare [Dutta et al., MatDot, Section III](https://arxiv.org/pdf/1801.10292v2). Here evaluations are charged as fixed measurements. We recover a whole strip of coefficients using a symmetric high-degree term that disappears under one common exterior projection.

## Why there is a low-degree common annihilator

For the original pairing the image of each reading in the exterior square is precisely $`b_i\wedge v(t_i)`$. Thus we may take $`B_i=\mathbb R b_i`$ in the [criterion](compression.md). For each label, the possible $`v(t_i)`$ span the whole space by Vandermonde independence. The projected columns likewise span their allowed spaces, and the parameters are independent between labels. By the multilinear minor argument there, every short list passes the test simultaneously for generic parameters. The degree $`u^3`$ polynomial produced there is one common annihilator. In particular a cheap query must be in the span of few **tabulated** vectors, even though it may require every one of $u$ independent **left factors**.

## Why re-pairing destroys the savings

Take $`\pi`$ to send each label to the next, wrapping once. For $`k=u-1`$ and $`k=u`$ we prove that every $`k^2`$ re-paired matrices are independent on their first $`k\times k`$ entries for generic parameters. There are strictly more than $`u^2`$ labels by the basis groups.

Fix $`k^2`$ labels. Form the determinant with those rows and with columns indexed by pairs $`0\le r,c\lt k`$. The entries are

```math
 ((b_i)_r+t_i^{u+r})\, t_{\pi(i)}^c.
```

The top possible total degree terms all use the second summand in every row. This follows since every determinant term uses each column once, with a strict degree loss for every first summand. The component of that degree equals

```math
 \left(\prod_i t_i^u\right)\det\left[t_i^r t_{\pi(i)}^c\right]_{i,(r,c)}
```

with the product on the selected labels. Its nonvanishing uses the cycle. The selected edges $`i\to\pi(i)`$ are a proper subset of its edges and hence split into vertex-disjoint directed paths. On $k$ symbols take an Euler tour of the directed graph of all ordered pairs, loops included. This exists by equal positive in- and out-degrees and connectivity, or by splicing closed trails until no edges remain. Cut the tour into segments of the selected path lengths. Assign the symbols along each path accordingly. Specialize each symbol to one of $k$ distinct positive real values. Repetitions are allowed to show a polynomial is nonzero. The displayed matrix inside the determinant is now a row permutation of a tensor product of two invertible Vandermonde matrices. Thus the determinant polynomial is nonzero.

At $`k=u`$ this proves full span. At $`k=u-1`$, every set of at most $`k^2`$ labels stays independent under projection, by extension to a set of that size. No such span can contain $`ae_{u-1}^\top`$ for nonzero $a$, since this matrix projects to zero. A single coordinate function therefore annihilates the short-list locus.

## Simultaneous parameter choice and stress tests

The right factors have the required independence for distinct nodes. For the left factors the leading determinant of any $u$ of them is a nonzero monomial times a Vandermonde determinant. For any fixed nonzero grid vector appended to any $`u-1`$ left factors, the highest possible contribution taking the powers in all those factors is also a nonzero polynomial. Expand along the fixed vector. The minors omitting different coordinates use different multisets of exponents, and for each nonzero coordinate the corresponding alternant has distinct monomials with coefficients $`\pm1`$. Equivalently take the highest-degree nonzero such minor. Lower summands within the same minor have smaller degree. Thus all independence conditions hold simultaneously by avoiding the zeros of a finite product of nonzero polynomials. The positive orthant is open, so the nodes can even be positive rationals. No efficiency of choosing their bit lengths is assumed.

Each dictionary is dense in the supplied coordinates. Even after any invertible output basis change, each coordinate vanishes on at most $`u-1`$ right factors by independence. Every sufficiently large list has some factor meeting all output coordinates once the list exceeds $`u(u-1)`$. More pertinently, on the original pairing the first $u$ coefficients require exact cancellation of every higher term. For a single group the right factors alone span all outputs, but the left factors need $u$ elements to span a nonzero grid target. Adding such lower bounds over individual outputs misses the common cancellations.

[check.py](check.py) uses ordinary integer, rational and modular arithmetic. With $`u=3`$ and 24 labels it verifies the decoder identities, independence on each side, avoidance of the three supplied targets by two left factors, one full spanning minor and all 10,626 projected minors of the cyclic pairing. A nonzero determinant modulo a prime implies a nonzero integer determinant. This small check does not certify the asymptotic budget or genericity. The general argument is by hand. Priority is open.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/pair.md"
```
