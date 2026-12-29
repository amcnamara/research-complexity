# Making all orders give the same observations

**Candidate transfer for reuse.** On the original residual, let a full endpoint decision have an arbitrary recoding of the counts of finitely many types of local patterns as its word of NOT inputs. Allow overlapping, nonuniform patterns, with a linear total number of interacting pairs of permission bits. After inspecting the decision one can choose **one** installation of $\Omega(P/\ell)$ hard tasks such that **every** order and every choice of minimizing ties gives the **same list of words**. Consequently all but $O(1)$ of the physical NOTs have common pair witnesses. The argument also treats bounded error in the integer word, a growing number of effects, and changes of either sign. No assumption on the final decision's bypasses is needed.

## What is observed

Use the [fixed experiment](middle.md#experiment), its three lower premises and the [joint permission cube](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. Fix the circuit, one legal enumeration of its $k$ physical NOTs, $M=2^k=O(P/\ell)$ and the integer $p$ of the actual NOT inputs. Start with a direct packing of $m=\Theta(P/\ell)$ pieces of order $T=\lceil H\ell\rceil$ for a sufficiently large **fixed** $H$. Here $H$ is chosen using the constants in the hypotheses and the comparison degree. No new alphabet is used.

On this cube suppose there is a map $f$ to an abelian group. It need not be supplied or positive. On **successful** points $x,y$ require only

```math
             f(x)=f(y)\quad\Longrightarrow\quad |p(x)-p(y)|\le B.        \qquad (1)
```

Take $B$ a nonnegative integer. A removal at site $a$ sets one permission from one to zero, keeping all others fixed. Its effect is the value of $f$ before minus the value after. Impose two assumptions on effects.

* Some undirected graph on the permission sites with at most $P\Delta$ edges suffices to determine each effect by the values on the neighbors of the site. We take $\Delta\ge1$. Only a **total** bound on interactions is required.
* The effects available at all sites and settings together take at most $r$ values, $1\le r\le C\ell$ for a fixed $C$. It suffices to impose this on sites of degree at most $C_0\Delta$ with $C_0$ a sufficiently large host constant specified by the deletion budget below.

Allow $\Delta\le\ell^c$ for any fixed $c$. We get

```math
                  n=\Omega\left(\frac{P}{\ell\, r\Delta^3}\right)
```

fresh tasks with a single value of $f$ after each given number of steps. Their common witness set omits at most

```math
             \log_2(1+B)+O(r\Delta^3)                                    \qquad (2)
```

gates. All constants are independent of the desired NOT saving. In particular **fixed** $r,\Delta,B$ suffice for the original transfer. For $B=0$ the list itself is identical. This covers arbitrary postprocessing of the entire observations, including comparisons and recodings that depend on one another. The approximation in (1) concerns only what is observed about the circuit. The decision must still have zero error.

For example, partition the raw ports arbitrarily into $r$ classes and count the ones of each. There are no interactions. More generally take a fixed finite collection of output counters and $O(P)$ local tests of bounded arity, adding a fixed unit to one of the counters when a test passes. Join two sites if a test mentions both. One can include a singleton record at each site. The graph has $O(P)$ edges. To handle unbounded repetition of the same tests, assume each site outside the deletion budget occurs in a bounded number of tests, or directly check the finite effect condition. At bounded occurrence these effects are bounded integer vectors even for arbitrary local truth tables. Differences of counts, residues and any functions of the counters can all be used. This includes observables invariant under permutations inside arbitrary fixed classes. A growing collection of independent port counts gives the displayed trade with $r$.

## Preserve hardness while separating sites

The [direct price](../l3-product/product.md#the-map-and-constants) supplies constants $A,\lambda_0,\rho_0\gt0$ so that each piece has at most $AT$ permission sites, needs more than $2^{\lambda_0 T}$ positive gates on coherent donors against table failures, and $mT\ge\rho_0 P$. Use the three premises with the original $q=2^{32784}$, reducing $\lambda_0$ if necessary. Each permission occupies one raw port. Fix a small $\eta\gt0$ with $4\eta\lt\lambda_0$.

Set $d=\lceil C_0\Delta\rceil$. Mark all vertices of graph degree above $d$. There are at most $2P/C_0$ such sites. Choose $C_0\ge16/(\rho_0\eta)$ so at most $m/4$ pieces have more than $\eta T/2$ marked sites. Set those pieces to top and consider the others. In the graph of the remaining unmarked sites select pieces independently with probability

```math
                       \theta=\min(1,\eta/(8Ad)).
```

Conditioned on selection of a piece, the expected number of its unmarked sites adjacent to an unmarked site of a different selected piece is at most $ATd\theta\le\eta T/8$. Discard selected pieces with more than $\eta T/2$ such sites. Some outcome leaves $N=\Omega(m/d)$ pieces by expectation. Set all nonretained pieces to top. In each remaining piece mark those crossing sites too. There are at most $\eta T$ marked sites per piece. The unmarked sites on distinct remaining pieces have no edges between them.

First partition each piece's coherent donors by the values at its marked sites. Choose a hard part. On a marked site valued zero, replace the port by constant zero. On one valued one keep the original wire. Consequently on all retained successes including top the marked values are fixed. A table failure has only been decreased. The modified top contains a retained coherent donor. This is a positive wire substitution. The distinction between the zero and one cases avoids turning on a forbidden port on negatives.

Now consider each retained donor in its piece. Remove from the modified top the missing permissions in any fixed order. All intermediate settings contain that donor. Record the **histogram** of effects along this path. These effects are independent of other pieces' unmarked sites. Partition donors again by histogram and, if desired, by the tuple selected at one specified socket in the piece. Keep a hard part. The latter refinement leaves at least one permission at that socket off on every retained donor.

Here is the price of the two choices. A partition into $J$ positive parts against the same failures loses at most a factor $J$ in size plus the OR gates. Otherwise the OR of the separators would solve the original problem. Equivalently use size plus one in this argument. The first count is at most $2^{\eta T}$. The second count is at most

```math
                  q^3 \binom{\lceil AT\rceil+r}{r}\le 2^{\eta T}
```

eventually, by the bound $(e(\lceil AT\rceil+r)/r)^r$ and $r\le C\ell$. Indeed $r/T\le C/H$ and $u\log(1/u)$ tends to zero with $u$. Take $H$ large enough for this and $(\lambda_0-2\eta)H\gt 9$. Then every retained part still needs more than $P^8$ gates. At a different fixed degree replace nine by a larger fixed constant as needed. Hardness is for the original logical donor words against the original failures. The map to the physical cube can discard any marked zero because it preserves the two signs. No lower theorem for a changed alphabet is used.

## Supply independent copies of individual effects

Write $a_{it}$ for the common count of occurrences of effect $t$ on paths of piece $i$, and $L_t=\sum_i a_{it}$. Call a piece good when

```math
                     N a_{it}\le 4r L_t\quad\text{for every }t .
```

At least $3N/4$ pieces are good by summing the count bounds. Any effect used by a good piece satisfies $L_t\ge N/(4r)$.

In every piece take a representative path. Each removal uses a different site. On the graph restricted to unmarked sites use at most $D=1+d^2$ colours so vertices of the same colour have disjoint closed neighborhoods. This follows by greedy colouring of the graph joining sites at distance at most two. Neighboring marked sites are already fixed for the purposes of observations.

Independently for each piece, reserve it with probability one half. If reserved, select one of its $D$ colours uniformly and make all representative removals of that colour available individually. For each effect $t$ the supply $Z_t$ has mean $L_t/(2D)$ and variance at most $AT$ times its mean, since individual independent contributions lie in $[0,AT]$. Thus

```math
      \Pr\{Z_t\lt L_t/(4D)\}\le 8ATD/L_t .
```

For all effects used by good pieces together the failure probability is at most $32ATDr^2/N=o(1)$. Also with probability tending to one, at least $N/4$ good pieces are unreserved, by variance at most $N/4$ and mean at least $3N/8$. Fix such an outcome. No probability enters any circuit.

Each available occurrence can reproduce its effect independently. Set the other unmarked neighbors of its site to their setting at that removal on the representative path. Leave the site itself available to switch. Distinct neighborhoods are disjoint inside the unmarked graph. Set any remaining sites of the reserved piece to their modified top values. With any switches, the whole piece still contains its representative donor, since each assigned bit lies between its donor and its modified top. A selected removal sees the same neighbors as on its path for every setting of the other switches. This is why counts of overlapping tests can be corrected even when their changes have both signs.

## Final installation

Choose $n=\lfloor N/(16Dr)\rfloor$ good unreserved pieces and hold all other unreserved pieces at their modified tops. Put $c_t=\max_i a_{it}$ over the chosen pieces. Each chosen piece needs $c_t-a_{it}$ auxiliary removals of type $t$. Assign them disjointly from the reserve, which is possible because

```math
                n c_t\le L_t/(4D)\le Z_t
```

for every used type. Unused switches can be fixed to one. For each task drive **all** its assigned switch sites by one of its logical permission bits that is off on every retained donor and on at top. Such a bit exists by the socket refinement. It can be used even if its original occurrence was replaced by constant zero. A failure can set the switches arbitrarily without breaking the donor in any reserved piece.

Alternatively, to use no repeated wires add one private logical bit per assigned switch, fixed to zero on donors and failures, and one at logical top. This preserves hardness by fixing these private bits to zero in a proposed separator. Neither version uses any computed gate in the map. In both versions the positive sets consist of the top and retained donors. All successful physical settings contain coherent solutions. One failing piece still makes the system inconsistent and gives a table column. The full permission cube lies in the original regional disagreement. No observation is supplied to the circuit.

In any all-success context moving task $i$ from top to **any** donor now changes $f$ by the same total, before minus after,

```math
               \sum_t a_{it}t+\sum_t(c_t-a_{it})t=\sum_t c_t t .
```

Indeed replay the path of this donor, then the assigned removals. Changes on other unmarked pieces do not affect the path, and the switch neighborhoods certify the rest. This path is used to telescope the observation. Only the endpoints must be installed. Thus the observation is a function of the number of tasks moved. This proof applies even if the full set of raw input words arising on the different orders is very large.

## From equal observations to the same comparisons

The [positive guard](middle.md#experiment) forces every minimizing step to leave top, so all minimizers are among the retained donors. Compare any order and any adaptive choices with one fixed reference execution after the same number of steps. By (1) their labels differ by at most $B$. When $B=0$ every word is common.

In general use bins of width $W$ the least power of two at least $\max(1,4BM/n)$. For $W\le M$ discard the first and last $B$ positions in every bin. At most $2BM/W\le n/2$ reference points are lost since the reference labels are strictly decreasing integers. A surviving reference point forces every execution into the same bin at the same time. There are at least $n/(2W)$ common leading words, of density at least $n/(2M)$. Apply [the single-family comparison](../l3-common-contacts/orders.md#a-common-ordered-subset) at `cf09cf0062460998e1ae02fb4aa0d9200586b08d` to these leading words. Omit $O(M/n)$ positions and the $\log_2 W$ suffix. Every remaining pair has witnesses on every order, using the same two times and testing all earlier gains in the full word. When $W\gt M$ take the trivial deletion. This gives (2) in both cases. At fixed $r,\Delta,B$ the robust version even gives $\Omega(P/\ell)$ disjoint comparisons per surviving pair.

In particular, for a decision escaping every eligible installation the diameter in (1) must grow beyond any fixed bound for every such fixed-complexity local observation on the indicated large cubes. This necessity concerns actual NOT inputs on successes. It imposes no model on the positive bypasses, the negative labels or the decision algorithm.

## Checks

[Equalize.lean](Equalize.lean) checks replay given local dependence, equalization in an arbitrary abelian group, the supply inequality and bin margins. [equalize.py](equalize.py) checks 121 assigned switches and 12,288 equal changes on 3,072 executions with ties. The test counts ones, disagreeing edges and all-one triples on overlapping cyclic neighborhoods. It also checks 86,400 supply bounds. The thinning, variance, preservation of hardness, host and asymptotic deductions are hand arguments.
