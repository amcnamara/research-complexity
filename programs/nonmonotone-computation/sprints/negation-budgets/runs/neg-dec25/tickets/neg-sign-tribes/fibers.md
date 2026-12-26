# How far a single rectangle lifts with the extra orientations

A step toward the [unrestricted separator question](proof.md#an-exact-remaining-task-for-dags) is to ask how many values of the selected string are possible when Alice is fixed and Bob is restricted to one gate. We prove a statement allowing a small exceptional set of **pairs**. Then a rectangle shows why this cannot directly give the small exceptional sets of **vertices** used for independent input products. No claim here is a lower bound on unrestricted circuit size.

## Binary address rows

Use $k$ selected binary values and put

```math
M=2^{4k},\qquad R=k\log_2 M,\qquad L=kM,\qquad h=6L.
```

A selector $`p\in[M]^k`$ is specified by $R$ address bits. Take one row for each **bit**, with two groups, using the [shifted product construction](sharp.md#encoding-all-table-bits-at-once) with table length $L$. Each row may also have one ignored orientation bit per group called a tag. A tuple $W$ contains all orientation bits. Choose $`y\in\{0,1\}^{k\times M}`$ uniformly, then sample the rows independently conditioned on each decoding to $y$. Choose any joint law of the tags independently of all other bits. Choose $p$ independently and uniformly.

Alice sees $`\alpha=(p,\pi_p W)`$ where the group indexed by each address bit is hidden in its row. Bob sees $W$ including its table. Write $`z(p,y)_i=y_{i,p_i}`$. These are compatible inputs in the sense used in the formula proof. To use these addresses with the parity source, take data items indexed by a vertex and one whole address for each incident edge. Require an item or some ready group in the **bits** specifying those addresses. A chosen unready group per row then forces the entire selected item at each vertex. A full row reads the whole table as before. The number of items is at most $`rM^{194}`$ on the graph with $r$ vertices. This variant still has a polynomial source in the port count.

For a Bob set $Y$ define the attainable strings at fixed Alice input by

```math
Z_Y(\alpha)=\{z(p,y'):\ W'\in Y,\ \pi_p W'=\pi_p W,\ W'\text{ decodes to }y'\}.
```

Restrict $Y$ to the support of the Bob law. Say a point has a certificate on $I$ if every string agreeing with its selected string on $I$ belongs to $`Z_Y(\alpha)`$. The witnesses for different strings can use different Bob inputs in $Y$.

## A certificate through almost every point

Put $`l=2^{2k}`$. For every fixed $Y$ and sufficiently large $k$, outside a Bob set of **unconditional** probability at most $`\exp(-2^{k-1})`$, every $`W\in Y`$ satisfies the following statement simultaneously for all $`0\le d\le k`$.

> The fraction of selectors with no certificate of size at most $d$ is at most $`(kl/M)^d`$.

Any Alice restriction can simply be imposed on the conclusion, counting exceptions relative to the original uniform selector measure. No lower bound on the conditional density of that restriction is asserted. The coordinates in the certificate can depend on **both** inputs.

### The packing event

Fix $`I\subsetneq[k]`$, addresses $`a\in[M]^I`$ and bits $`b\in\{0,1\}^I`$. For each $W$ take the selectors with $`p|_I=a`$ for which some string extending $b$ is missing from $`Z_Y(\alpha)`$. Call this set $T$. Assign each of them the first missing extension in a fixed order, denoted $`\beta(\alpha)`$. Both membership and the missing word depend only on the Alice view, with $`I,a,b,Y`$ fixed.

Greedily choose from $T$ in lexicographic order, requiring different addresses from all previously chosen selectors in **every** coordinate outside $I$. Stop when none is available or $l$ have been chosen. Consider the event that $l$ were chosen and no selector in $T$ matches its own missing extension on all coordinates outside $I$.

In an auxiliary law with the untagged orientations fully uniform and independent of the uniform table $y$, the event has probability at most

```math
(1-2^{-k})^l\le e^{-2^k}.
```

Indeed, fixing $W$ fixes the greedy list, whose free lookups are disjoint. For this auxiliary experiment and intermediate hybrids, define $`Z_Y`$ by the same fixed set $Y$ of original Bob inputs, even at views having no compatible extension there.

### Returning to the actual table

Fix $y$, all tags and all rows except one. Membership and the assigned string for any $p$ can be tested from just one of the two groups of this row, the group that $p$ reveals. Divide the selectors by which group they reveal. Two parties each holding one group can compute the event deterministically by sending the first still available selector from each part at every greedy step, using a special symbol for none. Given the previous choices each local list is well defined. The last no-match test takes one local bit from each side. The total communication is at most

```math
c=2l(R+1)+2=o(L).
```

Each fixed transcript constrains the two sides separately. Hence the event is a disjoint union of at most $`2^c`$ rectangles on the two groups, with no bound needed on local computations. By the [character calculation](sharp.md#encoding-all-table-bits-at-once), replacing one uniform row by a row conditioned to decode to $y$ changes its probability by at most $`2^{c+L-h/2}`$. This bound is uniform over the fixed bits and the tags. Replace all rows in sequence and take a union bound over $`I,a,b`$. The total exception is at most

```math
(1+2M)^k\left(e^{-2^k}+R\,2^{c-2L}\right)\le e^{-2^{k-1}}
```

for large $k$. In particular even when $Y$ is arbitrary, no communication about its actual membership predicate is needed in this estimate.

### Counting the remaining selectors

Fix $`W\in Y`$ outside the exception. Start with $I$ empty. At each node keep $`p|_I=a`$ fixed and take $`b_i=y_{i,a_i}`$ for $`i\in I`$. Selectors having no certificate of size at most $d$ must belong to $T$ whenever $`|I|\le d`$ and $`|I|\lt k`$. No selector in $T$ can match its assigned extension on the free coordinates, since $W$ itself witnesses the actual string. The greedy list thus stops short of $l$.

By maximality, every selector in $T$ shares at least one free coordinate and address with the list. Branch on those at most $`kl`$ coordinate-address pairs, adjoining one new coordinate to $I$ in each child. After $d$ levels we cover the exceptional selectors by at most $`(kl)^d`$ cylinders, each fixing $d$ addresses. This proves the claimed fraction. At $`d=k`$ the full set of coordinates also works directly.

For $`d=\lfloor k/10\rfloor`$ the edge error is $`2^{-\Omega(k^2)}`$, smaller than any inverse polynomial in the port count. A union bound thus works over polynomially many gates for a single sampled pair. This fact by itself does not support changing pairs during a walk through a circuit.

## A sparse set of edges that cannot be discarded by small vertex sets

Use one fair global coin for the ignored tags. On one outcome all tags are zero. On the other choose $`c\in[M]^k`$ uniformly and tag exactly the group named by each address bit of $c$ in each row. This choice is independent of the table and of the orientations that compute it. It leaves every row hybrid above valid conditional on the tags.

Let $X$ require every tag visible to Alice to be zero. Let $Y$ require marked rows and $`z(c,y)=0^k`$. Among compatible pairs in $`X\times Y`$ we must have $`p=c`$. Thus the probability of a compatible sample landing in the rectangle is

```math
2^{-k-1}M^{-k}.
```

At any such point, every compatible Bob extension in $Y$ must also mark exactly the hidden groups for $p$. Consequently $`Z_Y(\alpha)=\{0^k\}`$. Even a single free bit cannot be accommodated. The assertion persists if $Y$ is shrunk.

Yet to remove all the compatible points in this rectangle by deleting Alice inputs $D_X$ and Bob inputs $D_Y$, the sum of **marginal** costs must satisfy

```math
\Pr[\alpha\in D_X]+\Pr[W\in D_Y]\ge 2^{-k-1}.
```

To prove this, sample $W$ conditional on $Y$ and set $`p=c`$. The Bob law of this coupling is dominated by $`2^{k+1}`$ times its original marginal. The Alice law is exactly her law conditional on the all-zero tag choice. Indeed $c$ stays uniform since every choice has probability $`2^{-k}`$ of reading all zeros. Each one-group view in a row is uniform independent of $y$ because the opposite group contains a fresh extra bit for each table coordinate, and the rows are conditionally independent. The visible tags are all zero. Thus the Alice law is dominated by twice her original marginal. Every coupled pair has to be deleted, proving the bound.

The ratio between vertex and edge costs is at least $`M^k`$. In particular an allowance of $`2^{-\Omega(k^2)}`$ in vertex mass cannot remove the points of this rectangle where extension fails. This tests a direct use of the exceptional row and column step in [Garg et al., §5.3](https://www.theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=12) after the single-rectangle estimate. The [full range lemma of de Rezende and Vinyals, Lemma 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.html) concerns an independent product and a spread set of indices. Here the tag example preserves the two-view estimate but obstructs a direct passage from pair exceptions to vertex exceptions. Alternative choices of support, more structure at actual gates or a proof avoiding vertex deletion remain possible. The example concerns a proposed proof step, with no implication that the target admits small DAGs.
