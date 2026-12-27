# A paid nested traversal for timed reference tests

**WINDOW · windows obligation · candidate.** A unit-speed head attains the proposed bound at intermediate caps. For a nonempty catalogue $Y$ of words of positive length $N$, put $`M=|Y|`$, $`h=\log_2 M`$, $`s=1+h+\log_2 N`$. For any integer cap $`1\le r\le M`$, a single fixed deterministic machine with $O(s)$ contiguous common initial bits has exact closure of the supplied positive histories in time

```math
N\,s^{O(1)}r\,2^{O(\sqrt{\log_2(r+1)\log_2(2s)})}
\le N\,\mathrm{poly}_{\epsilon}(s)\,r^{1+\epsilon}
\qquad(\epsilon\gt0).
```

The same preparation works for every fixed positive $`\epsilon`$. It may depend on $`N,Y,r`$. Only finding the preparation is free. One unit-speed head writes a semi-infinite binary work tape, all other cells initially zero. A separate one-way input can pause. The machine gives one final answer. The result concerns legal timed replay with up to $r$ distinct supplied references per batch, chosen adaptively and interleaved arbitrarily. It holds under the control restriction alone, the cell restriction alone and both together. There is no cap on ordinary donors, changes or finite iterations.

## Where the time goes

The supervisor proposed splitting the reference pool geometrically. [The construction](route.md) keeps the old live-prefix residue and new block unchanged. Evaluate this pair as a polynomial on all tuples of $k$ digits in radix $D$, forming an address from the results. Pairwise coincidence counts multiply, so one tuple separates the replay from its whole pool of different pairs. The machine never learns which tuple does so.

Enumerate in lexicographic order. A carry affecting $i$ trailing digits reserves $`D^i`$ one-cell shifts on every path, including stationary padding. The first trip, changes of outer region, inner movements and return together cost exactly $`(2+k(D-1))D^k`$ shift iterations. All counters move with the interval. A separating address forces a single donor along a full scan by control agreement, or along visits to one unchanged marked bit by the cell rule. Successive scan tags at that bit reveal the entire pair. This argument uses only internal links of one list of scans, even if the donor at every other cut changes. Agreement of the old residue identifies the previous live prefix. Induction recovers a supplied word, and determinism recovers its entire history.

Depth three gives exponent $`4/3`$. Choosing depth on the order of $`1+\sqrt{\log_2(r+1)/\log_2(2s)}`$ gives the displayed bound. The start size and local computation cost are detailed in [the derivation](route.md).

## Comparison at each work extent

The [previous displacement proof](../tape-window-switch/motion.md) at `b662246dc2d4147d957cd72e06741aca34567fe9` took $`O(Ns^{5/2}r^{3/2})`$ steps in $`O(s+\sqrt{sr})`$ cells. The faster exponent here can use more cells. The [fixed layout](../tape-window-switch/guard.md) remains available in $`O(Ns^2r^2)`$ steps on $O(s)$ cells.

Let $`J=\min(M,r^2)`$ and $`X\ge1`$ be a displacement budget. One can achieve

```math
O(s+\min(X,\sqrt J))\ \text{cells},\qquad
N\,\mathrm{poly}_{\epsilon}(s)\,r^\epsilon
\left(\sqrt J+\frac{J}{X}\right)\ \text{steps}.
```

Take the largest dyadic $R$ at most $`\min(X,\sqrt J)`$. Only this rounded choice needs encoding. One prepared mode bit selects the branch.

* For $`r\le\sqrt M`$, use (6) in [the proof](route.md) with this $R$. The low address bits choose displacement and the high bits select one active time slot among $`P/R`$ slots, with $`P=D^k`$. Apply (5) with $`\epsilon/2`$ to bound both $`D^{k+1}`$ and the square in $`P^2/R`$. Even $`R\asymp r`$ suffices for the leading bound.
* For $`r\ge\sqrt M`$, the earlier [saturation proof](../tape-window-switch/saturation.md) with [displaced tests](../tape-window-switch/motion.md) takes $`O(Ns^2 M/R)`$ steps for all references. This branch uses the spectral bound cited there. With enough space one can always take the better of $`N\,\mathrm{poly}_\epsilon(s)r^{1+\epsilon}`$ and $`O(Ns^2\sqrt M)`$.

At $`h=\lfloor\sqrt N\rfloor`$, the [previous disjunct lower test](../tape-window-switch/lower.md) forces $`\Omega(\sqrt{J/N})`$ time with arbitrary motion and $`\Omega(J/(N H))`$ if confined to the first $H$ physical cells, for all but a fraction $`2^{-N+O(\sqrt N)}`$ of catalogues at any fixed $O(s)$ preparation budget and fixed table. Its padding test also forces $`\Omega(\sqrt r)`$ for universality. If positions are shared across the catalogue the disjunct test gives $`\Omega(J)`$. The nested construction uses word-dependent positions.

The lower test works because a covered step record can use its donor as reference at the following cut, also witnessing the outgoing cell bit. At a common preparation permitting each word to be replaced separately, every column must therefore have a record outside the union of any $r$ others. This forces the disjunct matrix row bound. For $`H=O(s+X)`$ and $`N=\Theta(s^2)`$, the new upper and the applicable lower bounds now differ by at most a polynomial in $s$ times $`r^\epsilon`$ for each fixed $`\epsilon\gt0`$. In particular at superpolynomial $`r\le\sqrt M`$ the optimal unrestricted exponent in $r$ is one, up to a vanishing exponent.
## What remains open

[The restriction count](limits.md) uses one covering column per box of trials. When each output digit depends only on the corresponding trial digit, even uneven radices can cost $`r\,2^{\Omega_\alpha(\sqrt{(\log_2 r)\log_2 s})}`$ iterations for $`\log_2 r=\lfloor h^\alpha\rfloor`$, fixed $`0\lt\alpha\lt1`$ at the sparse scale above. This assumes separation by addresses and the full suffix reservations. [The tree comparison](tree.md) lets output digits depend on the entire trial prefix. It achieves $`N\,\mathrm{poly}(s)\,r`$ steps with a **larger** preparation of $`O(s+s\log_2 r/\log_2(2s))`$ bits. Exact linear dependence up to a polynomial in $s$ under the original preparation bound remains open.

**Visible negative gap.** The positive construction accepts every word. Its modulus distinguishes live prefixes of equal length. There is no test that a continuation stays live. If one outsider $z$ is specified before preparation, use $`Y\cup\{z\}`$ and reject equality with the stored final residue of $z$ in a fixed final comparison. Closure on supplied histories persists. A preparation chosen before every possible challenge must reject all outsiders to decide membership. Universality for arbitrary catalogues would then require $`a+1\ge\log_2\binom{2^N}{M}\ge M(N-h)`$ for $a$ preparation bits, by counting acceptance sets. See [the outside-word test](../tape-window-local/outside.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`. This gives no lower bound for any particular short-description catalogue.

**Decision problem.** [The December comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` uses $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$ for fixed $`0\lt\mu\lt1`$ and $`h=O((S+1)\log(n+S+2))`$ by circuit descriptions. For polynomial caps in $s$, a test valid for this prepared positive experiment cannot exclude every $`N\,\mathrm{poly}(S)`$ time. [Guess and verify](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L55-L65) can select a different circuit per word and spend $`O(NS^2\,\mathrm{poly}(n))`$ time. Here identical prefixes with the same exposed symbols have the same deterministic history, but correctness on unknown negatives and construction of the preparation from blank are both missing. [Free prefix transitions](../tape-window-prefix/prefix.md) at `fe4311c77ac8d2d051f729d66e88a174732f4759` could encode the live test directly. None of these controls settles the unrestricted windows obligation or a class separation.

## Attribution and checks

[Thistlethwaite v1, §§3–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L175) and [Khanukov v1.0.2, §§2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L58-L128) use reference records in simultaneous substitutions. The growing reference pool is the experiment studied here. The measured scan and work bit come from the preceding WINDOW ticket.

The polynomial digit is a relative of [Kautz and Singleton's superimposed codes](https://doi.org/10.1109/TIT.1964.1053689). See [the explicit Reed–Solomon to binary construction on pp. 4–5](https://arxiv.org/pdf/1808.01457v2#page=4) and [a later probabilistic analysis, §III](https://arxiv.org/pdf/2611.25468v2#page=3). This application needs separation against **every** pool, with a priced order of physical locations, synchronized computation and a mark usable in both orientations. The tree comparison uses [Alon, Goldreich, Håstad and Peralta, §5, Proposition 3](https://www.wisdom.weizmann.ac.il/~oded/PSX/aghp.pdf#page=10). It supplies a field representation in the initial data as discussed in their [addendum](https://doi.org/10.1002/rsa.3240040109).

I searched the program and historical indices, the academic graph and public sources for strongly selective families, disjunct matrices, tree codes, group testing and motion. Historical vectors were stale. The academic snapshot used S2AG CS dated 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December. The graph returned 37 citing S2AG items for the 2018 preprint and three for [the journal version](https://doi.org/10.1109/TIT.2019.2902397), 54 for [the powering paper](https://doi.org/10.1002/rsa.3240030308) and zero for the original superimposed code and the addendum. These queries lacked outgoing reference coverage. A broad title query for the powering paper hit a local memory limit, so I used the DOIs. The November preprint lacked a resolved S2AG identifier, and neither December deposit DOI resolved locally. Priority remains open.

[Reproduction details](checks.md) separate the Lean proofs, finite logical movement and pool tests from the hand arguments. There is no independent review yet.

**Next decision.** Test whether a locally computable binary tree of addresses can have polynomially few agreeing leaves per pair with only $O(s)$ prepared bits. In the moment argument the cost to remove is the product of depth and moment order in the field degree. An independent digit construction paying the same full suffix reservations encounters [the covering obstruction](limits.md).
