# A two-level control with larger observations

The [previous control (14)](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/boundary.md#two-populations-of-known-size) uses positive omission thresholds to simulate complementary bits on a fixed population. Its population counts change here. We give a new control valid for **every relabelling** of [the present family](mirror.md), any permitted partial advances and support updates, and zero or one deletion anywhere inside $C$. The initial support edges remain present. All updates stay within the specified degrees. The control will fail on an isolated half-clique.

Use the following positive bits, with each sum over labels $`z\ne i`$. Let $`M=s+(10d+4)+(4d+2)`$.

```math
\begin{aligned}
U_i &= [d_i\ge v-1],\qquad A_i=[d_i\ge s+14d],\\[0pt]
J_i &= A_i\land\left[\sum_z U_z\ge s\right]
               \land\left[\sum_z x_{iz}A_z\ge s+1\right],\\[0pt]
Q_i &= [d_i\ge s+6d+1]\land\left[\sum_z A_z\ge M\right]
               \land\left[\sum_z x_{iz}J_z\ge1\right].
\end{aligned}
\qquad (8)
```

Here $`U_i`$ is a bit at label $i$, unrelated to the names of the companion classes.

* Exactly $s$ vertices are universal. The other residual degrees are at most $`32d`$.
* The high bit $`A_i`$ selects the universal vertices, all $`10d+4`$ helpers and the $`4d+2`$ stage copies in the common bank. Helpers have residual degree at least $`16d`$. Even before a stage copy's full exposure it has its entire initial support segment, of length at least $`16d-2d`$. Every other copy and every core or matching vertex has residual degree at most $`12d+2`$. The two sets supporting the helpers have residual degrees $`4d+4`$ and $`6d`$, the set supporting the bank at most $`9d`$, and private banks at most $d$.
* Omitting $i$ from the first count for $`J_i`$ excludes precisely the universal vertices. Every true helper has some high residual neighbor. Stage and unreserved triple helpers see other parts, and reserved helpers see the opposite reserved class. The stage copies have **no** high residual neighbors, since they only see matching vertices and support vertices. Thus $`J_i`$ identifies exactly the actual helpers.
* Omitting $i$ from the count with cutoff $M$ excludes precisely the high vertices. The only remaining vertices seeing a helper are the core and the two sets supporting the helpers. Both support sets fail the degree cutoff. Each core vertex has at least $`H-2+2d\ge6d+1`$ residual neighbors even after a deletion, using opposite stages for main and companion vertices and the corresponding stage color for each remainder vertex. Thus $`Q_i`$ identifies the core exactly.

Take the nondecreasing rank

```math
R_*(x)=\left[\sum_{i\lt j}x_{ij}Q_i Q_j\ge\binom H2\right].
\qquad (9)
```

By uniqueness of the candidate clique this equals the answer throughout the promise. Use one true raw guard at rank one named zero and one at rank zero named $n$. One positive test suffices for the rank-one cut. This test combines information from other rows through (8), so the profile comparison in (5) does not apply.

Charge at most $`2k^2`$ binary gates per table of all count cutoffs on $k$ inputs. At each vertex one degree table and four further count tables suffice. Include two families of edge masks and four binary conjunctions per vertex. The final count costs at most $`2n+2n^2`$ gates including its masks. Thus the scalar answer costs at most

```math
10v(v-1)^2+2v(v-1)+4v+2n+2n^2=O(n^2)
```

positive gates, with no ordinary source on this promise. The bit remains increasing on the full cube. For an $h$-clique with every other vertex isolated all degrees are at most $`h-1=s+5d-1`$. Every $`Q_i`$ vanishes, so this yes has rank zero and only name $`n\gt\binom h2`$. This violates the full-cube directional requirement. The same example fails [the earlier control](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/boundary.md#a-paid-two-level-rank-and-its-failure) as well.
