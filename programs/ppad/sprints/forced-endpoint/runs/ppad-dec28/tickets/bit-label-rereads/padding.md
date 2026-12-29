# When extra coordinates cost extra reads

Use [the cover theorem](supports.md) throughout, with $`s=\lfloor\log w\rfloor`$ above the constant threshold and $`w`$ polynomial in the original dimension. Write $h$ for the number of added zeros. The original edge names are kept visible in these examples, and all choices are made before seeing a vertex.

## Copies, including one high-use flag

For each extra bit choose an old edge and XOR that raw edge into the extra bit. This fixes zero and colour, is its own inverse, and has cap two in both directions regardless of multiplicity. The support on the two layers is already present for that original edge. Thus $`G_s`$ is unchanged by any number of copies. Grouping up to $`\lfloor s/2\rfloor`$ original edges together gives $`G_s=O(n/s)`$, and coverage of all labels gives $`sG_s\ge2n`$. The reread cost stays $`\Theta(n)`$.

For a direct upper bound, check every copy of an edge just after its first occurrence in the [cycle traversal](rereads.md#width-scales-and-upper-bounds), remembering its bit. Every copy is read once and any discrepancy rejects. All the original repeats still cost $`M-2n`$ in that schedule. This construction also handles the extreme case in which just one edge supplies all the copies. In the other direction, a plan rereading only its copies across blocks has at most two attainable shared patterns and fails [inequality (1)](rereads.md#a-quantitative-transfer) at polynomial width.

## Distinct subsets of a matching

Use the $n$ diagonal edges of the alternating cycle, denoted $`x_i`$, with distinct endpoints on both shores. For a fixed integer $`t\ge2`$ choose a list of $h$ subsets $`E_j\subseteq[n]`$, each of size $t$. Change each helper by

```math
z_j\longmapsto z_j\oplus\bigoplus_{i\in E_j}x_i .
```

The core bits never change. The map is a whole-cube involution fixing zero and colour, with both caps at most $`t+1`$. Each helper has exactly the two copies of $`E_j`$ as its combined essential support, one on each shore. The offset changes only a constant in the two restricted tables. Testing consistency is part of exact recognition.

Take all $`\binom nt`$ subsets once. For $`s\ge4t`$ each bag covers at most $`\binom{\lfloor s/2\rfloor}{t}`$ such helpers. Conversely split the indices into chunks of size at most $`\lfloor s/(2t)\rfloor`$, using full chunks except at the end. Form bags taking both copies of at most $t$ chunks. These $`O_t((n/s)^t)`$ bags suffice for the helpers. Use another $`O(n/s)`$ for the core. Consequently

```math
G_s=\Theta_t((n/s)^t),\qquad
R_*(w)=\Theta_t(n^t/s^{t-1}) .
```

For example the all-pairs map has cap three and costs $`\Theta(n^2/\log n)`$ repeats at width $`n^c`$ with fixed $`c\gt0`$. The constants in that last expression may depend on $c$. This is an explicit polynomial-time example where the number of extra reads grows faster than $m$, even though all information comes from the original $m$ bits. If consistency is promised for free, just testing the old coordinates with the cycle traversal would instead suffice.

## Worst case at polynomial padded lengths

For every fixed $`C\ge1`$ there is a fixed cap depending only on $C$ for which the worst-case cost, over maps of at most that cap in both directions, is $`\Theta_C(m+h)`$ for $`0\le h\le n^C`$ at polynomial width above the threshold. This is a statement about the **maximum** over allowed maps. The minimum over maps remains $`\Theta(m)`$ at the same lengths. The order of these quantifiers matters.

Here is an existence proof for the lower bound on that maximum. Choose a fixed integer $`t\gt C`$, for instance $`t=\lfloor C\rfloor+1`$. Use the previous involution with independent uniform $t$-subsets, allowing repeated choices. Set $`\rho=(t-C)/(2(t-1))`$ and take an integer $`K\gt2/(t-C)`$. With probability tending to one every set of $`u\le n^\rho`$ indices contains fewer than $`Ku`$ chosen subsets counted with multiplicity, for $`u\ge1`$. Indeed, for a fixed size the probability of any violation is at most

```math
\binom nu\binom h{Ku}(u/n)^{tKu}
\le \left[
  \frac{\mathrm e n}{u}
  \left(\frac{\mathrm e}{K}n^{C-t}u^{t-1}\right)^K
\right]^u.
```

The event is empty if $`Ku\gt h`$. The bracket is $`O_C(n^{1-K(t-C)/2})=o(1)`$ uniformly in this range, taking the stated choices as functions of $C$. Summation is bounded by a vanishing geometric series. This is just a count of support patterns.

Since $`s=O(\log n)`$, every bag now covers at most $`Ks`$ helper positions, by considering even just its left indices. Thus $`sG_s\ge h/K`$, and $`sG_s\ge2n`$ still. Apply (5). The general inverse-row scan gives the matching $`O_{t}(m+h)`$ upper bound. All the lists and local tables have polynomial print, with the [same conjugation costs](rereads.md#accounting-and-logical-scope). Sampling the lists takes polynomial expected time. The existence proof makes no claim of a deterministic construction of these sparse lists for every length.

In particular quadratic padding can have order $n$ cost using copies, order $`n^2/\log n`$ using all pairs, or order $`n^2`$ using a suitable list of triples. All three fit the same common cap four. One can take the same $`h=\binom n2`$ and $`w=n^c`$ for all three. The number of printed coordinates alone cannot distinguish them.
