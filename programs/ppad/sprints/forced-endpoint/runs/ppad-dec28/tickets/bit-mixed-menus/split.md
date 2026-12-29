# Spending more affine replies

Use the [same locality-two print](mixed.md), with $n$ independent pairs and label $`x\cdot y`$. Write $k$ for the maximum path rank of the affine replies on the cube and $r$ for the maximum number of ordinary replies. All choices can depend on earlier answers. Let $e$ be the error under uniform free wiring bits. These results extend the range for **exactness**. They give positive error bounds there that can be much smaller than the near-half bound for shorter transcripts.

## Depth two with no bound on the number of available tests

Suppose each ordinary query is a DNF with at most $S$ terms or the complement of one. This includes AND and OR depth at most two with $`S=\lfloor N^a\rfloor+2n+2`$. Push signs to the children of the output, flatten equal gate types, and include any distinct direct literals as singleton terms. If necessary complement the output first. Opposite direct literals or opposite signs of the same child make the top gate constant. Thus at most one direct literal per free bit and one sign per distinct child need to be charged. A single signed literal, a single conjunction and constants are included. There is **no width bound**.

For integers $`2\le w\le B\le 2n`$ with $`Bw\ge 8n\ln(4S)`$, we have

```math
k+Br\le n-1\space
\quad\Longrightarrow\quad\space
e\ \ge\ 2^{-wr}\,\frac{1-2^{k+Br-n}}{2}\ \ge\ 2^{-wr-2}.\space
\qquad (2)
```

For instance $`B=w=\lceil\sqrt{8n\ln(4S)}\rceil`$ works eventually for polynomial size. Hence exactness requires $`k+O_a(r\sqrt{n\log N})\ge n`$. This excludes linear affine rank below $n$ by a fixed fraction together with a sufficiently small multiple of $`\sqrt{n/\log N}`$ arbitrary depth-two replies. The circuit at each node can be unrelated to every other one. Taking $B$ larger allows smaller $w$, improving the error bound when there is room in the rank budget.

### Forcing a DNF from inside an affine space

Let $H$ be any nonempty affine space of the $2n$ original free bits, with its uniform measure. A term either misses $H$ or specifies an affine subspace in $H$. Its relative rank is the codimension of that subspace **within** $H$. Drop disjoint terms.

If some term has relative rank at most $w$, restrict to its satisfying set. This fixes the answer, costs codimension at most $w$ and retains at least $`2^{-w}`$ of the measure. Complements only exchange the chosen branch.

Otherwise draw a uniform $`z\in H`$. Independently mark each of the $2n$ coordinates with probability $`\rho=B/(4n)`$. Pin the marked coordinates to their values in $z$. This is always consistent. In each surviving term choose $w$ of its constrained coordinates whose linear parts on the direction space of $H$ are independent. Such coordinates exist by the relative rank test. Their values in $z$ are independent fair bits, even when many other coordinates are dependent. The probability that no chosen coordinate is pinned against its literal is

```math
(1-\rho/2)^w\le \exp(-Bw/(8n)).
```

[Pins.lean](Pins.lean) checks this count for a finite uniform seed at each selected coordinate, assuming that every bit pattern on the chosen independent coordinates has equally many preimages. A union bound over the terms gives probability at most $1/4$ that some term escapes. The expected number of pins is $B/2$, so the probability of more than $B$ pins is at most $1/2$. With probability at least $1/4$ the DNF is fixed to zero on a nonempty child space of relative codimension at most $B$. This covers the empty DNF as well.

The random choice here is part of the proof. For each fixed marked set, pinning to a uniform $z$ chooses each fibre with its actual weight under uniform input on $H$. Thus expected conditional error on these fibres is the current error, even when a circuit was chosen after observing affine answers. In the high-rank case retain the successful fibres in this averaging identity. They have total weight at least $`1/4\ge 2^{-w}`$. We never charge a single arbitrarily chosen fibre as a quarter of the space.

### Propagating the budget

After contracting dependent affine queries, follow **both** nonempty branches of an affine question with their natural weights. Their relative codimensions are at most one. At an ordinary query use the preceding rule for its DNF. Recurse with the actual forced reply at every retained space. For each parent space the weighted sum of child errors is at most its error. This is equality before discarding any outcomes. The retained child weights sum to one for an affine question and at least $`2^{-w}`$ for an ordinary question.

This gives terminal spaces of codimension at most $k+Br$ and total weight at least $`2^{-wr}`$ by induction on the reader. The weights are probabilities in a refinement procedure. Fibres from distinct random marked sets can overlap. For a terminal space of codimension $j$, the [affine sign estimate](budgets.md) bounds absolute conditional bias by $`2^{j-n}`$. Its decoder is constant. Averaging the resulting conditional error proves (2). This argument needs the average only over the original uniform cube. All bounds persist for mixtures of readers independent of the input.

## A pool of arbitrary fixed depth, with unrestricted alternation

We can do better when many replies reuse a common collection of circuits. Suppose depth is $`d\ge2`$, size per query is at most $s$, and the reader can draw from $M$ distinct ordinary questions in total, including all branches. The affine queries remain arbitrary. Set

```math
L=\lceil\log_2(2+2M(s+1))\rceil,\qquad\space
\gamma=2^{-(2d+12)},\qquad\space
p=\gamma^{d-1}/L^{d-2},\qquad \mu=np.
```

Let $`t=\lfloor\mu/(4(d-1))\rfloor\ge1`$, $`q=\lceil\mu/4\rceil`$, and $`\epsilon=4\cdot2^{-6t}+\exp(-\mu/8)`$. If $`\epsilon\lt1`$, then

```math
k+2Lr\le q-1\space
\quad\Longrightarrow\quad\space
e\ge (1-\epsilon)\,2^{-2Lr-2}.\space
\qquad (3)
```

In particular for a polynomial pool of polynomial-size questions exactness implies

```math
k+O(r\log N)\ \ge\ \Omega\!\left(\frac{n}{(\log N)^{d-2}}\right)
```

where the implicit constants may also depend on the two polynomial exponents. At depth two this allows a small **linear** affine budget alongside order $`n/\log N`$ ordinary replies. At every greater fixed depth it saves a logarithm on the affine budget compared with the total-count bound. This pool condition is automatic for a polynomial-size fixed menu. It must be charged separately for an arbitrary adaptive tree, which can contain exponentially many different ordinary tests.

### Leave whole pairs free

Regard each pair of free bits as **one** four-valued variable. This keeps the surviving quadratic a sum of intact pair products up to a constant. Independently keeping individual bits with probability $p$ would preserve only $`p^2 n`$ complete pairs in expectation.

We use only the first regime of the [ordered witness argument](https://github.com/amcnamara/research-complexity/blob/6ab169feda65720c18191ede0d448fc44b82894f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-menu/matching.md#one-stage-of-the-restriction-argument). Here are the changes and the counting details. A term is an intersection of requirements that individual variables belong to specified proper nonempty subsets of the alphabet. Merge repeated requirements, erase vacuous ones and drop impossible terms. Suppose at most $`2^L`$ DNFs up to complement have width at most $u$. A restriction keeps each variable live with probability $v$ and otherwise fixes it uniformly. Except with probability at most $`2(1024uv)^t`$ when $`1024uv\le1/2`$, a common four-way tree of depth below $t$ leaves each formula computable separately in depth below $L$.

Take the first function of minimum decision depth at least $L$. Its canonical tree queries all currently free variables of the first nonfalsified term as a group, stopping for a satisfied term or when no term remains. Select a canonical path reaching $L$ queries and finish the last whole group. Ask this entire block on all branches, then recurse on actual replies. A long branch with $`T\ge t`$ total queries has at most $T/L$ blocks. Fix each queried star to the first allowed value of its group requirement. Per query record its position among at most $u$, two boundary flags and the canonical and actual symbols, giving at most $`(64u)^T`$ choices. The formula indices contribute at most $`2^T`$ given those boundaries.

For each group the original term can be found as the first fully satisfied one in the marked restriction. Earlier terms were already falsified by original fixed positions, actual replies of older blocks or canonical replies of earlier groups here. The selected term had every other requirement marked to satisfy it. Recover positions, restore canonical values inside the block, and switch the entire block to actual replies at its end. Finally turn all recovered positions back to stars. This is an injection for fixed records. The ratio of starting to marked restriction probabilities is $`(4v/(1-v))^T\le(8v)^T`$. Summing first over records and then geometrically over lengths gives the bound.

### Stop one level earlier

Apply this version to the first $d-1$ gate levels of **all** pool circuits. The first survival rate is $`\gamma`$ and subsequent ones are $`\gamma/L`$. Stage one handles signed literals as width-one requirements. Each later stage represents ORs of the preceding short trees by accepting paths, or ANDs up to complement by rejecting paths, using width at most $L$. Gates at lower levels keep their individual short trees. The number of gates per stage is at most $`Ms\le 2^L`$.

Condition on past successful stages as in [the mixed argument](mixed.md). There are at most $`4^{(j-1)t}`$ old leaves at stage $j$ because one query has **four** outcomes. The chosen $`\gamma`$ ensures $`1024uv=2^{-(2d+2)}`$ at each stage with the stated width bounds. A union bound gives

```math
2\sum_{j=1}^{d-1}4^{(j-1)t}2^{-(2d+2)t}\space
\ \le\ 4\cdot 2^{-6t}.
```

The final live count is binomial of mean $`\mu`$. Except with probability $`\exp(-\mu/8)`$ it is at least $`\mu/2`$. On success each common leaf has at least $`\mu/2-(d-1)t\ge\mu/4`$ live pairs. Every depth-$`d`$ output is now a DNF of width at most $L$ in **pairs**, up to complement, by one last path expansion. Outputs at earlier levels already admit this representation. There is no last switching stage and no union over adaptive transcripts.

Fix this restriction and a common leaf. The remaining pairs are uniform. All affine answers still refer to those coordinates linearly up to constants. At every ordinary query on an affine subspace, choose one satisfiable term if possible and fix its at most $L$ pairs to the values of a satisfying point. This costs codimension at most $2L$ and retains at least $`2^{-2L}`$ of the current affine subspace. With no such term the answer is forced. Such a short certificate remains available, or the answer becomes constant, after *any* earlier affine replies. Keep both branches of affine queries, as before. The label on the leaf is the inner product on at least $q$ pairs up to a fixed bit. The sign estimate now gives terminal error at least $1/4$ on the retained spaces. Average over leaves and over the restrictions, using the uniform conditional input law. This proves (3).

The small-error guarantees (2) and (3) address exact computation and errors below their displayed budgets. The [total-count matching](mixed.md) is the stronger conclusion for constant error with arbitrary adaptive lists. The optimal frontier with independently prescribed affine rank, number of ordinary replies and number of distinct circuits remains open here.

## How often the available depth-two tests can change

For depth two an intermediate model interpolates between arbitrary choices and one fixed pool. Allow at most $b$ phases on a path. At the start of each phase, based on everything so far, the reader specifies a pool of at most $M$ possible ordinary tests. During the phase any affine questions and any of these ordinary questions may alternate, with choices depending on all previous replies. It can start the next phase whenever it likes. Each test has a DNF up to complement with at most $S$ terms. Assume $`b,M,S\ge1`$. For $`1\le w\le 2n`$, $`1\le B\le 2n`$ and $`Bw\ge 8n\ln(4MS)`$,

```math
k+bB+rw\le n-1\space
\quad\Longrightarrow\quad\space
e\ge 4^{-b}\,2^{-rw-2}.\space
\qquad (4)
```

At the start of a phase use the pinning calculation on its current affine space. Apply it **simultaneously** to only those terms whose relative rank exceeds $w$, at most $MS$ terms. With probability at least $1/4$ we pin at most $B$ positions and kill all these terms. Retain these outcomes with the weights in the averaging argument. Every other term is either impossible or has relative rank at most $w$. That bound persists throughout the phase. Indeed its linear parts restrict to the direction subspace of each subsequent affine space, so their rank can only fall. At each ordinary question a surviving satisfiable term costs at most $w$ further equations and retains a fraction at least $`2^{-w}`$. If none survives the answer is forced. The same terminal sign argument proves (4). The conditioning at a phase boundary is important. Future pools are not needed when pricing the current pins.

For example let $g=n-k$ and $`g\ge 128b\ln(4MS)`$. Take $`B=\lfloor g/(2b)\rfloor`$ and $`w=\lceil8n\ln(4MS)/B\rceil`$. They fit the displayed ranges since $`B\ge g/(4b)`$ and $`w\le 32nb\ln(4MS)/g+1`$. Exactness requires $`rw\ge g/2`$, hence

```math
r=\Omega\!\left(\frac{(n-k)^2}{nb\ln(4MS)}\right).
```

For $b=1$ this prices even a pool announced **after** an initial sequence of affine replies, which can select different pools at different transcripts. For $b=r$ and $M=1$ one can announce each question separately. In that case (2) gives the better constants by choosing between forcing a single short term and killing all long ones at each node.
