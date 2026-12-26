# Changing the polynomial guess menu can also fail

[The obstruction in (13)–(20)](obstruction.md) fixes the entry and menu as requested. Here is a stronger stress test. There is one supplied signed DAG that passes the random test on the whole anchor law with a single guess. For any polynomial menu of pairs $`c,J`$ fixed before drawing the old word, outside a set of old words of superpolynomially small mass **every** partition up to the block count below has an erasure killing all copies using that menu. The exceptional words can depend on the menu. In particular this applies to polynomial lists of menus by taking their union.

The restriction to copies of the supplied DAG matters. Dropping the extra gates is a valid redesign and gives a small decision.

## Demands that need several rescues

Use (7) and put

```math
 j=\lceil\log_2 g\rceil,\quad d_0=h+j-1,\quad t_0=d_0-g=t+j-1,\quad
 P_0=\binom{d_0}h=2^{O(\log^2 g)} .
 \qquad (21)
```

Use sufficiently large $g$. Replace (13) by

```math
 B_1=\left\lfloor
 2^{\min\{g^{3/2},\ (Ag h+t_0\log_2 g-\log_2 P_0-12\log_2 g)/(t_0+1)\}}
 \right\rfloor .
 \qquad (22)
```

Again $`\log_2 B_1/g\to\infty`$ for $`t=o(g)`$. For $`t=\Theta(g)`$ this gives $`\log_2 B_1=Ag h/t+O(\log g)`$. Since $`\log_2 P_0=o(g)`$ and $`t_0=O(g)`$, also $`\alpha B_1=2^{\Omega(g)}`$.

On $`M_1'=d_0^3 B_1`$ labels take $`H_1=\lfloor\alpha^{-h}/(32P_0)\rfloor`$ independent uniform demands of size $`d_0`$. The following two properties again hold simultaneously for one list.

1. Every $`|I|\lt h`$ has total completion bound at most $`1/2`$, summing over **all** $h$-subsets of all demands.
2. Every colouring in $`B_1`$ colours puts a whole demand on at most $g$ colours.

For the first, for a demand $D$ use

```math
 Z_D=\sum_{\substack{Y\subseteq D\\ |Y|=h}}\alpha^{|Y\setminus I|}
 \le P_0\alpha .
 \qquad (23)
```

The summands inside one demand may be dependent. By symmetry a uniform $h$-subset of the uniform demand is a uniform $h$-subset of the full label set. Thus (16) gives mean at most $`2P_0\alpha^h`$ for (23). Apply (17) to the **independent demands**, with $`P_0\alpha`$ in the exponential moment denominator. The mean total is still at most $`1/16`$. The upper tail $`\exp(-3/(8P_0\alpha))`$ beats the number of challenges since $`1/(P_0\alpha)=2^{\Omega(g)}`$.

For the second, (18) applies with demand size $`d_0`$. The probability of using at most $g$ colours is at least $`(g/B_1)^{t_0}/2`$ by the ordered sampling calculation. Now $`B_1^{t_0+1}\le \alpha^{-h}g^{t_0}/(P_0g^{12})`$. Thus (19) holds with $`B_1,d_0`$ in the outside factor and logarithmic cost. This proves the two properties.

## One address per label

Use [the anchor law and entry](obstruction.md#realisation-on-the-given-outside). Instead of one pair per abstract label, give it a private bin with $`L_1=2^b`$ pairs and another $b$ address pairs. Take the largest $b$ with $`M_1'(2^b+b)\le k-1`$. Since $`M_1'=2^{o(g^2)}=v^{o(1)}`$, we have $`L_1=v^{1-o(1)}`$. Choose all bins disjointly before seeing the old word. This uses the [earlier address test](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#different-events-on-the-lifts).

For each label OR over its addresses, with the following two requirements per term. Require the indicated high anchor link on each address pair, and the usual pair absence test on the addressed pair. For each demand require **at least** $j$ of its label tests to pass, and AND all requirements into the original sound positive decision. Using binary prefix thresholds, an additional

```math
 O(rD_{\mathrm{phys}}^2+r^2+M_1'L_1(b+1)+H_1 d_0^2)
```

gates suffice, including the signs and the fixed checks. This is polynomial with the same optional positive decoder as in (20).

Let $`z_i(x)`$ be the low link in the addressed pair for label $i$. For every compatible guess $`c\in x,\ J\cap x=\varnothing`$ the positive thresholds expose exactly the true address, including if $c$ itself is an address link. A high group can never pass the absence threshold. On the addressed low group the test passes exactly when $`z_i(x)\notin E\setminus J`$. The guess fixes the group genuinely on $J$. On a genuine lift at weight $a$, incompatible guesses fail the guards.

With the original fixed high cross link and $`J=\varnothing`$, a demand fails exactly when at least $h$ of its selected low labels are erased. Apply (23) and the first property to the preimage of any challenge under $`z_i(x)`$. This gives random acceptance probability at least $`1/2`$ for every word, on the original menu.

## Any fixed polynomial menu

For one fixed set $J$, consider its anchor links in a bin's $`L_1`$ candidate pairs. If $J$ guesses both links of a pair, compatibility is impossible. Otherwise suppose it guesses one link each on $`c'`$ different pairs. In order that $J$ be compatible and contain this label's addressed low link, all $`c'`$ guesses must be absent and the independent address must choose one of those pairs. Ignoring further requirements on $J$ gives probability at most

```math
 \frac{c'}{L_1}2^{-c'}\le\frac1{2L_1}.
 \qquad (24)
```

Use these necessary events only. They are independent across bins. Even if other guesses constrain address pairs, dropping those constraints is an upper bound. A union bound over $j$ labels and the polynomial menu gives

```math
 \Pr_x[\exists\text{ compatible guess fixing at least }j
           \text{ selected low links}]
 \le \mathrm{poly}(N)\binom{M_1'}j (2L_1)^{-j}
 = N^{-\omega(1)} .
 \qquad (25)
```

Here $`\log_2(2L_1/M_1')=\Theta(\log N)`$ and $`j\to\infty`$.

On every other word take **any** partition. Its colours on the selected links put one demand in at most $g$ blocks by the second property. Erase those blocks. For that demand every passing guess needs at least $j$ selected links in $J$. None is available. Thus no distribution on the menu and no choice of positions and proofs can supply the missing erasure on this word. This final argument concerns the menu of guesses **inside (40)**. It gives no lower bound for arbitrary gates supplied independently for (14).

[Menu.lean](Menu.lean) checks the threshold equivalence, the required rescue count and the numerical bound in (24). [menu.py](menu.py) tests the support and address calculations.
