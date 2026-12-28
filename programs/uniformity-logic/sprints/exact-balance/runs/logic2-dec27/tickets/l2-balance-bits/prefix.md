# A stable reading of the nearest tape cell

Use the [absolute error convention](loss.md#absolute-errors) at any scale $`e\ge0`$. Here is the quantitative version of [the short-prefix lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md) in the [one-time experiment](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#experiments-at-a-time). The output will be a bound on the **mass** of a wrong reading.

## Inputs for one stack

Fix the retained data and the time in question. Include the time representative, head and horizontal comparisons in each test as needed. We assume the following estimates with spare observations for the stated tests.

* Representative and head counts are one, and the tied row count is $s$, all in the unnormalized convention. For example, the unit estimate with an external observation $E$ is $`p(E)+O_*(e)`$. Uniqueness, consistency of repeated readings, order of the cells and immediacy of the head's neighbour hold except on mass $`O_*(e)`$. On one side of this head, order the stack away from it. The keys in this order are distinct integers in a range of polynomial length. Reversing the direction simply reverses the ordering of keys. All comparisons use the same first root and strip choices.
* Compare with one fixed genuine stack of length at most $s$ and $N$ nonblank sites, called markers. For every allowed external observation $E$ the length and marker totals agree with those integers times $p(E)$ up to $`O_*(e)`$. These estimates hold through the larger allowance for external names, including after fixing all the choices in one moment.
* For $`0\le\ell\le m`$ and each feature $f$, the corresponding joint sums agree, within $`O_*(e)`$, with

```math
 p(E) M_\ell(f),\qquad
 M_\ell(f)=\sum_{i=0}^{N-1} f_i\binom{N-1-i}{\ell}.
```

The features are one, the indicator of each marker letter, and the number of **all** nearer cells on that stack. On the genuine stack $i$ indexes markers from the nearest, starting at zero. In the laws, count a marker pivot and an ordered tuple of $`\ell`$ distinct farther markers, dividing by $`\ell!`$. For the last feature count also a nearer cell of any letter. These moment estimates hold through the smaller allowance, including a wrong neighbour and a list of up to $m$ markers with their comparisons. The common time reference is used once. If already fixed, it can be inserted or removed at small error by uniqueness and unit mass.
* Assume $`m\ge2`$. When $`N\gt m`$ use the numerical hypothesis (1) of [the exact reading lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#the-sums). The [effective cutoff](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#an-effective-cutoff) applies with the marker bound on the **comparison** history. The input laws have no assumed space bound.

**Conclusion.** A witness to wrong presence or a wrong letter at the immediate neighbour has mass $`O_*(e)`$. This bound holds for every small witness. In a larger test just restrict to that witness.

## Retain a whole list

Endpoint status and immediacy test presence. With a missing neighbour the stack length is zero up to small error. With a neighbour its reading contributes at least the retained mass. Thus a discrepancy in presence is small by the length estimate and integrality. When $`N=0`$ any marker reading costs its mass in the marker total, so is small too.

Otherwise fix a wrong letter reading $W$ with its reference, strips, head and actual neighbour. Fixing these extra data is allowed by the unit estimates. Put $`p=\min(m,N)`$, using $p$ as a list length only in the remainder of this proof. Consider all full witnesses $x$ extending $W$ by $p$ distinct marker names and their strips, sorted by their stack keys. Do not assert that these are the nearest markers. All comparisons among retained names are included. A marker already observed in $W$ is eligible.

It suffices to bound the mass of each such witness. Indeed, sum over ordered distinct choices before sorting. Given $i$ choices, the mass for a new one is $`N-i`$ times that extension's mass up to $`O_*(e)`$ by the larger allowance. Subtract the $i$ known names. This is valid even for a choice already mentioned by another part of the observation. Iterating gives the product $`N(N-1)\cdots(N-p+1)\ge1`$ times the mass of $W$ up to $`O_*(e)`$. Wrong comparisons cost small error. Sorting and summing over all witness data lose at most the factors in [rule 1](loss.md#absolute-errors).

Give $x$ rank equal to its farthest stack key, translated to start at zero. Let $z$ be the greatest mass of any witness with this same $W$ and smaller rank, using zero if none exists. Inside $x$ any **unlisted marker nearer than the farthest** costs $`O_*(e+z)`$ in mass, even in a further joint test. Indeed, except for a comparison failure, replace that farthest name by the new one and restrict to $W$ and the new list with their readings. This has smaller rank and contains the extension in its projection. The dropped name may still be mentioned in $W$ or other answers. Only membership in the list changes. Key stability uses the common reference and deterministic paths. Distinct equal keys already have small exceptional mass. This replacement keeps the same list length and lowers an integer bounded by $`3^L`$ for the strips of length $`L=2\lceil\log_2(6s+1)\rceil`$.

For this $x$ put $`b=\Pr(x)`$ in the current measure, which need not be normalized. Work at scale $`e'=e+z`$ until the last step. It suffices to show $`b=O_*(e')`$ uniformly, by [rank descent](loss.md#a-bound-for-improving-a-retained-list). Replacing one marker at a time **while building** the list and keeping earlier relative tolerances would not justify this step.

## Approximate binomial inequalities

For the chosen feature let $`u_i`$ denote its unnormalized value at retained marker $i$. This is the known indicator times $b$, or the joint mass counting nearer cells. In all cases $`0\le u_i\le sb+O_*(e')`$ by the row estimate. For at least one feature and one choice $`\sigma\in\{-1,1\}`$,

```math
 \sigma(u_0-b f_0)\ge b-O_*(e'). \qquad (1)
```

If the observed neighbour is a marker it must be first, up to small error. Otherwise it is an omitted earlier marker or violates immediacy. Two different marker letters are distinguished by one indicator. If just the observed neighbour is blank, the position of the observed first marker counts at least that neighbour, while the true first marker is at position zero. In the reverse case there is no nearer cell and the true first position is at least one. This proves (1), allowing the case where $b$ itself was already small.

The contribution of retained pivot $i$ to a moment is

```math
 u_i\binom{N-1-i}{\ell}+O_*(e').
```

At each further choice, exclude the $`i+1`$ nonfarther retained markers and any previously chosen farther names. The remaining nonfarther markers have small mass by replacement. The larger allowance gives the desired integer multiplier with absolute error on **each extension**, including when the position's nearer cell was observed first. At multiplier zero the total further mass is small. Any longer tuple projects to this case, so the zero convention for binomials applies. The linear recurrence has at most $m$ steps with multipliers at most $n$ and sums over at most two to a polynomial many records. This proves the formula without relative errors.

When $`p=N`$, the unlisted marker total is small by subtraction. Taking $`\ell=N-1`$ isolates the first retained marker, contradicting (1) unless $`b=O_*(e')`$.

Otherwise $`p=m`$. For all other pivots the joint contribution is nonnegative and at most

```math
 s^2 b\binom{N-m-1}{\ell}+O_*(e').
```

The pivot mass is at most $`sb+O_*(e')`$. On any pivot reading the possible nearer cells cost a further factor $s$ with small error. For a farther choice all $m$ retained markers are excluded, as are the pivot and previous choices. Each additional restriction can only reduce the count. The same upper estimate holds for the genuine tail with no error. Consequently

```math
 \left|\sum_{i=0}^{m-1}(u_i-b f_i)\binom{N-1-i}{\ell}\right|
 \le 2s^2 b\binom{N-m-1}{\ell}+O_*(e'),\qquad 0\le\ell\le m. \qquad (2)
```

## Only a small determinant

For $`b\gt0`$ divide by $b$ in just the following finite system. Choose a common absolute error upper bound $`K e'`$ in (1), (2) and the feature bounds. With $`v_i=u_i/b`$ and $`\xi=K e'/b`$ we have

```math
 \begin{aligned}
 0\le v_i&\le s+\xi,\quad \xi\ge0,\\[0pt]
 \sigma(v_0-f_0)&\ge1-\xi,\\[0pt]
 \left|\sum_{i=0}^{m-1}(v_i-f_i)\binom{N-1-i}{\ell}\right|
 &\le 2s^2\binom{N-m-1}{\ell}+\xi\qquad (0\le\ell\le m).
 \end{aligned} \qquad (3)
```

At $`\xi=0`$ this is impossible by [the exact coefficient separation](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#separating-the-first-coefficient). In detail, put $`c_i=v_i-f_i`$, so $`|c_0|\ge1`$ and $`\sum_i|c_i|\le s^2`$. The last inequalities are precisely (2) there. With $`\delta=m/(8N)`$ and $`D=\lceil\log(2s^2)/\delta\rceil`$ that calculation gives an upper bound $`3s^2\exp(-\delta m)`$ and lower bound $`s^2/(2D(D/\delta)^{D-1})`$ for the maximum absolute polynomial value on $`[1-2\delta,1-\delta]`$. The stipulated numerical condition makes the bounds incompatible. Only this exact assertion is needed. In particular, the coefficients may be real.

If $`\xi\ge1`$, the required mass bound follows directly. Otherwise add $`\xi\le1`$ and minimize it over (3). This is a nonempty compact polytope, and its minimum is positive. A minimizing vertex exists, for example by successively minimizing the remaining coordinates on the minimizing face. The active normals there span the whole space since otherwise a small segment in a common null direction stays feasible on both sides. Choose $`m+1`$ independent active rows. Their matrix and right side are integral, as all true features are integers. The matrix entries have absolute value at most $`2^n`$. Cramer's rule and the determinant expansion give

```math
 \xi\ \ge\ \min\xi\ \ge\ \frac{1}{(m+1)!\,2^{n(m+1)}} .
```

Here $`m+1\le n`$ since $`m\lt N\le s`$. Thus $`b\le 2^{O(n^2)}K e'`$ in all cases, including $`b=0`$. This division has *proved* an absolute estimate. We never assume $`e'/b`$ is small. [Minor.lean](Minor.lean) checks the determinant identity, the positive-coordinate inequality and the return to absolute mass.

Apply whole-list descent, using the same $K$ bound at each rank. Then sum as in the construction of the list. This proves the stated reading bound at scale $e$. It uses a determinant in $`m+1`$ variables, regardless of the number of observation tables. There is no algorithm here for acquiring those tables.
