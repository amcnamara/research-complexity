# Charging a pointer versus charging its bits

**Correction to the query paragraph at `40535921defac56732ae1932e96e8ac4a42fc234`.** [Göös et al. v3, §3.1 and Definition 4](https://arxiv.org/pdf/2205.02168v3#page=10) discuss both binary encodings and larger alphabets. In [Lemma 4 in the proof of Theorem 7](https://arxiv.org/pdf/2205.02168v3#page=21) the successor and predecessor **values** are obtained by depth-$`d`$ trees. This supports a linear lower bound in the [three-block parameter](product.md) $n$ when a whole pointer has depth $d$. If each pointer bit has its own depth-$`d`$ tree, I obtain $`\Omega(\sqrt n)`$ for depth plus log size. The $`O(n)`$ upper bound works in both conventions. The gap for separate bits on this family is open here.

## Direct lower bound in both models

Write $m$ for the number of nodes of End-of-Line or the **total** number of grid sites in End-of-Potential-Line, and $`b=\lceil\log_2(m+1)\rceil`$. We use explicit names and pointers as in [§3.2](https://arxiv.org/pdf/2205.02168v3#page=11). A reduction has one tree for each target coordinate and one decoder tree per possible answer. Each decoder must output a valid clause whenever its answer is legal. All trees read the same original assignment. Let $D$ bound the depth to read a whole pointer and $g$ the decoder depth.

On the line count mutual edges. The root has no predecessor. On the grid count mutual edges between consecutive rows, **no** outgoing edges from the last row. For each site use the integer charge
```math
B_v=[v\text{ is the root}]+\mathrm{indeg}(v)-\mathrm{outdeg}(v).
```
The sum is one since each edge cancels. A nonzero charge always licenses the answer $v$. At the root it means the required first edge is absent. At a nonroot site above the bottom it means a proper source or sink. A bottom site with an incoming edge is either an active last-row answer or a proper sink. Valid answers of charge zero need no contribution.

To evaluate this charge query at most four pointers, including the reciprocal entries, then run the decoder if the charge is nonzero. Each nonzero leaf fixes a single violated clause on every extension of its path, so its cube refines that violation. For a non-tautological clause this follows by setting any missing literal true. Summing the leaf charges gives an integer identity with mass at most
```math
m\,2^{4D+g}. \qquad (7)
```
No promise about reachable nodes or unique answers was used. By [the all-degree bound](product.md), $`\log_2 m+4D+g=\Omega(n)`$. This proves the lower bound without using a converse simulation for terminal proofs.

* If $d$ bounds the tree depth for each **whole symbol** and decoder, then $`D,g\le d`$.
* If $d$ bounds the depth separately for each **bit** and each decoder, then $`D\le bd`$ and $`g\le d`$. Thus $`(1+\log_2 m)(1+d)=\Omega(n)`$, which implies the stated square-root lower bound. With polynomially many nodes this also gives $`d=\Omega(n/\log n)`$.

Encoding the whole instance by bits changes its log length by at most constant factors here. The additional factor in (7) comes from obtaining the pointer value. Short ordinary reversible proofs and the other cheap formulations in [the comparison](transfer.md#query-costs) remain cheap in either convention.

## Why the loss can be real

Use $`k\ge2`$ and $`k^2`$ input bits. Require every bit to be zero by a negative unit and also require their disjunction. The all-zero assignment forces the long clause as the unique answer. Stopping at the first one, or after the last zero, gives unary mass at most $`k^2+1`$, but that long clause forces width at least $`k^2`$. One nonzero leaf in the preceding charge calculation must report the long clause on that assignment and hence read all $`k^2`$ bits. Thus
```math
4D+g\ge k^2 .
```
The whole-symbol cost is $`\Theta(k^2)`$. For the upper bound leave the root without an edge and use that decision tree as its decoder. For separate bits, the lower bound on depth plus log size is $`\Omega(k)`$.

To attain the latter, break the bits into $k$ blocks of $k$ bits each. Use a root pointer with leading bit one and the $k$ block ORs as the remaining bits. Its value is $`2^k`$ exactly at zero. Each bit costs at most $k$ queries. Use names from 1 to $`2^{k+1}-1`$.

* For the line, all nonroot successors are 2. All nonroot predecessors are 1 except at $`2^k`$, whose predecessor is itself. Thus no nonroot outgoing arc is mutual. The root has an edge precisely when a block OR is true.
* For the grid use the same range on each axis. Only the root has a non-null successor. Second-row predecessors are 1 except in column $`2^k`$, where it is null. All other predecessors are null.

In either case at zero the only output is the root, decoded as the long clause. Otherwise the only output is the designated sink with the OR vector in its name or column. Read one indicated block and report a negative unit at a one. The decoder uses at most $k$ queries. This gives depth plus log size $O(k)$ even for the grid. One can add $`2^k`$ independent positive units on fresh variables to make the clause width polylogarithmic in the variable count. Ignore these in the upper bound and fix them true in the lower bound.

[Exact control](pointers.py) checks all legal outputs on all 16 and 512 assignments at $k=2,3$ for both graphs. Run `python3 -B pointers.py` from this directory. The separation of conventions uses a long clause. It gives no matching bit upper bound for the constant-width three-block family.
