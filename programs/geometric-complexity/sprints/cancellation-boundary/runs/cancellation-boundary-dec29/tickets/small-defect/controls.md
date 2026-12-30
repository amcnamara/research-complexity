# Sharpness for a single table and the matching check

Use the [rows and defect](defect.md#rows-and-statement) with even $n$, $k=n/2$ and $1\le h\le k$. Restrict to uniform $k$-subsets. There is a common addition with $2n$ inequalities whose best mean defect has order $`hn/\log n`$, and whose **single table** of positive slacks at this point has polynomial nonnegative rank. Thus one cannot increase the order of the necessary defect for polynomial rank merely by sharpening the lower bound on that table. This is about the one chosen point and row family. No small positive lift follows.

## A row table with a low-cost certificate of nonnegative rank

Choose a prime $p$ with $n\le p\le 2n$ and integer $2\le r\le p$ with $h\le p/r$. Pad the incidence words to length $p$ with zeros. Define

```math
a=p/r,\qquad b=p(p-1)/(r(r-1)),\qquad D=(2h-1)a-h^2 .
```

Here $b$ is just a coefficient in this calculation. Choose a uniform affine permutation on the prime field and let $S$ be the image of a fixed $r$-set. There are $p(p-1)$ choices. Ordered pairs of distinct positions map uniformly to ordered distinct pairs, since two distinct images fix both coefficients uniquely. For a row $A$ and column $x$, set $`z=|A\cap\mathrm{supp}(x)\cap S|`$ and $`t=|A\cap\mathrm{supp}(x)|`$. Then $`a\mathbb Ez=t`$ and $`b\mathbb E[z(z-1)]=t(t-1)`$.

Set $c=(2h-1)a$. Because $b/a=(p-1)/(r-1)\ge p/r$, we have $c\le2b$. The local value

```math
g(z)=c-cz+bz(z-1)
```

is nonnegative at every nonnegative integer. At zero it is $c$, at one it vanishes and for $z\ge2$ it is $`(z-1)(bz-c)`$. Its mean equals $`(h-t)^2+D`$. For each fixed sample it depends on the column through at most $`2^r`$ binary patterns. One nonnegative rank-one term per pattern suffices by using the column indicator and the corresponding row value. Average over the permutations. Therefore

```math
\mathrm{rank}_+\big[((h-t)^2+D)_{A,x}\big]\ \le\ p(p-1)2^r .
```

No configuration with large intersection is omitted. For $`r=\lceil\log_2 n\rceil`$ and large $n$ this is polynomial with $`D=\Theta(hn/\log n)`$ for $1\le h\le p/r$. For example $D\ge(h-1)a$ by $h\le a$, and for $h=1$ it equals $a-1$. Entries use rational coefficients of $`O(\log(2n))`$ bits after accounting for sample probabilities. A term index comprises a multiplier, translation and $r$ pattern bits. The explicit table still has exponentially many rows and columns. This factorization certifies a rank bound only on the displayed data.

## Realizing the shift by one small addition

In the single coordinates let $`v_i=e_i-\mathbf1/2`$, with all pair entries zero, and take

```math
Z=\sum_{i=1}^n[-\eta,\eta]v_i,\qquad \eta=2D/((2h-1)n) .
```

The assumption on $h$ makes $D\ge0$. This costs $2n$ inequalities, one shared sum of the segment parameters, one subtraction of half that sum per coordinate and zero pair outputs. It uses $O(n)$ nonzeros of $`O(\log(2n))`$ bits plus output indexing. Take $q=0$. Every balanced row has support $D$ on $Z$ because $`w_A\cdot v_i=(2h-1)(\mathbf1_{i\in A}-1/2)`$. All signs are nonzero. The centered point minimizes mean loss since each sign has mean zero. In fact every point has the same mean $D$. Thus the above table is precisely a table on $`C_n+Z`$ at $`p(x)+0`$. Adding $Z$ to both terms of any pair leaves the difference unchanged.

For $\eta\gt0$ fix any representation $`q=\eta\sum_i t_i v_i`$ with $`|t_i|\le1`$. At a row write $`\sigma_i=2\mathbf1_{i\in A}-1`$. Then

```math
d_A(q)=\frac Dn\sum_i(1-\sigma_i t_i).
```

Choose either sign for a zero $`t_i`$. Every disagreement costs at least one in the sum. Hence there are at most $`\sum_{j=0}^{\lfloor n/4\rfloor}\binom nj`$ rows with defect at most $D/4$ for any point. The mean is not driven by a small number of extreme observations. Compare [FACE's separating segments](../face-transfer/count.md) at 31e6f84c55f6f7cfd5fabf987014f16ff606865a. The normalization here matches the balanced sampling certificate. Other points of $Z$ give other tables, and all rows on all points still have to be handled by any genuine positive lift.

For the opposite stress test choose one balanced set $`A_0`$. Use a segment from zero to a vector with single entries $T$ on $`A_0`$ and $-kT$ outside, and no pair entries. At zero only $`A_0`$ has positive loss, of magnitude $`(2h-1)kT`$. Every other balanced set has at least one negative entry and at most $k-1$ positives in its sum. The mean can be made arbitrarily large for any fixed $n$, or with $`T=2^{2n}`$ at linear bit length as $n$ grows. The good-row count in [the defect theorem](defect.md) is insensitive to this magnitude. This segment does not refute the theorem because no small positive lift has been assumed.

## Matching and changes of presentation

A matching score control can contain all the binary correlation columns and still have different slacks. Take independent copies of the bipartite four-cycle, one per coordinate of the $`n+\binom n2`$ dimensional dictionary. Mark one edge on each. The marked perfect-matching readings form the binary cube, with every binary vector represented uniquely. Its hull has two inequalities per coordinate. At a zero price both local matchings remain and ties combine independently. This graph needs $`4(n+\binom n2)`$ vertices, as many edges and one price wire per marked edge. It has $`O(n^2\log(2n))`$ sparse bits.

On our rows and the special columns $`p(x)`$ the cube slacks are

```math
(h-t)^2+\big((2h-1)k-h^2\big).
```

Indeed all positively priced singles and no negatively priced pairs can be chosen together. This excess is already order $hn$ for large $k$ and $1\le h\le k$. Thus a matching example permits zero added defect and a cheap lift by changing the support of the target itself. Conversely it can have a large defect by adding the same $Z$ to both sides of its trivial pair, still with small lifts. A large defect is only a necessary condition on the specified correlation pair.

Use the same linear change on the **whole** cube and both added outputs to test XOR prices. The map $`x_i+x_j-2X_{ij}`$ is then a signed linear coordinate. It is a binary XOR on the special correlation columns. Replacing it by the logical XOR on every cube point would change the feasible readings. The code tests the transformed price on the special columns with integer doubling.

## Checks and provenance

Run `python3 -B tables.py` in this directory. The replay checks 1024 grouped entries including empty traces, 2336 intersection masks for balanced samples, 17920 combinations of switch corners and balanced rows with matching and XOR scores, and a single outlier among 924 rows. [Defect.lean](Defect.lean) checks the grouping identity, inversion, local nonnegativity and the expectation identity given the two factorial moments. From the repository root run

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Defect.lean")
```

The four `#print axioms` lists contain only `propext`, `Classical.choice` and `Quot.sound`. Neither Lean nor the exact finite checks establish the external shifted rank theorem or the entire polyhedral argument.

I searched the program and semantic indexes for shifted unique disjointness, shifted disjointness, corruption and smooth nonnegative rank. The [program comparison](../../../../../../SECOND-LOOK.md) separates shifts from width and approximation. Title searches and two-way citation checks included arXiv 1204.0957, DOI 10.1287/moor.2014.0694 and DOI 10.1007/s00453-016-0132-0. The academic graph covers selected S2AG CS through 2026-11-10, Crossref links through 2026-07 and arXiv snapshot 316 with updates through 2026-12-29. The CS slice matched eight citations and no outgoing references for the Braun–Pokutta DOI. The indexed [ECCC revision 5 primary statement](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) supplies Theorem 4.4. Direct ECCC access intermittently returned a maintenance page. The [IOL formalization notes](https://lemmata.iol.berlin/common-information-unique-disjointness/) distinguish that theorem from other variants with corrected hypotheses. The fixed-shift fallback in [defect.md](defect.md) uses [the original BFPS statement](https://arxiv.org/pdf/1204.0957#page=16). I did not audit all editions or certify priority.
