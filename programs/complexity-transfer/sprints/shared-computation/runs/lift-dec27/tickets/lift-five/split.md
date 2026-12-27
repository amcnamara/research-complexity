# Five losses reduce the full problem to the XOR restriction

Use the [binary Index model](https://github.com/amcnamara/research-complexity/blob/b1da88410128c66813ff2f05b72ac65e2c6e6790/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-erasure/one.md) with a deletion-minimal contradiction $F$ on $N$ variables, $`p=4N/3`$ triples with three distinct variables each and exactly four occurrences of each variable. A port $(c,t)$ names an occurrence and three addresses in its scope $`S_c`$. With $`s_c`$ the falsifying word, the $`L=8p=32N/3`$ ports are

```math
X(a)_{c,t}=[a|_{S_c}=t],\qquad
Y(b)_{c,t}=\bigvee_{i\in S_c}[b_i(t_i)\ne s_{ci}].
```

There are $N$ row bits and $2N$ column bits. Use every pair. Keep all positive $X$ unchanged. A single function on **distinct words** $y$ in the negative set $V$ can zero at most $k$ additional positions per word, with no charge for computing that function. Let $`g_k(V)`$ minimize binary monotone gates jointly over this choice and an exact separator on the $L$ inputs. Fan-out is free. The upward closure of the positives separates since every original pair has a directed difference. Erasures preserve that fact.

A table is mixed if it contains both values. Put $`V_\oplus`$ for negatives from tables that are **all** mixed. Then

```math
g_5(V_\oplus)\le g_5(V)\le g_5(V_\oplus)+64N.\qquad (1)
```

In particular the full and XOR-restricted models have the same polynomial versus exponential question at five. No lifting premise enters (1). At four there is a further residual class described below.

## One explicit circuit on the original ports

For a variable $i$ and a bit $e$, take any $`j\ne i`$ sharing some scope with it. For each $`f=0,1`$ independently choose a block containing $i,j$ and take its two ports with $`t_i=e,t_j=f`$. The union is a set of four ports hitting every row with $`a_i=e`$. The two blocks can coincide. Let $`d_i(e)`$ be the largest number of original zeros on such a set. Set

```math
s(y)=\max_i\{d_i(0)+d_i(1)\}.
```

When $`s(y)\ge8-k`$, take the first maximizing choices and zero all remaining ones on the eight chosen ports. The two sides are disjoint and hit all rows. All choices can be made on $y$ itself.

For each $i,e$ compute the AND of all four-port ORs just described. For each $i$ take the OR of its two side results and then AND over $i$. Every row makes one side true for every $i$. Each edited word makes both sides false for its chosen $i$. To count gates let $`m_{ij}`$ count occurrences containing both variables. For fixed $i,e,j,f$, AND the $`m_{ij}`$ two-port ORs. The OR of the two results for $`f=0,1`$ equals the AND over all pairs of choices by distributivity. This costs $`4m_{ij}-1`$ gates for the given $j$. Taking the AND over neighbors costs altogether $`4\sum_j m_{ij}-1=31`$ per side since the sum over distinct neighbors is eight. The final cost is at most $`64N-1`$ gates. The criterion is exact for these two consecutive address splits.

For $`R_k=\{y\in V:s(y)\lt8-k\}`$ we have

```math
g_k(R_k)\le g_k(V)\le g_k(R_k)+64N.\qquad (2)
```

Indeed restrict any successful map and circuit for the lower comparison. Conversely use an optimum map on the residual words and the explicit choice elsewhere. AND the two separators once. Even if the edited images collide, at least one factor rejects each edited negative and both accept every positive. The map is defined before any row is seen. If the residual class is empty, the explicit circuit suffices.

## Columns containing constant tables

An active block has some zeros. Its zero tuples fix one address of each mixed variable and allow both addresses of each constant variable. If a constant satisfies the clause, the block has no zeros. View each active block as the cylinder of rows extending its fixed addresses. These cylinders cover the cube since the formula contradicts. Call a cylinder short if fewer than three addresses are fixed.

If any table is constant, the long cylinders alone fail to cover. Every long clause omits that variable, so they form a proper subfamily. Satisfy them by deletion minimality and realize the assignment through the mixed tables. This argument also proves that one cannot have just singleton nonempty zero sets in the presence of any constant table.

Take a row missing all long cylinders. On every coordinate requested with just one polarity among **all** active cylinders, set the address to the opposite value. This cannot create membership in any cylinder. The adjusted row must hit a short one, and every fixed coordinate there occurs with the opposite requirement somewhere as well.

* With at most one fixed address the block has at least four zeros. Use both halves of that block, giving $`s(y)\ge4`$.
* With two fixed addresses it has two zeros. Split on either of them and take these two zeros in one half. An opposing cylinder contributes at least one in the other half. Thus $`s(y)\ge3`$.

This proves (1) by the same combination as (2). In the four-loss residual class having a constant table, every active shortened block has exactly two zeros. On the mixed variables its two tests form a binary constraint. These binary constraints are **unate together**. If two asked for opposite addresses of any shared variable, they would already contribute two zeros each on opposite halves. Moreover on the opposite half of any requested mixed bit even a pair of quarter-blocks can contribute at most one zero. All these are necessary restrictions. The exact residual test for the displayed circuit is $`s(y)\le3`$.

## What remains on all-mixed words

Write $`b_i(t)=t\oplus z_i`$. Each block has a unique zero at $`s_c\oplus z|_{S_c}`$. These words recover $z$ since each variable occurs. A block without a zero or with more than one zero excludes membership in $`V_\oplus`$, and the preceding argument proves the converse on the promise.

Deletion minimality forces both polarities at each variable. Otherwise one could satisfy the proper subfamily omitting it and extend by that variable. Thus $`d_i(e)`$ is either one or two on all-mixed words. It is two exactly when two occurrences have the same falsifying bit on $i$ (translating to $e$) and opposite falsifying bits on some other common variable. Call this a **split at the literal**. Hence the following are sufficient for a linear separator on the indicated classes.

* At five, one split anywhere suffices for all of $V$.
* At four, splits at both polarities of one variable suffice for $`V_\oplus`$. Other columns still require the previous test or a separate argument.

On the remaining XOR game the inputs are $a,z$ and the original answer at occurrence $c$ means $`a|_{S_c}=s_c\oplus z|_{S_c}`$. A column may offer up to $k$ more pairs $(c,t)$ as acceptable tuples, where the row must still have $`a|_{S_c}=t`$. The extra choices may depend arbitrarily on $z$. Denote the minimum binary covering rectangle DAG size with these rules by $`D_k`$, counting terminals. Then

```math
g_k(V_\oplus)\le D_k\le g_k(V_\oplus)+\min\{L,g_k(V_\oplus)+1\}.
```

An answer needs $`\lceil\log_2 L\rceil`$ bits. The [binary cover argument](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/separator.md#the-promise-and-all-legal-outputs) applies directly. True rows times false columns give one rectangle per gate or used input. Conversely at a leaf use the named input. At each internal node use AND if both child wires accept all its rows. A child missing a row forces the other wire to reject every parent column by the cover. Thus use OR if both miss and the other wire if exactly one misses. This costs at most one gate per physical internal node under arbitrary overlap and reuse. No clause-only decoding of an extra tuple is assumed.

Finally the [private-word bound](https://github.com/amcnamara/research-complexity/blob/b1da88410128c66813ff2f05b72ac65e2c6e6790/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-erasure/one.md#lower-baseline-and-six-erasure-control) gives $`g_k(V)\ge(8-k)p-1`$ for $`k=4,5`$. It uses constant tables, so this particular lower argument is for the full model. [Halves.lean](Halves.lean) checks the short-cylinder selection, row coverage, loss arithmetic and the combination of maps.
