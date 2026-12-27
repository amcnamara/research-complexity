# Short paths on a random colorable component

A deterministic construction will make a change in one graph invisible to many tests. Those tests include earlier summary answers as parameters. To handle that dependence, we need **high probability of acceptance under a specified distribution** when a program accepts many cliques. Existence of a single colorable graph can leave the witnesses correlated with data that have yet to be chosen.

## Parameters and statement

Use integers
```math
b\ge64,\quad m=2^b,\quad 4\le d\le b,\quad H=dm,\quad
T=2^H,\quad W=2^{H^2},\quad D=2^{m^2},
```
```math
r=4d^2,\quad k=2r+3,\quad K=k-1,\quad B=T^{200k}.
```

There are $k$ parts of vertices with sizes $`D_j\in[D/2,D]`$. A vertex includes its part index. Put $`U=\prod_j D_j`$. Each tuple $x$ selects one vertex per part and is also viewed as the set of its vertices. The graph $`C_x`$ consists of the edges of the clique on $x$ alone.

A **random component** independently marks each vertex active with probability $p$, where
```math
T^{-40}\le p\le 2T^{-40}.
```
Each active vertex receives an independent uniform color among $K$. An edge between different parts is present exactly if both ends are active with different colors. Call this random graph $R$. It is $K$-colorable. There is no requirement that it be connected.

Take a layered nondeterministic program with a single start and finish, $T$ transitions on each full path and width at most $W$. Each transition is free or tests one cross edge for presence or absence. Permit repeated tests and unrestricted parallel transitions. A path works if all its tests hold on the same graph. Fix the program before drawing $R$.

**Component lemma.** If at least $`T^{-12} U`$ tuples have an accepting path on $`C_x`$, then the program accepts $R$ with probability at least $`1-T^{-29}`$.

Here are size estimates used throughout. We have $`k\le9b^2\lt T`$ and $`200kd\le m/4`$. Indeed $`7200b^3\le 2^b`$ holds at 64 and the ratio of successive cubes is below two. Thus
```math
\log_2 B\le m^2/4,\qquad
\frac{2B}{D}\le 2^{-m^2/2},\qquad
TW(2B/D)^{r+1}\le 2^{H-H^2}\lt T^{-16}.
```
In particular $`2BT^{13}\le D`$ since $`H\le m^2/800`$.

## A prefix with an exposed set of vertices

For $`J\subseteq x`$, draw a uniform injection of colors on $J$, activating all of $J$. Other vertices outside $x$ have the independent component law. Leave $`x\setminus J`$ unspecified.

At time $s$ and state $u$ call $x$ **good** if some fixed $`J\subseteq x`$ of size at most $r$ has the following property. With probability at least $`1-\epsilon_s`$, where $`\epsilon_s=s T^{-30}`$, there is a prefix to $u$ working on this assignment that touches no vertex of $`x\setminus J`$ in **either** sign of test. Such a path survives all assignments to those unspecified vertices. Paths may depend on the random draw. The start is good with empty $J$.

Suppose $`s\lt T`$, and one transition to a particular next state works on $`C_y`$ from a good state for $y$. Add to the exposed set all endpoints of this test in $y$, giving a set $`J_y`$ of size at most $r+2$. Under a uniform injection on $`J_y`$, the restriction to the old set is uniform. The old prefix ignored the newly added vertices. A positive test now works since both ends are distinct members of $`J_y`$. A negative test has an endpoint outside $y$. It works whenever that endpoint is inactive, losing probability at most $p$, by a union bound even if the prefix depends on its value. A free step costs nothing. Thus the extended prefix property holds with error at most $`\epsilon_s+p`$ and exposed set $`J_y`$.

## Mixing at one state

Let $G$ be a nonempty family of tuples with such extended prefixes at a **common next state**, choosing one predecessor, transition and exposed set for each tuple. Suppose $I$ is a set of at most $r$ vertices common to $G$, and
```math
\Pr_{y\in G}[v\in y]\le1/B\quad(v\notin I).
```
Family averages use uniform weights. We show that at least one $`x\in G`$ is good at the next state with exposed set $I$.

Draw a uniform injection on $I$ and the independent component law on all other vertices. For each $`y\in G`$ let $`E_y`$ require that all vertices of $`J_y\setminus I`$ be active and that the coloring on $`I\cup J_y`$ be injective. This is possible because
```math
|I\cup J_y|\le 2r+2=K.
```
Write $`p_y=\Pr(E_y)`$. Even conditional on any injection on $I$ this probability is the same. Revealing the new vertices successively gives
```math
p_y\ge (p/K)^{r+2}\ge T^{-41k}=:\beta.
```

Use weight $`Z_y=\mathbf 1_{E_y}/p_y`$ and write $Z$ for the family average. Then $`\mathbb E Z=1`$. For two tuples with disjoint sets $`J_y\setminus I`$ the two weights are uncorrelated, by conditional independence and the constant conditional means. For each tuple at most a fraction $k/B$ of partners can overlap it off $I$. Thus, for $`\delta=T^{-2}`$,
```math
\mathrm{Var}(Z)\le k/(B\beta^2),\qquad
\Pr[Z\lt1-\delta]\le k/(B\beta^2\delta^2)\le T^{-100}.
```

Conditional on $`E_y`$ the colors on $`I\cup J_y`$ are a uniform injection, **averaging also over the colors on** $I$. Its restriction to $`J_y`$ is uniform. The law outside $y$ is unchanged since $`I\cup J_y\subseteq y`$. The prefix promise ignores $`y\setminus J_y`$. Consequently the expected weight lost to failure of the extended prefix for $y$ is at most $`\epsilon_s+p`$. This step uses the average over injections and does not multiply the error by the number of possible color assignments.

Whenever possible choose one working prefix as above before selecting a recipient. For a uniform $`x\in G`$, the chance that this particular prefix touches any member of $`x\setminus I`$ is at most $2T/B$. Indeed it has at most $2T$ endpoints. Averaging with the weights of mean one, there is **one fixed recipient** $x$ for which the expected total lost weight, measured as a family average, is at most $`\epsilon_s+p+2T/B`$. If this recipient has no qualifying prefix, all weight is lost. Therefore its failure probability is at most
```math
T^{-100}+\frac{\epsilon_s+p+2T/B}{1-\delta}
\le (s+1)T^{-30}.
```
For the last inequality multiply by $`1-\delta`$ and use $`(s+1)\delta\le T^{-1}`$. The event that **some** working prefix avoids $`x\setminus I`$ is independent of the values assigned there. We may forget those values. This proves goodness for $x$. For $`I=\varnothing`$ it also proves that the next state is reached on an ordinary draw of $R$ with probability at least $`1-\epsilon_{s+1}`$.

## Counting failures and removing all exposed vertices

At any next layer and state, collect the tuples with a transition as above from a good state on their pure clique, but which are not good there. Their number is at most
```math
U(2B/D)^{r+1}.
```
Otherwise start with this family and no fixed vertices. Whenever a vertex outside the fixed set occurs in more than a $1/B$ fraction, keep its tuples and fix that vertex. After $r+1$ restrictions the remaining family would have more than $`U(2/D)^{r+1}`$ members. Distinct common vertices fix distinct parts, so this is impossible. Stopping earlier gives a family to which the mixing argument applies, contradicting failure of every member.

For each accepted tuple choose one accepting path on its pure clique. Discard tuples having a first failure of goodness **before** the last transition. At most $`TW U(2B/D)^{r+1}\lt T^{-16}U`$ tuples are discarded. At least $`T^{-13}U`$ remain. These all have a last transition from a good state to the same finish. In this whole remaining family, the frequency of any vertex is at most $`2T^{13}/D\le1/B`$. Apply mixing with empty $I$ at the finish. The error is $`\epsilon_T=T^{-29}`$, as required.

The proof extends the [previous one-state argument](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/prefix.md). Here we transfer a guarantee for random graphs rather than merely a distribution over prefixes known to admit some coloring. The wider label fields allow the moment estimate to absorb the probability of extending a color assignment.
