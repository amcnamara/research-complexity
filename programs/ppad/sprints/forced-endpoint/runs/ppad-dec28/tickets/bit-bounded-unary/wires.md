# A single use across the two maps

Use the [mutual edge and source conventions](../../../../../../CONTROL.md). Impose unary output locality and exactly one endpoint distinct from zero. Count, for each vertex coordinate, **all** the records of $S$ and $P$ together that read that coordinate. The construction has maximum count one, even counting printed nonpadding names. Every named input is essential on arbitrary probe strings. Some inputs are forced to zero at actual edges. They are included in the count.

## Moving the colour

In the [earlier unique construction](../bit-unary-batches/observations.md#shortening-the-construction) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb`, the colour output and a second output read the same live anchor. A shared zero wire and repeated addresses also ran up the count. Giving the colour to a coordinate already used by the dependency cycle allows the **first** successor to be blue. A second mutual edge will turn the colour red.

Let $C$ have $n$ elements, $`n\ge1`$. For an integer $`H\ge2`$ let $`Z=C\times[H]`$. In group $i$ exactly one label $`z_i=(i,\sigma_i)`$ is live. Write $`\ell_z=[z=z_i]`$ for $`z=(i,j)`$, and $`\delta(z)=i`$ if live and $`\delta(z)=\bot`$ otherwise. Take a set $B$ with a fixed element $`b_*`$. The two address maps must be injections

```math
C\xrightarrow{\gamma}B\xrightarrow{\beta}Z.
```

Use one bit $`w_b`$ per address $b$, one $`r_z`$ per label and one private zero coordinate $`d_z`$ per label. Place $`w_{b_*}`$ first. No extra colour bit or separate copy of an anchor is present. The width is $`m=|B|+2Hn`$. Here are the records on all vertices.

| Output | $S$ | $P$ |
|---|---|---|
| $`w_b`$ | $`r_{\beta(b)}`$ | $0$ |
| $`r_z`$, $`z=(i,j)`$ | constant $`\ell_z`$ | $`w_{\gamma(i)}`$ if live, $`d_z`$ otherwise |
| $`d_z`$ | $0$ | $0$ |

The choice between two predecessor wires is made when writing the record. Each such record is a copy with **one** input. The arities are fixed, and only the constant tables for $`S_{r_z}`$ vary. In particular a probe with $`d_z=1`$ at a dead position returns one there in the predecessor.

* The successor reads exactly $`|B|`$ distinct $r$ bits, since $`\beta`$ is injective.
* The predecessor reads $n$ distinct $w$ bits, by one live label per group and injectivity of $`\gamma`$. It also reads $`(H-1)n`$ distinct private $d$ bits.
* These three sets of names are disjoint. There are $`|B|+Hn`$ genuine dependencies, of which $`(H-1)n`$ read the private zeros. Neither unused vertex bits nor record padding act as free copies. The colours and the counts hold with each record listing only its essential names.

If arities are hidden along with the tables, one can omit all $d$ bits and replace the dead predecessor records by constants. The same proof then uses width $`|B|+Hn`$, but the arities alone would disclose the live set. Keeping the private bits gives the stronger fixed-arity statement and accounts for their full cost.

## All components

Let $U$ be supported on exactly the live $r$ positions. Then $`P(0)=0`$, $`S(0)=U\ne0`$ and $`P(U)=0`$. A tail $v$ of a mutual edge satisfies $`P(S(v))=v`$. Substitution gives the following **equivalent** equations.

```math
w_b=d_z=0,\qquad r_z=0\ \text{for dead }z,\qquad
r_{z_i}=r_{\beta(\gamma(i))}.
```

In the dead case $P$ reads a zero output of $S$. Put $`h=\delta\beta\gamma`$ and $`a_i=r_{z_i}`$, with $`a_\bot=0`$. The only remaining equations are $`a_i=a_{h(i)}`$.

* Suppose $h$ is a single cycle on all of $C$ and $`b_*\in\gamma(C)`$. Every $`a_i`$ has one common freely chosen value, so the only tails are zero and $U$. Write $`V=S(U)`$. Its $r$ block is the live indicator and $`V_{w_b}=\ell_{\beta(b)}`$, in particular $`V_{w_{b_*}}=1`$. Thus $`0\to U\to V`$ is a path with a unique red answer.
* Suppose $h$ is obtained from such a cycle by sending one value to $`\bot`$. Every orbit reaches the break. All $`a_i`$ vanish, and zero is the only tail. The path is $`0\to U`$ with a unique blue answer.

Every head is the successor of a tail. These lists exclude any further edges, even loops or disconnected components. The cycle is in the **dependencies** of the coordinates, while the vertex graph has only a path and isolates.

## The change of one record

On the intact input the $n$ addresses used by $`\gamma`$ already map onto all $n$ live labels under $`\beta`$. Because $`\beta`$ is injective, every unused $`b\in B\setminus\gamma(C)`$ maps to a dead label. Changing just $`\gamma(i)`$ to such a $b$ preserves injection and breaks exactly the arrow at $i$. The two descriptions differ only in the input name of $`P_{r_{z_i}}`$. In particular the tables, the first successor, the entire successor map and the proposed second successor agree. The broken input need not continue to use $`b_*`$. The output colour of its only answer is still zero.
