# Charging a separate padding check

The basic [shell result](universal.md) has only trustworthy observations. Here append $q$ extra bits **before** the change of names. The observations still have to be true on every promised word. The $q$ bits are arbitrary even on the promise. Acceptance now requires both centre membership and zero in all these slots. This is the checked-padding convention of [the earlier address problem](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/center.md#data-and-cost) applied to the suffix only. A promised zero suffix has the [opposite effect](copies.md#promised-and-checked-bits).

Suppose $`q\le m^c`$ for fixed $`c\ge1`$. On the same explicit paired family the following are **worst cases over the change of names**, with fixed caps large enough depending on $c$. In each case width is polynomial, allowed a sufficiently large constant or polynomial for the upper bounds. Write $`s=\lceil\log_2(w+1)\rceil`$. These statements allow all the truthful absolute copies as well.

| Observation on the family | Total extra reads $F$ | Distinct repeated names $D$ |
|---|---:|---:|
| Some type hidden | $`\Theta_c(m+q)`$ | $`\Theta_c(m)`$ |
| Both types visible, $`q/\log m\to\infty`$ | $`\Theta_c(q)`$ | $`\Theta_c(\min(m,q))`$ |
| Both visible, $`q=O(\log m)`$ | Zero | Zero |

The last row allows a polynomial exponent depending on the implied constant. More generally the lower bounds due to checking alone are

```math
D+O_c(s)\ge\Omega_c(\min(m,q)),\qquad
F+O_c(s)\ge\Omega_c(q).
\qquad (4)
```

They hold simultaneously under some maps of polynomial print size, obtained by existence. The direct hidden lower bound at identity with implicit positions and the map erasing absolute copies require no random choice. At $`q\le m`$ use that lower bound for the hidden row. Above that scale use (4). For the minimum over maps the earlier constructions can always leave checked bits alone.

## Upper bounds

With visible shells, read the constant number of needed observations via their inverse supports and test the $q$ decoded bits. With the origin exception comparisons in [the family proof](window.md#exact-shell-test), use the two known images with **zero** checked padding, while rejecting every failed suffix separately. Alternatively use the [uniform contour tests](universal.md#subtracting-a-neighbouring-sign). There are $`O_b(q+1)`$ relevant inputs. The suffix alone costs at most $`bq`$ additional reads. If $`q=O(\log m)`$, simply store the union of all these inputs once. When a type is hidden the general inverse simulation gives $`O_b(m+q)`$ extra reads.

For either row when $`q\gt m`$ the paired family permits **both** upper bounds in the same schedule. Recover the address from its $`O_b(m)`$ inverse inputs as often as needed for the bare membership test. For each encoded position in the inverse supports of the suffix, inspect it once and compare it with its predicted value at this address with true observations and zero suffix. The two regular positive or negative templates and the single origin exception can be tracked in parallel. On each regular template every original position is constant or a literal copy of an address data bit, by [spacing](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md#geometry-and-the-stencil). For the exception they are constants. So each predicted encoded bit takes $`O_{a,b}(1)`$ reads from the address's inverse supports. Reproducing the entire input to every inverse padding row forces every decoded padding bit to be zero. Conversely any legal yes input passes all comparisons. Only the $`O_b(m)`$ address support positions ever need repeats. The extra read count is $`O_{a,b}(m+q)`$ regardless of the size of the trusted observations.

## A promised cube with arbitrary checked bits

Vary a left labelling in the first level on a regular negative site, fixing two labels oppositely and all other levels to their common words. There are $`n_1-2=\Theta(m)`$ independent bits. Every choice is a yes address before considering the suffix. Retain just $n$ of them, for $`n\le n_1-2`$, holding the rest fixed. Choose each free **raw** diagonal bit in $X$ as its representative $`u_i`$. On this family all other address and observation bits are constants or copies of these representatives up to fixed complements. This holds on visible and hidden shells.

XOR each such copy with its representative, leaving the representatives unchanged. In the suffix use a list of subsets $`E_j\subseteq[n]`$ of bounded cardinality. Replace each suffix bit by

```math
z'_j=z_j\oplus\bigoplus_{i\in E_j}u_i .
```

Together these operations are a whole-cube involution with fixed row size in each direction, fixing zero and the first letter. On the restricted encoded domain the only variable fields are the $n$ representatives and $q$ new suffix bits. **All** assignments to them are promised, because inversion restores the consistent data and the old padding can be arbitrary. Recognition on this subcube is exactly the graph of the displayed parities with $`z=0`$. This last all-assignment assertion would fail for trusted padding.

## A linear number of distinct repeats up to the data dimension

Take $n$ the greatest multiple of four at most $`\min(n_1-2,q/32)`$. Bounded small values of $`\min(m,q)`$ are absorbed by the $s$ term. Of the $q$ subsets choose $`16n`$ pairs so that every two disjoint sets of size $`n/4`$ have an edge between them. Independent uniform pairs work with positive probability. For given sets one edge hits with probability at least $`1/8`$, and the failure probability summed over the at most $`3^n`$ choices is at most $`3^n\exp(-2n)\lt1`$.

Append skipped names once. Cut the schedule after the first appearance of half the representatives. Assign every position to its first side. Record the state and the values of all repeated names. Each record class of yes words on the subcube gives a product of the two projections, accepted by replay. This product is still in the promised subcube. For a pair crossing the cut, its XOR slot belongs to one side. The other endpoint is fixed throughout the product, since one may change that endpoint's side independently while the XOR and its partner stay fixed.

If fewer than $`n/4`$ representatives are fixed in the product, each side has at least $`n/4`$ varying representatives, contradicting the edge property. Thus each product covers at most $`2^{3n/4}`$ of the $`2^n`$ yes words. This gives $`D+\log_2 w\ge n/4`$ and proves the first part of (4).

## When the suffix dominates

For $`q=O_c(m)`$ the distinct bound already suffices, with any fixed threshold multiple depending on $c$. For larger $q$, $`n=\Theta(m)`$. Use the remaining at least $`q/2`$ suffix slots for sparse sets of size $`t=\lfloor c\rfloor+1`$. The [small-set construction](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/padding.md#worst-case-at-polynomial-padded-lengths) gives a list such that any $`1\le v\le n^\rho`$ indices contain at most $`Kv`$ of these slots with multiplicity, where $`\rho=(t-c)/(2(t-1))`$ and $`K\gt2/(t-c)`$ is a fixed integer. Indeed the failure probability for random independent sets is bounded, at each $v$, by

```math
\binom nv\binom q{Kv}(v/n)^{tKv}
\le \left[O_c(1)n^{1-K(t-c)/2}\right]^v .
```

Here $`q=O_c(n^c)`$ suffices and the sum over $v$ vanishes. The constants in this argument can be fixed before choosing the large threshold multiple of $m$.

Use the [interval replacement argument](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/supports.md#2-bound-the-range-seen-during-one-interval) on the promised subcube. Mark every occurrence of a representative or a physically repeated name. There are at most $`n+2F`$ marks. Split into intervals of at most $s$ marks, using at most $`1+(n+2F)/s`$ intervals. Within each interval the projection of the yes words on its read positions has size at most $`w^2 2^s`$. Indeed, equal entering and leaving states and equal marked values permit replacing the other positions of this interval only. They are read only here. The replacement stays in the promised subcube and must agree with the original word because the representatives did not change.

In particular the binary rank of the parity rows read there is at most $`3s`$. A basis of the rows of size $t$ read there therefore involves at most $`3ts`$ representatives and all those rows are supported inside that union. For polynomial width this is below $`n^\rho`$ for large $m$. At most $`3Kts`$ of the sparse slots can be read in one interval. Hence

```math
q/2\le3Kt(s+n+2F).
```

For $`q\ge 12Kt\,m`$ absorb the $n$ term. For smaller $q$ the first bound in (4) suffices. This proves the second bound. Neither the extra cost nor the parity construction is a lower bound for computing the common half. It prices a separate requirement to validate a suffix.
