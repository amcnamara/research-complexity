# One-site probes rule out a cheap cut on every realization

There is a linear-size positive map to the prescribed physical slots for which [the joint bound (13)](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/joint.md) holds for **all** admissible sparse realizations, cuts and positive redesigns. Even the term $`(r+e_B)/m`$ suffices. Hence a proof finding one cheap realization and cut in every linear map cannot work from size alone.

## Same experiment and costs

Use [the three-slot sequence](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) with $`0\lt\delta\lt 1`$ fixed, $`b=\lfloor\log_2 h\rfloor`$ and $`t=\lfloor\delta h/b\rfloor`$. Use the [original site flags](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names) $z$ and all other flags $u$, of respective lengths

```math
M=t\lfloor\sqrt{b/C}\rfloor^2=\Theta_\delta(h),\qquad N=3bt-M.
```

Here $C$ is the fixed split count. Put $`D_0=\log_2 b`$, $`J=\log_2 D_0`$, $`m=\lfloor hJ^3/D_0\rfloor`$ and $`B=\lceil D_0^2\rceil`$. In [the sparse experiment](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md) choose one word $u$ per system of $m$ disjoint nontrivial simple paths of length at most $`\lceil C_0J\rceil`$ in the logical unit graphs. The logical product on the **entire** site cube must then be the AND of the endpoint disjunctions. Write $U$ for the resulting set of words. This permits different systems to use the same word when they give the same function.

The only fact needed about $U$ is

```math
|U|\ \ge\ \binom{\lceil M/18\rceil}{m}.
\qquad (1)
```

Indeed the unit graphs have maximum degree eight and no isolated points for large $b$. A maximal matching covers all points by the closed neighborhoods of its endpoints. Take systems of $m$ edges from that matching as in [the earlier mask test](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/masks.md). Different choices have different sets of essential sites. Therefore they require distinct control words regardless of how paths, duplicates, padding and spare guards are realized. Here $`m=o(M)`$.

Use [the original cut convention](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/cuts.md#removing-shared-signals-at-the-cost-of-positive-certificates). Substitute one independent bit per cut signal at all uses, including outputs. Count by $q$ the gates of any common binary positive circuit on $z$ making all nonconstant remaining slot sections available as signals for $`u\in U`$ and all independent cut settings $v$. Count by $`e_B`$ the distinct remaining slot functions on this domain with more than $B$ nonconstant sections. The certificate cost $r$ bounds the number of high sites that must be held high to keep the **actual** cut vector unchanged under lowering, jointly for the whole cut. For the proof it suffices to assume that bound at the all-high site word for each $`u\in U`$.

## A map on actual matching edges

Partition the sites into $`d=\lfloor M/2\rfloor`$ data sites and $`M-d`$ tags. Arrange the $N$ controls into $`a=\lceil N/d\rceil=O_\delta(1)`$ rows of $d$ positions, padding the last row with ones. Divide the tags as evenly as possible into $a$ disjoint sets $`T_l`$. Their minimum size $`s=\lfloor(M-d)/a\rfloor`$ is $`\Theta_\delta(h)`$. Compute

```math
H_l=\bigwedge_{i=1}^d (u_{li}\lor z_i),
\qquad
Y_{lj}=H_l\land z_j\quad(j\in T_l).
\qquad (2)
```

Install the outputs on different edges of a fixed physical perfect matching. Set its other edges high and all other slots low. Such a matching exists by the split construction, and $`M\le tb\lt h`$. This uses at most $`a(2d-1)+M-d=O_\delta(h)`$ binary positive gates in one DAG with free constants, wires and fan-out. No NOT gates or extra inputs are used. The map is fixed before choosing $U$.

All displayed slots can matter to the physical answer. With every site high it accepts, and lowering just tag $j$ makes it reject for **every** $u$. This last test also proves failure of the desired full identity. On $U$ the logical product still accepts with any one site lowered, since each disjunction has two distinct endpoints. The example concerns the power of (13) as a size test.

## Recovering controls despite independent cut bits

Use **any** positive implementation of these slot functions, even one agreeing only for $`u\in U`$ and all $z$. Let $`g_u(z)`$ be its actual vector of cut signals and $`P_{lj}(z,u,v)`$ the output after replacement. Substituting $`v=g_u(z)`$ recovers the old answer by topological evaluation, including for nested cuts. For each $u$ set

```math
v_u=g_u(\mathbf 1),\qquad f^u_{lj}(z)=P_{lj}(z,u,v_u).
```

This is a permitted section even if the choices of $v$ used in counting are fully independent. Let $`R_u`$ be one joint certificate at the top of size at most $r$. Write $`w^i`$ for the top with just site $i$ lowered. For $`i\notin R_u`$, the cut values at $`w^i`$ are exactly $`v_u`$. Thus

```math
f^u_{lj}(\mathbf 1)=1,\qquad
f^u_{lj}(w^i)=
\begin{cases}
u_{li} & i\text{ a data site},\\[0pt]
0 & i=j,\\[0pt]
1 & i\text{ a different tag}
\end{cases}
\quad (i\notin R_u).
\qquad (3)
```

Only probes outside the certificate are used. No assertion is needed about the section on other inputs. For **one** fixed $`u_0\in U`$, all outputs whose tags avoid $`R_{u_0}`$ are pairwise distinct as remaining functions, by probing the corresponding tag at this same $`(u_0,v_{u_0})`$.

Let $`A_{lj}`$ count the distinct sections $`f^u_{lj}`$ over $`u\in U`$, including the possible constant one. Choose **one fixed tag per row** $`j_l\in T_l`$. For any integer $`k\le d`$ bounding $`|R_u\cap [d]|`$ for every $u$, we have

```math
|U|\ \le\ \left(\prod_{l=1}^a A_{l j_l}\right)
\binom{d}{k}\,2^{ak}.
\qquad (4)
```

To specify $u$, give the tuple of chosen sections, a single $k$-subset of data sites containing the data portion of the certificate, and the $a$ control bits at each of those $k$ sites. Pad the subset arbitrarily. Probe at every other data site in (3) to restore the whole array. This is injective even though both the sections and the exceptional set may change with $u$. In particular the cost of describing the **positions** of the certificate occurs just once.

## Consequences for the simultaneous test

Fix any $`0\lt\epsilon\lt1`$. Suppose $`r\le(1-\epsilon)m`$ and take $`k=\lfloor(1-\epsilon)m\rfloor`$. Put $`L=\log_2(M/m)=J-3\log_2 J+O_\delta(1)`$, which tends to infinity. By (1), $`\log_2 |U|\ge mL-O(m)`$. The cost $`\log_2\binom d k+ak`$ is at most $`(1-\epsilon)mL+O_\delta(m)`$ by $`\binom d k\le(ed/k)^k`$ and boundedness of $`x\log_2(1/x)`$ for $`0\lt x\le1`$.

Choose a tag minimizing $`A_{lj}`$ in each row. By (4) some row has

```math
\min_{j\in T_l} A_{lj}\ \ge\ 2^{\epsilon m L/(2a)}
\qquad (5)
```

eventually. At most one of these sections per output is constant. Every output in this row therefore exceeds $B$ nonconstant sections. By (3) at least $`s-r`$ of these are distinct remaining functions. Even if one identifies functions agreeing on the restricted domain, this gives

```math
e_B\ge s-r=\Omega_\delta(h),\qquad
q\ge 2^{\epsilon m L/(2a)}-1-M.
\qquad (6)
```

The second inequality counts signals at just one output, allowing the $M$ input wires free. In particular, uniformly over the allowed choices,

```math
\liminf_{h\to\infty}\frac{r+e_B}{m}\ge1 .
\qquad (7)
```

Indeed for fixed $`\epsilon`$ either $`r\gt(1-\epsilon)m`$ or $`r+e_B\ge s\gg m`$ eventually. The conclusion still follows if only the sections at $`v_u`$ are counted. Counting all independent cut settings only strengthens it. This refutes the proposed universal cheap cut even without relying on a lower bound for $q$.
