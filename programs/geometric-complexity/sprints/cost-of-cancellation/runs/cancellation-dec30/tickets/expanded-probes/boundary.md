# Exactly which original intersections lose the tie at radius one

Take a list of the [original relaxations](intersection.md#the-relaxation-being-tested) containing the split $`S`$ with $`t\ge2`$ selectors and $`m\ge2`$ payload labels. Every central order tuple has the following property.

**The intersection passes all closed unit-ball tests for this split, including full faces, if and only if the list also contains some split $`S\cup\{j\}`$ adding exactly one payload label.** Regardless of the list, the scalar values on that ball are correct. For $`t=1`$ full faces are already correct.

In particular, among all eligible splits on the same labels the only unresolved boundary from the [first calculation](intersection.md#the-exact-unit-boundary) occurs at $`m=2`$, $`t\ge2`$. There the false tie **does** survive every split. Every antichain of selector sets also has the false tie at each member with $`t\ge2`$. The extra clique inequality from the first calculation works even where the required larger split is ineligible. These conclusions concern precisely the original branches.

## Sufficiency and the only dangerous bonus

At a new false tie the old binary loser must have unit gap and tie every original winner. The [unit-gap argument](intersection.md#the-exact-unit-boundary) forces count two, all payload singles and pairs one, all cross pairs zero. Only selector pair coordinates can vary under the perturbation since only they are constant over all old winners. Such a losing binary point has just one selector pair flag. Thus the only dangerous perturbation is a unit bonus on one flag $`Y_{ab}`$.

For a set $`R`$ put $`c_R(z)=\sum_{i\in R} z_i-\sum_{\{i,j\}\subseteq R}z_{ij}`$. The original relaxation for $`R`$ implies $`c_R\le1`$ by the count equations. Every old winner has $`c_{S\cup\{j\}}=1`$, and every false tied binary point has value two. A single such inequality excludes every mixture having positive weight on a false tied point.

## A common witness for all other splits

Fix $`a,b\in S`$ distinct. Write $`W(U)`$ for the true binary reading on the subset $`U`$. Let $`P`$ be the payload set, $`E_i=W(\{i\})`$, $`L_i=W(\{i\}\cup P)`$, $`D=W(\{a,b\})`$, $`X=W(P)`$. Take the bad reading $`Z=D+X`$. It is binary, has no cross pairs and belongs to the count-two branch for $`S`$. The witness is

```math
 z=\frac{Z+\sum_{i\in S}(3E_i+L_i)}{4t+1}.
```

These summands all tie after the bonus on $`Y_{ab}`$, irrespective of the orders. Yet $`c_{S\cup\{j\}}(z)=1+1/(4t+1)`$ for every $`j\in P`$, so $`z\notin C_n`$.

Fix an auxiliary split $`R`$, write $`A=R\cap S`$, $`J=R\cap P`$, $`h=|J|`$. Suppose $`R`$ is not $`S`$ plus one label. We replace some summands in the numerator without changing the coordinate sum or the total mass. Unused summands are true words.

* If $`R=S`$, keep the displayed mixture.
* If $`A`$ is empty, replace $`Z,E_a,E_b`$ by $`X,D,E_a+E_b`$. The last reading has both singles but no pair flag and is legal at count zero.
* If $`J`$ is empty and $`A\ne S`$, take $`o\in S\setminus A`$. Replace $`Z,E_o`$ by $`D,E_o+X`$. The latter is legal at count zero.
* If $`A,J`$ are nonempty and $`A\ne S`$, take $`i\in A`$ and $`o\in S\setminus A`$. Replace $`Z,E_o,L_i`$ by $`D,X,L_i+E_o`$. The last reading has count $`h+1\ge2`$ and only adds a single outside $`R`$. In particular no internal pair count changes.

It remains to treat $`A=S`$ and $`h\ge2`$. This case uses the independence of the two cardinality slices in the old high-count branches.

For $`h=2`$ take $`Z,L_a`$ and three copies of $`E_a`$. Their internal single counts total ten and their internal pair counts total five. Replace them by five copies of their average. This lies in the count-two branch.

For $`h\ge3`$ let $`\lambda=1+4/(h-1)`$. Take a sum

```math
 V= Z+L_a+(\lambda-1)E_a ,
```

of mass $`\lambda+1`$. This uses at most two of the three available empty prefixes at $`a`$. We realize $`V=U+\lambda H`$ at counts $`h-1`$ and $`h`$, respectively. Inside $`R`$ set $`U_a=1`$, every single and pair on $`J`$ to $`(h-2)/h`$ and everything else to zero. Thus the two internal sums are $`h-1`$ and $`\binom{h-1}2`$. Outside these internal coordinates use $`U=H=V/(\lambda+1)`$ coordinatewise.

For $`H`$ inside $`R`$, take the remaining mass divided by $`\lambda`$. Its single at $`a`$ is one. Its single at $`b`$, pair $`ab`$ and pairs from $`a`$ to $`J`$ are $`1/\lambda`$. The singles and pairs on $`J`$ are $`(1+2/h)/\lambda\le1`$. All remaining internal coordinates vanish. Its two sums are

```math
 1+\frac{1+h+2}{\lambda}=h,\qquad
 \frac{1+h+\binom h2(1+2/h)}{\lambda}=\binom h2 .
```

Both counts are at least two, which is why no other constraints are needed. This completes the decomposition for every eligible auxiliary split. The mixture is fixed across the entire list.

## Consequences and replay

With $`2\le t\le n-2`$, any list containing every size-$`t`$ split and requiring their closed-ball ties must contain at least $`\binom nt/(t+1)`$ size-$`(t+1)`$ splits if those are eligible. Each can serve only its $`t+1`$ immediate predecessors. If all members of a nonempty finite list must pass their **own** closed balls and one has at least two selectors, a maximal member of size at least two necessarily fails. Thus adding more original branches alone cannot meet that last requirement. The [branch redesign](intersection.md#open-radius-four-at-the-original-order-of-cost) does. Common Minkowski addition preserves both the agreement and the disagreement of faces by cancellation of support functions.

Run `python3 -B boundary.py` in this directory. For all $`4\le n\le9`$ and $`2\le t\le n-2`$, using fixed selector labels and a fixed bonus pair by symmetry, it checks 4,940 choices of auxiliary split. There are 65 one-label exclusions and 4,875 decompositions, including 105 two-label and 191 larger strict supersets. It checks every coordinate and the defining branch conditions over the rationals. The symmetry and arbitrary-size argument are human proofs.
