# Quadratic reports at a fixed fraction of fractional cover weight

**Candidate theorem.** Let $X,Y,Z$ be finite, with a nonempty legal domain exactly $`P(x,z)\land Q(y,z)`$. On legal inputs the Boolean answer is

```math
D_1(y,z)=D_2(\beta(x,y),z),
```

where $`\beta`$ has at most $b$ bits, $`b\ge1`$. Let $w$ be the minimum total nonnegative weight of complete rectangles in $P$ covering each pair in $P$ to weight at least one. For every fixed $`0\lt\delta\lt1`$ there is a deterministic chain $`D(B(A(x),y),z)`$ with fixed maximum binary lengths

```math
p=\lfloor\delta w\rfloor,\qquad q=O_\delta(b^2).
```

The reader receives just the report and the question. All descriptions and local work are free. The constant is independent of the alphabets, the number of positive weights and the least positive weight.

The [integer argument](https://github.com/amcnamara/research-complexity/blob/a4f422263930c0611876ffc7241d935f7644f21e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/rectangles.md) sends one mask per exceptional rectangle. For fractional covers we control the **union weight** of exceptional rectangles, and also the weight associated with **each individual** undecided question. The [repair lemma](repair.md) uses both to compress the masks.

## 1. Live weight

Take an optimal finite cover $`(U_i\times V_i,w_i)`$, dropping empty rectangles and zero weights. It exists by finiteness and compactness after bounding the total by any feasible total. Write $`\omega`$ for weight on indices. For suppliers $`F\subseteq X`$ and questions $`C\subseteq Z`$ put

```math
\begin{aligned}
A_z&=\{x\in F:P(x,z)\},&
T_z&=\{i:z\in V_i,\ U_i\cap F\ne\varnothing\},\\[0pt]
m(F,C)&=\omega\left(\bigcup_{z\in C}T_z\right),&
M_F(E)&=F\setminus\bigcup_{z\in E} A_z.
\end{aligned}
```

The sets $`A_z,T_z`$ use the current $F$. Every pair of $P$ in $`F\times C`$ still has its full coverage. Thus positive live weight is at least one. Let $`r(F,C)`$ be triangular length as in [the repair lemma](repair.md#one-color). We have

```math
r(F,C)\le m(F,C),\qquad
m(M_F(E),C)\le m(F,C)-m(F,E)\quad(E\subseteq C). \qquad (1)
```

No complete rectangle can contain two diagonal pairs of a triangular list, since it would contain a forbidden cross pair. The first inequality follows by adding the disjoint charges. For the second, any rectangle meeting $F$ and a question in $E$ has no supplier in $`M_F(E)`$. This retains the [earlier weighted charge](https://github.com/amcnamara/research-complexity/blob/ffc59b865a02e3e4ae3c8f6e8fe86808e992e9b0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weight/proof.md#a-charge-for-touching-distinct-blocks).

For price $`a\gt0`$ call a probability $`\mu`$ on $F$ admissible if

```math
\mu(M_F(E))\le 2^{-a m(F,E)}
\quad\text{for all }E\subseteq C. \qquad (2)
```

All tests concern sets of original questions. In particular a step eliminating a positive live weight always eliminates at least one unit.

## 2. Global records and one list of supplier classes

Assume $w$ is sufficiently large depending only on $`\delta`$, so that $`p\ge\delta w/2`$ and the rounding bound below holds. For all smaller $w$ select suppliers successively admitting a previously unhit question. The paired choices form a triangular list, so at most $`\lfloor w\rfloor`$ suppliers hit all nonempty supports. Send their labels in public order with a silent supplier. This costs $`O_\delta(b)`$ bits.

Let $`\eta=\delta/32`$. Start at $C=Z$. If a nonempty $F$ with $`m(F,C)\gt p/64`$ admits a distribution at price $`\eta`$, record that $F$, the distribution and all current questions with $`A_z\ne\varnothing`$. Remove those questions from $C$ and repeat. Every index contributing to this record's live weight has **all** its current questions removed, by completeness and incidence with $F$. The charged index sets are disjoint. Hence at most $`64w/p=O_\delta(1)`$ records are made. On record questions the observer will use just $y$. If $`Q(y,z)`$, every $`x'\in A_z`$ gives the correct answer by using $`\beta(x',y)`$, even when the actual supplier is outside $F$.

Freeze the remaining $C$ and generate a random class beginning at $F=X$.

* At $`m(F,C)\gt p/64`$ use price $`a=\eta`$. Admissibility fails by the global stopping rule.
* Otherwise use price $`a=2`$. Stop if $F$ is empty or admits such a distribution. This includes length zero.
* Whenever admissibility fails draw $`E\subseteq C`$ of positive live weight by the rule below, charge $`a m(F,E)`$ and replace $F$ by $`M_F(E)`$.

Use finite minimax with rows $`x\in F`$, columns $`E\subseteq C`$ and entries
$`2^{a m(F,E)}\mathbf1[x\in M_F(E)]`$. Failure of (2) means the attained minimum over row distributions of the maximum column expectation is greater than one. Thus there is a column distribution giving expectation greater than one for every row. Drop columns of weight zero and renormalize, preserving the strict inequality since those columns are constantly one.

By (1) a path has at most $`\lfloor w\rfloor`$ steps and total charge at most

```math
\eta w+2p/64\le 3p/32\le p/4.
```

For each supplier, its survival indicator times two to the accumulated charge has nondecreasing conditional expectation. After padding paths with zero charges, its final expectation is at least one. The supplier therefore belongs to the final class with probability at least $`2^{-p/4}`$.

Use the [whole-class rounding argument](https://github.com/amcnamara/research-complexity/blob/a4f422263930c0611876ffc7241d935f7644f21e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#the-residue-fits-on-the-first-link). On final classes the ranges consisting of the classes containing a given supplier have VC dimension at most $`\lfloor w\rfloor`$. Indeed, in a shattered list choose one supplier per class absent there alone. A question used to exclude it on that path is missed by all the other chosen suppliers, giving a triangular list. This works because each class is an intersection of complements of actual supports. Apply [the sampling estimate proved there](https://github.com/amcnamara/research-complexity/blob/a4f422263930c0611876ffc7241d935f7644f21e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact) with error $`2^{-p/4-1}`$. The estimate uses $`O((v+1)e^{-2}\log(2/e))`$ draws for VC dimension $v$ and error $e$. The resulting covering list of classes has index length at most $`p/2+O(\log(w+1))\le p`$. Fix it publicly and send the first containing index. This is the only supplier message.

## 3. Short vote lists

Write $`K=2^b`$ and $`h(x)=\beta(x,y)`$. At a record or named terminal class with admissible distribution at price $a$, retain all labels of mass at least $`\xi/K`$ for a fixed $`0\lt\xi\lt1`$. Normalize their mass to a distribution $`\nu`$. Put $`H_z`$ equal to the retained labels witnessed on $`A_z`$. For any retained label $l$, the question set $`E_l=\{z:l\notin H_z\}`$ satisfies

```math
m(F,E_l)\le k:=\left\lceil\frac{b+\log_2(1/\xi)}{a}\right\rceil. \qquad (3)
```

Indeed its entire fiber misses these questions. In a triangular list of labels versus questions under membership in $`H_z`$, the first label is absent at every later question. The remaining list lifts to suppliers by choosing witnesses. Thus this length is at most $`1+k`$ by (1) and (3), and so is VC dimension, since shattering isolates singletons. The same sampling estimate selects a list of $`O_\delta(b)`$ retained labels approximating the $`\nu`$-masses of all $`H_z`$ to any fixed positive error used below.

**Final class.** At price two use $`\xi=1/4`$. Every incident question misses at most $`1/4`$ of the original mass. Consequently $`\nu(H_z)\ge 2/3`$. Error $`1/12`$ suffices for strict majority. Send this one list for the named class. On a legal remaining question, a majority of its labels gives the correct bit under $`D_2`$. The reader uses the same rule for all classes without seeing the index.

**Global record.** Now $`a=\eta`$. Put $`\rho=1-2^{-\eta}`$ and $`\xi=\rho/4`$. Every support has mass at least $`\rho`$, so $`\nu(H_z)\ge3\rho/4`$. Use error $`\rho/8`$. The reader evaluates $`D_2(\cdot,z)`$ on the transmitted list and uses any bit of frequency strictly greater than $`1-\rho/2`$. If permitted, this is correct because the true answer occurs on at least a $`5\rho/8`$ fraction.

Let $E$ consist of the permitted questions of this record where neither bit passes the test. Two bounds hold simultaneously.

1. For each $`z\in E`$, its empirical fraction of witnesses is at most $`1-\rho/2`$, so $`\nu(H_z)\le1-3\rho/8`$. The original mass missing $z$ is at least $`(1-\xi)3\rho/8\ge\rho/4`$. Hence (2) gives

```math
\omega(T_z)\le D:=\log_2(4/\rho)/\eta.
```

2. Let $`I=\bigcup_{z\in E}T_z`$. Assign to each $`i\in I`$ any $`z\in E`$ with $`i\in T_z`$. At least a $`\rho/2`$ fraction of list positions have labels absent on that question. For each such position with label $l$ the index contributes to $`m(F,E_l)`$. Averaging (3) over positions gives

```math
(\rho/2)\,\omega(I)\le k,\qquad
\omega(I)\le L:=2k/\rho=O_\delta(b).
```

The first bound controls one question even if it uses very many tiny weights. The second controls the union, counting a shared index once.

## 4. A public coloring for each record

We give a short metric argument using the probability $`\mu`$. It needs only (1) and (2), and replaces the two-step neighborhood test of [the earlier coloring proof](https://github.com/amcnamara/research-complexity/blob/a4f422263930c0611876ffc7241d935f7644f21e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/upper.md#2-even-small-intersections-can-be-treated-as-edges).

Choose a constant integer $`d_0\ge1`$ with $`2^{-\eta d_0}\le\rho/4`$ and set $`T=\rho/(4d_0)`$. Join questions whose supports have intersection mass at most $T$. This graph has no loops. The open neighborhood of each question has triangular length less than $`d_0`$. Otherwise a list of $`d_0`$ neighbors covers at most $`d_0 T`$ of the center's support, while the mass missing all the listed questions is at most $`2^{-\eta d_0}`$. Their sum is less than $`\rho`$.

Take a maximal set of centers at pairwise distance greater than $`T/4`$, with distance the mass of symmetric difference of supports. Assign each question a center within $`T/4`$. The graph induced by centers has bounded degree depending only on $`\delta`$. For $n$ separated neighbors take $`s=\lceil (4/T)(1+2\ln(n+1))\rceil`$ independent samples. With positive probability every pair differs on at least one sampled position by a union bound. On the other hand there are at most $`(s+1)^{d_0}`$ different traces. For a given trace choose positions outside it successively so that a neighbor hits the new position and misses all preceding ones. There are at most $`d_0`$ choices in the list by triangular length, and the union of traces missing them is the given trace. Therefore $`n\le(s+1)^{d_0}`$, bounding $n$ by a constant.

Color the centers greedily and use their colors on all questions assigned to them. An intersection of mass at most $`c=T/2`$ would give center intersection of mass at most $T$ by the two distances, forcing distinct adjacent centers. Thus every same-color pair, repetitions included, has intersection mass at least $c$.

## 5. The common report

For each record and each of its boundedly many public colors apply [the repair lemma](repair.md) to that color's part of $E$, using $`U_i\cap F`$, $`T_z`$, $I$ and the constants above. The simultaneous miss hypothesis follows from (1) and (2). Unit coverage inside $F$ is retained. On a permitted question $`t_z(l)=D_2(l,z)`$ is constant on $`h(A_z)`$. Thus the repair rule works whenever the reader needs it, using $`O_\delta(b^2)`$ bits per color.

The question alone selects the record and its color, or the residue. Whether to use repair in a record is decided by the transmitted votes. All fields, including empty ones, have public fixed lengths. There are $`O_\delta(1)`$ records with $`O_\delta(1)`$ colors each, each vote list costs $`O_\delta(b^2)`$ bits, and only one list is needed for the residue. This gives the claimed $q$. All selections use public tie breaking, so no randomness, weight descriptions or first-message identifiers are needed at the reader.
