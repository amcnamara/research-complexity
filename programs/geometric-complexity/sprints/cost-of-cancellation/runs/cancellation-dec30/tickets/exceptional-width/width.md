# Charging exceptional width through changes of price

## Result

Take a single positive system [as in (6)](count.md) for $`X=C_n+H`$ on **all real prices**, with an arbitrary polytope $H$. Write $G(w,x)$ and $F(w,x)$ for its good and exceptional contributions. Let $`|J|=o(n^3)`$ and let $e$ be the number of exceptional products. There are no assumptions on the column choices or the cost of $H$. Put $D=n(n+1)/2$.

For a finite price list $`\mathcal R`$, take functions of $`w\in\mathcal R`$ modulo the subspace of functions $`w\mapsto w\cdot v`$ for fixed $`v\in\mathbb R^D`$. For columns $x,x'$ use the classes of

```math
                 F(w,x)-F(w,x') .                                    \qquad (11)
```

Let $k$ bound the dimension of their span. One can use all columns and all prices for this parameter. Below it suffices to measure it on **one tied face**, on a finite list of prices chosen after the addition and system are fixed. In fact it suffices to bound it on the separate chains of columns specified in step 4, taking the maximum over profiles.

**Claim.** There are integers $`t,m=\Theta(n)`$ for which

```math
                    2^e m^k\ \ge\ (m!)^t .                             \qquad (12)
```

In particular $`e+k\log_2 m=\Omega(D\log D)`$. If $k=o(D)$ this gives the requested $`\Omega(D\log D)`$ **exceptional** products, even if the good slots already exceed the counting bound. If $`e=o(D\log D)`$ then some chain family must have $`k\ge(1-o(1))tm`$. This is a requirement of large variation **after removing all price-linear column differences**. The previous ordinary rank test cannot distinguish these alternatives.

For the special case

```math
               F(w,x)=h_B(w)-w\cdot b(x),                              \qquad (13)
```

with one arbitrary polytope $B$ and one selection of points, $k=0$. The conclusion also holds for a sum of such tables, even with unrelated selections, and with a shared price function in place of $`h_B`$. There is no requirement that $B$ be a summand of $H$ or that the slack of $H$ itself factor cheaply. In particular, adding a box and designating its ordinary slack as all the exceptions cannot circumvent (12) on all real prices. This differs from its behavior on [the prescribed normal cones](cones.md).

## 1. Localize on one face with paired labels

Use [the support reduction](../broken-symmetry/descent.md#3-spend-the-original-pair-multiplicity) at `99aafda93981300a3951a9304f5c920f38526d2a`. Eventually $`|J|\lt\binom n3`$ and every good slot has support of size at most two and is fixed by even relabelings fixing that support pointwise. There are $T$ slots over a given unordered pair and at most $T$ pair-supported orbits. In particular $`T\binom n2\le |J|`$, so $T=o(n)$.

Use $`M=\lfloor n/2\rfloor`$ groups of two labels, indexed cyclically. Let $`N_i`$ count the selected bits in group $i$ and let $`\rho(i,j)`$ be undirected cyclic distance. Price by

```math
 -\sum_i(N_i-1)^2+\sum_{i\lt j} p_{\rho(i,j)} N_iN_j,\qquad |p_\ell|\lt 1/(4D),\quad 1\le\ell\le\lfloor M/2\rfloor .              \qquad (14)
```

Use representatives from zero to $M-1$, drop constants and reduce bit squares. The price $q(p)$ has active singles one, group-internal pairs $-2$ and between-group pairs $`p_{\rho(i,j)}`$. An unused label has zero prices. Every word with one chosen bit per group ties for maximum, and every other word loses since the perturbation has magnitude at most $1/4$. This is the paired case of [the circle argument](../broken-symmetry/circle.md).

There is an open parameter box on which the **whole** maximizing face of $H$ is constant. Avoid the finitely many tie hyperplanes of distinct affine score functions on its vertices. Identical functions cause no problem. Choose one interior parameter $`p^0`$ and one small positive step in each single parameter separately, giving $`1+\lfloor M/2\rfloor`$ choices. Write $Y$ for the common maximizing face of $X$ at these prices. Let $`\mathcal R_0`$ include these prices and their label translates. Only the four translates per group pair below and the original prices are needed. In particular the steps may depend on $H$, with no bound on their denominators.

For a pair orbit $o$, the coefficient at a primary price is constant over the slots on a pair of any given distance, including the two possible orientations. Permutations inside groups and dihedral motions move any ordered placement to another of the same type. Match the parity of the map transporting the slots by a swap in a third group. The two maps then differ by an even permutation fixing the support pointwise. Write $`a_o(p)`$ for the within-group value and $`c_{o\ell}(p)`$ for distance $`\ell`$. The same description holds on the relabeled patterns by equivariance.

## 2. Four rows leave a dense graph

Use formal changes of columns on $Y$, that is, finite real combinations $`\Delta`$ of its point columns with coefficients summing to zero. Interpret the columns by a fixed convex representation in vertices throughout. Suppose the exceptional change is linear in price on $`\mathcal R_0`$. Thus, for some $b$,

```math
        \Delta F(w)=-w\cdot b,\qquad \Delta G(w)=-w\cdot v,\qquad v=\Delta x-b .                   \qquad (15)
```

Consider **all** such changes and all possible choices of $b$ at once. No descent to a new table is taken.

For two groups with labels $a,b'$ and $c,d$ at distance $`\ell`$, set $`V=e_{ac}+e_{b'd}-e_{ad}-e_{b'c}`$. Call this pair of groups live if $`V\cdot v\ne0`$ in some (15). For each $o$ let $`Z_o`$ be the alternating sum with signs $+,+,-,-$ of the changes of the column entries aggregated over the slots of that orbit on each of these four supports.

Relabel a price (14) by exchanging $b'$ and $c$. Now $a,c$ and $b',d$ are the two internal pairs. Use the four choices of further toggling $a,b'$ and $c,d$ with signs $+,-,-,+$. The mixed price is $`(-4-2p_\ell)V`$. The mixed good coefficients vanish except on supports containing one end from each toggle. Indeed a toggle away from the support can be made even by composing with a transposition within an unmarked group of the source pattern. The remaining coefficients are $`\pm2(a_o(p)-c_{o\ell}(p))`$. Every original cross term is zero on $Y$ by nonnegativity and tightness at $q(p)$. In particular $`c_{o\ell}(p)Z_o=0`$. Applying the signed sum to (15) gives

```math
                   (2+p_\ell)V\cdot v=\sum_o a_o(p)Z_o .              \qquad (16)
```

Only price rows were moved. The witness for a given live pair, including the $`Z_o`$, is fixed over all parameter steps.

Choose one witness per live distance. Subtract the equation at $`p^0`$ from those at the single-axis steps. The matrix of readings on the live distances is diagonal with nonzero diagonal and factors through the list of within-group coefficients. Thus at most $T$ distances are live. See `inside` and `live` in [Width.lean](Width.lean).

Delete every pair at one of those distances. Each group loses at most $2T=o(M)$ neighbors. On the remaining edges **every** vector $v$ in (15) has zero pair contrast, independent of the choice of representation. Call the graph of remaining edges $L$.

## 3. Keep independent orders on this graph

Designate one group $r$ as reference and retain its neighbors. Their induced graph has $N=(1-o(1))M$ vertices, each missing $o(N)$ neighbors. On a paired word in $Y$'s target summand, write $`s_i\in\{-1,1\}`$ for the difference of its two bits. The contrast of groups $i,j$ is $`s_i s_j`$. Thus the graph's single bits and available pair products are obtained by the affine readings

```math
 z_i=(1+s_i s_r)/2,\qquad z_i z_j=(1+s_i s_r+s_j s_r+s_i s_j)/4 .                             \qquad (17)
```

Every bit pattern occurs. Here the products $`s_i s_j`$ always mean **linear readings of the pair coordinates**, even on the other summand. Pull back graph prices by their linear parts, all supported on the retained contrasts. The constants in (17) do not affect maximizers or differences.

The following dense graph construction gives $`t=m=\lfloor N/4\rfloor`$. Choose $t$ selectors $`y_i`$ and $`\lfloor N/3\rfloor`$ payload bits $`x_j`$. For each selector choose $m$ of its payload neighbors, a set $`B_i`$. Their orders will vary independently. Extra vertices supply the binary digits of an address with $`\lceil\log_2 t\rceil`$ bits and of a threshold $h$ with $`\lceil\log_2(m+1)\rceil`$ bits. Each digit is represented by a disjoint connected set of copies adjacent to every vertex outside the set.

To see existence, for each digit choose a fresh center in the reserve and $`\lceil3\log_2 N\rceil`$ of its fresh reserve neighbors. The pool has size at least $N/3$ for large $N$ since all earlier choices use $`O(\log^2 N)`$ vertices. Every vertex misses at most a quarter of the pool including itself. For uniformly chosen neighbors without replacement, the chance of missing any given vertex is at most $`4^{-\lceil3\log_2 N\rceil}`$. A union bound gives a valid choice. Only existence is needed. The support test uses no randomness.

Use the following prices in lexicographic order **inside the initial tied face**.

1. Penalize disagreement between each copy and its center by minus the square of their bit difference. At maximum each digit agrees across its copies. Its products with every required external bit or other digit can now be read on an available edge.
2. Give the selectors distinct binary addresses. Price by $`\sum_i y_i(1-2d_i)`$, where $`d_i`$ is the Hamming distance from the represented address to that of selector $i$. This is a quadratic price because $`d_i`$ is affine in the address bits. The maximum one requires exactly the matching selector, with no others active. Unused addresses give at most zero.
3. Let $R$ be the largest represented threshold and $A=2R+1$. For any independent ranks $`\pi_i(j)`$ from one to $m$ on the sets $`B_i`$, use

```math
 -h^2+\sum_j(2h-A)x_j +\sum_i\sum_{j\in B_i}\big(A-(2\pi_i(j)-1)\big)y_i x_j .        \qquad (18)
```

All single and pair entries required in (18) are available. With selector $i$ active, every bit outside $`B_i`$ has strictly negative coefficient. For a set of $s$ active neighbors the score is at most $`-h^2+2hs-s^2=-(h-s)^2`$, with equality precisely for the first $s$ labels. Thus the maximum zero keeps every prefix at its own length, and no other active set. Unused bits can be fixed arbitrarily.

Take one real price $`u_\pi`$ for the primary row at $`p^0`$ followed by these three tests. Use successive sufficiently small positive steps, common over the finite profile list. Earlier strict losses remain strict on the finitely many vertices of each summand. This gives the specified lexicographic faces simultaneously in the sum and each summand. Write $`\delta\gt0`$ for the coefficient of (18). The only changes to the primary price are linear combinations of the retained contrasts. All the new prices use the same system.

## 4. Charge the exceptional products once

Set $`\mathcal R=\mathcal R_0\cup\{u_\pi\}_\pi`$. For any reference profile $`\tau`$ choose one point of $H$ maximizing $`u_\tau`$. For each selector $i$ and length from zero through $m$, take a realizing word for the corresponding prefix of $`\tau_i`$ at that threshold. Add the chosen point to each word. These are columns on $Y$ maximizing $`u_\tau`$. Keep their simultaneous values at every price in $`\mathcal R`$.

Use the space of changes spanned by differences of successive columns within each of these $t$ chains. Map a change to the class of its exceptional function on $`\mathcal R`$ modulo price-linear functions. Denote the rank by $`k_\tau`$. For any element of the kernel take a representation as in (15) valid on $`\mathcal R`$. By step 2 all the retained contrast readings of $v$ vanish. At the primary price $`\Delta G=0`$ by tightness. Hence $`\Delta G(u_\pi)=0`$ for **every** $`\pi`$, since these prices differ from the primary by retained contrasts. Thus the array of good readings on the successive differences, with rows $`\pi`$, has rank at most $`k_\tau`$. This is one kernel inclusion. There is no summing of ranks over choices of $`\tau`$.

Partition the profiles by the support of the exceptional **row** coefficients $`c(u_\pi)`$. There are at most $`2^e`$ classes. Take one representative $`\tau`$ in any class. At every chosen column in its chains all active exceptional terms vanish individually by tightness at $`u_\tau`$. They therefore vanish also for every other profile in this class. It follows that successive differences of full slacks for these profiles equal the good readings just bounded.

At position $a$ of the reference chain for $i$, let $j$ be the label added. The difference of slacks, current minus previous, equals

```math
                         2\delta(\pi_i(j)-a).                          \qquad (19)
```

Indeed the first two graph prices and the primary are tied. In (18) the term $`-h^2+2h\sum_j x_j`$ increases by $2a-1$ and the new odd cost is $`2\pi_i(j)-1`$. The support value and the chosen added point cancel. Equation (19) determines every order. A matrix of rank at most $`k_\tau`$ has at most $`k_\tau`$ columns determining its rows. Each such position takes at most $m$ values, so the class contains at most $`m^{k_\tau}`$ profiles. This bound works for every representative, including the one with the smallest rank there. Use $`k=\max_\tau k_\tau`$ to get (12). The calculation and the class-dependent code are checked in `readRank` and `supportCode` in [Width.lean](Width.lean).

## Scope

For (13) the exceptional change function is linear on all prices, even with arbitrary choices of preimages. The same conclusion holds for the sum of a fixed slack component and a perturbation whose column changes have rank $o(D)$ on these rows. More generally the proof yields a bound on the number of profiles with $`k_\tau\le k_0`$, namely $`2^e m^{k_0}`$. The open step is excluding large nonlinear variation when $e$ lies between order $D$ and $`o(D\log D)`$. Nonnegativity and $`k_\tau\le e`$ alone do not do this.

[Finite checks](width.py) cover both slot orientations in the mixed equation, a dense graph missing two cyclic distances, and all pairs of order profiles for two selectors with different missing edges. The graph and face deductions are structural lower bounds. No support algorithm is assumed.

## Comparisons

[Aboulker et al., v2, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=2) ([journal](https://doi.org/10.1016/j.orl.2018.12.001)) contract graph edges using faces of the correlation polytope. The copies of the address and threshold digits above use that principle. The order count here survives arbitrary addition and permits a different neighbor set for each selector. This also yields an ordinary $`\Omega(N^2\log N)`$ lift lower bound after arbitrary addition for the correlation display of any graph with $N$ vertices each missing $o(N)$ neighbors, by steps 3 and 4 with no good slots and starting directly on that graph.

Compare [the selector-prefix count](count.md) and [the signed response menus](../order-span/menus.md) at `ffe7e282a6093657c8bd69a598d8df8abca59c32`. There are related dimension and multiplicity counts for linear spaces of responses in a signed graph. In (12) the code is built from one list of price coefficients of unrestricted products and a rank measured modulo linear price functions on fixed columns. The open-box step and (16) are essential for passing from that rank to the readings on the dense graph. The [previous circle bound](../broken-symmetry/circle.md) used only the ordinary rank of the entire remainder. It does not imply (12) for a slack contribution with $k=0$ but rank $D+1$.
