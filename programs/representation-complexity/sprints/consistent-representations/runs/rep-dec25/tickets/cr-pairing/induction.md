# A direct induction for clipped parity mass

I checked [equation (11)](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product.md#statement-and-application) by a second proof. I use the paired words and the binomial count of the pinned proof. Two changes allow induction at the actual weights under test. A signed row estimate gives the product step by applying the clipping bound twice. The two possible pairs that leave the whole system intact are bounded by the original clipped mass.

Take $m$ disjoint blocks partitioning the sign coordinates, with sizes $`r_i\ge0`$. Label a word by its vector of block products. Each empty block contributes $+1$. Let

```math
 B_j=\binom j{\lfloor j/2\rfloor},\qquad B=\prod_i B_{r_i}.
```

For any nonnegative weights $f$ on a finite labelled set, write

```math
 \Phi(f,C,t)=\sum_{x\in C}\min(f(x),t)-\sum_{x\notin C}f(x).
```

Here $C$ is the fiber of a single label, possibly empty. Say $f$ has bound $R$ when $`\Phi(f,C,t)\le Rt`$ for each label and every $`t\ge0`$. The zero threshold is automatic. Scaling $f$ by a positive number scales the appropriate threshold by its reciprocal, so it leaves the bound valid. The zero measure also has every nonnegative bound.

## The product step from a row estimate

Suppose $`f(u),g(v)`$ have respective nonnegative bounds $R,S$. Consider the product weight $`f(u)g(v)`$ on the event that their labels match. This covers prescribing the product of the two parity vectors, since multiplying one label by the prescribed vector is a permutation of the label set.

Write $`G_l`$ for the mass under $g$ on label $l$, $G$ for its total, and $`e_l=2G_l-G`$. For a row with left weight $w$ and left label $l$, the contribution to $`\Phi`$ is at most both $`w e_l`$ and $`St`$. The first follows by discarding the cap, the second by applying the bound to $`wg`$.

If all $`e_l\le0`$ the sum is nonpositive. Otherwise choose the unique $c$ with $`e_c=e\gt0`$. Every other label has $`e_l\le-e`$ since $`G_l+G_c\le G`$. Thus each row contributes at most

```math
 \begin{cases}
 \min(ew,St)& l=c,\\[0pt]
 -ew& l\ne c .
 \end{cases}
```

The sum is bounded by $`\Phi(ef,\{u:\mathrm{label}(u)=c\},St)\le RSt`$. This is [PairCut.envelope and PairCut.matched](PairCut.lean). Keeping all the mass outside the chosen label is essential to this particular estimate. The negative row bound could fail if that mass were also clipped.

## Paired words

Now let $`f=\exp(p)`$ for any real polynomial of total degree at most two. Induct on the total number of signs, keeping empty blocks. With no signs, the unique word has the all-positive label and $`B=1`$. For a nonempty system fix $C,t$ and write

```math
 a=\sum_{x\in C}\min(f(x),t),\qquad b=\sum_{x\notin C}f(x).
```

A mask $D$ is allowed if it meets every block evenly. Write $`x^D`$ for the word obtained by flipping $D$. For each fixed $x$, $`D\mapsto x^D`$ is a bijection from allowed masks to words with the same label as $x$. Indeed the inverse is their disagreement set. In $`a^2-b^2`$ discard only the negative contributions of pairs in different cells. The rest, counted as **ordered** pairs, gives

```math
 a^2-b^2\le\sum_D U_D,\qquad
 U_D=\sum_{x\in C}\min(f(x),t)\min(f(x^D),t)
      -\sum_{x\notin C} f(x)f(x^D). \qquad (A)
```

For a proper, nonempty allowed $D$, put $`d_i=|D\cap\text{block }i|`$. Bound the product of minima by the minimum of the products. The paired weight is the exponential of $`p(x)+p(x^D)`$. A monomial of degree at most two meeting both sides of the cut has exactly one variable in $D$, hence cancels. Fields in $D$ cancel too. After absorbing squares of signs into the constant, the sum consists of two separate quadratics on the two sides, plus a constant assignable to either side. Thus the paired weight factors. The original cell requires the product of the two new labels, even when a side misses an entire block. Both systems are smaller. Induction and the row estimate give

```math
 U_D\le t^2 W_D,\qquad W_D=\prod_i B_{d_i}B_{r_i-d_i}.
```

For the empty mask and, when allowed, the full mask, simply use $`U_D\le ta`$ by bounding the second minimum by $t$ and dropping the negative sum. Write $k$ for the number of these exceptional masks. They are distinct on a nonempty system, $`1\le k\le2`$, and each has $`W_D=B`$.

## Counting and closing

For a single block of size $r$, choose two subsets independently, each with $`\lfloor r/2\rfloor`$ elements. With their symmetric difference fixed to be a particular even set of size $d$, the first takes half of that set. The second takes the other half. Their common part has size $`\lfloor(r-d)/2\rfloor`$. This gives precisely $`B_dB_{r-d}`$ ordered choices. The same reasoning in each block, including empty ones, yields $`\sum_D W_D=B^2`$. Removing the exceptional masks leaves $`B^2-kB`$.

Substitute in (A) and complete the square.

```math
 \begin{aligned}
 a^2-b^2&\le (B^2-kB)t^2+kat,\\[0pt]
 (a-Bt)^2+(2B-k)t(a-Bt)&\le b^2.
 \end{aligned}
```

If $`a\le Bt`$ we are done. Otherwise $`2B\ge k`$ makes the second term nonnegative and $`a-Bt\le b`$. This proves the desired bound, including $`B=1`$. [PairCut.induction_step](PairCut.lean) combines (A), the two local comparisons and this last inequality given the mask enumeration, proper-cut budget and proper-cut estimates.

For a sharpness test take $`t=1`$ and the exponential of minus a large positive multiple of the sum of squared deviations of the negative counts from their lower central integers. These counts are affine in the signs. The $B$ central words all have the prescribed central parities and weight one. Other weights tend to zero. Flipping one designated sign in each block requiring a different parity transports this limiting example to any feasible cell.
