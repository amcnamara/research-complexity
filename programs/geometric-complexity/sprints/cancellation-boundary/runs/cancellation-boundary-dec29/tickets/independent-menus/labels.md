# How often can an adaptive subspace contain the hidden labels?

**Candidate probability estimate.** A procedure observes a vector by sequential linear measurements. In a specified block of coordinates, most rows are noisy, with a possible signal at one uniformly chosen label in each row. The procedure outputs a short list of subspaces. We bound the probability that one space nearly contains the whole label vector, even though neither the label vector nor its coordinates have to be returned.

The proof erases subsets of signals. For coordinates that get substantial measurement weight, erase only up to the time the coordinate is selected for that weight. The comparison experiment can put back each signal at that time. This makes it possible to count the positions of the selections in a list, even with different query paths on different inputs.

## Experiment

There are $n$ rows with $M$ coordinates each, and ambient dimension at most $`d\ge nM`$. Independently, a row of $`\theta`$ is zero with probability $1/2$, or a uniformly random unit vector with probability $1/2$. Write $S$ for the support and extend by zero outside the block. Observe

```math
X=\mu\theta+Z,\qquad Z\sim N(0,I),\qquad \mu\ge1 .
```

The Gaussian is independent of the labels. A known mean can be added outside the block. Independent side information may be fixed throughout. The procedure asks at most $d$ orthonormal scalar questions, each chosen by a Borel function of past answers, with Borel stopping and output. Extend after stopping with zero rows, using dummy independent standard Gaussian replies there that are ignored. Write $`v_j`$ for a question and $`Y_j`$ for the answer after removing known bias. Conditional on $`\theta`$,

```math
G_j=Y_j-\mu\langle v_j,\theta\rangle
```

are independent standard normals. Indeed on each fixed history the component of $Z$ orthogonal to all past questions is still standard Gaussian on that complement. Resolve one new unit axis there and induct. This can equally be derived by the orthogonal slicing in [the earlier separate test](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/separate.md#adaptive-slicing).

The block trace is $`F=\sum_j\sum_{e\text{ in block}}v_{j,e}^2`$. At the end the procedure specifies at most $P$ block subspaces of dimension at most $u$ each. This restriction need only hold on the event $`F\le T`$. Let $`\mathcal C`$ be the event that

* $`|S|=n/2`$ for even $n$,
* $`F\le T`$, and
* $`\theta`$ in the block is within one-norm distance $1/8$ of some listed space.

All choices of spaces depend only on the answers and known data. In particular the procedure does not see $S$.

Put

```math
\alpha=\mu^{-2},\qquad B=(1+\lceil\log_2 d\rceil)^2,\space
\qquad s=\lfloor n\alpha/(128B)\rfloor,\qquad l=\lfloor n\alpha/128\rfloor .
```

For $`s\ge1`$ the estimate is

```math
\Pr(\mathcal C)\le\space
\exp(-n\alpha/B)\space
+2\left(\frac{8e^{11}T}{\alpha nM}\right)^s\space
+2P\left(\frac{8e^{11}(1+u/l)}{M}\right)^l .\space
\qquad (1)
```

In particular for $`T=e^{-40}\alpha nM`$, $`u\le 2(T+2)`$, growing $M$, and $`s\to\infty`$, both bases are eventually below $1/2$. No part of (1) counts all the possible paths of a procedure.

## Stopping the columns

For every block coordinate, issue a tag **before** the first question for which its cumulative sum of squared coefficients, including that question, would exceed $`\alpha`$. Order simultaneous tags by coordinate. The question is chosen before the answer, so its tags are predictable. The total number of tags on $`F\le T`$ is at most $`K=\lfloor T/\alpha\rfloor`$. A tag here marks only that the procedure will spend measurement weight. It need not identify a signal.

On the true support columns form the matrix $A$ with entries $`A_{je}=v_{j,e}`$ while $e$ is still untagged at the end of issuing the tags for step $j$, and zero thereafter. Each column $`a_e`$ has squared norm at most $`\alpha`$. Conditional on the truth, each row of $A$ is predictable. Pathwise,

```math
\mathrm{tr}(A^\top A)\le n\alpha,\qquad\space
\|A\|_{\mathrm{op}}^2\le B. \qquad (2)
```

For the latter, pad the question rows to the next power of two by zeros. Each column retains an initial interval, partitioned into dyadic intervals with at most one of each length. At any one length the resulting rectangular pieces have disjoint row sets for distinct intervals and disjoint column sets. Each rectangle is a restriction of an operator of norm at most one. Their sum at that length has norm at most one by orthogonality. Sum over the lengths.

The following noise estimate is important because the selected columns and the fitted noise are dependent. For each fixed test vector $w$, sequential Gaussian integration gives

```math
\mathbb E\exp\left(\langle Aw,G\rangle-\|Aw\|^2/2\right)=1 .
```

Here and below the expectation can condition on the truth. Integrate in $w$ against $N(0,I/B)$. Completing the square with $`N=A^\top G`$ gives

```math
1=\mathbb E\left[\space
\frac{\exp(\tfrac12 N^\top(BI+A^\top A)^{-1}N)}\space
{\sqrt{\det(I+A^\top A/B)}}\right]\space
\ge\mathbb E\exp\left(\frac{\|N\|^2}{4B}-\frac{n\alpha}{2B}\right)
```

by (2) and $`\log(1+x)\le x`$ for $`x\ge0`$. Thus except on probability at most $`\exp(-n\alpha/B)`$ we have $`\|N\|^2\le8n\alpha`$. On this event at most $n/8$ signals have $`|N_e|\gt8\sqrt\alpha`$.

If $`\mathcal C`$ occurs, at least $n/4$ signals are tagged or at least $n/4$ are never tagged. In the applicable case there is a set of $`q\ge n/8`$ signals of that kind with $`|N_e|\le8\sqrt\alpha`$.

## Many simultaneous erasures cost little

In the tagged case take a uniform $s$-subset $J$ of these $q$ signals. In the untagged case take an $l$-subset. Write $p$ for the chosen size and $B'$ for $B$ or $1$ respectively. In the latter case the entire untagged submatrix is a restriction of the original orthonormal system. Expanding pairwise inner products gives

```math
\mathbb E_J\left\|\sum_{e\in J}a_e\right\|^2\space
\le p\alpha+\frac{p(p-1)}{q(q-1)}\space
\left\|\sum_{e\ \mathrm{eligible}}a_e\right\|^2\space
\le p\alpha+p^2B'/q\le2p\alpha .
```

Consequently at least $`\binom qp/2`$ subsets have squared norm at most $`4p\alpha`$. For each such subset the log likelihood cost of erasing the signals while their columns are retained is bounded by

```math
\mu\sum_{e\in J}N_e+\frac{\mu^2}{2}\left\|\sum_{e\in J}a_e\right\|^2\space
\le10p . \qquad (3)
```

To specify the sign and timing, on a given transcript let the comparison law have conditional mean at step $j$ equal to the true mean minus $`\mu\sum_{e\in J} A_{je}`$. The conditional variance remains one. The true density divided by that density has log exactly the left side of (3), by multiplying the normal likelihoods at the same history. We now specify the comparison laws without giving them the erased labels.

## Counting the tagged case

For a successful path and one of its cheap subsets, remove those $s$ signals from the truth, leaving $`\theta'`$. Record the increasing list of the $s$ **tag positions** in the ordered list of all block tags. There are at most $`\binom Ks`$ choices. Given $`\theta'`$ and these positions, generate a comparison history with mean initially given by $`\theta'`$. At each question inspect its newly issued tags. At each recorded position insert a unit at the coordinate just tagged, **starting with the current answer**. This is a well-defined predictable experiment. One may allow insertions even on occupied rows on unused histories. No insertion is made for an unreached position.

For fixed $`\theta'`$ and position list, a history recovers at most one original pair of truth and erased set. Indeed the positions name the coordinates on that history. On a recovered history the mean difference is exactly the sum of the erased, still untagged contributions in (3). Thus we can integrate the original successful pairs against this single comparison density, paying at most $`e^{10s}`$. The recovered truth's prior is $`M^{-s}`$ times the prior of $`\theta'`$, because a specified unit replaces a null in each of $s$ rows. Integrating and summing over the position lists and remaining truths gives an upper bound $`\binom Ks e^{10s}M^{-s}`$ on the expected number of these cheap subsets counted on successful paths.

Divide by $`\binom{\lceil n/8\rceil}s/2`$. The inequalities $`\binom ap\le(ea/p)^p`$ and $`\binom ap\ge(a/p)^p`$ for $`a\ge p`$ give the second term of (1). If $`K\lt s`$ this case is empty. Counting tag positions uses the order within each question, so the argument also handles a single question issuing many tags or a procedure choosing questions using arbitrary real answers.

## Counting the untagged case

Record only the $l$ erased row indices and remove the corresponding signals from the truth. For each fixed remaining truth $`\theta'`$ use its actual transcript density without insertions. On a compatible history none of the erased columns was tagged, so (3) applies to this density.

Given the history, original labels at those $l$ rows form a one-hot word within one-norm distance $1/8$ of the restriction of a listed subspace. Each space accounts for at most $`(1+u/l)^l`$ such words. To see this, choose maximum absolute determinant coordinate rows of any basis matrix for the restricted space. Their number is at most $u$. Every coordinate of a vector in the space is a combination of its chosen coordinates with coefficients of magnitude at most one, by replacing a determinant row. Reconstruct from the corresponding entries of a nearby word. Each answer differs from the ideal entry by at most $`1/8+1/8=1/4`$, so thresholding at $1/2$ recovers the whole word. With $`a_i`$ chosen entries in row $i$ at most $`1+a_i`$ binary records are possible there. Use the arithmetic-geometric mean inequality on the product. The zero-dimensional case also satisfies the bound.

Thus for fixed erased rows and $`\theta'`$ the density comparison counts at most $`P(1+u/l)^l`$ compatible originals per history. Multiplying by the prior ratio, summing and dividing by the required number of cheap subsets gives at most

```math
2\frac{\binom nl}{\binom{\lceil n/8\rceil}l}\,\space
e^{10l}M^{-l}P(1+u/l)^l .
```

This proves the last term and completes (1). The two subset sizes serve different purposes. Stopping the columns can cost a squared logarithm in operator norm. The larger subset of untagged columns avoids that loss when reconstructing the labels.

The label record is adapted from the [fixed-subspace reconstruction](https://github.com/amcnamara/research-complexity/blob/4bc32cf8c0b5d810124551e1cc5fb8d918aaeed6/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/menus-error.md#recovering-symbols-and-transferring-the-two-counts). Gaussian mixing follows the approach in [Abbasi-Yadkori, Pál and Szepesvári, Theorem 3](https://arxiv.org/pdf/1102.2670). The subset erasures and replay cost are the proposed steps for this experiment.

## Checks and limitations

[Replay.lean](Replay.lean) verifies the signal reconstruction identity, the difference of the two conditional means when a tagged signal returns on the current question, and the simultaneous likelihood estimate (3) from its noise and energy hypotheses. In the file the coefficients incorporate the amplitude. The squared-residual difference is twice the log likelihood ratio. The three declarations print only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The Gaussian conditioning, predictable matrix argument, averaging, integration and label count remain hand proofs.

[The finite checks](labels.py) use a small adaptively reordered orthogonal system and exact rational likelihood differences. They cover 3267 replays. Delaying reinsertion by one answer gives 1728 failures. The checks include 81 simultaneous-tag and 81 nonzero mixed-term examples, 16384 sample-mean identities, 950 menu evaluations and nine asymptotic parameter checks. The chosen finite replay thresholds test the stopping mechanism separately from the size assumptions of (1).

Run from the repository root with the checkout's adjacent Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/independent-menus
python3 -B "$d/labels.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "../$d/Replay.lean"
)
```
