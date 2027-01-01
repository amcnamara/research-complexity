# One fixed polytope and one table suffice for bounded membership patterns

**Confirmed** for the stated family in [DESCENT, profiles.md](https://github.com/amcnamara/research-complexity/blob/82679b11ed95c501163d89990f42e3d558935f40/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40`. Both bounds hold simultaneously, including ties and losing columns. A useful check is that one may fix **any** preimage of each vertex. I give the argument for fractional leaf weights below.

## Scope and independence

Take integers $`n\ge12`$, $`r=\lfloor n/12\rfloor`$, $`k=3r`$ and $`M\ge2`$. Use the singles and distinct pair coordinates of the question. Each allowed row is a probability distribution on subsets of size $r$ in $`[k]`$ with at most $M$ distinct membership strings across its positive support. The equivalence relation can change with the row. Write $`a_i`$ for mask membership and use $`s,t,v_i`$ also for the corresponding bits of the word $x$. Then the objective on the binary point of singles and products satisfies

```math
-u_A(p(x))=H_x(a)=t(1-s)+(s-t)\sum_i a_i v_i+
     \sum_{i\lt j}a_i a_j v_i v_j .
```

This vanishes at the all-zero word. Put $`P=1+(M-1)\binom M2`$ and $`H=P24^M`$. I checked the existence of one nonempty polytope $Q$ given by a real affine image with at most $`11MkH`$ inequalities and free equations, and one nonnegative column map on all words and all vertices, with

```math
b\le12MkH+2^M H\left(1+2k+4\binom k2\right),\qquad
c_\lambda^\top f(x,q)=\mathbb E_\lambda H_x(a)
          +\max_{z\in Q}u_\lambda(z)-u_\lambda(q).
```

Only the nonnegative row vector may depend on the mixture. The equality is exact. The model charges inequalities and factors. There is no finite-precision bound or sampling assumption.

**Exposure and adverse test.** Earlier reviews in this session covered width products, examples with fixed prices and the full-mixture rank question. I had seen the model, sprint context, related selection and switching arguments and snippets on fixed frequencies. I cannot rule out incidental exposure to related ideas. I froze the test and prior exposure before receiving this revision. All five pinned file hashes matched. This review concerns the bounded-pattern statement in `profiles.md` alone. I tested equal marginals with crossing supports, vanishing weights, repeated and unused labels, and a tied vertex with different preimages. The key risks are losing a margin at a small split and letting a column depend on the row partition.

## A uniform margin without a minimum positive weight

For each mixture the disagreement matrix has entries $`d_{ij}=\mathbb E|a_i-a_j|`$. For distinct labels this is $`u_\lambda(e_{tv_i}+e_{tv_j}+2e_{v_iv_j})`$ in the specified coordinate basis. The sign of the last term follows from the negative pair coefficient. Set $`d_{ii}=0`$. Two labels agree on the support exactly when their disagreement is zero. In particular their individual frequencies need not separate them.

Take $P$ fixed vectors $`w^s\in\mathbb R^k`$. For every partition into $`m\le M`$ nonempty classes, require that any $m$ vectors, summed over the classes, give an invertible matrix. There are enough vectors since $`P\ge M`$. Each determinant is a nonzero polynomial, witnessed separately by unit vectors on class representatives. The product of these finitely many polynomials is nonzero, so a simultaneous choice exists. For every resulting square matrix $B$ on class values we have

```math
\|Bz\|_\infty\ge\xi\|z\|_\infty,\qquad
\xi=\min_B\|B^{-1}\|_{\infty\to\infty}^{-1}\gt0 .
```

Each row difference of $d$ is constant on classes and for labels $`i,j`$ its norm is at least $`d_{ij}`$ by coordinate $i$. Hence for a given pair of distinct classes at most $`m-1`$ probes can have $`|(dw^s)_i-(dw^s)_j|\lt\xi d_{ij}`$. There are $`\binom m2`$ class pairs. The definition of $P$ leaves one probe good for them all. Its scores $`x_i^s=(dw^s)_i`$ take exactly $m$ values. The number of partitions enters only the existence of the fixed vectors and scale.

## Why the interval tests fit

For each probe use all ordered full binary trees with at most $M$ leaves, as in [section 2 of the pin](https://github.com/amcnamara/research-complexity/blob/82679b11ed95c501163d89990f42e3d558935f40/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent/profiles.md#2-a-fixed-family-of-interval-tests). At a node whose child subtrees have $a$ and $`b'`$ leaves, include the first $`2\min(a,b')+1`$ fractions as separate choices. Set $`\rho=1/(16M)`$. For current scores $y$ with extrema $`l,u`$ and range $`R=u-l\gt0`$, test fractions of the range alternately from the two ends in steps of $`1/(4M)`$. For $`m'`$ distinct values, the first $`m'+1\le M+1`$ candidates lie away from both endpoints and are separated by at least $`4\rho R`$. Each failure of the margin $`\rho R`$ uses a different interior value. Therefore some candidate succeeds.

If the first success is number $j$, every earlier failed left candidate has its obstructing score strictly left of this threshold, and likewise on the right. This uses the spacing and the order on each side. Counting an endpoint on each side gives at least $`1+\lfloor(j-1)/2\rfloor`$ scores on either side. Thus for the eventual child leaf counts $`a,b'`$ we have $`j\le 2\min(a,b')+1`$. This checks the potentially circular point that the chosen fraction is present in the list for the resulting shape.

At threshold $v$, the left vector has entries $`\min(y_i,l+\rho^{-1}(v-y_i)_+)`$. A left score is preserved since the second argument is at least $u$. Every right score becomes $l$. Similarly $`\max(y_i,u-\rho^{-1}(y_i-v)_+)`$ preserves the right scores and sends the left ones to $u$. So even when extrema use every label, the child value sets are exactly the two desired sets. Repeating to one value per leaf gives a test on the fixed list. Equalities at the margin are safe.

For each test define $`P_{ie}`$ as the sum along the path to leaf $e$ of $`(y_i-v)_+`$ on left turns and $`(v-y_i)_+`$ on right turns, at the current scores. Every test has a zero-penalty leaf for each label by following a side of zero cost, even at a tie. In the successful test use one representative $`j(e)`$ per leaf. At the first turn separating label $i$ from that representative, both original scores are still present, so

```math
P_{ie}\ge\rho |x_i^s-x_{j(e)}^s|\ge\rho\xi d_{i,j(e)} .
\qquad (1)
```

For the correct class the right side vanishes. The scale $`K=k/(\rho\xi)`$ thus works for every permitted row.

For $m$ leaves the product of the smaller child sizes is at most $`2^{m-1}/m`$. The induction joins child bounds using $`\min(a,b')/(ab')=1/\max(a,b')\le 2/(a+b')`$. There are at most $`3\min(a,b')`$ choices at each node. The preorder record with the last leaf bit removed has length $`2m-2`$, hence at most $`4^{m-1}`$ shapes. This gives at most $`24^{m-1}`$ tests per probe for that size, including the one-leaf case. Summing through $M$ and multiplying by $P$ gives fewer than $H$. No label assignment is counted as a new test.

## The same body gives the actual loss

Order the maxima for all tests so that dependencies precede their uses. Each has the form

```math
W_j=\max_h\left(u_\lambda(q_{jh})+\sum_{i\lt j}c_{jhi}W_i\right).
```

All vectors and scalar coefficients here are fixed. This follows by substituting the linear representations of $d$, writing a minimum as a negated maximum, and taking the thresholds as fixed affine combinations of extrema. At an interior node, the two extrema use $`2k`$ alternatives, the two positive parts per label use $`4k`$, and the two clamped values per label use $`4k`$. At the end of each test, include the $k$ maxima over leaves of $`-P_{ie}`$, each of value zero and used nowhere later. The internal nodes and terminals together cost at most $`10k(M-1)+kM\le11Mk`$ alternatives per test.

Set $`B_i=U_i=K`$ for terminals. At each earlier index in reverse order set

```math
S_i=\sum_{j\gt i} U_j\max_h|c_{jhi}|,\qquad
B_i=1+S_i,\qquad U_i=1+2S_i .
```

Take the image $Q$ under $`q(z)=\sum_{j,h}z_{jh}q_{jh}`$ of the system

```math
z_{ih}\ge0,\qquad \sum_h z_{ih}= B_i+\sum_{j\gt i,h}c_{jhi}z_{jh}.
\qquad (2)
```

For arbitrary distributions of later masses the absolute incoming signed term is at most $`S_i`$, since it uses the **total** later mass at each index. Thus every nonterminal mass lies in $`[1,U_i]`$, and terminal mass is $K$. Reverse substitution permits any distribution of each prescribed total. The system is bounded and nonempty, with one inequality per alternative. Its image is a polytope in the required space.

For $`D_{jh}=W_j-u_\lambda(q_{jh})-\sum_{i\lt j}c_{jhi}W_i`$, rearranging the double sum in (2) cancels every incoming term exactly once. This yields

```math
\sum_{j,h}z_{jh} D_{jh}=\sum_i B_iW_i-u_\lambda(q(z)).
\qquad (3)
```

Every $`D_{jh}`$ is nonnegative. The left side attains zero by distributing each total on an attaining alternative in reverse order. The first term on the right is therefore the actual maximum over $Q$. The identity holds for every preimage of every losing or tied vertex.

## Fixed columns even for fractional preimages

Fix any feasible $`z(q)`$ above each vertex, once. For each label in each test let $`p_{ie}(q)=z_{ie}(q)/K`$ at its terminal, a probability vector over leaves. Keep $`z_{jh}(q)`$ as column functions everywhere with coefficients $`D_{jh}`$ except set the terminal coefficients of the successful test to zero. Include the additional $`p_{ie}(q)`$ for all tests, costing at most $`MkH`$. Only on the selected test use them, with coefficients

```math
K P_{ie}-k d_{i,j(e)}\ge0
```

by (1). This leaves $`k\sum_{i,e}p_{ie}(q)d_{i,j(e)}`$ of (3) to pay alongside the target.

At a terminal the old gap is exactly $`P_{ie}`$ since its maximum is zero. For a mask in the row let $`\tau_e=a_{j(e)}`$. For each test and every possible leaf pattern $`\tau`$, define the provisional list and its errors by

```math
b_i'=\sum_e p_{ie}(q)\tau_e\in[0,1],\qquad
E_i=|a_i-b_i'|=\sum_e p_{ie}(q)|a_i-\tau_e|.
```

The last equality uses that $`a_i`$ is binary. Thus the remaining term is exactly $`k\,\mathbb E_\lambda\sum_i E_i`$. The provisional list for any given pattern depends only on the column and the fixed test. Which pattern a mask uses is a row choice.

To see $`H_x(b')\ge0`$ directly for fractional lists, write $S$ and $R$ for the sum and unordered pair sum of provisional hits so far. Starting from zero, appending $`y=b_i'v_i\in[0,1]`$ preserves nonnegativity of $S$, $R$ and $`1-S+R`$. Indeed the latter becomes $`(1-y)(1-S+R)+yR`$. The four settings of $`s,t`$ give $R$, $`S+R`$ or $`1-S+R`$. This also checks the target winner for binary lists.

The [DENSE replacement identity, (5)](https://github.com/amcnamara/research-complexity/blob/ba570853c34418fbcf763174913c108e2cc76a42/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/segments.md#one-set-of-factors-including-inconsistent-columns) also holds with fractional provisional bits. Expanding the target gives

```math
\begin{aligned}
H_x(a)+k\sum_i E_i
 &= H_x(b')+\sum_i\left(E_i+(s-t)(a_i-b_i')v_i\right)\\[0pt]
 &\quad+\sum_{i\lt j}\left(E_i+E_j+(a_i a_j-b_i'b_j')v_i v_j\right).
\end{aligned}
\qquad (4)
```

Each error occurs once singly and $`k-1`$ times in pairs. Every bracket is nonnegative since $`|s-t|\le1`$ and $`|a_i a_j-b_i'b_j'|\le E_i+E_j`$, the latter by adding and subtracting $`b_i'a_j`$. Thus for each test and pattern one column function gives $`H_x(b')`$, two per label give the single brackets indexed by the true bit, and four per pair give the pair brackets indexed by the true pair. The row coefficients are the total probabilities of masks inducing the indicated pattern and, when needed, the indicated true bit or pair. They are zero for other tests. No representative or actual label partition appears in these fixed column functions.

Averaging (4) now supplies the target plus exactly the omitted part of (3). This proves the identity simultaneously on all columns. The three upper bounds are $`11MkH`$, $`MkH`$ and $`2^M H(1+2k+4\binom k2)`$. The proof in the pin uses deterministic terminal choices. Those are available since a split terminal of a lift vertex could be perturbed in both directions with all earlier proportions fixed. Reverse substitution is affine in that perturbation, contradicting extremality. The preimage of an image vertex is a nonempty face, hence contains a lift vertex. The fractional check above avoids needing that choice.

## Adverse cases

**Multiple preimages of a vertex.** Use $`n=12`$, $`k=M=3`$ and labels numbered from zero in this example. Allow the first probe to be $`(4,1,1)`$. Every partition gives it a nonzero class-sum vector, so every determinant involving it can still be made nonzero by completing to a basis. Take a three-leaf test with a split on the left child and the first fraction at both nodes.

At the pure mask $`\{0\}`$ the root scores are $`(2,4,4)`$. Fix any image vertex maximizing this price and take a lift above it. Every positive coordinate then uses an attaining alternative by (3). Normalize each local mass to proportions. Substituting these proportions for the maxima gives a vector $`g_j`$ at each node, namely the same weighted average of the vectors $`q_{jh}+\sum_{i\lt j}c_{jhi}g_i`$. By (2) the image equals $`\sum_j B_jg_j`$.

In these vector expressions the three left clamped scores are all the original label-zero score vector. The first entry strictly selects its own score. The others strictly select the unique minimum. Hence both child extrema and the threshold have the identical vector, and both positive parts of the child differences give the zero vector even at ties. The two left leaves for label zero therefore have identical substituted penalty vectors, both zero. Switching its terminal mass between them and keeping other proportions fixed leaves the image unchanged, since no later term uses that terminal. Both lifts and their midpoint project to the same vertex. At the pure mask $`\{1\}`$ the scores are $`(1,5,1)`$. Label two was forced right at the first price and now pays root penalty $`1/3`$ there. Thus this very vertex loses at the second price. The fixed preimage must work for both.

**Equal marginals and vanishing weights.** On six labels take the two perfect matchings consisting of alternating edges around a cycle. Uniform weights on either have all marginals $`1/3`$ but different disagreement matrices. Giving the second matching total mass $`2^{-h}`$ splits the three classes into six while preserving all marginals. Within the first matching the disagreement is $`2/(3\cdot 2^h)`$. A positive gap independent of the row would fail. The proportional margin in (1) survives.

**Even identical prices can come from disjoint supports.** On nine labels take one member of each of three disjoint pairs and leave three labels unused. Use the four even choices uniformly, then the four odd choices uniformly. The singles and all pairs have identical means, hence the same price, while the supports are disjoint. Equation (4) may use different pattern weights for those descriptions. Both choices yield the required entries on the same columns.

## Checks, comparisons and limits

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-patterns
python3 -B "$d/checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Patterns.lean"
)
```

* [checks.py](checks.py) passed 67,680 mask and word identities, 276 margins and 153 terminal balances across eight rational fixtures. These cover all four modes and every word on the priced labels in each fixture, with deterministic and split terminal choices. They include $`M=2`$ on the smallest slice, the two matchings, splits at $`h=8,80,240`$ and the parity supports. Separate checks include the three-leaf scores, a first success at threshold five and equality at the margin. The fixed probe in the fixtures serves only those examples.
* [Patterns.lean](Patterns.lean) passed Lean 4.19.0 at trust zero. The six printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The lemmas cover the hit recurrence and modes, the fractional mismatch and terminal balance and the signed sum in (3). I checked the existence of the probes, interval induction, lift feasibility and attainment, vertex example, bracket expansion and simultaneous counts by hand.
* I checked the actual replacement identity from DENSE at `ba570853c34418fbcf763174913c108e2cc76a42`. Its segment construction concerns mixtures on at most two masks. The present family uses a bound on distinct membership strings per row, with one set of columns across partitions. The local identity uses no large-slice hypothesis.
* [Braun, Fiorini, Pokutta and Steurer, Theorem 1, page 7, arXiv v3](https://arxiv.org/pdf/1204.0957v3#page=7) relates the extension complexity of a nested polyhedral pair to the nonnegative rank of its slack matrix within one. It does not supply this common added polytope and continuum of row coefficients. The review uses the explicit equalities above. I compared the program and historical indexes, semantic matches and academic searches for slack factorizations, polyhedral pairs and bounded membership patterns. The local graph includes S2AG CS from 10 November 2026, arXiv 316 updated through 29 December, Crossref links from July and selected updates. Citation samples were available for both `arXiv:1204.0957` and the [journal DOI](https://doi.org/10.1287/moor.2014.0694). Reference coverage was sparse. I checked the 16 May 2014 preprint revision and have not assumed identical edition numbering. Priority remains open.

**Scope boundary.** The charge depends on $M$ for each row, even if the rows collectively use every mask. The first missing implication for the unrestricted mixture question is a comparable cost bound when the number of distinct strings grows beyond this budget. Neither that question nor any other claim of the pinned directory is decided by this review.
