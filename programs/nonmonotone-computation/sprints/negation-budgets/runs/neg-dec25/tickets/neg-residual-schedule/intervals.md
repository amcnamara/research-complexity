# Prices on selected layers

Here is a more local obstruction than projecting an entire pair of Hall layers through the source. It concerns the **actual** costs at the chosen placement. No assumed formula for the cost as a function of thickness is used.

Use [the panel parameters](panels.md), and let $z$ be an ambient matching side with $`z\ge n`$. Consider any consecutive weights $`[u,v]`$ on its $`z^2`$ independent edge bits. A circuit need only agree with matching there, even if its behavior elsewhere is arbitrary. Write

```math
a=k-\lfloor k/2\rfloor,\quad m=n-a,\quad
1\le t\le T,\quad r=st,\quad f=m-r .
```

For large $n$ we have $`r\lt m`$. Suppose all three inequalities hold.

```math
\begin{aligned}
v-u&\ge r(m-1),\\[0pt]
v&\ge z+fr+r(m-1),\\[0pt]
u&\le a+r+(z-a-r)z.
\end{aligned}                                                       \qquad (14)
```

Then no circuit of size at most $`n^{\gamma k}`$ with $`2^q-1\le t/4`$ at NOT count $q$ suffices. This also holds for pointwise success $`2/3`$ under both caps on each draw of a finite input-independent law.

## Fixed rows with room for every injection

Choose $a$ anchor rows paired to distinct anchor columns. Give them only those edges. Use $r$ active rows with edges variable only into the $m$ other columns among the first $n$. Index those $m$ columns from one to $m$. Of the other rows, $f$ are reserves. Initially give reserve row $i$ the columns from $i$ through $`i+r`$ inclusive among the $m$ columns. The remaining $`z-n`$ rows start with one fixed edge each onto distinct columns outside the first $n$. Thus the fixed ones on all rows other than the active rows number

```math
c_0=a+f(r+1)+z-n=z-r+fr .
```

Every injection on the active rows into the $m$ columns extends to a perfect matching. After removing the $r$ used columns, the remaining column at position $i$ belongs to $`[i,i+r]`$. Assign these in order to the reserves. Any further edges on the reserve and final $`z-n`$ rows preserve this assertion. Add them arbitrarily for any fixed count

```math
c_0\le c\le c_1=a+(z-a-r)z .
```

A group of $h_0$ active rows confined to $`h_0-1`$ of the $m$ columns still witnesses failure, regardless of the new fixed edges. The full set of anchors and these rows also witnesses deficiency at size $k$.

## One placement works for the entire history

Vary just the active rows, in $t$ panels of $s$ rows. Start them complete into the $m$ columns. Assign them successively as in [the transcript argument](panels.md#successive-assignments). At a given step the fresh columns number $`m-is`$ after $i$ previous panels. This is at least $`n/2`$. When using (2) and (5) on that square, ignore every row except the current panel. The other actual board rows are fixed constants for the comparison at that history.

For every injection, the next board is positive by the reserve property, and on every panel negative the test board is negative by deficiency. Rank comparisons use two boards for an injection. The test board leaves later panels unchanged, and the actual next board deletes their edges into the newly occupied columns. All the boards involved have between $r$ and $`rm`$ variable ones. In particular the deficient rows of a panel negative each still have $`h_0-1\ge1`$ neighbors. Conditions (14) are exactly the conditions that an integer $c$ exist with

```math
c_0\le c\le c_1,\qquad u\le c+r,\qquad c+rm\le v.
```

Take $`c=\max(c_0,u-r)`$. No edge is retuned between histories. An interval circuit would therefore have all the required accuracies on the test boards. The proof of (1), using only $t$ steps, gives $`2^q-1\gt t/4`$. This argument needs no monotonicity of the output outside the interval. No projection of a full square of independent weights into one clip was assumed.

## Consequences at the fixed source price

Put $`L=\lfloor\log_2 N\rfloor`$, $`p=d=\lfloor\log_2 L\rfloor`$ and $`K=2^p`$. Choose a constant $C$ large enough for $`k=\lceil C L/\log_2 L\rceil`$, $`n=k^{16}`$ to satisfy $`n^{\gamma k}\ge N^2`$ eventually. For instance $`C=1/\gamma`$ suffices by $`\log_2 n=(16-o(1))\log_2 L`$. Now $`4K^2\le T`$ eventually, since $`T=\lfloor k^{33/16}\rfloor`$. Take $`t=4K^2`$ for a whole source with $`2p`$ NOTs or $`t=1`$ for a positive subcircuit. Either way (14) is forbidden at this price, even if the designer chooses the interval last.

To see the scale, set $`z=n`$. Every interval with

```math
v-u\ge 3n(a+r+1)                                                    \qquad (15)
```

satisfies (14) regardless of placement. The second inequality uses $`v\ge v-u`$ and $`z+fr+r(m-1)\le n+2nr`$. The third follows by $`u\le n^2-(v-u)`$. For the entire source the forbidden width in (15) is $`O(K^2 k^{144/5})=o(n^2)`$. For positive children it is $`O(k^{144/5})`$. Thus even a union of $`K^2`$ arbitrarily located such positively priced intervals has only $`o(n^2)`$ distinct weights on this board. Repeated intervals, overlap and shared gates do not help this coverage bound, since any one output cone costs at most the total. This compares the numbers of weights, not the numbers of boards.

Taking a larger fixed $C$ handles any fixed polynomial price by the same argument. At a general ambient side $z$ the three inequalities distinguish a placement near a tail from one able to host the comparison. Failure of even one inequality merely leaves this particular embedding unavailable. Narrow intervals can be hard for reasons not measured here.
