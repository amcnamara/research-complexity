# How many negative bits must change?

Use the [paired construction](pair.md) and [singleton maps and physical graph model](separator.md). For two columns $h,v$ define their **loss set** to be the ports with $`h_p=1,v_p=0`$. These are the only positions that could give spurious directed answers when using $v$ in place of $h$. Call a set of ports hitting if it contains a one of every positive word.

## The natural pairing

Write $P$ for the eight ports of the edited Main descendant, $Q$ for the eight of the edited Test descendant. They share the one variable $x$ and have four distinct other variables. At the same Bob input, all column changes are in $`P\cup Q`$. In either block let $`k_1,k_2`$ count the addresses falsifying each unchanged literal, respectively. Precisely $`2k_1k_2`$ bits differ, since then either choice for the address of $x$ toggles the answer. The total possible Hamming distances are exactly $`\{0,2,4,6,8,10,12,16\}`$, with independent choices of the four counts. For each fixed address of $x$ the two edits go in opposite directions. Thus at most eight ones are lost, and at most eight gained.

For the hard comparison use the subset $`V_H^*`$ obtained by starting with **any** tables for $S$, fixing the square and extra pairs at $11$, and applying the signed filling to the tables. Let $`V_E^*`$ use the same resulting tables. Retain **all** positive rows. Both edited triples use constant tables on all five variables in their union. Before repair the Main split uses the first square test, its guard and $x$. The Test split uses its fixed split bit, the switch and $x$. Copies of these tests are constant too. During repair the only descendant retaining $x$ has its other two slots filled by local pad bits, again constant. Thus this property persists.

The Test descendant is satisfied in both signings because its split descends at the auxiliary mismatch. The Main descendant exactly preserves the square violation. At $11$ that violation holds only in $E$. On the entire subset, then, the column for $H$ is one throughout $`P\cup Q`$ and the column for $E$ differs **exactly** by zeroing $P$. The hard subset still needs exponential monotone size by the very same pullback to $S$. On the easy subset the OR of $P$ uses seven gates and is optimal. Indeed each tuple is chosen by exactly one eighth of the rows, so any set of fewer than eight used inputs misses some row. Its restriction is all zero there, and a monotone circuit accepting that row could reject no negative. The linear lower bound for $E$ in the main claim uses the full negative image.

## Allow the pairing to depend on the entire column

For all sufficiently large members, **some** $`h\in V_H^*`$ has the following property. Every $`v\in V_E`$ whose losses from $h$ lie inside $`P\cup Q`$ loses a hitting set. This allows insertions anywhere. In particular

```math
\max_{h\in V_H^*}
\ \min_{\substack{v\in V_E\\v=h\ \mathrm{outside}\ P\cup Q}}
d_{\mathrm{Ham}}(h,v)=8.
```

At either fixed address of $x$, all four other address pairs in Main combine freely with all four in Test. A hitting set inside the two blocks must take **all four ports on at least one side** at each address of $x$. Otherwise the two omitted tuples combine to give a row that it misses. Conversely these requirements suffice. This gives the lower bound eight, and the natural mate above attains eight for every hard column on this subset.

To prove the property, suppose each $h$ has some replacement $v$ whose losses lie in these blocks and miss a row. For each Bob input of $S$ choose such a $v$ and the five addresses of a missed row. Branch on Bob's choice of just those five addresses. This takes at most 31 internal vertices. In each branch attach one copy of the directed graph of the easy separator. Alice uses the usual filling for her source addresses, overwriting the five addresses with this branch's pattern. Bob supplies $v$. These are separate maps on this rectangle. The five tables are constant for the original hard column, so the changed addresses preserve every selected value on that side. No selected tuple is lost. Any directed answer against $v$ is therefore a directed answer against $h$ on the modified row. Forget the tuple and use the original hard clause decoder to return a violation of $S$. Empty preimages may be discarded. With arbitrary reuse the resulting graph satisfies

```math
D(S)\le 31+32\bigl(g_E+\min(L,g_E+1)\bigr).
```

This contradicts the external lower bound via the [source transfer](separator.md#the-lower-bound-premise-and-exact-sizes). The argument allows arbitrary local choice functions. It makes no assertion about alternatives that may lose bits elsewhere.

## Erasing a fixed set anywhere in the full image

There is also a general bound for any contradictory signing $F$ with the same full product and triple arity. Choose one fixed port set $Z$. Set its bits to zero in every negative, keeping every positive unchanged. Write $g$ for the new minimum monotone cost. If $Z$ is hitting then $`g\le |Z|-1`$ by OR. Otherwise, if $r$ distinct variables occur in its port scopes,

```math
D(F)\le 2^r(2g+2)-1,\qquad r\le 3|Z|.
```

Fix a row $w$ avoiding $Z$. Split the original rows on the $r$ involved addresses. In each of the at most $`2^r`$ branches, Alice sets those addresses to the corresponding bits of $w$. Bob repeats the value at the **original branch address** in both cells on those variables and leaves other tables alone. All selected bits are unchanged. Each chosen tuple avoids $Z$, so every directed answer after erasure gives an original violation. Use the preimage of a graph of at most $`2g+1`$ nodes once per branch and add the binary branching vertices. The full table product ensures the repeated tables are allowed.

Thus for $H$ a fixed set of $`o(N)`$ erasures preserves exponential cost unless it hits every row. Seven fixed erasures anywhere always preserve it by the one-eighth count. Eight on any one block give cost seven. On $`V_H^*`$ alone every proper subset of $P$ also preserves hardness since the three addresses there can be fixed to an unerased tuple without changing any selected value.

The fixed-set hypothesis in the general bound matters. If the erased positions can depend on the negative and range over the whole word, seven erasures suffice to obtain a linear upper bound. Every negative already has a zero somewhere. Complete that block to all zeros. The AND over blocks of the OR of each block separates, using $`L-1`$ binary gates. This operation changes the promise and need not come from a signing.

[Ports.lean](Ports.lean) checks the local validity of both address changes and the criterion for covering independent pairs. [masks.py](masks.py) enumerates the masks of the two edited blocks and the single-block cases. The graph accounting and asymptotic deductions are hand arguments.
