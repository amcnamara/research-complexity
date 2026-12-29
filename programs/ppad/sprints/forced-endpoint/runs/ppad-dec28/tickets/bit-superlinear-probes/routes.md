# The cost of ordering probes along sampled walks

Consider the following proposed way to get linear cost from the [trajectory construction](../bit-surviving-uses/routing.md) at `70fcb15b8319ca670a2e53c895a9419b2a990be0`. Learn a few exact rows. For the remaining positions, propagate masks along copy walks to that sample, choosing the walks adaptively and sharing work between different starts. Use positive delays with bounded excursions so the same short known prefix suffices at every ordinary start.

**Obstruction.** If this proposal keeps the ordered probes along those walks, its worst-case bit depth is $`\Omega(m\log\log m)`$ even for reaching half the indicated moving positions with constant probability and allowing half the probes along a long walk to be absent. This holds for bounded excursions, including the ordinary walks $`S(SP)^j`$ in that construction. We also give the dependence on the excursion and the scale. The bound concerns ordered access. On the same family the **endpoint itself** has a [linear probe test](clocks.md#a-single-observation-can-test-the-colour) that does not require this access.

## Law and target

Use the [two clocks](clocks.md), initially intact. Recall $`b=k^2`$, $`d=k/4`$ and $`n=bd=\Theta(m)`$. Write $V$ for the active rectangle on levels $`I=\{k/2,\ldots,k\}`$ and columns $`J=\{2,\ldots,b+1\}`$. The $n$ starts $U$ are the active sites in this rectangle on even levels **other than the first**. On the intact path all of them move, their original inputs move, and at each the permitted exchange can change the colour.

Fix the sets of physical labels for each side of each level, respecting the layout. Even give all these sets to the observer. Within each active half in $V$, independently permute its $b$ labels uniformly. Fix all unrelated permutations or sample them independently. This is a fixed law for **all** scales below. The same estimates therefore hold for a mixture over side sets, including the intact part of the printed lower bound. Knowing the side sets gives a shortcut for the endpoint question.

An arrow means moving from an output position to the single input of its indicated row. In the rectangle the two steps are

```math
S:(i,j)\mapsto(i-1,j),\qquad P:(i,j)\mapsto(i+1,j+1).
```

The level displacement equals the time displacement along the copy equations. In particular two paths to the same site cannot supply different delays inside this region. Both steps increase $2j-i$ by one. Thus every walk has distinct sites while inside, and its first $R$ steps advance at most $R$ columns. See [fresh](Packing.lean).

## A relaxed requirement on a probe sequence

The observer can learn up to $t$ adaptive bits, even **arbitrary binary predicates** of the hidden description. All paid preparation counts. Fixing an independent tape gives at most $`2^t`$ different transcripts, however complicated the sets or the calculations. For each transcript permit **any** list of at most $t$ physical labels. For a probe implementation use one label per probe, namely its output position, ignoring which map was read and what was tested. The relaxed list need not even be the list actually probed. There is no extra charge per start or per reuse of an entry.

Take an even integer $R$ and an integer $w$ satisfying

```math
2\le R,\qquad R+1\le b/16,\qquad 1\le w\le R,\qquad w+1\le d/32 .
```

Allow either of the following stopping rules.

* Grant up to $`n/(128wR)`$ exceptional sites in $V$ for free. They can even be chosen with full hindsight.
* Allow an unrestricted number of exceptions specified by the transcript. At each such site inside $V$ the observer must correctly supply one exact outgoing wire, specifying $S$ or $P$ and its physical destination. All listed claims must be true. Names learned by inference or shared information count equally. There is no assumption of a separate $\ell$-probe bill for each one.

A start is covered if some walk from it stays within $w$ levels of its starting level until stopping, and either reaches an exception or leaves $V$ in at most $R$ steps, or takes $R$ steps in $V$ with the following order property. Among the **first** $R$ sites, excluding the last destination, at least $`r=R/2`$ of their physical labels occur as a subsequence of the list in walk order or reverse walk order. On early stopping we impose **no order at all**. The walks, the selected subsequences, their directions and their interleavings need not be specified by the transcript. The observer may use different choices for every successful input, even at the same leaf.

For $`R\to\infty`$, covering at least $n/2$ starts with probability bounded below by any positive constant requires

```math
t=\Omega\!\left(\frac{n}{w}\log_2 R\right).
\qquad (1)
```

For the second rule assume also $`R\log_2 R\le\log_2 b`$. The proof below gives a probability bound uniform in the other parameters. It permits unlimited independent coins. A method that succeeds at this coverage with probability $2/3$ on each input must satisfy (1).

## Packing many walks

Fix a deterministic tree and one leaf list. Keep the **unconditioned** permutation law for now. Let $`t_i`$ be the number of list entries in active blocks within $w$ levels of eligible starting level $i$. This depends on the side sets and the list alone. Each occurrence contributes to at most $`2w+1\le3w`$ such counts, so $`\sum_i t_i\le3wt`$.

If at least $n/2$ starts are covered, discard the following starts.

* Those within $w$ levels of either vertical boundary, including the boundaries. At most $`2(w+1)b\le n/16`$ are lost. Discard also the last $R+1$ columns, at most $n/16$ further starts.
* Those with $`t_i\gt24wt/d`$. These occupy fewer than $d/8$ levels, or none if $t=0$, and cost at most $n/8$ starts.
* Those with an exception anywhere in the box $`[i-w,i+w]\times[j,j+R]`$ of the start $`(i,j)`$. Each exception removes at most $`(2w+1)(R+1)\le6wR`$ starts. Under the first rule this costs less than $n/16$. For the second rule count only marked sites with declared destination in $V$. Every site of any remaining box has both outgoing wires inside $V$ by the extra boundary margins. We treat large sets separately below.

Under the free budget, at least $n/8$ covered starts remain. Every witnessing walk has its first $R$ steps in the indicated box and must have the order property. A box meets the boxes of at most $`(4w+1)(2R+1)\le15wR`$ starts counting itself. Take a maximal disjoint family. Its overlaps cover the remaining starts, so we can choose exactly

```math
h=\left\lceil n/(128wR)\right\rceil
```

pairwise disjoint boxes with such walks. This uses [packing](Packing.lean). No assumption that the original walks were disjoint or had small basins enters the proof.

## Counting within a strip of levels

There are at most $`\binom nh`$ choices of starts. For each chosen start there are at most $`2^R`$ words in the two arrows, $`2^R`$ subsets of $r$ sites and two directions. Choose $r$ ordered list times in its strip, in at most $`\binom{t_i}r`$ ways. These times prescribe the labels of the selected sites. Mismatched levels or duplicate demands for the same label at distinct sites are impossible.

There are $rh$ distinct sites in total, by disjointness and the strictly increasing potential. If $u$ of them are on one level, fixing their labels leaves at most $`(b-u)!`$ permutations there. [oneLevel and candidates](Permutation.lean) check the single-level count and the product and union bound for a finite collection of such prescriptions. For $`0\le u\le b`$,

```math
\frac{(b-u)!}{b!}\le (e/b)^u .
```

Indeed the geometric mean of the largest $u$ factors is at least that of all $b$ factors, and integrating $\log x$ from one to $b$ gives $`b!\ge (b/e)^b`$. The empty restriction has probability one. Multiply over levels. Summing over **all** transcripts for the fixed tape gives the following upper bound on the probability of coverage under the first rule,

```math
2^t\binom nh
\left[
2^{2R+1}\left(\frac{24ewt}{dr}\right)^r
\right]^h
(e/b)^{rh}.
\qquad (2)
```

Here $`\binom zr\le(ez/r)^r`$, including the zero case for $z\lt r$. We never assume the unobserved names remain uniform after an actual sequence of probes. We price the choice among possible lists by $`2^t`$ and bound the event of fitting each fixed list before conditioning on its transcript.

Since $`\binom nh\le(128ewR)^h`$, $w\le R$ and $r=R/2$, (2) is at most

```math
2^t\left(\frac{C_0 wt}{nR}\right)^{rh}
\qquad\text{for an absolute constant } C_0 .
```

In particular, when $`t\le n\log_2 R/(1024w)`$ and $R$ is sufficiently large, the parenthesis is at most $`R^{-1/2}`$. We have $`rh\ge n/(256w)`$. The probability is at most $`2^{-n\log_2 R/(1024w)}`$, uniformly over the fixed tape. Averaging proves (1).

## Paying for exact names only once

For the second rule, fix a leaf and retain one claim at each marked site with declared destination in $V$. The source and destination levels are known from the physical labels. If there are more than $`n/(128wR)`$ such sites, at least $`n/(256wR)`$ claims use one of the two directions. Take the more frequent direction, breaking ties by a fixed convention.

For $S$, expose the active permutations in descending level order. When exposing a level, the sites in the level above making claims about this level already have known logical columns. If there are $u$ such claims, they prescribe labels at $u$ distinct columns in the new level. For $P$, expose the levels in ascending order. The prescribed columns are now the previous columns increased by one. A target falling outside the required half makes the claims impossible. Again the other prescriptions are at distinct columns. In both cases conditional on the **higher or lower levels already exposed**, the fresh permutation is uniform. This uses just one direction, so an equation does not get charged again through its reverse.

Consequently the probability of reaching any leaf with that many **correctly** specified exceptions is at most

```math
2^t(e/b)^{n/(256wR)} .
\qquad (3)
```

If the count is smaller, the packing proof applies exactly as before. For $`R\log_2 R\le\log_2 b`$ and $`t\le n\log_2 R/(1024w)`$, (3) is at most $`2^{-n\log_2 R/(1024w)}`$ for large $b$, using $`\log_2(b/e)\ge(\log_2 b)/2`$. Adding the two bounds gives (1) under the second rule. Even if a method infers exact names long after a walk was chosen, the final transcript pays this information cost.

## Scales and applicability

Take $`R=2\lfloor\sqrt{\ell}/2\rfloor`$, where $`\ell=\lceil\log_2(m+1)\rceil`$. Then $`R\log_2R\le\log_2 b`$ eventually. For fixed $w$, (1) becomes $`\Omega(m\log_2\ell)`$. This blocks a linear bound under either rule, in particular even with $`O(m/\ell)`$ free anchors, for which the first budget is ample. There is no dependence on a lucky choice of just this scale. For any diverging lower scale, the estimates hold simultaneously with probability tending to one against choosing $R,w$ after the probes when the cost is below the displayed threshold for the chosen parameters. Indeed there are at most $bd$ parameter pairs, $`n/w\ge b`$, and the small probability bounds sum to $o(1)$. The exact-name version still requires its scale constraint.

A particular variant pays for $w$ entire layers of $m$ single-bit observations to allow excursions of size $w$. At the chosen $R$ its depth is at least

```math
\Omega\!\left(m\max\{w,(\log_2\ell)/w\}\right)
=\Omega(m\sqrt{\log_2\ell})
```

when $`1\le w\le R`$. Larger $w$ costs at least $mR$ just in these direct probes. The sum bound over choices of $w$ also handles a variable paid width, by splitting at $`\sqrt{\log_2\ell}`$. Charging these layers is specific to that variant. There is no general lower bound of $mw$ for learning a prefix, as the active indicators in this example illustrate.

One can put **both colours** in the law while keeping even the selected moving starts far from the sink. Restrict the tested rectangle to the first $d+1$ levels of $I$, through $3k/4$. Replace $d$ by $d/2$ and $n$ by $n/2$ in the proof. With probability $1/2$ make a uniform digit exchange from the [printed law](clocks.md#printed-and-map-bit-lower-bounds) restricted to links $`i\ge7k/8+1`$, leaving the other half intact. Here use the parity assignment of the active sets throughout. The edit selection uses only levels above the rectangle. Even conditioning on that choice and all permutations outside, every estimate holds. All tested starts and inputs move after trimming $`k/8`$ from the two ends on either branch. On an intact input, an exchange at any of these earlier starts changes the colour in the original family. These earlier exchanges are outside this last restricted law. The same restricted law also gives the printed and map-bit lower bounds with one quarter as many possible edit rows.

## Matching order when each question can inspect the full input

In the relaxed model allowed for the lower bound, (1) has the right order. The upper bound here is for the ordering requirement alone, with the same side sets supplied. It makes essential use of arbitrary binary predicates of the entire description. Work on the intact rectangle or the shortened rectangle unaffected by higher edits.

First, the logical column of each label in the rectangle is determined by the hidden records. At the bottom level each of the $S$ copies in the block names a public position immediately below in its own column. Inductively the same copies on later levels identify their columns by the columns of their arguments. Thus one can legally ask for a bit of the residue of $2j-i$ modulo $R$ in this relaxed model. The predicate may be defined arbitrarily on other inputs.

Let $`v=\min(w,R/2)`$. Group all $2d$ levels strictly above the bottom of the rectangle, from bottom to top in consecutive groups of $v$, possibly shorter at the top. For each group's lowest level $a$ retain levels $a$ and $a-1$. Learn the residues of every physical label on these retained active levels. List their labels in order of nondecreasing residue, breaking ties by physical label. Repeat the list once.

From any start in the group beginning at $a$, take $S$ steps down to level $a$, then alternate $S,P$ on its retained pair. The two phases together stay within $v$ levels of the start. An early exit is allowed. Otherwise fewer than $R/2$ initial steps were used to reach the pair. In the remainder, the residues increase by one modulo $R$. As there are at most $R$ sites to order, the list repeated twice contains their labels in order. The vertices on the pair alone supply at least $R/2$ entries. This works simultaneously for all starts without exceptions.

There are at most $`2b\lceil2d/v\rceil`$ retained labels, and $`v\ge w/2`$. The list length and the number of bits together are $`O((n/w)\log_2R)`$. [Residue.lean](Residue.lean) checks the ordering across a wrap. Reading the entire description to implement these predicates would instead cost $`\Theta(m\ell)`$ printed probes. The existence of a direct map-bit implementation at the matching cost does not follow.

## Relation to the proposed method

The ordinary first-array walks in [the earlier construction](../bit-surviving-uses/routing.md#samples-and-short-walks) take one $S$ step and then alternate $S,P$. Their excursions have size at most two, however long they run. The explicit mask computation for a word visits its rows in reverse walk order. At every stored start in $`H\cup F`$, either a full positive-delay walk is read from there or the successor row is read exactly. Inside the rectangle each initial reading supplies an exact wire. These facts imply the second rule on successful branches which retain these ordinary walks and store exceptions this way. The initial sample fraction, the form of the masks, the list interleaving and whether name queries are pooled are immaterial. Computing the first memberships by a different procedure need not imply the order property.

More explicitly, on the intact family the tested sites survive the earlier choice of face after $`O(\sqrt{\ell})`$ initial rounds by movement. Their rows in the interior remain unary copies. The earlier method defines ordinary walks for every retained site outside its stored set, including those with genuine movement. For the portion of any such walk inside the rectangle, its parallel evaluations include the corresponding sequence of output labels, even if the observer never identifies those labels as a chain. The method pays more than (1). This is a barrier to reducing its cost to linear **while retaining the indicated access**, with no contradiction to its submaximal upper bound.

The bound leaves open procedures that use arbitrary membership tests to compute a combined statistic without an ordered walk, methods with cheap wider excursions, and methods that store many trajectories without learning wires. In particular applying the two masks from [the clock comparison](clocks.md#a-single-observation-can-test-the-colour) can recover all actual trajectories on this family for linear bit cost. A lower bound on ordering the probes therefore cannot be promoted to a bound on arbitrary endpoint trees by assuming they must produce such an order.
