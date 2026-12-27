# Adding transversals to affine layers costs more than half a table

**Candidate for the reuse obligation.** The sharp leading report rate is $`2^{-3/4}=0.5946035575\ldots`$ bits per table site. Half a table permits at most $`1/2+o(1)`$ common success, and this ceiling is attainable to leading order. The [proof](proof.md) gives matching bounds without fixing any supplier partition, list representation or decoder in advance.

For primes $`D\to\infty`$ use $`h=D^3`$ rows over $`\mathbb F_D`$, all lines in directions $`(1,t,0)`$ for nonzero $t$ and $`(0,0,1)`$, and all singletons. One private $h$-bit supplier message encodes an arbitrary length-$h$ word on $h$ letters before demand. The observer sees this message, one arbitrary binary table and the request. The reader gets the fixed-length report including control, the request and its addressed letters. All maps are free. The public coins are independent of each fixed input. Joint success of at least $2/3$ allows $`b=o(D)`$ wrong rows on a batch and none on a singleton. The lower bound works for every such allowance, already on permutations. The construction uses $b=0$ and allows all repetitions.

## What changes when one direction is replaced

The [isolated layers](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-inverse-batches/controls.md#local-geometry) cost $`2^{-3/2}`$. Replacing one of the $D$ directions by the transverse partition preserves batch sizes, degrees and pair uniqueness. The [uniform obstruction](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-inverse-batches/controls.md#a-few-batches-can-obstruct-the-optimum) proved a strict gap above that rate. It gave no decision at half. The replacement multiplies the optimum by $`2^{3/4}`$, even though the transversals comprise only $1/D$ of the batches.

More generally, for prescribed horizontal and transverse successes $`s_H,s_V\in[0,1]`$ of positive sum and singleton target $`\max(s_H,s_V)`$, the answer is

```math
R_*(s_H,s_V)=2^{-1/(s_H+s_V)}.
```

* **Upper bound.** Choose the corresponding fractions of whole layers and whole transversals by public randomness, rounding counts up. A private name specifies one tuple of lists covering every selected occurrence, including overlaps in both counts. Independent random lists give covers simultaneously for every word by a union bound. The observer uses only the relevant list and a [common array of tables](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#finite-transfer). The reader needs no list, header or activity flag.
* **Converse.** Test a single uniform permutation against both kinds of requests. The [same-report argument](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-inverse-batches/proof.md#a-list-for-each-batch) gives active lists and marked misses with $`o(D)`$ auxiliary bits per tested line, including at densities above one half. Retain all transversals and a slowly growing number of the best slopes. One record with the supplier message costs $`h+o(h)`$ bits. At each row multiply the transverse weight by the average horizontal weight. Arithmetic–geometric mean charges both kinds of hits along each compatible permutation.
* **Coordination test.** Offset pairs for distinct slopes are uniform, so horizontal averaging within a layer has vanishing variance even for adversarially coordinated lists. The transverse weight is the same function of the point in every layer. Thus column means of the product matrix are bounded by $`a_i b_i+o(1)`$, with each factor sequence of mean one. The permanent bound uses the **product over letters**. Factoring the slack and bounding the two products separately avoids any assumption of independence between lists. In fact the [aligned example](check.py) on 27 rows admits a $1/2925$ fraction of all permutations. The mean of $`a_i b_i`$ over letters is $19/18$.

For a fixed $`0\lt R\lt1`$ with $`q/h\le R`$, the resulting inequality is $`(P_H+P_V)\log_2(1/R)\le1+o(1)`$. The two probabilities average within their respective families on the same test law. This stronger converse accounts for the rare family at full weight.

## Comparison and priority

[Madiman and Tetali, v2, Proposition I](https://arxiv.org/pdf/0901.0044v2#page=1) give the degree form of the entropy cover bound. Applying it to the two regular families separately and mixing the resulting inequalities gives a convex combination of their list savings. In the permutation test one must also account for the difference between the entropy of a permutation and the sum of its individual entropies. Equations (4)–(10) of the proof account for both charges by counting weighted permutations directly.

[Wullschleger, v2, Corollary 2](https://arxiv.org/pdf/1012.2291v2#page=3) bounds exact recovery on a random subset of positions after encoding. Here the request reaches the observer before it reports. The prior private message can concentrate the distribution of addressed positions, and the reader observes the whole addressed tuple. A direct substitution of the table length and batch size would miss those resources.

The permanent estimate is established machinery. [Radhakrishnan, 1997, pp. 161–164](https://doi.org/10.1006/jcta.1996.2727) gives the entropy proof of the binary inequality. [Barvinok, v2, section 5.2, (5.2.3)](https://arxiv.org/pdf/math/0511596v2#page=16) attributes a weighted extension to A. Samorodnitsky. It already gives the scale of (8). For a nonzero column of sum $`S_i`$ and cap $C$, pad within the cap to sum $`Ct_i`$ for $`t_i=\lceil S_i/C\rceil\le h`$. Transpose and normalize to rows of sum one with entries at most $`1/t_i`$. Undoing normalization bounds the original permanent by $`\prod_i C(t_i!)^{1/t_i}`$. The same factorial estimate then costs $`O(C(1+\ln h)/h)`$ per column in the normalized bound. A zero column makes the permanent zero. The proof here uses independent binary rounding for explicit constants. [The Nguyen, v1, Theorem 1.5, 24 December 2026](https://arxiv.org/pdf/2612.40351v1#page=3) gives another row-stochastic bound using maximum entries and an entropy product. This recent preprint is unnecessary for the argument.

The candidate contribution is the joint permutation count using affine averaging and two separately normalized factors, and its matching communication law. **Priority is open.** Searches covered the shared program and historical indexes, related vocabulary in the academic graph, references and citations under available preprint and journal identifiers, and primary texts online. The local arXiv metadata ran through 25 December 2026, with the July 2026 Crossref mapping and the 10 November 2026 S2AG computer science snapshot. The latter restricts endpoints and has citing years from 2020 and abstract coverage from 2018. Historical semantic coverage was stale, some edge lists were empty, and correspondence with final editions was incomplete. The Finner DOI matched locally but lacked citation edges. A broad title and text search for that reference hit a temporary storage limit, so I checked the triangle form in the linked lecture notes and derived it directly below. No priority inference follows from a missing match.

## Why testing only two horizontal slopes cannot settle half

Keep any two distinct horizontal slopes, the transverse direction and all singletons, at the common target $2/3$. **This restriction has optimum $1/2$.** The three vectors form a basis. On the public tape choose two of them uniformly without replacement. Their span partitions the rows into $D$ parallel affine planes of size $`D^2`$. Use one list per plane, all planes active. In the [covering calculation](proof.md#achievability) this gives $n=h$, hence $`q/h\to1/2`$. Every singleton is served, and every line is served whenever its direction was chosen.

For the converse use the [short records](proof.md#extract-lists-with-a-short-record) for all three directions. There are $`3D^2`$ lines, so the description including the supplier message costs $`h+o(h)`$ bits. At each row use the square root of the product of all three corrected weights in place of (4). If the three active fractions are $`f_1,f_2,f_3`$, the product along a compatible permutation is at least

```math
d^{-h(f_1+f_2+f_3-3k/D)/2}.
```

For each letter $i$ the uncorrected weights in basis coordinates are functions $`A(y,z),B(x,z),C(x,y)`$ of two independent coordinates apiece. Write their means as $`a_i,b_i,c_i`$. Use the triangle case of [Finner's inequality](https://doi.org/10.1214/aop/1176989534), also given in [Zhao, Theorem 5.3.5](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=197). In detail, Cauchy–Schwarz first in $z$ and then in the pair $`(x,y)`$ gives

```math
\mathbb E\sqrt{ABC}
\le\mathbb E_{x,y}\sqrt{C(x,y)\,\mathbb E_z A(y,z)\,\mathbb E_z B(x,z)}
\le\sqrt{a_i b_i c_i}.
```

With cap $`d^{-3/2}`$, the corrections and the [permanent estimate](proof.md#a-permanent-bound) add at most $`\eta=d^{-3/2}(3k/D+2(1+\ln h)/h)=o(1)`$ per column. Bound each resulting factor by

```math
\sqrt{a_i b_i c_i}+\eta
\le(\sqrt{a_i}+\eta^{1/3})(\sqrt{b_i}+\eta^{1/3})(\sqrt{c_i}+\eta^{1/3}).
```

Each square-root sequence has mean at most one by concavity. Thus the permanent divided by $`h!`$ is at most $`(1+\eta^{1/3})^{3h}`$. The [entropy calculation](proof.md#pay-for-the-record-once) now charges half the sum of expected active fractions, at least $`1-o(1)`$. It forces $`\log_2(1/R)\le1+o(1)`$, proving the lower bound.

The full theorem works for **any growing number** of nonzero horizontal slopes. One need only take the slowly growing sample size $m$ no larger than the number available. The control explains why a test using just three independent directions loses the distinction at half.

## Verification and decision

From this directory run `python3 -B check.py` and `sh replay.sh`.

* [Exact checks](check.py) cover all 512 binary and 19,683 ternary matrices of order three for the rounding step, distinct nonzero slope pairs for primes from 3 through 19, and all 32,768 binary choices of two line functions and a transverse function on a plane of order three. There are also 75 seeded records on 27 rows with aligned padding and planted permutations, testing corrections and simultaneous charges across 2,025 columns.
* The finite protocol at $D=3$ uses disjoint excluded pairs, one private name of $27$ bits and an even-parity table extension with $26$ report bits. Four words including repeated letters and a permutation, three tables, all 54 requests and all 252 public selections give 163,296 cases. On the all-ones table the success fractions are exactly $2/3$ per batch and $8/9$ per singleton. These cases check implementation and control costs. The asymptotic rate follows from the proof.
* [Transverse.lean](Transverse.lean) checks offset invertibility, cross sums, the centered energy and mixing bounds in (7), the product charge in (5) raised to the slope count with hit sets supplied, and the separate product estimate in (9). [Weighted.lean](Weighted.lean) checks the extension of the binary affine majorant to bounded nonnegative matrices by finite product weights. Its `weighted_bound` takes the binary majorant **as a hypothesis**. Use $`A=h!/h^h`$ and $`t=2(1+\ln h)`$ for (8).
* [Replay](replay.sh) used Lean 4.19.0, sibling Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust level zero and warnings as errors. Nine `#print axioms` checks used only `propext`, `Classical.choice` and `Quot.sound`. Formal coverage leaves the covers and list extraction, binary entropy and factorial bounds, incidence and correction counts, entropy accounting, limiting argument and three-direction control to the written proof.

**Decision.** Return the sharp candidate for independent review. All evidence here comes from the same investigation. The result concerns a single late request with joint accuracy on its rows. It makes no claim about unrestricted schedules or complexity classes. A distinct next test would keep exactly three horizontal slopes and the transversals. Any two of those slopes already force half, while the column variance estimate has a constant error with three. Whether the fourth direction forces a strict increase would distinguish finite directional constraints from the averaging mechanism here.
