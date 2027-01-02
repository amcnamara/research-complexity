# What a selector must pay after refining rows

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Fix the [independent copies](twins.md) at `9ccd8d4c2640cc24fa8310055422ac755ff03c4e`. On the all-zero transcript suppose fewer than $s$ labels are individualized, with the selector allowed to see all incident multiset updates and even the entire touched parts as there. A method which now uses shared sets of word moments has the following tradeoff. The selector may still see **all the ordered bits** for choosing which of its precomputed certificates to use, and for the final test itself.

## One model with two kinds of adaptivity

Based on the transcript, supply a finite menu of lists of lifted sets. Each component is a linear or real positive semidefinite lift with affine projection to first and distinct second word moments. Allow equations, arbitrary real coefficients, unbounded fibers and any choice of auxiliary coordinates. For component $j$ count $`p_j`$ scalar inequalities or total matrix order including scalar blocks, and put $`Q=\sum_j(1+p_j)`$ across the menu. Empty components can be discarded. Count each distinct component with its projection only once, even across many overlapping lists.

Take an untouched input and fix the other inputs to zero. Require the following two properties only.

1. Each list covers the evaluations of the tested violations of **one** forbidden image specified below. Different lists may use unrelated extensions of each word. This requirement is automatic for a relaxation built from inequalities valid on actual words. It also applies to one common list retained by transcript-based implications from the forbidden side.
2. For each of the specified genuine images there is a list on **all** of whose feasible points the loss of that image is at least $`-2r(r-1)\epsilon`$, in unnormalized units, where $`\epsilon=2^{-12}`$. The chosen list can depend arbitrarily on the ordered input. A proof in which the negative slice with unnormalized gap one is empty gives this inequality for large $r$.

Then for sufficiently large $r$,

```math
       Q\ge\left(\frac{3}{2+\exp(-1/(8(1+\epsilon)))}\right)^r
       \quad\text{for linear lifts},\qquad
       Q\ge\exp\!\left(\Omega((\log r)^{3/2})\right)
       \quad\text{for real PSD lifts}.
```

With $s$ polynomial in $r$, the first rate is exponential in a positive power of the larger number of labels, and the second is superpolynomial in that number. These costs apply to the explicit shared components. A circuit generating many different components from the ordered bits without listing them is outside this price. So is the general registered separator, which need never expose a set of word moments.

## One forbidden image and the whole subset table

In the smaller input use $r$ data labels, a further $r$ pads and two other labels $`a,b`$. For every $X$ contained in the data labels take the designated larger word with just those data bits on, both controls off, in the first bank of the untouched part. All other banks and fillers are off. The old array with $`Y_{ab}=-1`$ and all other entries zero makes **every** tested word a violation on the larger grid. Its larger unnormalized loss there is exactly $`-4`$ by [the exchange formula](twins.md#encoding-by-exchanges). Every new pair entry is positive.

For every subset $I$ of the data labels take the old genuine input with a single clique on $I$ completed to size $r$ by the first $`r-|I|`$ pads. On evaluation $X$ the unnormalized loss in the larger input is exactly $`2r(r-1)g(|I\cap X|)`$, with $`g(j)=(j-1)(j-2)/2`$. All these larger images, and the forbidden image, have the **same transcript** as the all-zero one by [the hidden part argument](twins.md#signs-encodings-and-observing-the-rows). The loss direction does not need to be a function of the transcript.

For each component $j$ separately take all rows $I$ on which it satisfies the required lower bound and all $X$ for which it contains the evaluation. Call these families $`\mathcal A_j,\mathcal B_j`$. Their rectangles cover the entire subset table by the two hypotheses. In fact the proof needs only a cover of the **disjoint** entries. It allows the component to depend on both $I$ and $X$, provided validity holds on that entire component for that row.

On the rectangle take the affine loss divided by $`2r(r-1)`$ and add $`\epsilon`$. This function is nonnegative on the component for each retained row. Choose a single feasible preimage per covered word within that component. Evaluation gives
$`g(|I\cap X|)+\epsilon`$. For a linear lift, nonnegative rank there is at most $`p_j+1`$ by the nonnegative combination of inequality slacks and a constant for any valid affine function. For PSD lifts the analogous real positive semidefinite rank is at most $`p_j+1`$ by [the face restriction and factorization argument](../cc-moment/resets.md#paying-for-exact-numerical-columns) at `09b0a4227a2bfc475a302c1f45e366632a769972`. In particular there is no requirement of a strictly feasible point before restriction to the minimal face. Equality penalties are free.

The rectangles can overlap. Adding their restricted factorizations could multiply entries by variable multiplicities, destroying the required values. The next lemma lets us charge the rectangles individually.

## Extracting a full intersection table from one rectangle

For two arbitrary families $`\mathcal A,\mathcal B\subseteq 2^{[n]}`$ let $D$ count their disjoint ordered pairs. Say $m$ **fits** if there are maps $`a:2^{[m]}\to\mathcal A`$ and $`b:2^{[m]}\to\mathcal B`$ such that

```math
                       |a(U)\cap b(V)|=|U\cap V|
                       \quad\text{for all }U,V.                       \qquad (1)
```

For $`q\gt0`$ and $`M\ge0`$, suppose $`1\le Mq^m`$ for every $m$ that fits. Then

```math
                          D\le M(2+q)^n .                              \qquad (2)
```

In particular if the maximum fitting $m$ is $h$, one can take $`M=q^{-h}`$ for $`0\lt q\le1`$. A sharper counting form is $`D\le\sum_{j=0}^h\binom nj2^{n-j}`$.

**Proof.** Take the zero and one sections $`A_0,A_1,B_0,B_1`$ at the first coordinate, viewing them on $`n-1`$ coordinates. Form the three rectangles

```math
      (A_0\cup A_1,B_0),\qquad
      (A_0,B_0\cup B_1),\qquad
      (A_0\cap A_1,B_0\cap B_1).                                      \qquad (3)
```

Their disjoint counts sum to at least $D$. The excess is exactly the disjoint count of $`(A_0\setminus A_1,B_0\setminus B_1)`$, by expanding the two unions. For a table fitting the first rectangle, extend each row by its own available bit and each column by zero. The reverse works for the second. For the third, a fitting table gains **one full coordinate**, since either bit can be prepended on either side independently. The maps for the two sides remain separate.

Induct starting at $`n=0`$, where a nonzero count is one and zero fits. The first two children use the same $M$. The third uses $`Mq`$ since every fitting size there increases by one on return. Adding the bounds gives (2). For the sharper count, the recursion has two children retaining $h$ and one with bound $`h-1`$. A negative bound forces count zero. Pascal's identity proves the assertion. This also explains why only disjoint entries have to be covered to apply (2), while values of the lifted functions on the other entries of each rectangle still matter.

## Charging physically distinct components

On a fitting table of size parameter $m$, we have exactly $`g(|U\cap V|)+\epsilon`$. In particular the disjoint and one-hit entries are $`1+\epsilon`$ and $`\epsilon`$.

For linear lifts the [independent entropy argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md#from-supports-to-products) at `676dbacef24cfc41c31edfe48084f5c79a2e8301` gives
$`\ln(p_j+1)\ge m/(8(1+\epsilon))`$. Use its product step after dividing by $`1+\epsilon`$ with $`\rho=1+\epsilon`$. The empty row already has the required disjoint entries, so no extra factor is needed after the allowance for the affine constant. Apply (2) with $`M=p_j+1`$ and $`q=\exp(-1/(8(1+\epsilon)))`$. Summing over distinct components gives $`3^r\le Q(2+q)^r`$, as claimed.

For PSD lifts, if no component fits $`m\ge r/10`$, (2) with $`q=1/2`$ and $`M=2^{r/10}`$ gives at most $`(2^{1/10}\cdot 5/2)^r`$ disjoint entries per component. This forces exponentially many components. Otherwise restrict a fitting table of parameter $`m\ge r/10`$ to rows of size $`\lfloor(\log_2 m)/4\rfloor`$, retaining all its columns. The [quantitative rank estimate](../cc-moment/directions.md#the-quantitative-rank-estimate) at `84b750d2db22e1ac3d86f3b58d221fa26fab8e05` applies directly with every row retained, ambient size $m$ and shift $`2^{-12}`$. This gives $`p_j+1\ge\exp(\Omega((\log m)^{3/2}))`$. The input is [Lee, Raghavendra and Steurer, v1, Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17) with the signed layer witness in that earlier estimate. This rate permits quasipolynomial PSD order.

The price is for a menu of **distinct represented sets**, with one count for each set and the order of its lift. It is not a lower bound on the number of branches of a shared circuit. The same estimates hold if one lift with its whole output set satisfies all required inequalities. They give no license to sum the sizes of exponentially many sections of one smaller lift. A test that adapts an unrestricted feasible set to the ordered entries can evade the hypotheses.

## Verification and comparison

[Intersection.lean](Intersection.lean) proves (2), including the count inequality and the separate row and column maps. `pairs` lists the three disjoint choices at each coordinate recursively. `Fits` states (1). `bound` uses the hypothesis on every fitting dimension. The two axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Use [the replay command](histogram.md#verification-and-sources) with `Intersection.lean`. The conversion to geometric costs and the sharper binomial variant are hand arguments.

Run `python3 -B cost.py` here. The [finite check](cost.py) exhausts all 65,536 rectangles on three coordinates, builds and checks both maps, tests the sharper binomial bound and three weights, and verifies 21,824 exact subset entries from the signed exchange formula. It does not test the asymptotic rank estimates.

Compare [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543#page=3) and the [journal edition](https://doi.org/10.1007/s00454-014-9655-9). Their disjoint-pair count excludes a singleton cross intersection. Keeping the joint child in (3) explicitly extracts tables of larger dimension for rectangles where such intersections are possible. I checked the primary preprint argument, searched the shared index for disjoint rectangles and shattering, and consulted limited preprint and journal citation and reference listings in the [earlier snapshot](histogram.md#verification-and-sources), with a dated OpenAlex record on 30 December 2026. The local historical shard was stale. The general shattering literature and all citing papers have not been exhausted. Priority for this form and its application is open.
