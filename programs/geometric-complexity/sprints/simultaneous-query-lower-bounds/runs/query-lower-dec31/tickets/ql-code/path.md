# How many requests can hide an inconsistent family of lists?

**CODE · arbitrary linear redecoding on each prescribed list.** Even with unbounded real coefficients and a fresh choice of those coefficients in every test, a failure can require examining many more requests than there are labels. The examples below use projectively distinct directions for all the constraints in the obstructing family. They are tests of a proof method. The model permits changing the lists, so these are **not** counterexamples to a bound on $T(u)$.

A test chooses a subfamily of requests, then asks if **one** real dictionary on the labels recovers every request in it. Each request may use any linear combination on its supplied list for each output. The same list must serve all outputs, exactly for all real data. Different tests may use different dictionaries. Compare [fixed coefficients](joint.md), where $`L-u^2+u+1`$ requests suffice on the grid.

## Result

Choose integers $`1\le r\le u-4`$ and $`3\le N\le u^3-(3r+4)u`$. There is a subsystem of the integer grid using $`N+(3r+4)u`$ labels with list length at most $`(r+4)u-1`$. No dictionary works. Every test with fewer than

```math
                         M=(N-2)ru+N-1                               \qquad (4)
```

requests passes. In fact each of $M$ indicated requests is indispensable even with all the remaining constraints present.

* With $r=1$ and $`N=(1-o(1))u^3`$, this requires $`(1+o(1))u^4`$ requests on a subsystem with lists shorter than $5u$.
* With $`r=\lfloor u/\log_2 u\rfloor`$, the test size is $`(1+o(1))u^5/\log_2 u`$ for the same asymptotic $N$. One can complete the **instance** to the full grid at $`L=u^3`$, with every list of size $`O(u^2/\log u)`$. One can also make an instance for all signs at this rate.

These statements concern a single fixed assignment of lists to requests. The completion uses the known upper rate on the other requests. In particular the first assertion does not supply a full grid of $5u$ lists.

## Lists and forced spans

Write $`E_q=\{qz^\top:z\in\mathbb R^u\}`$ and let $`f_j`$ denote output unit vectors. Use standard row directions $`a,b,c`$, another $`r-1`$ directions $`n_1,\ldots,n_{r-1}`$, and two tag directions. Put $`n_0=0`$. The tag directions have full banks of $u$ labels each. Query each of the two tag directions on its bank alone. These tests force the two banks to be bases of their respective row spaces.

For all subsequent tests append **both** tag banks and add a different nonnegative pair of tag coefficients to the request. There is room. The number of these tests is $`r+2+2r+2+M`$, below $`u^8`$ in the stated range, and each coefficient is below $`u^4`$. The untagged rows have entries in $`\{0,1\}`$ with some one, so no two test directions are proportional. Work modulo the two tag row spaces. Necessity follows by projection. For sufficiency choose the stated untagged readings and use the two banks to supply the tags. Every length below includes both banks when used.

1. For each of $`a,b,c,n_1,\ldots,n_{r-1}`$ require a full bank of $u$ separate labels by querying that row. In the quotient, the bank must be a basis of the corresponding $`E_q`$. Write $`A_q`$ for its first $`u-1`$ labels and also their span. Let $F$ be the sum of all the noise row spaces $`E_{n_k}`$ for $`k\ge1`$. An occurrence of $F$ in a list means all those banks.
2. For each $`q\in\{a,b\}`$ and $`0\le k\lt r`$, similarly require a separate bank for $`q+n_k`$. Denote the $ru$ labels for this $q$ by $`G_q`$. Their images form a basis of $`E_q+F`$, since the $r$ row directions are independent and span the required rows. Even for $k=0$ the extra bank is disjoint from the first one.
3. Use $N$ new labels with unknown images $`v_1,\ldots,v_N`$. Alternate $`p_i=a,b,a,b,\ldots`$, with $`q_i`$ the other row. For the left endpoint request $a$ use $`A_a,v_1`$. For the right endpoint $`p_N+c`$ use $`A_{p_N},A_c,v_N`$.
4. For every edge $`1\le i\lt N`$ require $`a+b`$ using $`A_a,A_b,F,v_i,v_{i+1}`$. This costs $`(r+3)u`$.
5. For each interior vertex $`2\le i\lt N`$ and each label $`g\in G_{q_i}`$, require $`p_i`$ using $`A_{p_i}`$, the full bank for $c$, all of $`G_{q_i}`$ except $g$, and $`v_i`$. This costs $`(r+4)u-1`$.

Steps 4 and 5 give the $M$ indispensable requests. Forced spans concern arbitrary real vectors. None of the labels in an individual bank needs to be a coordinate direction.

## Incompatibility after every redecoding

If a target subspace lies in $`S+\langle v\rangle`$ but not in $S$, then $v$ lies in the sum of the target and $S$. Indeed some target element requires a nonzero coefficient on $v$, and one can divide by that coefficient.

At an interior vertex, before using $`v_i`$ the list in step 5 projects onto just $`A_{p_i}`$ in the row $`p_i`$. The label is therefore essential, so for every omission

```math
 v_i\in E_{p_i}+E_c+\mathrm{span}(G_{q_i}\setminus\{g\}).
```

Since $`G_{q_i}`$ is a basis in a space complementary to the first two terms within their joint sum, intersecting these conditions gives $`v_i\in E_{p_i}+E_c`$. Each omitted basis direction kills one coordinate, even with arbitrary mixing within the banks.

Put $`H=E_a+E_b+F`$. The left endpoint forces $`v_1\in E_a`$. If $`v_i\in H`$ for $`i\lt N`$, then $`v_i\in E_{p_i}`$ by the preceding intersection or the left endpoint. In the edge test all labels except $`v_{i+1}`$ lie in $H$ and supply at most $`A_{q_i}`$ in the opposite row. The target fills that row. Thus $`v_{i+1}`$ is essential, so it belongs to $H$. Induction gives $`v_N\in H`$. But the right endpoint then has only $`A_c`$ in row $c$, a contradiction.

## Each listed omission matters

Use standard unit columns in the first banks. In each extra bank use the output basis

```math
                  f_u,\ f_u+f_1,\ldots,f_u+f_{u-1}.
```

If edge $k$ is absent set $`v_i=(p_i+t_i c) f_u^\top`$ with $`t_i=0`$ for $`i\le k`$ and $`t_i=(-1)^{N-i}`$ afterwards. Adjacent coefficients cancel on every required edge. The full $c$ bank on each omission test subtracts its own offset.

If the omission of $g$ at interior vertex $k$ is absent, take the same coefficients as for the missing edge $k$ and replace only $`v_k`$ by $`p_k f_u^\top+g`$, writing $g$ for its chosen matrix. Every remaining omission test at $k$ includes $g$ and subtracts it. Modulo $`A_a+A_b+F`$, the new label alone gives $`(a+b) f_u^\top`$. Indeed $g$ has row direction $`q_k+n_h`$ and coefficient one in output $u$. This handles **both** incident edges without using the other path label. All other tests remain satisfied. The first $`u-1`$ directions on each edge come from the short banks throughout. These assignments explain why simply summing rank losses of individual omissions can greatly overestimate what a single dictionary permits.

## Completing the families

For the rest of the grid, reserve disjoint labels of the [checked construction](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md). Its $`L_0\le u s_0=O(u^3/\log u)`$ storage leaves $`N=u^3-(3r+4)u-L_0`$ as claimed for the growing choice of $r$. Install its lists for all remaining requests unchanged. Local witnesses extend by the checked dictionary and the full contradiction persists. Reassigning **all** requests to the checked design bypasses it.

Here is the sign version for sufficiently large $u$ at the growing choice of $r$. Represent each of the $`r+2`$ active rows by a separate pair of sign positions. For a desired entry one, take $`(+1,-1)`$, and for zero take $`(+1,+1)`$. Half the difference of the positions reads the entry. Reserve $`t=\lceil6\log_2 u\rceil`$ further positions for distinct sign tags and set all unused positions to $+1$. There is room since $`2(r+2)+t\lt u`$ eventually.

Replace the two grid tag banks by banks for a basis of the space of vectors constant on each pair, unrestricted on the tag positions, and constant on the unused positions. This space has dimension $`r+2+t+1`$. It has a basis of sign words, for instance the all-plus word and flips of one class at a time except the unused class. Require each basis request on its own bank. Append all these banks to every other test. In the span of the sign requests, or just in the space with constant unused positions, quotienting by this space gives precisely the active rows by half differences. The preceding proof works in the quotient, and lifting each chosen row by the pair $`(1,-1)`$ on its own positions allows the extra banks to supply every correction. The unused positions distinguish opposites, and the tags give enough distinct words. There are still $`(1-o(1))u^3`$ path labels available after these banks and disjoint [sign blocks](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md), which cost at most $`u^2\lceil u/\lfloor\log_2 u\rfloor\rceil`$ storage. Both the new tag cost and the remaining lists are $`O(u^2/\log u)`$ in access.

## What the example tests

One scalar per label, a common list for all outputs, no data-dependent addressing, arbitrary cancellation, zero error. The impossibility quantifies over every assignment of real matrices to the labels. It therefore includes any dense change of the measurement basis followed by arbitrary redecoding on the prescribed lists. Applying a common isomorphism to the ambient target and the readings also preserves the argument. Transporting a decoder to a new basis **and changing its allowed list** is outside the obstruction.

[INFORMATION](https://github.com/amcnamara/research-complexity/blob/ec1ef7703daa3edfcc6fb5792f3f0da248835b54/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/local.md) established agreement of ranks on large label regions and a failure of global realization, even on many requests. Here only the full lists must work locally. The new parameter is the size of the smallest contradictory request family, including families whose lists together use the entire store. A local test sees the actual linear span on every tested list. The witnesses can disagree on shared labels between tests.

[Sitharam, Tarifi and Wang, Theorem 12, p. 10](https://arxiv.org/pdf/1603.04109#page=10) study the same containment relation with prescribed subspaces and describe generic minimal rigidity under general position and combinatorial hypotheses. The [journal article](https://doi.org/10.1016/j.jsc.2018.02.003) is a related edition. The subspaces here are highly dependent, with a full common output factor, and the question is feasibility on every small subfamily. No generic rigidity result is used. Priority and independent review remain open.

[Propagation.lean](Propagation.lean) checks the essential-label implication, the simultaneous vanishing given coordinate omissions, and the propagation contradiction given the stated inclusions and missing directions. The realization of those hypotheses in this model, cuts and asymptotic counts are hand proofs. All three axiom reports on Lean 4.19.0 list only `propext`, `Classical.choice` and `Quot.sound`. [check_path.py](check_path.py) verifies dual basis identities and explicit coefficients in every remaining request after every single edge or omission deletion at $`(u,r,N)=(5,1,8),(6,2,5),(8,3,7)`$. It checks 158,819 output identities against matrix units and every list cap. It does not infer nonexistence from examples.

```sh
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-code
python3 -B "$t/check_path.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Propagation.lean"
)
```
