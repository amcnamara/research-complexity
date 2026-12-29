# Reusing long paths against every common rank revealing sparse marks

The [positive factor lower bound](factor.md) leaves open a rank with an entirely different numerical meaning. Here is a second obstruction, independent of approximation and additivity. It applies also to signed producers, with an explicit **interface restriction**.

Use the [same fixed graph, charge, costs and actual scalar presentation](pool.md#interface-on-the-fixed-family). Fix $`1\ll w\le\ell`$, $`L=\log_2\ell`$ and a fixed degree $a$. Call a component eligible if $`s_C\ge w(c_C+1)`$. Suppose an integer rank $R$ is increasing in physical absences and **each** of its cuts costs at most $`P^a`$ positive binary gates on those absences. The cuts can have different circuits. Impose just this local requirement.

* On comparable feasible words in $Z$, pin an extra request at one interior transmission vertex and its opposite end to zero. If this raises an adjacent wire label's multiplicity from two to three and the wire stays in an eligible component on both words, require $R$ to increase strictly. We only use isolated taps on long equality paths with no other input change.

Then at every sufficiently large order the range, even measured by the difference between two comparable words of $`U\cap Z`$, is at least

```math
  \Omega_a\left(\frac{P}{w}\min\left(w,\frac{\ell}{L}\right)\right).
  \qquad (8)
```

In particular **no** common positive rank with $`O(P/w)`$ levels can expose every missing branch on every eligible component at any fixed degree. For example if positive gates at the selected value of $R$ certify $`r_a\lt3`$ on used labels there, the old true certificate could not disappear after the tap while $R$ stayed fixed. The same applies to exact two-sign node membership at a selected root or to both signs of its excess. The newly added slope using the pin was absent earlier and now belongs to the anchored component. We do not assume the circuit knows a component name.

## A useful consequence for signed producers

On the original raw inputs consider any circuit with at most $`P^a`$ physical gates, including $k$ shared NOTs. Suppose it supplies, on every eligible component, at least the **presence** test $`[r_a\ge3]`$ for each used label. Its other outputs and behavior elsewhere are unrestricted. This includes exposing both signs of the relevant multiplicities, and also any implementation from which the tests are obtained by extra polynomial positive gates on the raw inputs and internal signals. It suffices to have some required bit rising on each of the above ordered pairs as raw inputs decrease.

Take the binary word of the actual NOT **inputs** in topological order, as an integer $p$. On increasing raw inputs it is lexicographically increasing. Until the first differing digit the same cuts leave positive gates. Each threshold costs at most the original size by the [backward comparison](../l3-dependent-switches/transfer.md#two-records-without-replaying-the-merger). If $p$ is constant on comparable words then **all** internal bits and outputs are increasing in raw inputs on that pair. In the absence convention $`R=2^k-1-p`$ has positive cuts by duality. Thus the required rising bit forces a strict increase of $R$ on each tap. Applying (8) gives

```math
 k\ \ge\ \ell-\log_2 w+
       \log_2\min\left(w,\ell/L\right)-O_a(1).
 \qquad (9)
```

At widths up to $`\Theta(\ell/L)`$ this gives $`\ell-O_a(1)`$, including the upper midpoint width. At $`w=\Theta(\ell)`$ it gives $`\ell-\log_2 L-O_a(1)`$. Both exceed the proposed lower midpoint at degree eight eventually, **for these producers**. They exclude both targeted width implementations with the stated signs even if the rank is implicit, shared or redesigned. The trivial upper control for reporting these signs on the whole cube uses $`\ell+O(1)`$ NOTs. Select the raw weight and recover each complement by an omitted-input count at that weight, then run the fixed positive preprocessing in absences. Even quadratic unary sums per omission cost only $`O(P^3)`$ total gates. A full residual separator need not reveal any such bit. All the comparisons here are feasible.

## A contact matrix with a designated first left center

Use [the biased contact test](spread.md). A positive circuit smaller than (10) accepting all perfect matchings must accept **some** graph of the equal-color edges where the first left vertex has color zero, at least one right vertex has color zero and there are at most $`4n/H`$ minority vertices. The minority colors are left one and right zero. The leader condition permits reuse of a particular root chosen in advance.

## Parameters and circuit-independent wiring

Take, with a sufficiently small fixed host constant $\delta$,

```math
 \begin{aligned}
 J&=\left\lfloor\min(w,\ell/L)/4096\right\rfloor,\qquad H=64J,\\[0pt]
 n&=\lfloor P^{1/(20J)}\rfloor,\qquad M=n^J,\qquad
 B=\lfloor\delta P/M\rfloor,\\[0pt]
 m_j&=\left\lfloor B n^{j-1}/(32w)\right\rfloor
                \quad(1\le j\le J).
 \end{aligned}
```

We have $`J\to\infty`$, $`M\le P^{1/20}`$ and $`\log_2 n\ge\ell/(21J)\ge 190L`$ eventually. Thus $`H\le w\le\ell\le n^{1/64}`$, and $`\lfloor n^{1/64}\rfloor\log_2 n/4`$ exceeds $`a\ell`$ for every fixed $a$ eventually. The [contact comparison](spread.md) therefore handles every single cut. The same matrix variables can occur repeatedly as wires.

Begin with $M$ base centers, each with a path pad of $B$ nodes without taps. At stage $j$ group the $`M/n^{j-1}`$ available left leaders in ordered groups of $n$. For each group give $n$ fresh right centers, each with a path pad of $`4m_j`$ positions and $`m_j`$ possible separated taps. Each tap, controlled separately, adds the paired request pin and its opposite unary, with exactly the [two units of excess](matching.md#the-two-kinds-of-tree) when present. Use all potential contacts within each group between its left and its right centers. Choose the first left leader as the leader of that group at the next stage. This entire hierarchy is fixed. A continuing leader uses the same central copy tree, with branches for all its contacts at **all** levels. There are at most $`3M`$ centers in all and at most $`2Mn`$ potential contacts. As before there is an anchor at every center and a separate spare core guard. Free contact tips for an inactive switch, and make both pin incidences free for an inactive tap. Every activation is positive in absences. All settings have the same feasibility and disagreement guarantees.

The total prescribed length is at most

```math
 MB+\sum_{j=1}^J 4m_j M/n^{j-1}\ \le\ MB(1+J/(8w)).
```

To avoid needing disjoint long random walks, allocate disjoint intervals of a single doubled spanning-tree tour on sockets, twice the required length per pad. These fit by choice of $\delta$. For a pad of length $b$ independently start at a uniform one of the first $b$ positions of its interval and use the next $b$ steps, cutting off the physical path at length $b$ as in [the fixed routing](matching.md#fitting-all-contacts-on-the-fixed-host). Its start has point probabilities at most $`3/b=O(w/B)`$. The padding visits themselves have bounded total congestion because the intervals are disjoint.

Use the conditional walk construction there for the contact halves between those starts, with separate channel banks from the padding. A lazy walk preserves the maximum point probability bound by double stochasticity. Halves of distinct contacts belonging to distinct centers have intersection probability at most $`O(h^2 w/B)`$ by the same conditional domination, where $`h=O(\ell)`$. This also excludes coincident starts. The union bound $`O((M n h)^2 w/B)=o(1)`$ fixes all paths at once. No restriction against meeting padding routes is needed, since their visits are bounded separately. A leader of many contacts still uses one tree in the union of its halves, with bounded degree per socket. The [private indices and bridges](matching.md#fitting-all-contacts-on-the-fixed-host) therefore suffice. Only $`O(Mn h)`$ central vertices are used. The total excess away from the internal taps is at most

```math
                           E=O(Mn h)=o(B/w).
```

As before every pad remains intact and connections between centers are exactly the connected components of enabled contacts, regardless of deletions on unused branches.

## Keeping a large sparse component while the rank rises

Leave all future contacts and taps off. Inductively fix completed stages. At the start of stage $j$ every current left leader is in a separate component with at least

```math
            B\,n^{j-1}(1-4/H)^{j-1}
               \ \ge\ (15/16) B\,n^{j-1}
```

nodes from base pads. The excess just from taps in that component is at most $`(j-1) B n^{j-1}/(4Hw)`$. Both hold initially. Groups are disjoint even though earlier unselected components still exist.

First consider **any** perfect matching, copied into all the groups at this stage. Add those contacts and then turn on every new tap, one at a time. Every touched component has the displayed lower bound on size and at most

```math
         E+(j-1) B n^{j-1}/(4Hw)+2m_j
```

excess. Unmatched branches of future stages lead to no other pad. This bound plus one, times $w$, is less than the size bound for all large orders. Thus every tap meets the strict-rise hypothesis. The matching contacts could only have increased $R$. Starting with rank $r$, every matching with all current taps on therefore has rank at least

```math
                        r+m_j M/n^{j-1}.
```

Apply the positive cut there, substituting constants for history, future and tapped sites and the same matrix bit at corresponding contacts of every group. This costs at most $`P^a`$. By the designated-center matching comparison there is a two-color graph accepted at the same cut. **Fix that graph** instead of a matching. This change of trial is an existence argument. All final settings through this stage extend the prior fixed history. The choice can depend on the rank circuit.

The color-zero component contains the designated first leader, at least $`(1-4/H)n`$ old left leaders and between one and $`4n/H`$ right pads. The size bound follows for the next stage. Its old tap excess is bounded by $n$ times the preceding bound, and the new tap excess is at most $`8 n m_j/H\le B n^j/(4Hw)`$. This proves the induction. The complementary part can have arbitrary excess and cannot join the next groups through inactive contacts.

Accumulating the rank increases gives at least $`J BM/(64w)=\Omega_a(J P/w)`$ by the floor bound. This proves (8). These are increases of **rank value** along nested stage endpoints. The proof does not exhibit that many separate changes of an arbitrary monotone report with an unpriced decoder. Between endpoints it uses a matching comparison on a cut of the rank, which is the specific resource needed for (9).
