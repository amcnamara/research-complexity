# Shared information in a repeated-read certificate

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

A global choice of almost linear length can be allowed alongside arbitrary group fields. In particular, it is insufficient to make every supplied bit the sum modulo two of a local field and an arbitrary combination of a shared set of $`p/\log^A p`$ parity bits, for a sufficiently large fixed $A$. There is **no charge per group for a parity bit**. The argument does not require a small circuit for undoing the mixing. The main step is to expose a random subset of the groups and record a controlling port of a large gate only if that port meets the subset.

## Precise statement

Use the [simultaneous read test](../bit-short-fields/reads.md#exact-test). Write $`b=2^k`$, $`p=b^2`$, $`w=\log_2 p=2k`$. The $p$ row pins carry high names $`h_i`$, low names $`z_i`$ and reports $`y_i`$. There are $p$ public table bits $`X_{g,j}`$. Every acceptance with any supplied string must imply

```math
y_i=X_{h_i,z_i}\quad\text{for every row }i. \qquad (1)
```

Test balanced $h$ with $`b/2`$ occurrences per high name in each half. Conditional on $h$, the $b$ groups $`Z_g`$ are independent. Each consists of a uniform $b$-bit table and two independent uniform permutations of $`0,\ldots,b/2-1`$ on the respective rows. Supply the true reports for sampling. Soundness applies in particular when a single name changes, including outside this distribution.

The same Boolean circuit of depth $d$ for all $h$ uses unbounded AND, OR and signed wires. Count all predecessor and output ports with multiplicity, $`W\le p w^c`$ for fixed $c$. Arbitrary extra controls can depend on $h$ alone, with their uses paid. Include a last gate testing acceptance. The layout of the circuit is fixed before $h$. No uniformity is needed.

For each $h$ take any family of recipes indexed by a global choice $v$. For fixed $`h,v`$ each of the $q$ supplied bits is an arbitrary function of a fixed set $`J_j`$ of at most $`s\le w^a`$ groups for fixed $a$. The sets, all these functions and constant parts can vary with $`h,v`$. Count

```math
I=\sum_{j=1}^q |J_j|.
```

This is a parameter of the **residual** description. It has no terms for the number of groups affecting the choice $v$. A recipe can be used on any subset of the samples. Call a sample covered when a recipe produces an accepting witness. Neither this family nor its choice rule is a circuit input unless explicitly printed. The verifier need not check the recipe.

**Claim.** Constants $`A,\eta,\lambda\gt0`$ depending only on $`a,c,d`$ suffice for the following statement. For a $`1-o(1)`$ fraction of balanced $h$, simultaneously for every family of at most $`2^{p/w^A}`$ recipes with

```math
 I\le \eta p w^2/\log w, \qquad (2)
```

the covered fraction is at most $`2^{-\lambda p/w^{A-1}}`$. All estimates hold for sufficiently large $b$. Thus reliable coverage with bounded residual support requires $`q=\Omega(pw^2/\log w)`$. The estimate also applies just to the part covered by recipes satisfying (2).

For instance let every supplied bit be an XOR of arbitrary functions of individual groups as in the question. Subtract constants at one base point per group, and write the functions of group $g$ as a vector $`F_g(Z_g)\in\mathbb F_2^q`$. They can be unrelated in different coordinates. For each original polylogarithmic selector value suppose one can write

```math
F_g(Z_g)=L_g(Z_g)+D_g(Z_g),\qquad
\dim\left(\sum_g \mathop{\mathrm{span}}\nolimits\{D_g(z):z\in{\cal Z}_g\}\right)\le r .
\qquad (3)
```

Here $`{\cal Z}_g`$ is the group alphabet. Let $`J_j`$ include the groups with nonconstant $j$-th entry of $`L_g`$. Select the vector $`\sum_g D_g(Z_g)`$ by its $r$ basis coefficients once, alongside the original selector. If $`r\le p/(2w^A)`$ and the residual satisfies the hypotheses, the claim applies. It is the rank of the **sum of spaces** that matters even if the same space occurs in every group. Even nonlinear shared choices with this log image size are covered. There is no conclusion here from a large value of $r$.

## A graph independent of the recipes

At level zero mark every terminal of fan-out exceeding $`T_0=w^{C_0}`$, treating a marked terminal as an identity gate on that terminal. At levels $`1,\ldots,d`$, assigned by longest gate paths, mark a gate if either its fan-in or its fan-out exceeds $`T_l=w^{C_l}`$. Mark acceptance too. Take fixed integer exponents so that

```math
C_0\gt c+a+6,\qquad C_l\gt c+a+6+\sum_{0\le j\lt l} C_j .
```

Use ceilings for thresholds. Every marked gate has ordered input ports. Following any one port backwards to the first earlier marks and the remaining terminals gives a cone. At level $l$ the number of exposed terminals per cone is at most $`B_l=\prod_{0\le j\lt l}\lceil T_j\rceil`$, with $`B_0=1`$. High pins and extra controls are fixed. Form a graph on the rows (one vertex for the low pins and report together), table entries and auxiliary bits. Make the varying terminals in each cone a clique, using all syntactically variable pins regardless of current values. A marked terminal appears only at its own single port.

The maximum degree is at most $`w^D`$ for a constant $D$ depending only on $`a,c,d`$. Indeed follow each pin forward to the first marks. Until stopping, fan-out at every level is bounded, and each port reached sees at most $`B_d`$ terminals. Grouping row pins adds a factor at most $`k+1`$. This argument includes shared gates. Increase $D$ if necessary.

Choose $`\rho=\lfloor\gamma w/\log w\rfloor`$ with a sufficiently small fixed $`\gamma\gt0`$. Every radius-$`\rho`$ ball has fewer than $`p^{1/4}`$ vertices. For a uniform balanced $h$, a row shares its high name with any other specified row or specified table location with probability at most $`2/b`$. Thus in expectation $`o(p)`$ rows are within $`\rho`$ of another row or a table location of the same high name. Fix any $h$ with at most $`p/8`$ such rows. This excludes only $`o(1)`$ of the high assignments. Everything so far is independent of the recipes.

For one recipe, use for group $g$ the induced graph on its rows, table entries and auxiliary vertices with $`g\in J_j`$. For each of the remaining far rows consider the closed ball of radius $`t=\lfloor\rho/2\rfloor`$ there. It has only auxiliary vertices besides its centre. Such balls are disjoint **within a group**. The sum of their auxiliary sizes, over all groups, is at most $I$. By taking $`\eta`$ small in (2), at most $`p/8`$ balls have more than $`t\lfloor k/4\rfloor`$ auxiliary vertices. Thus at least $`3p/4`$ rows have a first layer of size at most $`\lfloor k/4\rfloor`$ somewhere between distances one and $t$, inclusive, in a ball with at most $`O(w^2)`$ vertices. Use the first such layer as separator, putting all strictly nearer vertices inside. An empty layer is allowed.

For each such row in group $g$, list all other groups influencing an inside vertex or any of its neighbors. This uses the fixed supports of the recipe, and singleton supports for public data and rows. The list has size at most $`w^H`$ for some fixed $H$ by the degree and ball bounds. If $g$ can vary and every group on its list is fixed, every outside neighbor of the inside set has fixed value or is in the separator.

## Recording just the relevant controllers

Take $`\alpha=w^{-H-3}`$ and $`A=H+4`$, increasing $H$ to a positive integer. In the analysis only, sample a set $S$ of groups, including each independently with probability $`\alpha`$. Make this draw **after** choosing one covering recipe on a covered sample. A row survives if its group is in $S$ and its entire list avoids $S$. For any chosen recipe, with probability tending to one,

* $`|S|\le 2\alpha b`$ and at least $`\alpha p/2`$ of the candidate rows belong to selected groups,
* at least $`\alpha p/3`$ rows survive.

For the first assertion the variance of the selected row count is at most $`\alpha bp`$, since each group contributes at most $b$. For the second the expected loss is at most $`p\alpha^2 w^H`$. Use Chebyshev and Markov, respectively.

Fix the values outside $S$ and transmit the choice $v$. At an OR a controlling port has value one, at an AND zero, after wire signs. At every mark take the first controlling port of the actual assignment, if any. List the mark and its chosen port only when that port has an exposed terminal whose support meets $S$. Reaching earlier marks does not count as meeting $S$. At a marked input use the same rule with a single OR port. Omitted entries have a common default.

For each covered sample the actual controlling ports were chosen independently of the draw of $S$. A chosen controller at level $l$ has probability at most $`\alpha \max(1,s)B_l`$ of being listed, before conditioning on any survival tests. The expected length of the list in bits is at most

```math
O\left(w+\alpha w\max(1,s)\sum_{l=0}^{d}(2W/T_l+1)B_l\right)=o(\alpha p).
```

Use a count and two numbers per pair, each of $`O(w)`$ bits. Gate and port numbers refer only to the circuit with unused nodes removed. The bound follows from the strict inequalities on the exponents. A single common threshold would not give this estimate. The choice $v$ also has length $`o(\alpha p)`$. With probability tending to one both the survival conditions and a uniform $`o(\alpha p)`$ length cap hold, by Markov with a slowly growing factor.

To see why the list works, compare two samples with the same outside, choice and list. At a mark a listed controller is common. A controller omitted because its port sees no selected group is also common, by induction through the earlier marks. If neither assignment has a controller all ports are noncontrolling. This proves equality of marked values and the common forcing condition. If we splice the inside of a surviving row from the first sample into the second, with the separator bits equal, every exposed cone has either all its terminal values from the first or all from the second. Indeed a cone meeting the inside has all exterior terminals among its neighbors, hence fixed or in the separator. Induction through the marks again preserves the common values. [SparseRecord.lean](SparseRecord.lean) proves the combined induction including the omitted entries.

## Counting without fixing the other selected groups

Fix $S$, the outside, choice and list with the stated size and survival conditions. The set of samples producing them can be arbitrarily correlated. Nevertheless a surviving row and a setting of its separator force a single partial assignment to its group's table. Use the set of all low names attained by that row with this setting. Every table occurring with the setting agrees with **every** report made at those names. This is the splice just proved and (1). No other row or table location is inside. The other groups of $S$ can vary freely between the two samples. This is essential for charging a shared choice once.

At least $`\alpha b/6`$ groups have at least $`b/16`$ surviving rows. Otherwise their rows and those of the remaining $`2\alpha b`$ groups together would contribute less than $`\alpha p/3`$. In each such group the projection of the sample set has measure $`2^{-\Omega(b)}`$ under the **original** group law. Here are the details adapting the [forced table count](../bit-short-fields/reads.md#why-many-small-separators-would-reveal-the-table).

There are at most $`b2^{k/4}`$ fixed patterns over all these rows and their separator settings. For a given table greedily take agreeing patterns adding at least $`1024k`$ new positions, until none does. The union $E$ has size at least $`b/128`$ with probability at most $`2^{-\Omega(b)}`$. A list has length at most $`b/(1024k)`$, and its choice costs at most $`(5k/4)(b/(1024k)+1)+O(k)`$ bits. A fixed list reaching that size agrees with a uniform table with probability at most $`2^{-b/128}`$.

Otherwise fewer than $`b/64`$ requests can be in $E$, because each used name occurs **twice**. For each surviving row list the names outside $E$ from any of its patterns adding fewer than $`1024k`$ positions outside $E$, whether or not they agree with this table. At most $`1024k2^{k/4}`$ names occur per row. At least $`b/32`$ rows must hit their lists. For a fixed such subset and fixed $E$, expose those rows under the independent permutations. Each draw has at least $`b/2-b/32`$ options. The bound

```math
 2^{2b}\left(\frac{1024k\,2^{k/4}}{b/2-b/32}\right)^{b/32}
 = 2^{-\Omega(b\log b)}
```

allows all subsets and all $E$. This proves the projection estimate, including choices of patterns depending on the whole sample class.

The original distribution inside $S$ is a product conditional on the outside. The fixed class lies inside the product of its group projections. Its probability is therefore $`2^{-\Omega(\alpha p)}`$. Union over the $`2^{o(\alpha p)}`$ choices and lists. Average over the outside and the independent draw of $S$. Each covered sample satisfied the required events with probability tending to one. This proves the claim.

The result charges physical advice by its length, including any shared masks only once. It rules out low-dimensional overlap even when the basis is dense and the functions of a group have no succinct implementation. It leaves open a large shared rank with many locally exploitable cancellations.
