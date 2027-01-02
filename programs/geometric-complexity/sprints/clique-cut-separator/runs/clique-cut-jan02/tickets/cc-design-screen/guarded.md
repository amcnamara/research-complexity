# An exact paid screen on the guarded roots

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [replay](background.py)

**Result.** The entire background in the [guard construction](../cc-design-asymmetric/guard.md) at `ce8221338a1d92ef7e607efcc7454cfd1d1d7380` has a polynomial cut test. After the defining cell checks, exactly the ordinary triangle and perimeter tests on the source indices suffice there. The remaining independent position block can be restricted to nested cuts, with a polynomial test for a constant number of pair classes. Every original cut is still present. This addresses the price of **testing the root**, independently of any prescribed reinsertion identities.

## Which cuts survive

Use $`s\ge3`$ original slots, $k=3s$, and source normalized singletons $h$ and pairs $z$ from the [signed grid](../../../../MODEL.md). Keep the entry, zero and cell checks of the construction. Each two-bit cell probability is nonnegative with the stated singleton marginals. Consider the new array itself, including every cancellation encoding. A fixed-layout branch first checks the entire displayed form, as detailed below.

For disjoint blocks with cross pairs the products of the means, call the separate selected means $u,v$ and the internal pair sums $X,Y$. The total loss is

```math
        (1-u)(1-v)+X+Y = (1-u+X)+Y+(u-1)v.                      \qquad (1)
```

If both means are at most one the left side is nonnegative. If one is at least one its block loss alone is a lower bound. Thus safety is equivalent to safety on each block in isolation. Compulsory padding is safe and unused labels do nothing. Only the background with its guard, and the independent position copy, need tests. Comparisons with reduced cuts need no enumeration. Every negative cut would force a negative block cut by (1).

## The background test

Recall the following unnormalized measure on partial patterns. An event is a data index asserted present, or a nonblank register cell prescribing two bits. Its value $`v_e`$ is respectively $`h_i`$ or the prescribed cell probability. Two such events are compatible exactly when they agree on common indices. Put $`b=s+\binom k2`$. Give weight $`1+\binom{b-1}2`$ to the empty pattern, one to each singleton event and one to each compatible event pair. Fill unoccupied registers by blanks. With $l$ data indices present choose $s-l$ of the $s$ dummies uniformly. Write $`N_b`$ for this total pattern weight. The guard has mass one in these units, paired with the events in amounts $`v_e`$ and with blanks and dummies in amount zero. The alternative guard gets the complementary amounts.

For an arbitrary cut $B$ in these labels excluding both guards let $J$ be its pattern hits. Write $U$ for the number of selected blanks and dummies, its empty-pattern hits. Put $`q=\sum_{e\in B}v_e`$ over events only. Let $L$ and $Z$ be the unnormalized sums of $g(J)$ and $`\binom J2`$, where $g(j)=(j-1)(j-2)/2$. The four losses in units of $`1/N_b`$ are

| Guard choices | Loss in those units |
|---|---|
| neither | $L$ |
| both | $Z$ |
| guard | $L+q-1$ |
| alternative | $Z+1-q$ |

Let $`\delta_e`$ be the expected change from $U$ for the singleton event $e$. For a data event it is its selection indicator minus the fraction of dummies selected. For a cell it is its selection indicator minus that of its blank. Since the data means sum to $s$ and each register totals one,

```math
                         q=U+\sum_e v_e\delta_e.                    \qquad (2)
```

**Alternative guard.** For $`U\ge2`$ the empty-pattern contribution to $Z$ is already at least $b-1$, and $`q\le b`$. For $U=1$, (2) gives $`q-1\le\sum_e(\delta_e)_+`$. Singleton patterns pay this via increments to two hits.

When $U=0$, $Z$ counts the compatible pairs of selected events. Delete one endpoint of each such pair, taking a union of the deletions. At most $Z$ weight is lost. This leaves a mutually inconsistent family. Conversely any such family used alone has $Z=0$. Thus the exact remaining test is

```math
               \sum_{e\in I}v_e\le1
               \quad\text{for every mutually inconsistent family }I.       \qquad (3)
```

There are at most four events in one family because their disjoint Boolean cylinders each have fair measure at least $1/4$. In fact their supports are pairwise intersecting sets of size one or two. If they share a common index, within each value of that index the events must prescribe mutually exclusive values at the same other index, or be just the single assertion. The marginals already imply (3). Otherwise two distinct supports meeting at one index require the edge on the two other indices to avoid a common center. All supports then lie on this triangle. On each edge the other two prescribe opposite values to the event at its two endpoints, allowing just one event there. Expanding the eight choices of orientations reduces (3) to

```math
 \begin{aligned}
       h_i-z_{ij}-z_{il}+z_{jl}&\ge0 \quad\text{for each pivot }i,\\[0pt]
       1-h_i-h_j-h_l+z_{ij}+z_{il}+z_{jl}&\ge0 .
 \end{aligned}                                                     \qquad (4)
```

Indeed cyclic $01$ assignments give the second bound, and complementing one index gives the first. These are the usual triangle and perimeter inequalities in coordinates $`h_i+h_j-2z_{ij}`$, as in [Deza et al., equations (1)–(2), p. 126](https://www.cas.mcmaster.ca/~deza/lncs2001.pdf#page=2). The claim here is their sufficiency on this particular background.

**Guard.** For $U=0$ or $`U\ge3`$ the empty pattern already gives $`L\ge1`$. For $U=1$ the singleton patterns pay $`\sum_e(-\delta_e)_+\ge 1-q`$ by changes to zero hits. For $U=2$ ignore any added hits when estimating $1-q$ from above. The following cases show how to pay for simultaneous losses of both initial hits. In each case the paying patterns themselves have zero hits, including any added labels.

* For two blanks let $`p_1,p_2`$ be the probabilities of cells unselected in the respective registers. Then $`1-q\le p_1+p_2-1`$. Couple the two cell tables by their common bit if present, using conditional independence there and ignoring zero-probability branches. Otherwise use the product. If the bound is positive some compatible pair of unselected cells exists. Its unit pattern pays the entire bound.
* For one blank and one dummy let $p$ be the mass of unselected cells in the register. Let $A$ be the unselected data labels. Then $`1-q\le p-1+\sum_{i\in A}h_i/s`$. If $p=0$ this is nonpositive. Otherwise each $`i\in A`$ compatible with some unselected cell pays $1/s$ through one such pair pattern, by dropping the selected dummy. At most two indices are incompatible with every unselected cell, each having $`h_i\le1-p`$. Their combined contribution is at most $`2(1-p)/s\le1-p`$.
* For two dummies with $`a=|A|`$, $`1-q\le 2\min(a,s)/s-1`$. The patterns with two unselected data indices give $a(a-1)/(s(s-1))$ zero-hit mass by dropping both dummies. This suffices since the difference for $`a\le s`$ has numerator $(s-a)(s-a-1)$, and for $`a\ge s`$ the payment is at least one.

This proves the exact test without an extension of the cell tables to any joint law. It uses the actual blank and dummy rules in the construction.
## The position screen

Let $`\mu_i=h_i/s`$ and $`P_{ij}=z_{ij}/[s(s-1)]`$, with $`P_{ii}=0`$. The pair array on any two different positions is $P$. In a position cut let $`n_i`$ be the number of positions selecting label $i$. The contribution of labels $i,j$ to the pair sum is $`P_{ij}`$ times $`n_i n_j`$ minus their overlap count times $`P_{ij}`$. Align every label to the first $`n_i`$ positions, maximizing every overlap simultaneously. Nonnegative entries prove that it suffices to certify

```math
        1-\sum_i n_i\mu_i+
        \sum_{i\lt j}P_{ij}\big(n_i n_j-\min(n_i,n_j)\big)\ge0.        \qquad (5)
```

These are exactly the nested selections $`T_1\supseteq\cdots\supseteq T_s`$ in successive positions. No sorting operation on an unknown cut has to be executed. Unaligned cuts are dominated by their aligned representatives and the difference is a sum of nonnegative entries. With $A$ the complement of $`T_1`$, (5) has left side

```math
       \mu(A)-\sum_{q=2}^s P(A,T_q)
                 +\sum_{2\le p\lt q\le s}P(T_p,T_q),                \qquad (6)
```

where $P(U,V)$ sums over the ordered rectangle. This is the actual surviving comparison. With every $`T_q=T`$, it is the source loss on $T$. With $`T_2=\cdots=T_s=T`$ and $A$ any set disjoint from $T$, multiplying by $s$ gives

```math
                    h(A)-z(A,T)+(s-2)z(E(T)).                       \qquad (7)
```

**The new tests are substantive.** At $s=3$ take three classes of sizes $1,3,5$, called $A,T,B$. Use the following pair values in units of $1/1500$.

| Classes | $A,T$ | $A,B$ | $T,T$ | $T,B$ | $B,B$ |
|---|---|---|---|---|---|
| Value per distinct pair | 60 | 24 | 0 | 148 | 198 |

The singleton totals are $1/10,4/5,21/10$. The minimum original cut loss is $114/1500$ by the 48 class counts. The cells and (4) are nonnegative by direct substitution. Even covariance passes. For the first two class counts the variances are $9/100,4/25$ and covariance $1/25$, a positive definite block. The third count is fixed by the total. Within-class contrasts have eigenvalues $(400-0)/1500$ and $(630-198)/1500$. Yet (7) is $`1/10-3\cdot60/1500=-1/50`$. The ordered loss at mean $3/2$ is $-1/150$. In a genuine law the independent class $T$ could hit at most once, forcing $`z(A,T)\le h(A)`$. Thus the old point is free. The transformation can send a free corner to a forbidden one, as allowed for a one-way transfer. It preserves the genuine and forbidden requirements in the forward direction with the original entry and cell exits. The same synchronized cuts preserve every old tie and strict reading, regardless of the other cuts.

## Paying for survivors when classes are few

Recognize $c$ classes as in [the direct mode](branch.md#exact-controls), this time on source labels. The class counts $`a_{pj}=|T_p\cap C_j|`$ of a nested sequence decrease weakly down each column. Every such table is attainable by nested prefixes in each class. After $d$ positions store the last counts and column totals $`u_j=\sum_{p\le d}a_{pj}`$. Initialize the last counts at the class sizes, totals zero. For a valid next row of counts $v$ the increment to (5) in position order is

```math
    -\sum_j \mu_j v_j+
      \sum_{j,l}P_{jl}u_j v_l-d\sum_j P_{jj}v_j .                 \qquad (8)
```

Here $`\mu_j`$ and $`P_{jl}`$ now denote per-label class readings, with $`P_{jj}`$ the value for **distinct** labels in the class, zero for a singleton class. The final term removes all self coincidences by nesting. The increments are independent of any earlier history at a fixed state.

Give each reachable state a common lower bound on the running loss. Start at one. Require the next bound to be at most the previous bound plus (8) on every allowed transition, and each terminal bound to be nonnegative. Induction proves all cuts safe. Conversely the smallest prefix loss at each state always satisfies the transition constraints. One may compute these integers after clearing by propagating the least incoming reading, with a reachability bit to ignore unused states. This is an explicit finite acyclic certificate. There are at most

```math
                      (s+1)(k+1)^{2c}(sk+1)^c
```

transitions including all layers, previous counts, totals and proposed next rows. The construction pays once per transition, with no assumption about the number of histories reaching a state.

**Price and input recognition.** At the displayed larger slot count $R$ and registered field width $`w_R`$, decode every pair first. Keep the global entry veto and zero exit. For a fixed layout, take the raw pairs across the first two position groups as integers $`V_{ij}`$, check symmetry, zero diagonal and positive total $`H=\sum_{ij}V_{ij}`$. Recover $P=V/H$ and $`\mu`$ by row sums. Rebuild the entire normalized displayed array, including every background entry, zero row, degree, cell and product, and compare to the decoded array after normalization by its mass. Use cross multiplication. Disable the layout on failure. The actual guard construction passes this identity. All recognized nonnegative nonzero arrays, even if the recovered source exceeds an original field cap, obey the algebra above. Entry and cell checks on the original grid are paid when using the forward map. Genuineness there follows from the [signed background identity](../cc-design-asymmetric/guard.md#the-background-and-guard).

The sparse background has $`O(k^4)`$ patterns. Singleton and pair probabilities of completion use just the ratios for sampling at most two dummies without replacement. Even visiting every physical pair for every pattern takes $`O(k^4 R^2)`$ operations. Equation (4) takes $`O(k^3)`$. Use integer units $H$ for (8), and $`O(w_R+\log R)`$ bits throughout since the background normalization factors have polynomial size, the rebuild uses bounded-degree products and the paths have length $s$. Schoolbook arithmetic and bit selections suffice. An overestimate of bounded fan-in gates including the mode for $c$ classes, grouping by equality, decoding and checking the full layout is

```math
  O\left(\left(k^4 R^2+k^4+
    (s+1)(k+1)^{2c}(sk+1)^c(c+1)^2\right)(w_R+\log R)^2\right).
```

Generate the comparison and selection gates in field and table order, wiring fixed integer state addresses. For varying class sizes use $c$ available columns with empty columns padded by zero, and only allow counts within the computed sizes. All target states and predecessor lists are determined by integer counts. Generation takes polynomial time in this bound including addresses, constants and the registered width calculation by [integer powers](../../../../controls.py). Use $`2N_R`$ cube inequalities and four per AND, with NOT and output by equations. This gives a polynomial common branch for fixed $c$ and quasipolynomial for polylogarithmic $c$. On a genuine physical row the recovered source need not be given as a witness. The sign tests are exact on the recognized branch.

## Adverse controls

Run `python3 -B background.py` here with the [referenced fixture](../cc-design-asymmetric/guard.py) at the revision above. The fixture checks its small old cuts. The separate replay checks all 5,973 inconsistent families in each three-slot instance, reads the resulting guard-alternative cuts, compares 384 aligned and shifted position choices and checks the signed fields with cancellation.

* The genuine guarded tie at $s=3$ has first-block count equally one or two, uniform within each block. In the cited strict neighbor, the cyclic events $01$ on indices $0,1$, $10$ on $0,2$ and $01$ on $1,2$ together with the guard alternative give loss $`-2^{-80}/(8N_b)`$. The position block also gives $`-2^{-80}/8`$. Both have a direct check. The position mean is $3/2$ at both signs.
* The three-class example passes the first screen. Changing the class sizes to $1,2,6$ and using the corresponding table in the code gives a failed local screen.
* At $s=5$ all cell and triangle checks pass on the two-block controls at $t=2,3/2,5/2$. The exact ordered minima are respectively $0,-1/8,0$ by (8). Interpolating the first two inputs preserves the local tests and gives minimum exactly $`-2^{-b}/8`$ for mixing weight $`2^{-b}`$, since the synchronized first block attains both endpoint minima. The free input now has an ordered tie. The comparison handles this without imposing any claim of a law.

All of these statements concern a common root decision. The cost at arbitrary class count remains open. Class symmetry is only a sufficient branch, and the guarded roots retain the whole signed source obligation through synchronized cuts.
