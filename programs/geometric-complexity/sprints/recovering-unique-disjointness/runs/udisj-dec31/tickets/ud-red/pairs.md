# A signed permutahedron hides the coordinate tests

**RED · [slack](../../../../../../OBLIGATIONS.md) · author argument.** [Brief](../../../../SPRINT.md) · Entry revision `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`.

One addition of cost $`O(D\log D)`$ makes the best common translation require exponentially many groups, even for logarithmic restrictions picked last. For each such coordinate system, **one outer lift of the same order matches all the tested supports on the true sum**, including arbitrary unequal pair penalties. One lifted column per distinct sum covers every translation, including ties and losses. A different exposure using pairs of equal bits makes the true sum exponentially expensive. Thus the example rules out a numerical argument confined to these rows. It does not give an inexpensive positive lift of the true sum.

## Choices and costs

In $`C_n`$ retain $k$ distinct free bits, permute or complement any of them and fix every other bit arbitrarily. Write $P$ for the resulting face, $y$ for its logical bits and $`c_B`$ for its $`2^k`$ words. Retain all of them. One can expose any face containing $P$ first and take the corresponding face $H$ of the addition, including no exposure. A common linear projection is allowed by pulling prices back. For the full table below the first term is $P$. If a larger first face is kept, the statement covers its columns from $P$ at prices with the same support on $P$ as on the larger face.

Let $E$ be the $`N=\binom n2`$ physical pairs. Let $Q$ be zero on singles, with its pair entries ranging over the convex hull of all signed permutations of
$`3,7,\ldots,4N-1`$. The designer fixes it before all choices. For $`n\ge2`$ its cost is $`\Theta(D\log D)`$ by sorting and by counting $`2^N N!`$ vertices. Each projected vertex exposes a distinct face of any lift, and a system of $a$ inequalities has at most $`2^a`$ faces, even with equations and unbounded fibers. Write $`u_e=|w_e|`$. Rearrangement gives

```math
 h_Q(w)=3\sum_e u_e+4\sum_{e\lt f}\max(u_e,u_f)
       =\Phi(u\sqcup u),\qquad
 \Phi(v)=\sum_i v_i+\sum_{i\lt j}\max(v_i,v_j).
 \qquad (1)
```

The first expression realizes $Q$ as independent intervals and four-vertex diamonds on pairs of coordinates. They explain the obstruction. Sorting avoids paying for all diamonds separately.

At a primary price constant on $P$, every internal pair coefficient vanishes by the four-corner difference on its two free bits. Thus the zero block $Z$ of the primary pair prices includes all internal pairs. In $H$ this block retains the entire signed permutahedron with the first $`|Z|`$ levels. The other blocks have fixed signs and consecutive levels permutable within equal absolute prices. These choices are independent. The same assertion holds for successive common exposures retaining $P$, by lifting prices and using small positive successive perturbations on the finite vertex sets. In particular any diamond on two internal pairs survives. On projecting just to the free logical coordinates the result is the smaller signed permutahedron plus an axis box on its pairs, since deleting unused entries raises all retained levels by the same amount in the support function.

## Which rows are permitted

Fix the coordinate choices within a group. On $P$ every linear price is a quadratic
$`c+\sum_i s_i y_i-\sum_{i\lt j}d_{ij}y_i y_j`$.
For row $`\varnothing\ne A\subseteq[k]`$ and positive scale $`\lambda`$, the two levels in the brief and true support force

```math
 s_i=\lambda\,{\bf1}_{i\in A},\qquad
 d_{ij}=0\quad(ij\notin S_A),\qquad
 d_{ij}\ge\lambda\quad(ij\in S_A),\qquad S_A=\binom A2 .
 \qquad (2)
```

Indeed the empty and singleton words give the constant and singles. Two-bit words outside the internal clique still have intersection zero or one. Inside, the score cannot exceed $`c+\lambda`$. Conversely (2) suffices on the whole face since $`t-\binom t2\le1`$ for every nonnegative integer $t$ and a singleton in $A$ attains equality. Internal physical pair magnitudes are exactly $`d_{ij}`$, regardless of invisible prices on pins and crossings. Prices on a larger body still need the whole-body support condition.

## Sharp loss before tightening

For one point $`q\in H`$ let $`\eta_A=(h_H(w_A)-w_A\cdot q)/\lambda_A`$. For any two rows in one group,

```math
 \eta_A+\eta_{A'}\ \ge
 4\,|S_A\setminus S_{A'}|\,|S_{A'}\setminus S_A| .
 \qquad (3)
```

Decompose the point once using (1). On a diamond between one pair in each difference, write its chosen point as $`4(z_e,z_f)`$ with $`|z_e|+|z_f|\le1`$. The normalized losses are at least $`4(1-|z_e|)`$ and $`4(1-|z_f|)`$ by (2). Sum over distinct diamonds. All other components have nonnegative loss. The argument also works on any image by choosing one preimage, and with any further addition by decomposing that point too.

Take $`k\ge4`$ and $`r=\lfloor k/2\rfloor`$. Two distinct $r$-sets have at least $`r-1`$ edges in each difference. Therefore for

```math
 0\le \rho-1\lt 2(r-1)^2,\qquad
 \max_{A\text{ in group}}\eta_A\le\rho-1,
 \quad\text{one needs}\quad L\ge\binom kr .
 \qquad (4)
```

This allows new coordinates, projections, scales, prices, primary faces and translations per group. Each group must retain its common coordinate columns. Even allowing one translation per **column** with a uniform bound on all its row losses cannot improve (4), by applying it just on that column. No lift or dual choice changes (3).

The count is sharp for this $Q$ when the experimenter chooses rows. Partition the Boolean lattice into symmetric inclusion chains. Inductively a chain from size $i$ to $k-i$ gives one chain extended by the new bit on its last set and one copy with the new bit on all except the last set, omitting an empty copy. Start with the singleton lattice. Each chain hits level $r$ once. Drop the empty row. On one fixed ordinary cube use the usual unit singles and $-2$ internal pairs and no outside prices. Give the largest magnitudes with negative signs to edges in order of first appearance in the nested cliques. One point optimizes every row in the chain, including singletons. This also works after a fixing by singles alone. Thus the obstruction persists for every useful logarithmic grouping **before** any positive lift is tightened.

## A single small outer lift for all these rows

Fix the coordinates and $H$ above. There is a bounded polytope $K$ such that

```math
 P+H\subseteq K,\qquad
 h_K(w)=h_{P+H}(w)\ \text{on every row (2)},\qquad
 \mathrm{xc}(K)=O(D\log D).
 \qquad (5)
```

This includes all assignments to unused prices compatible with (2). In particular it includes the whole canonical family on $`C_n`$ in one lift. On the projected $k$-bit cube alone the cost drops to $`O(k^2\log(2k))`$ using the smaller signed permutahedron and box. If the first face is larger than $P$, (5) does not claim to contain its extra points.

**Construction.** Exhibit a homogeneous linear system on prices and proposed upper bounds with $`O(D\log D)`$ inequalities. Every feasible bound is valid on $`P+H`$, and every test admits the exact bound. Intersect the induced halfspaces in the output. By homogeneous Farkas, membership means that the coefficient vector of the bound minus the evaluation is a nonnegative combination of the system inequalities modulo equations. This is a lift with one inequality per multiplier. Add a sufficiently large coordinate box at cost $2D$. We can intersect the outputs for several such systems, paying their sum. All choices are real and deterministic.

Use $k\ge2$ first. For a base price keep $`d_{ij}\ge0`$. On $Z$ take $`u_e=d_{ij}`$ on internal pairs, and $`u_e\ge\pm w_e`$ otherwise. Start with two copies of every $`u_e`$. Use comparators with conserved sum and the high output at least each input. Require the outputs of each sorting network to be nonincreasing. The following are successive operations on the **same** wires.

1. Put one internal copy at each endpoint. Run a maximum tournament on the $k-1$ incident entries at each bit, retaining even the low wires. Call the high survivors $`p_i`$. Require $`s_i=p_i`$. Thus $`p_i\ge d_{ij}`$ for every neighbor $j$.
2. Use the relaxed network to sort just these $k$ survivors into $`b_1,\ldots,b_k`$. Impose
```math
 \sum_{i\lt j}d_{ij}\ge\sum_{j=1}^k(j-1)b_j .
 \qquad (6)
```
3. Use the relaxed network to sort all $`2|Z|`$ wires, including these outputs, into $v$. Use the bound
```math
 c+b_1+\Phi(v)+z_{\rm rest}.
 \qquad (7)
```

Here $`\Phi(v)`$ is linear in the sorted outputs, with consecutive coefficients down to one. The last term bounds support of the other blocks of $H$ by ordinary LP duality on their sorting lifts. All constraints use $`O(D\log D)`$ inequalities by the sorting network size bound.

**Why the relaxation is safe.** Each comparator increases or preserves $`\Phi`$. It increases the maximum on its own pair by the overestimate. Against each untouched entry $z$ the sum of the two maxima cannot decrease, by convexity on a pair of fixed sum. Thus in step 2 the increase in the global $`\Phi`$ is at least the increase on the survivors alone. With $`J(p)=\sum_{i\lt j}\min(p_i,p_j)`$ and $`H_Z`$ the zero block, this gives

```math
 \Phi(v)-h_{H_Z}(w)
 \ge\Phi(b)-\Phi(p)=J(p)-J(b)
 \ge J(p)-\sum_{i\lt j}d_{ij}.
 \qquad (8)
```

The equality uses $`\Phi(p)+J(p)=k\sum_i p_i`$ and conservation. The last inequality uses (6). For a selected set $U$ of logical ones,

```math
 \sum_{i\in U}p_i-\sum_{\{i,j\}\subseteq U}d_{ij}
 \le b_1+J(p)-\sum_{i\lt j}d_{ij}.
 \qquad (9)
```

Indeed $`b_1\ge\max_i p_i`$. Pair a largest survivor in $U$ with every other one in $U$. Their minima cover the sum except for that largest entry. Add the deficits $`\min(p_i,p_j)-d_{ij}\ge0`$ over all pairs. The empty selection is immediate. Together (8) and (9) certify (7) without an unspecified large scale.

**Reaching every test.** When $`|A|\ge2`$ and all internal magnitudes in $`S_A`$ equal $`\lambda`$, use exact comparisons and actual absolute values. The survivors are precisely the requested singles, (6) is tight and (7) is exact. Include also the following two ordinary systems.

* For a price with nonpositive logical pairs and zero logical singles, use $`c+h_H(w)`$ as bound, via the support epigraph. For a general row (2) split the physical pair prices in $Z$ into their signed parts up to magnitude $`\lambda`$ and the signed excess. Put all other pair prices in the base part. Choose the physical free singles in the base part so its logical singles are the prescribed ones. This is possible since each free single affects just its own linear coefficient with slope $`\pm1`$. The remaining singles can stay in the base part. This is a split of pulled-back prices, with no need for the parts to descend through a projection. The excess price has zero logical singles and nonpositive logical pairs. Both parts have a common optimizer on $H$ by the same signed order on $Z$. They have a common optimizer on $P$ at any singleton in $A$. Summing their exact inequalities proves equality for the original price, even with unbounded and unequal excesses.
* For zero logical pair coefficients use $`c+\sum_i\max(0,s_i)+h_H(w)`$ as bound. This includes every singleton row and handles $k=1$ alone.

Taking the three systems gives (5). Equivalently one can add the internal face $P$ to the zero block in the first argument and append the other blocks as an ordinary product. A further summand of lift cost $a_0$ enlarges the outer lift by at most $a_0$, retaining exactness on the same prices.

**Consequence.** One feasible lift per distinct sum, fixed across all rows, and optimal dual multipliers factor the true support slacks at every point of $`P+H`$ in $`O(D\log D)`$ nonnegative terms. This includes all choices of translates, fractional columns and all values off the two promised levels. It preserves the exact slack zeros on those points. The outer polytope can have additional winning points. Using different charts with different outer lifts costs the sum unless one proves sharing.

## The full positive cost and redesign

Here $`R=C_n+Q`$ has
```math
 (3/2)^{\lfloor n/2\rfloor}\le\mathrm{xc}(R)
 \le 2^n+O(D\log D).
 \qquad (10)
```

Pair the bits and require equality of the two in each pair. Pin one leftover bit to zero. The negative sum of squared differences, minus any leftover bit, exposes exactly these words. Among prices constant on them, an open relative neighborhood keeps that same face. In that neighborhood we can make all physical pair prices nonzero with distinct absolute values. Indeed within-pair coefficients are freely adjustable by compensating singles, as are pairs to a pinned zero. The four prices between each two groups may vary subject only to zero sum, which does not force any coordinate zero or two coordinates equal up to sign. Avoid finitely many proper hyperplanes. This exposes a **point** on $Q$. Projection to one bit per group and the corresponding pairs, followed by translation, yields $`C_{\lfloor n/2\rfloor}`$ on a face of $R$. Apply Kaibel and Weltge, Theorem 1. The upper bound uses the simplex over words and the sorting lift. Hence (10) holds with arbitrary positive lift replacement.

For every positive lift, restrict by the free supporting equation at that exposing price and project. All preimages on the smaller cube work. Tightening retains all selected points and cannot raise support above the original, so every normalized residual is zero. Also, at the displayed product budget, fix one preimage of a single $q$ in the independent addition factor on every column. Tightening its rows forces equality of its output to $q$. In fact the difference from the fixed preimage satisfies all homogeneous recession inequalities and equations, so bounded output kills the difference. This also removes a separately supplied product factor from **any** pair, at any scale, with any prescribed base tightening. It uses exactly the separately budgeted inequalities, and says nothing about a smaller budget after recompression.

Conversely, (5) permits free reoptimization on a small **outer** lift. After any preimage choices and tightening there are still only as many inequalities as before. Any extraction on such a lift giving the levels of the brief would still obey its shifted-rank bound. In particular no such operation on a counting-size outer lift can give parameters forcing a larger cost. The same applies to any other outer lift in that budget. This observation cannot be applied to the true sum by assuming its positive lift fits the outer budget. Equations (4), (5) and (10) distinguish raw translation, knowledge of all the test entries and the all-prices requirement.

## Comparisons

* The [moving cube and pin](../../../../../../CONTROL.md) at entry have $`2n`$ inequalities. The dot products on ordinary rows are $`(n+1){\bf1}_{i\in A}-|A|`$. After pinning one bit high, replace each active single by its pair with the pin. The score is $`2t-t^2`$ at pin one and $`-t(t-1)`$ at pin zero. This eliminates the whole addition. In (3), the obstruction survives all such pins.
* The [single-point control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/controls.md) at `f9b6fcc5152b376414c024ce4ef0616c9196a543` uses a fixed balanced row size and one translation for the small table. The [price cone](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/cone.md) at `ade1226d32073b124bc6cf65177c365f964d4fea` gives the general Farkas construction. Equations (6)–(9) give an explicit payment for relaxed comparisons here. The [all-translate control](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch/result.md) and [changing splits](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits/result.md) at entry distinguish restricted tables from total cost and compare actual payments. The present test uses every quadratic with the two prescribed levels, for a fixed coordinate system, without an extra equality on payments.
* Goemans [Theorem 3 and following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([journal](https://doi.org/10.1007/s10107-014-0757-1), 2015) supplies the comparator relaxation with two inequalities and the $`O(m\log m)`$ sorting network input for $m$ wires. Kaibel and Pashkovich [v1, Theorem 5](https://arxiv.org/pdf/1011.3597v1#page=9) (16 November 2010, [later chapter](https://doi.org/10.1007/978-3-642-38189-8_4)) already give the signed permutahedron cost. Braun, Fiorini, Pokutta and Steurer [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) (16 May 2014, [journal](https://doi.org/10.1287/moor.2014.0694)) give the general nested-polyhedra comparison. Kaibel and Weltge [v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) (25 February 2016, [journal](https://doi.org/10.1007/s00454-014-9655-9)) give $`(3/2)^m`$ for the $m$-bit correlation polytope, linearly equivalent to this convention. These are established inputs. The grouped rank implication is used only as stated in the brief, separately from the geometry.

## Verification

[Exact replay](pairs.py) checks optimal orders on symmetric chains up to ten bits, 42,761 pairs of middle rows, 5,808 word scores for sampled feasible relaxed systems, 294,128 complemented scores including unequal penalties and 8,188 scores at paired exposures through twelve bits. [Lean](Pairs.lean) checks one diamond, the comparator cross terms and gain, the scalar combination in (8)–(9) and ordered truncation. The five axiom reports contained only `propext`, `Classical.choice` and `Quot.sound`. The complete sorting argument, Farkas step, geometric quantifiers and asymptotic conclusions are hand proofs. No independent review is claimed.

```sh
t=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red
python3 -B "$t/pairs.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Pairs.lean")
node graph/github_math.cjs "$t/pairs.md"
node --test graph/test_markdown_math.cjs
```
