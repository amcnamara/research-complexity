# A matching that survives every simultaneous choice

**Candidate upper.** On the [fixed experiment](pool.md#fixed-experiment), for growing $r=O(\ell)$, one deterministic full circuit of size $o(P^8)$ uses

```math
             k=\max\{2r,\ell-L+\tfrac32\log_2(1+r)\}+O(1).        \qquad (8)
```

The matching is present. All assignments to any subset of its supplies preserve the answer. Either constant at **each** supply, tried individually, changes a NOT input and a physical mask permission on promised words of **both** signs. Clamping any nonempty subset of the nonheader NOT outputs at **all** uses gives some wrong answer. There is only one output. No hardness premise enters the construction.

## Spend some of the width on actual changes

Use the [reviewed interval assertion](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` for the six files at `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f`. For any fixed binary matrix with $n$ columns and $O(n)$ rows, fixed target and an interval of $`g=O(\log n)`$ consecutive mask weights, the positive circuit of price $`n^4 2^{2g+O(\sqrt{\log_2 n})}`$ decides membership in the enabled span on that entire interval. Both signs and arbitrary nullity are necessary here.

Use the [binary port columns](../l3-interfaces/columns.md#the-forced-vector) at `f710864360bdd4f45e268026587e9a4e263757d2`. The column at a vertex with local address contains its charge in the target coordinate and a one at the addressed coordinate of each incident edge. A coherent row sums to the unit target. A covering table defines a functional with its entries on edge coordinates and one on the target coordinate. It vanishes on every allowed column by parity. These two certificates persist on the full upward and downward closures. For this matrix $M$ and target $`v_*`$ take $`\mathrm{diag}(M,I_P)`$ with target $`(v_*,0)`$. Every enabled identity changes the rank by one but its coefficient in a solution must be zero. The height is $O(P)$.

At eight set $`g=\lfloor\ell\rfloor`$. Write

```math
 h=\min\{r,\lfloor g/2\rfloor\},\quad B=g-h,\quad
 q=\lfloor |x|/B\rfloor,\quad D=1+\lfloor P/B\rfloor,\quad
 p_q=P-Bq.
```

Always enable the first $p_q$ identities. At two designated bins optionally enable a subset of the next $h$ identities. For **any** such setting with $z$ extras, the total weight is

```math
                    P+(|x|\bmod B)+z \ \in [P,P+g).              \qquad (9)
```

Use one copy of the interval circuit at $n=2P$, start $P$. Call the result $W$. Changes to the padding feed this very decision. All the masks have the same correct span answer.

Compute all raw weight thresholds by a quadratic positive count. Let $`u=\lfloor D/4\rfloor`$, $`v=\lfloor D/2\rfloor`$. The four threshold bits of $q$ at $u,u+1,u+2,v$ and four paid NOTs supply the five disjoint block indicators by AND. The two special bins are $u,u+1$. The three data blocks are $[0,u)$, $[u+2,v)$ and $[v,D)$. At large orders $`Bu\ge P/4-B`$ and $`Bv\le (P+B)/2`$. Thus all positions for extra identities exist at special bins. Each bin from $u$ through $v-1$ admits both signs at weight $Bq$. Extend a coherent row for one sign. For the other omit all ports of a fixed vertex, realizing the prescribed incidences everywhere else by constant tables on a spanning tree after correcting the total charge there. See [the earlier argument](../l3-strict-words/replacement.md#how-many-digits-can-be-exceptions) at `795f2484f276be557c68f6cfc31e2359ae1b9474`.

## One common list of physical NOT gates

Besides the four header NOTs, use

```math
          K=\max\{2r,\lceil\log_2 D+\tfrac32\log_2(1+r)+C\rceil\}
```

NOTs for an absolute constant $C$. The first $r$ are sources and the last $r$ are targets, with any bijection matching them. The following rules are combined by positive block indicators **before** each physical NOT, with just one NOT per position. Denote its output by $o_i$.

**Data blocks.** Use [the central level](../l3-omitted-arcs/selector.md#a-large-list-without-a-separate-header) at `212b39e6d88f33b26c9d0a94d87458b1cef65727`. Take a most populated level of $`\sum_{i=1}^r i w_i`$ within $r^{3/2}$ of its mean on independent fair bits. Its variance is at most $r^3/4$, so such a level has at least $`c\,2^r/(1+r)^{3/2}`$ prefixes. Append all suffixes of length $K-r$. This gives at least $D$ words. Any increasing comparison between different prefixes has at least two gains. If there were just one at $i$, the score change would be positive without losses and negative with any losses, all of which have index greater than $i$.

For each data block choose an increasing list of this form with one word $w^d$ per bin $d$ in the block. In the middle block include witnesses of both signs at every bit. For the suffix this is free. For a prescribed single prefix bit take a consecutive run of at least $`(r-1)/2`$ other indices. On this run the sums of half the indices rounded down in number fill an interval centered within $O(r)$ of half its total, with radius $`\Omega(r^2)`$. Move a leftmost subset one place at a time until rightmost to see there are no gaps. A partial sum on the remaining free indices approximates half their total within $r$. The prescribed bit changes the centered sum by at most $r$. Thus for growing $r$ either value can be completed at the chosen level. At most $2K$ words are needed and the middle block has $`\Theta(P/\ell)`$ bins. Choose them before filling out the sorted list. For bounded small $r$ the price follows by taking only the all-zero prefix of length $r$, adding a bounded number of places if needed. The necessity assertion here is only for growing $r$.

For coordinate $j$, let $N_j$ consist of earlier nonheader indices except its matched source when $j$ is a target. In each data block use the ordinary input function

```math
      \bigvee_{d:\,w^d_j=1}
         \left([q\ge d]\land\bigwedge_{i\in N_j:\, w^d_i=0} o_i\right).
                                                                  \qquad (10)
```

It recovers the selected digit by induction. The correct term is available for a one. A false term from an earlier rank would need all previous gains omitted. Lexicographic order gives a previous gain. At equal source prefix it cannot be a source, and with different prefixes at a target at least two gains occurred. The exclusion is therefore safe. Only positive rank thresholds and earlier NOT **outputs** are shared between input cones. In particular no forward gate reintroduces a forbidden supply in (10).

**Special bins.** At $u$ use zero as the input of each source, at $u+1$ use one. At either bin feed each target just its matched source output. Set unmatched positions to zero there. Concretely a target receives the OR of the three gated data expressions and

```math
                  ([q=u]\lor[q=u+1])\land o_i
```

for its own source $i$. The bin tests are already supplied by the header. This is a direct physical path. A substitution changes just this occurrence. Even a simultaneous set needs no cone copies. In the data blocks the entire added term vanishes for either substitution. Inside the special bins the data expressions are all gated off. No preceding target change can affect a later special-bin rule.

## Decoder and actual changes in the padded test

On a data block the NOT inputs are $w^q$ exactly. Decode by the positive conjunction of the corresponding inputs and outputs for each listed rank. Prefix ORs on these live flags give $`[q\le d]`$ for padding. On the special bins the header alone selects the basic padding. Combine by the block indicators.

Partition the $r$ targets into $h$ nonempty groups. At bin $u$ drive one extra identity per group by the OR of that group's target outputs. At bin $u+1$ drive it by their AND. Route to the next $h$ positions after the appropriate $p_q$ using the two header flags. No extra permission is enabled elsewhere.

At $u$ the target outputs are all zero. Forcing any one designated supply to zero turns its target output to one and raises the corresponding mask permission. At $u+1$ the target outputs are all one. Forcing any one designated supply to one lowers its target output and mask permission. Every effect occurs on both promised signs. For $`r\le\lfloor g/2\rfloor`$ there is one identity per pair. In general all $2^h$ masks of optional identities occur under joint substitutions at a fixed special-bin input. This is an actual rank change for every added or lost identity. Equation (9) proves correctness in every case, including every mixed subset of either polarity. There is no enumeration of subsets by the circuit.

## Keep the nonheader gates necessary at their other uses

Give $o$ and the bitwise complement of a list word their usual binary values with the earliest nonheader bit most significant. On each data block define two positive comparisons by

```math
     T_{\diamond}=\bigvee_{d\text{ in block}}
        \big([q\ge d]\land[o\ \diamond\ \overline{w^d}]\big),
                    \qquad \diamond\in\{\gt,\ge\}.
```

These are comparisons with fixed constants, implementable by folding AND and OR over the bits. The thresholds decrease with $d$, so on the block these compare with $`\overline{w^q}`$. Return $`T_{\gt}\lor(T_{\ge}\land W)`$ on that block and $W$ on the two special bins, using only the header flags to combine. Honest operation and every allowed trial give a tie on data blocks. This is one bit. There is no separately required report.

In a different test, clamp the outputs at **all uses** of any nonempty set of the $K$ nonheader gates, with individual constants. Take the first such position. For a clamp to zero choose a middle-block rank with intended input zero there and a promised positive. The altered output word is smaller, forcing rejection whatever the later gates do. For a clamp to one use input one and a negative, forcing acceptance. All earlier positions are correct. Thus these are gates needed at the final answer even if arbitrary other nonheader outputs later in the order are clamped too. The tested direct dependencies tolerate every simultaneous intervention for a different reason, namely tolerance of the changed ranks by the same padded test.

## The success conditions themselves remain distinct

For each $0\le t\lt r$ take the same circuit and OR into its answer

```math
        [q=u]\ \land\ [\text{at least }t+1\text{ of the }r\text{ target outputs are one}].
```

A positive table costs $O(r^2)$ gates. At $u$ the count equals the number of supplies forced to zero. Thus every set of size through $t$ with either constant at each site still passes on both full closures. Every size $t+1$ set forced to zero fails on a negative at that bin. This works even for $`t\to\infty`$ and $`t=o(r)`$ in the original logarithmic range. The whole-output clamp test is unchanged on the middle block. Equality of optimal prices cannot imply equality of correctness tests on a given DAG.

## Total price

There are $K+4$ NOTs. All raw thresholds, block choices, input cones, leaf flags, padding, comparisons and final gates cost $`O(P^2+DK^2+r)`$ in addition to the one span circuit. In (10) the cost allows private terms for every position and bin. Formula (9) uses at most $P$ identity columns despite the number of possible masks. At $g=\lfloor\ell\rfloor$ and $r=O(\ell)$ this gives $`P^{6+o(1)}+O(P^2)=o(P^8)`$. At any fixed degree $a\gt4$ choose $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ and $2c\lt a-4$. Then $B=\Theta(\ell)$ uniformly in $r$ and (8) still holds at $o(P^a)$. The construction uses the interval assertion of the review. The intervention and necessity conclusions are new deductions.

**Separate candidate for smaller exponents.** Apply either [the common-law supplier (15)](../l3-common-laws/host.md#raw-selector-and-the-direct-circuit) at `0c3d11cfeba262dadb159f21d327160a1b84e977` or [the coordinate supplier](../l3-scalar-queries/result.md) at `01074531ff909ccfad8bd0d44a22692da372d39e`. Both allow arbitrary nullity on this same matrix with $2P$ columns and $O(P)$ rows. The respective span prices would be $`P^{7/2}2^{3g/2+O(\ell/L)}`$ and $`P^{7/2}2^{g+O(\sqrt\ell)}`$. With a fixed $`0\lt c\le1`$ and $`3c/2\lt a-7/2`$, either would give (8) at every fixed $`a\gt7/2`$. Neither enters the result at eight.

## More pairs than logarithmically many

For $`r\gt r_0=\lceil\ell\rceil`$ keep just $r_0$ pairs in the main list. Eventually $K_0=2r_0$ nonheader gates suffice there. Add the remaining disjoint pairs and include all $r$ targets in the same $h$ groups. At the special bins use exactly the same rule for the new pairs, including the direct term. On every data block give **both** NOTs of each extra pair the same input $`[q\ge m]`$ for $`m=\lfloor(u+v)/2\rfloor`$. This threshold, gated by the data-block flag, uses no direct marked supply. Form padding and the two regular comparisons on the main list as before. These comparisons ignore all new positions.

Use a second comparison on the extra outputs $o'$ against all ones before $m$ and all zeros thereafter. The two positive tests are

```math
      T'_{\gt}=[q\ge m]\land\bigvee o',\qquad
      T'_{\ge}=[q\ge m]\lor\bigwedge o'.
```

Inside the data-block formula replace $W$ by $`T'_{\gt}\lor(T'_{\ge}\land W)`$. The first clamp in the main list still decides the comparison if there is one. A clamp only in the extra positions is detected below $m$ in the middle block if any output is forced to zero, and at or above $m$ there if all are forced to one. The middle block has both signs on either side. Putting all sources before all targets remains possible since the main computations ignore the extra positions and the extra data rule uses only the header and raw thresholds.

Thus the main all-subsets construction retains (8) and its necessity test at $2r+4$ NOTs for arbitrarily large $r$ with $`r=o(P^a)`$ in the respective fixed degrees. This uses $O(r)$ extra gates, with the optional threshold for deliberately failing at $t+1$ omitted. At a constant fraction of the cap the same estimate works for sufficiently small fractions. The endpoint $`2r\approx P^a`$ with little space for positive gates is outside this estimate.
