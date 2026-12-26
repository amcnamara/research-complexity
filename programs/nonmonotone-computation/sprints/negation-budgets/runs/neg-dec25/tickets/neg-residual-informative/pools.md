# A fixed set of possible additions after conditioning

Let $Y$ be any monotone map on square boards of side $n$ with

```math
|Y(x)\setminus x|\le n\quad\text{for every input }x.                 \qquad (1)
```

On each permutation $`\pi`$ in a family $\mathcal F$ fix **any** set $`D_\pi\subseteq Y(\pi)\setminus\pi`$. For example use the new edges of a chosen witnessing permutation. No size bound on the circuit is required. In the [repair interface](https://github.com/amcnamara/research-complexity/blob/94f982c50be57e45a760625a20451e1e5022cbff/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-additions/repair.md#interface) with the one adverse monotone continuation, $Y$ can be the whole data tuple of an adaptive call in a fixed draw. Evaluate it with all earlier replies recomputed at each input. Even a board outside the correctness tests has to satisfy (1).

**Claim.** Fix $`C\gt0`$ and suppose the density of $`\mathcal F`$ among all permutations is $`\alpha\ge n^{-C}`$. For large $n$ there are at most $`\log_2(1/\alpha)`$ prescribed pairs $P$ and a fixed set $B$ of **at most** $n$ cells such that, for a uniform permutation completing $P$,

```math
\Pr[\pi\in\mathcal F,\ D_\pi\subseteq B\mid P\subseteq\pi]
\ \ge\ \alpha n^{-200}.                                            \qquad (2)
```

Here and below the event on the left uses only the specified $`D_\pi`$ on members. One may take no pins if every cell has probability at most $`2/n`$ under the uniform law on $`\mathcal F`$. The application cannot in general drop the conditioning just by multiplying by a polynomial. We give the unconditional loss below.

## Pinning and sampling

Starting with no pins, measure density within the completions of the current pins. At $j$ pins fix any free cell of probability above $`2/(n-j)`$ under the current family. It has probability $`1/(n-j)`$ among all completions, so this more than doubles the density. Stop when no such cell remains. This takes at most $`\log_2(1/\alpha)`$ pins. For large $n$ the resulting free marginals are at most $`3/n`$. Cells not pinned but meeting a pinned endpoint have probability zero. Pinned cells can never appear among the new ones.

Take $`r=\lfloor n/12\rfloor`$ independent permutations from the remaining family and let $E$ be the union of their new sets. Put $x$ equal to the union of the sampled permutations. By monotonicity, $`E\subseteq Y(x)`$, so $`|E\setminus x|\le n`$. Let $`E_{-j}`$ omit sample $j$ in the definition of $E$. Then

```math
|E|\le n+\sum_{j=1}^r|\pi_j\cap E_{-j}|.
```

Indeed a new edge is absent from its own permutation. The leave-one-out set is independent of $`\pi_j`$ and contains no pinned cell. Thus $`\mathbb E|E|\le n+(3r/n)\mathbb E|E|`$, giving $`\mathbb E|E|\le4n/3`$.

For one more independent sample $`\pi`$ let $`H=\pi\cap E`$ and $`J=D_\pi\setminus E`$. We have $`\mathbb E|H|\le4`$. Also

```math
r\,\mathbb E|J|\le\mathbb E|E| .
```

In fact, among the first $r$ samples, count the cells contributed by just one sample. By symmetry the expected count is $r$ times the expected number contributed by the last of those samples outside the first $`r-1`$. The fresh sample having $r$ predecessors can only lower this expectation. For large $n$ we have $`r\ge n/13`$, so $`\mathbb E(|H|+|J|)\le4+52/3\lt22`$.

Choose a fixed $E$ with conditional expectation at most 22. By Markov at least half of the remaining family has $`|H|+|J|\le44`$. There are at most $`(2n^2+1)^{44}`$ choices of this pair of sets, by listing at most 44 tagged cells with padding. Keep one common choice occurring on at least $`n^{-200}`$ of the family for large $n$.

## The final union

Take $Z$ to be the union of **all** input permutations in this last class. Every new cell from any class member is in $`(E\setminus H)\cup J`$. Every member avoids $`E\setminus H`$ by the common hit set and avoids $J$ because these are new cells for every member. Therefore

```math
B=\bigcup_{\pi\ \mathrm{in\ the\ class}}D_\pi
\ \subseteq\ Y(Z)\setminus Z.
```

This proves (2) by (1). In particular, the first random sample need not itself furnish a pool of size $n$.

**Unconditional accounting.** A prescription of $j$ pairs has mass $`1/(n)_j\ge n^{-j}`$, with the falling factorial convention. Thus the selected class has unconditional mass at least $`\alpha n^{-200-C\log_2 n}`$. Reapply the lemma to the uncovered family as long as it has density at least $`n^{-C}`$. At most $`\lceil n^{200+C+C\log_2 n}\rceil`$ fixed pools suffice to leave smaller error. This is a quasipolynomial bound. A direct union bound with cost exponential in $`(\ln n)^2`$ would not settle the desired range $`w/n\gg\ln n`$. The more useful form is (2), applied after fixing the event to be tested.
