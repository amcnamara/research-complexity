# A sound entry whose good random masks cannot be made simultaneous

The slack needed by [the transfer](transfer.md) has the right order, even if the random success required in (1) is increased to $`1/2`$. The obstruction is to the **same entry and menu** supplying every erasure of a partition via (40). Indeed some erasure has no successful draw at all. An unrestricted redesign computes the decision on this subfamily easily.

Keep (7) with $`A\gt0`$ fixed, $`t=s+1`$, $`h=g+t`$ and $`s=O(g)`$. Define

```math
 b_0=\min\left\{g^{3/2},
 \frac{Ag h+t\log_2 g-12\log_2 g}{t+1}\right\},
 \qquad B_0=\lfloor 2^{b_0}\rfloor .
 \qquad (13)
```

For large orders there is one polynomial signed entry with one fixed menu pair that passes (1) for **every word** of the [anchor subfamily](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/pairs.md#test-and-adverse-law). For each such word, every partition with at most $`B_0`$ blocks fails, even if chosen after seeing the word.

* If $`t=o(g)`$, then $`b_0/g\to\infty`$. Every admissible block count fails. The same obstruction applies along a subsequence if $`t/g`$ has liminf zero.
* If $`t=\Theta(g)`$, then $`\log_2 B_0=Ag h/t+\log_2 g-O(1)`$. Compare [the upper (10)](transfer.md#from-one-erasure-to-all-of-them). The leading exponent is determined with additive uncertainty $`O(\log g)`$ on the logarithm of the number of blocks. The cap in (13) ensures room in the old graph for the smaller slack cases.

## One family of demands

Let

```math
 M_0=h^3B_0,\qquad H=\lfloor \alpha^{-h}/32\rfloor .
```

Independently sample $H$ uniform $h$-subsets $D$ of $`[M_0]`$, with replacement. Write $`\mathcal D`$ for this list, counting repetitions. I show that one fixed outcome has both properties

```math
 \sum_{D\in\mathcal D}\alpha^{|D\setminus I|}\le1/2
       \quad\text{for every }I\subseteq[M_0],\ |I|\lt h,
 \qquad (14)
```

```math
 \text{for every } f:[M_0]\to[B_0]\text{ some }D\in\mathcal D
       \text{ satisfies } |f(D)|\le g.
 \qquad (15)
```

Condition (15) excludes a $`(g+1)`$-strong colouring. Both assertions concern the same list. Its length is polynomial since $`Ag h=O(g^2)`$. Also $`M_0=2^{o(g^2)}=v^{o(1)}`$ and $`\alpha B_0=2^{\Omega(g)}`$. For the latter bound subtract $Ag$ from the second expression in (13). Its numerator after subtraction is $`Ag(g-1)+(t-12)\log_2 g`$, with denominator $`t+1=O(g)`$. The first expression easily suffices as well.

### All challenges at once

For fixed $I$ of size less than $h$ let $`Z_D=\alpha^{|D\setminus I|}`$. We have $`0\le Z_D\le\alpha`$. Expand $`\prod_{i\in I}(1+(\alpha^{-1}-1)[i\in D])`$. The probability of containing any fixed $j$ positions is at most $`(h/M_0)^j`$ by sampling without replacement. It follows that

```math
 \mathbb E Z_D\le\alpha^h
 (1+(\alpha^{-1}-1)h/M_0)^{|I|}
 \le\alpha^h\exp(h^2/(\alpha M_0))\le 2\alpha^h .
 \qquad (16)
```

The expected sum in (14) is at most $`1/16`$. On $`0\le z\le1`$ use $`e^z\le1+(e-1)z`$. Independence of the sampled demands and the exponential moment at $`1/\alpha`$ give

```math
 \Pr\left[\sum_D Z_D\ge1/2\right]\le
 \exp\left(\frac{-1/2+(e-1)/16}{\alpha}\right)
 \le\exp(-3/(8\alpha)).
 \qquad (17)
```

There are at most $`(M_0+1)^h`$ challenges. The logarithm of this count is $`O(g^{5/2})`$, so the overall failure probability tends to zero. The upper bound $`Z_D\le\alpha`$ uses the strict inequality in $`|I|\lt h`$.

### All partitions at once

A fixed colouring minimizes the number of $h$-sets using at most $g$ colours when its class sizes are balanced. To see this, transfer one vertex from a class of size $`a+1`$ to one of size $b$ with $`a\ge b`$. Condition the count on the choice outside these two classes, leaving $j$ vertices to choose in them. For $`j=0`$ there is no change. For $`j\gt0`$ the only relevant case has exactly $`g-1`$ colours already used outside. The change in that count is

```math
 \binom aj+\binom{b+1}j-\binom{a+1}j-\binom bj
 =\binom b{j-1}-\binom a{j-1}\le0.
 \qquad (18)
```

Repeat for class differences of at least two. The sum of the squares of their sizes strictly decreases. This covers empty classes as well.

Under a balanced colouring, expose an ordered random $h$-set. Except with probability at most $`\binom g2/B_0=o(1)`$ the first $g$ labels have different colours. Given this event the next $t$ can all fall in those classes with probability at least

```math
 \left(\frac{g h^3-h}{B_0 h^3}\right)^t
 = (g/B_0)^t (1-1/(g h^2))^t .
```

Each step has at most $h$ labels already used. Thus for every colouring the chance that one random demand has at most $g$ colours is at least $`(g/B_0)^t/2`$ eventually. The probability that **any** colouring avoids all such demands is at most

```math
 B_0^{M_0}\exp\left(-\frac H2(g/B_0)^t\right)
 \le \exp\left(B_0\left[h^3\ln B_0-g^{12}/128\right]\right)=o(1).
 \qquad (19)
```

Indeed $`H\ge\alpha^{-h}/64`$ and $`B_0^{t+1}\le \alpha^{-h}g^t/g^{12}`$ by (13). This proves simultaneous existence for (14) and (15).

## Realisation on the given outside

In the old graph use one anchor, $`l=k-1`$ parts of two vertices each and at most one isolate. Put all edges between different two-vertex parts. In each part choose exactly one of its two anchor links to be high, independently and fairly. There are no other old edges. This is a single old weight $`4\binom l2+l`$. Every word contains the anchor clique on the chosen vertices. There are enough parts to allocate $`M_0`$ distinct ones before seeing any orientations.

Use [the same group tests and thresholds](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#boolean-survival-with-expensive-proofs). In the physical signed entry require all old cross links high and at least one high anchor link in each part. Test each link by the threshold of $`d+1`$ on its positive group inputs. These positive requirements imply a clique in the represented graph on every genuine input satisfying them, so upper rejection at $q$ holds regardless of the extra tests. For each allocated part its absence test is the OR of two thresholds, one per link, each requiring at least $d$ negative positions in its physical group. Add, in conjunction, one OR of these absence tests over each demand $`D\in\mathcal D`$.

Take $`J=\varnothing`$ and use one fixed high cross link for $c$. The guards pass on all designated words. Given any such $x$, in part $i$ let $`z_i(x)`$ be the actual low anchor link. On a lift, only this link has $d$ genuine negatives. Erasing it suppresses a live negative and leaves exactly $`d-1`$ of them. The high link has only $`d-1`$ even when untouched. The high marks on $c$ have no effect on these tests. Therefore at **every** choice of the remaining randomness in (40),

```math
 F_x(E)=
 \left[\forall D\in\mathcal D,\ \{z_i(x):i\in D\}\nsubseteq E\right].
 \qquad (20)
```

For any old challenge take $I$ in (14) to be its preimage under $`i\mapsto z_i(x)`$. The probability that all labels of one demand are lost after the extra independent erasures is $`\alpha^{|D\setminus I|}`$. By (14) and a union bound, (1) holds with $`\delta=1/2`$. Given any partition, apply (15) to the induced colours of these same low links. The union of the selected at most $g$ blocks has $`F_x(E)=0`$. Even fixing all copy draws optimally for that erasure cannot help.

At unrestricted depth, charge binary gates for the group thresholds, all input signs including unary NOTs, the cross and anchor checks, and every demand gate. Sharing the group tests gives cost $`O(rD_{\mathrm{phys}}^2+r+hH)`$ with $`D_{\mathrm{phys}}=2d`$. The optional positive count decoder in [the transfer](transfer.md#one-positive-circuit) adds only polynomial cost and leaves (20) unchanged at the tested low weight. The proof uses the same fixed outside, dummy count and reserve throughout.

This refutes an implementation rule requiring the specified fixed menu and entry to work for every erasure in some partition per word. It says nothing against supplying [the local gates in (14)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/blocks.md) by other means. Simply omit the extra demand gates here and the positive anchor check already covers the entire law.

[Colour.lean](Colour.lean) checks the smoothing inequality, the nonempty set of fresh labels and the weighted union bound. [colour.py](colour.py) checks exact finite colouring and challenge counts.
