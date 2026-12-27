# What every successful monotone circuit must do on rows

**Unconditional structural bound.** Take the [dense law](stars.md) on any of the two-vertex-connected expanders there. It is fixed before the circuit. Let $T$ be **any** monotone test accepting every raw row, with binary AND and OR, free wires and unrestricted reuse. For each physical wire $i$, including input ports, write $`f_i(x)`$ for its Boolean value on the row of the global address vector $`x\in\mathbb F_2^E`$. Take the ordinary real Walsh expansion, with characters $`\chi_a(x)=(-1)^{a\cdot x}`$. Let $`K_i`$ consist of the frequencies of nonzero coefficients together with zero. A constant uses just zero.

For binary gate $j$ with operands $`u,w`$, put $`L_j=K_u\cup K_w`$. Then the actual rejection probability $p$ satisfies, for a constant $`c\gt0`$ depending just on degree and expansion,

```math
p\ \le\ \exp(-cv)\left(P\,4^\Delta+\sum_j |L_j+L_j|\right)
\ \le\ \exp(-cv)\left(P\,4^\Delta+4sK^2\right),\qquad (1)
```

where $s$ counts gates and $`K=\max_i|K_i|`$. Here $`L+L`$ is the set of pairwise binary sums. The law has $`v`$ vertices and $`P=\Theta_\Delta(v)`$ ports. The first inequality counts the witnesses once per **physical gate**, including when both operands are reused elsewhere. One can even take a single union of all the frequency sets in the probability bound.

In particular, if $`\log N=o(v)`$ for $`N=C_1(G)+1`$, an inverse-polynomial mass guarantee in $N$ at size polynomial in $N$ forces exponential Fourier sparsity (number of nonzero coefficients) at an intermediate wire. No assumption about classifying by a particular support guess, substitution or graph partition enters (1). The conclusion concerns the circuit's restriction to **raw rows**, even if the separator on the promise gap is redesigned.

## Two estimates for the law

Use the constants $`L,R,B_j`$ from the star construction. Write $`\delta_D(S)`$ for edges of the active set $D$ crossing $S$, also viewed as their binary indicator vector. Every sampled graph has edge expansion at least

```math
\beta=\min\{1/L,\alpha-\Delta/L\}\gt0 .
```

For a connected vertex set of size $`a\le v/2`$ in the original graph, if $`a\lt L`$ use active connectivity. Otherwise every selected center whose deletions affect the cut is within distance one of the set. Choose one point in the set at distance at most one from each such center. If there are at least two points, they are far enough apart to have disjoint radius-$`L-1`$ balls **inside the connected set**, each with at least $L$ vertices by a path to another point. The number of relevant centers is at most $`a/L`$, also true for at most one center. The boundary loses at most $`\Delta a/L`$ edges. For a general set add over its original connected components.

For any fixed edge set $Q$,

```math
\Pr[Q\subseteq D]\ \le\ \exp(-\tau|Q|),\qquad
\tau=\frac{2^{-B_R}}{3\Delta B_{2R}} .
```

Choose one endpoint for each edge of $Q$ and greedily retain at least $`|Q|/(\Delta B_{2R})`$ of the resulting positions more than $`2R`$ apart. At each retained endpoint, selection has probability at least $`2^{-B_R}`$ and omission of its designated edge conditional on selection has probability at least one third by minimum degree two. These joint events are independent. Set $`c=\tau\beta/3`$ in (1).

## A signed functional for a fixed column

Fix a connected spanning $D$ and odd demands $r$. Call a vector a **balanced cut** here if it equals $`\delta_D(S)`$ for some $`v/3\le |S|\le 2v/3`$. Define a real linear functional on all functions of the row vector by its values on the Walsh basis,

```math
\mathcal L(\chi_a)=
\begin{cases}
(-1)^{\sum_{w\in S}r_w}&a=\delta_D(S),\quad |S|\lt v/3,\\[0pt]
0&\text{otherwise}.
\end{cases}
```

This is well-defined. Equal cuts of a connected graph come only from equal or complementary shores. In particular $`\mathcal L(1)=1`$. We do not assume global positivity.

Here is the needed local property. On any frequency set $U$ for which $`U+U`$ contains no balanced cut, the matrix with entries $`\mathcal L(\chi_{a+b})`$ for $`a,b\in U`$ is positive semidefinite. Partition $U$ by cosets of the active cut space. Between classes the entries vanish. In one class choose $`a_0`$. Each $`a+a_0`$ has a unique small shore $`S_a`$ of size less than $`v/3`$. The symmetric difference $`S_a\triangle S_b`$ has size less than $`2v/3`$, and by the assumption on $`a+b`$ its size must be less than $`v/3`$. Thus each block is the outer product of the corresponding demand signs. In particular, for functions $f,g$ supported on $U$ in frequency,

```math
\mathcal L(f^2)=0\quad\Longrightarrow\quad \mathcal L(fg)=0. \qquad (2)
```

This follows by writing the left side as the sum of squared signed coefficient sums over the classes. The same sums are the first factors in the bilinear expansion on the right. The size and ordinary degree of individual frequencies can be arbitrarily large.

## Why a rejection needs a balanced frequency difference

Assume for contradiction that $T$ rejects the fixed column and that neither any $`L_j+L_j`$ nor any pairwise sum within a single input frequency set contains a balanced cut. Work in topological order. At every wire that is **zero on the column**, prove $`\mathcal L(f_i)=0`$.

For a zero input port at $w$, the corresponding tuple fails its required parity. Put $`a=\delta_D(\{w\})`$. Its row indicator $f$ satisfies $`f\chi_a=-(-1)^{r_w}f`$. The indicator's Walsh support is the entire set of subsets of its star, as follows by multiplying the one-bit indicators. It contains zero and $a$. For $`v\gt3`$, the local block property on this support gives $`\mathcal L(f\chi_a)=(-1)^{r_w}\mathcal L(f)`$ since the two character columns for $a$ and zero coincide up to that sign. This proves the claim at a port. A zero constant is immediate. We use the asymptotic statement for $`v\gt3`$.

At an AND that is zero, one operand $f$ has zero functional by induction. Since $`f^2=f`$, (2) gives $`\mathcal L(fg)=0`$ for the other operand $g$. At a zero OR both operands have zero functional. Apply (2) and use $`f\lor g=f+g-fg`$. This completes the induction. The final wire is one on every row, contradicting $`\mathcal L(1)=1`$.

Every rejection therefore requires one of the indicated fixed frequencies to be a balanced cut in the **sampled** graph. Such a frequency has weight at least $`\beta v/3`$, and its support must be contained in $D$. The containment estimate and a union bound give (1), since an input contributes at most $`4^\Delta`$ candidate pairs. There is **no** union over shores. The implication holds for each odd demand separately.

## Scope and provenance

A large spectrum is possible at small gate cost. At each edge one can read the address on rows by OR of the ports at one endpoint carrying address one. An AND over $m$ edges has $`2^m`$ nonzero coefficients on rows at total cost $`O_\Delta(v)`$. Adding dead logic cannot invalidate the argument, which can be run just on the output cone. Even so, (1) alone does not give a size bound for arbitrary tests, or compare $`C_0`$ with $`C_1`$.

The signed small-shore rule is classical Tseitin pseudoexpectation machinery. Compare [the Grigoriev lower-bound presentation, discussion of Tseitin instances](https://www.sumofsquares.org/public/lec03-2_lowerbounds_csp.html) and the [earlier local consistency argument, SW-TSEITIN](https://github.com/amcnamara/research-complexity/blob/e8452e3c565e750bec0821198d2f402492a59690/branches/semantic-walsh-rank.md#sw-tseitin-a-proof-width-lower-bound-for-the-enlarged-local-cone). Here the small objects are the **lists of Fourier differences of two physical operands**, with no bound on their degree. A single distribution of connected slope masks makes fixed balanced differences unlikely. No priority claim is made.
