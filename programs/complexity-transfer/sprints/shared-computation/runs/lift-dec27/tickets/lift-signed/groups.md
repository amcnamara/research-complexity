# Two distinct binary-alphabet comparisons for the field count

**Candidate.** Both examples use the full product on every input coordinate. The output is any actual violated clause, with no address or other witness appended. They concern new formulas. Neither calculation settles the field count at two or three addresses for the bare pyramid or the original regular pyramid.

Use the side-$`n`$ raw pyramid, $`B=n(n+1)/2`$ sites, $`U=n+1`$ unit rules and $`J=n(n-1)/2`$ internal rules. In [the path proof](paths.md), $P$ has top coefficient one in the false bits. It vanishes on every root or internal violation. When one leaf is false the remaining monomials are supported on $`\mathcal S_j`$ of (2) there and have degree at most $`B-n`$. For $M$ addresses the rank ratio in (4) there gives a term lower bound $`M^{\Omega(n)}`$ uniformly for $`M\ge4`$. Indeed for $`M\ge256`$ its elementary (5) gives at least

```math
\frac{1-3M^{-1/4}}{M}\left(\frac{\sqrt M}{9}\right)^{n+1} \ \ge\ \frac14 M^{(n+1)/10-1}. \qquad (1)
```

For the finite range $`4\le M\lt256`$ use the site crossing estimate in that proof. The elementary argument alone suffices for any fixed $`M>81`$.

## OR groups, suggested by the sprint supervisor

Replace each truth bit by the disjunction of $k$ independent bits $`x_{v,i}`$. Write $`X_v`$ for this disjunction. Require $k$ negative units at the apex, $`X_v`$ at each bottom site, and, for children $`a,b`$ of $v$, all $`k^2`$ clauses

```math
\neg x_{a,i}\lor\neg x_{b,j}\lor X_v. \qquad (2)
```

A violation specifies one true bit in each child and all bits false at the parent. Every choice when there are ties proves the same raw violation. A violated root unit or bottom disjunction likewise fixes the raw violation. This output map is independent of the rest of the input and of the label choices elsewhere.

In $P$ substitute $`w_v=\prod_{i=1}^k(1-x_{v,i})`$, using individual false bits as polynomial coordinates. Every support is now a union of full groups, with the same coefficient. The top coefficient is still one over every field. Restricting the whole leaf group to false truth bits gives precisely the group expansion of $`\mathcal S_j`$. The degree drops by at least $`kn`$. Multiplication by a refining cube identity and comparison of top coefficients gives base degree at least $`kn`$.

Lift all $`kB`$ independent input bits by Index of size $m$. In the exact full-table rank formula (3) of the path proof sample $D$ by retaining each bit independently with probability $`1-1/m`$. The normalized rank after the leaf substitution equals

```math
\Pr[D\subseteq T\times[k]\text{ for some }T\in\mathcal S_j] =\Pr[\{v:D\cap(\{v\}\times[k])\ne\varnothing\}\in\downarrow\mathcal S_j].
```

Different groups are hit independently with probability $`1-m^{-k}`$. This includes the requirement that the substituted group be missed. The normalization is $`m^{kB}=(m^k)^B`$. Root and internal terms vanish. Thus the entire rank comparison is exactly the one at $`M=m^k`$ in the path proof, without needing to represent an arbitrary $M$-entry table as a product of smaller tables. Any field partition needs $`m^{\Omega(kn)}`$ terms when $`m^k\ge4`$. Reading all $k$ bits of each site queried by the raw descent gives a matching $`(2m)^{k(2n-1)}`$ upper bound for $`m\ge2`$ and an $`O(kn)`$ base degree bound.

For a small routed proof derive $`X_v`$ from $`X_a,X_b`$. For each fixed $j$, resolve away the $k$ bits in $`X_a`$ successively against (2), leaving $`\neg x_{b,j}\lor X_v`$. Then eliminate $`X_b`$ similarly. The width is at most $`2k`$ for $`k\ge2`$ and the number of resolutions is $`T=(k^2+k)J+k`$, counting the final contradiction at the apex. The full-product simulation costs at most $`(2T+1)(2m-1)m^{2k}`$ nodes including sinks. At $`m=2,k=2`$ the clauses and proof have width at most four with the site input. At $`m=2,k=8`$ the elementary estimate (1) suffices. The OR formula does not impose four occurrences per variable.

## A separate triple formula with four occurrences per variable

For a second construction fix $`M=2^d`$ with $`d\ge2`$ constant. Use **explicit** address and data bits in the base formula $`E_{n,d}`$. They are part of the CNF before its own Index lift. For each raw site $v$ use a $d$-bit word $`a_v`$ and $M$ bits $`b_{v,t}`$, indexed by all $d$-bit words. Interpret its truth as $`b_{v,a_v}`$. For each raw rule and each tuple of addresses for the sites of the rule, forbid the word fixing those addresses and the selected data giving the raw violation. List the address bits first, then the data bits. This direct encoding of Index has $`MU`$ words of length $`d+1`$ and $`M^3J`$ of length $`3(d+1)`$.

Keep length-three words as single triples. At length $`l\ge4`$ use the split into $`l-2`$ blocks of sizes $`2,1,\ldots,1,2`$ with private internal switches, fixed ends one and zero. Forbid a switch fall at a matching block. Replace every occurrence of an address or data bit with a copy in an implication triangle and fill deficits exactly as in the [regular review](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md#copies-and-filling). Apply those copy gadgets directly, without a parity substitution. The switches occur twice and are filled as usual. All original bits have positive occurrence. Put

```math
H=(d+M)B,\quad D=(d+1)(MU+3M^3J),\quad Z=(d-2)MU+3dM^3J.
```

There are $H$ representatives, $D$ copies and $Z$ switches. Counting as in the review yields $`N=21H+37D+11Z`$ variables and $`4N/3`$ distinct triples, four uses per variable. All clauses are on three distinct names. A representative has at most $`3M^3`$ copies because the raw site occurs in at most three rules. In particular $`N=\Theta_d(n^2)`$.

### Exact lower-bound maps

First lift **every** bit of $`E_{n,d}`$ by Index of size $`m\ge2`$. Put $`r=\lfloor\sqrt m\rfloor`$. Embed the raw pyramid with full tables of length $`Mr`$ in this product. Alice's raw address is a pair $`(a_v,i_v)\in [M]\times[r]`$ and Bob has the full table $`y_v[t,i]`$. All choices below assign a lifted address by Alice alone and a lifted table by Bob alone.

* An address bit is known to Alice. She uses one of two addresses according to its value while Bob gives them values zero and one. Supply $`b_{v,t}`$ by the address $`i_v`$ and the table $`y_v[t,\cdot]`$ padded to $m$. All leaf copies and relays use the same maps, and all enforcers and fillers get constant one.
* For a unit rule with $`d\ge3`$, set each internal switch to the indicator that all blocks through it match. These blocks contain only address bits. A mismatch gives a harmless fall. The last block holds the final address bit and the sole data bit. It fails exactly on the forbidden word. For $`d=2`$ the triple is already present.
* In a long internal rule the first $`3d-1`$ blocks contain all $`3d`$ address bits. Set their outgoing switches to the corresponding prefix match indicators, again supplied by Alice. The next block is the first data bit. Set its outgoing switch to **one minus the match of the last two data bits**, which form the final block. This switch uses a pair of inner addresses, encoded in $`r^2\le m`$ choices. Bob fills that table by comparing his two designated entries at each pair with the two prescribed values. The remaining entries may be zero. The last block can never fail. The first data block fails exactly when all addresses and all three data bits match.

Every input to the raw relation maps to legal full inputs of the lifted formula. Every surviving answer certifies its named raw violation. Nonzero rank-one summands pull back to rank-one summands, and maximum entries can only decrease. Consequently

```math
\chi_K(E_{n,d}\circ\mathrm{Ind}_m)\ge\chi_K(\mathrm{Pyr}_n\circ\mathrm{Ind}_{Mr}),\qquad R_m(E_{n,d})\ge R_{Mr}(\mathrm{Pyr}_n). \qquad (3)
```

At $`r=1`$ every supplied **bit value** depends on just one party, including the final switch on the data side. Hence even in the unlifted $`E_{n,d}`$ each cube pulls back to a rectangle indicator with a valid raw label, so

```math
S_K(E_{n,d})\ge\chi_K(\mathrm{Pyr}_n\circ\mathrm{Ind}_{M}),\qquad L_{\mathbb R}(E_{n,d})\ge R_M(\mathrm{Pyr}_n). \qquad (4)
```

For degree fix all these outer addresses and supply the same raw truth bit in every column of its site. Each literal now has degree at most two on raw inputs since the only joint data function is the last switch. A pulled-back product still vanishes off its raw violation. Multiplication by $P$ and comparison of top coefficients gives $`2d_K(E_{n,d})\ge n`$.

By (1) and the crossing estimate, (3) forces $`m^{\Omega(n)}`$ terms over every field, already at $`d=2`$. Indeed $`Mr\ge2\sqrt m`$. Equation (4) forces $`2^{\Omega(n)}`$ base support. For $`d=8`$ both conclusions are elementary. The real mass is also large in the latter case. On the raw pyramid the [weighted comparison](descent.md) and the [top coefficient estimate](result.md#the-price-of-high-degree-over-the-reals) give $`R_s\ge(\rho_s/2)^n`$ when $`\rho_s\ge2`$. Here $`\rho_s=\sqrt{(s-1)\lfloor s/2\rfloor\lceil s/2\rceil}/s`$. At $`s\ge256`$ this gives $`s^{n/5}`$ or more. Thus $`d=8`$ also works for the real mass and integer units in (3) and (4), with the same orders of growth. These real estimates use no lower bound on individual entries.

One can also cover $`4\le s\lt256`$ for **mass**, using the separate [binary estimate](binary.md). To map a full two-address lift of the original regular pyramid $`P_n^*`$ to the raw four-address relation, pair the two representative addresses and form Bob's four table entries by taking the parity at each pair of positions. This sends any representative input to a raw input. Given a raw violated-rule label, refine its term by the deterministic local inspection of [the regular upper bound](result.md#upper-bounds-on-arbitrary-helpers). Read the at most six relevant representative bits and the constantly many switches, copies, relays and enforcer variables needed to select a genuine clause. At two addresses each read splits a rectangle into at most four transcript rectangles. The cost factor is a fixed constant $C$ independent of $n$. Off the raw term's support the resulting label does not matter, and multiplication by a transcript indicator preserves factorization. Thus

```math
2^{\Omega(n)} \le R_2(P_n^*)\le C R_4(\mathrm{Pyr}_n)\le C R_s(\mathrm{Pyr}_n)\quad(s\ge4).
```

The last step restricts addresses and tables to a smaller full product. Combined with the estimate for $`s\ge256`$, this proves the same asymptotic mass and unit bounds in (3) and (4) at **every** fixed $`d\ge2`$. This direction uses a bounded transcript refinement per summand. It does not supply a small count for $`P_n^*`$ or a lower bound for its field count at $`m=2`$.

### Cost on all assignments

Restore representatives by the same $`23D-2H`$ resolutions as for the regular pyramid. Resolve away all $Z$ switches, recovering the address-conditioned clauses. For each $`v,t`$ derive

```math
(a_v\ne t)\lor b_{v,t}.
```

The inequality is a disjunction of $d$ address mismatches. At bottom sites these clauses are given after restoration. At an internal site, for each triple of addresses resolve its clause with the two child conclusions on their selected data bits. What remains is the desired clause enlarged by the two child address mismatch disjunctions. For each fixed parent address eliminate the second child address by a complete binary tree on its $M$ patterns for each first address, then eliminate the first one similarly. This takes $`M^2-1`$ more resolutions per parent address. Finally resolve the apex conditions against the negative apex rules and eliminate the apex address in another such tree. There are

```math
T=23D-2H+Z+(3M^3-M)J+2M-1
```

inferences of width at most $`3(d+1)`$. The covering DAG thus has at most $`(T+1)m^3+(2m-1)T m^{3(d+1)}`$ nodes including sinks. This is polynomial in $`n,m`$ for fixed $d$, irrespective of any inconsistent values of copies or switches.

A tree can read representatives to decode each raw site in $`d+1`$ queries. Upon finding a raw violation, inspect the matching forbidden word, its switches and the relevant leaves. There is a fall at some matching block on representative values. If a required leaf disagrees, inspect the triangles up to that leaf to find a broken implication and read its seven-clause enforcer to identify an input failure. This costs a constant depending only on $d$. The overall $`O_d(n)`$ queries give upper bounds $`2^{O_d(n)}`$ on base support and units and $`m^{O_d(n)}`$ on both lifted costs. This is the same output problem on arbitrary helper assignments as in (3).

The embedding in (3) is a restriction only for proving a lower bound. It requires independent full tables on the source. Equality of the two communication problems or a transfer to arbitrary circuits is unnecessary. The construction illustrates why shrinking the external alphabet after encoding larger selectors in the formula is a different question from shrinking the alphabet on a specified unchanged formula.

### Finite checks

[Replay](groups.py) enumerates all assignments and all columns for the side-two OR formula with $`k=m=2`$ over the fields of orders two and three. It compares downward closures on 13,312 leaf and subset pairs and checks their exact weighted dimensions. For the separate encoding it tests all local match patterns for $`d=2,3`$, all first-miss classes with every data pattern at $`d=8`$, 18,960 inner table entries, and the fixed local elimination with $`M=4,8,16`$. A triple needs no split. The checks include that boundary case explicitly. [Lean](Hits.lean) verifies the group weight sum for any test on the hit groups. The rank interpretation, privacy of the maps and asymptotic reductions above are hand arguments.
