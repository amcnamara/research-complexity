# A price for mixing unverified scalar reports

**PRODUCT · circuit · candidate restriction.** At the [true refresh (1)](reachable.md#the-different-queries), consider sharing a fixed fast rectangular product across all names and versions. If a product needs its participating senders to be present, a sparse outage can force the price back to $`S^{2-o(1)}`$ physical products **per receiving request**, despite free reuse, cancellations, codes and unrestricted choices on the query side. A [different implementation](products.md#decode-the-coefficients-first-on-this-same-family) on these very tests has a power saving. The distinction is whether one first repairs the coefficients or mixes reports whose availability is still individual.

## The interface and conclusion

Use $`p-V`$ sending positions of the code, write $`p_0=p-V`$, and take the data group of $S$ coordinates and $`Q=NV`$ different requests in [the realization](reachable.md). The input on the sender side consists of the true scalar coefficient reports, including the value at $`\theta`$ if desired. Thus sender $j$ supplies

```math
          c_j(A)(\epsilon_{B_1}^{\,\mathsf T},1),
        \qquad c_j(A)=C_{j,A},\qquad c_j(0)=0 .                    \qquad (2)
```

Arbitrary local functions of these reports, either sign, predetermined constants, and the identically zero payload at the zero name are free. One may even supply $`B_1`$ everywhere as a parameter for this side. The independent query side may see the entire matrix $X$ of columns $`X_{vi}`$, all its switch settings and all data depending on those settings alone. The test is at the scalar evaluation stage. Other observations leaking joint information, for example a full vector already computed for a receiver, are not assumed available at this interface. A bypass term is quantified below.

Use any fixed bank of $H$ physical scalar products. Each product slot has a set $I$ of participating senders fixed before the input and outages. An outage can erase all signals from any at most $E$ senders, the same set across the batch. Test the following class.

1. A product meeting an erasure is unavailable. Only products avoiding all erasures may contribute. Grant knowledge of the erasure set to the design of all remaining operations. For each fixed set one may choose any subset of the surviving products, their two factors and the output combinations. There is no inference of an erasure flag by a positive gate in this relaxation.
2. A surviving product is one Boolean scalar from the participating reports times an arbitrary Boolean scalar of the query input. The first factor has Boolean polynomial degree at most $t$ **across senders**. Equivalently allow any XOR of terms each depending arbitrarily on at most $t$ senders in $I$. Such terms may depend on every coordinate of each participating report and on $`B_1`$. Take any fixed $`t\ge1`$, or even $`t=o(\log_2\log_2 n)`$ with $`t\ge1`$.
3. Recover the output matrix by arbitrary binary-field linear combinations of product values, allowing free additions of any sender-only and any query-only outputs. One physical product used many times has just one coefficient matrix. Require the actual $S$ bits at each retained query. The set of retained queries can even be chosen separately for each erasure pattern, of size at least $`\alpha Q`$ for any fixed $`\alpha\gt0`$, independently of the mask. One can instead require the exact remaining code symbols, since the punctured code still has full column rank by its distance.
4. Optionally add a joint correction outside this representation if its mixed difference matrix defined below has rank at most a fixed fraction $`\beta\lt1`$ of the target rank on the retained set.

A standard two-flag bilinear implementation fits with $`t=1`$ when each input linear form on the sender side is obtained by strict parity operations on its designated sender reports. A strict operation gates both outgoing flags on every participating value being present. Each ordinary Boolean product in this accounting requires a distinct physical mixed gate, even granting free costs to make either operand and free output additions. It suffices to count slots with new scalar products, combining all fan-out in item 3. The class also covers small interactions followed by arbitrary XORs across unrelated rows, multiple independent fixed algorithms for outages, and forming a linear combination on the sender side of a pre-existing code before a product. The assumption in item 1 is substantial. Reconstructing unavailable coefficients from other senders, switching a product's required set as a function of outages, or correcting after arbitrary nonlinear mixing calls for a different argument.

Set $`R=\lceil 8p_0\ln(n)/E\rceil`$. For all sufficiently large orders either $`H\ge n^6`$ or

```math
    H \sum_{i=0}^{\min(t,R)}\binom Ri
                  \ \ge\ (1-\beta)\alpha S D Q .                       \qquad (3)
```

Here $`\log_2 R=O(\log n/\log\log n)`$, so the loss is $`S^{o(1)}`$. Since $`D=\Theta(S)`$, this is $`H\ge Q S^{2-o(1)}=n S^{3-o(1)}`$. It rules out a fixed power saving for this class at every growing allowed width, including any subsequence and any fixed $`1/2\lt\sigma\lt1`$. It counts even just one good payload per name. It does not give a multiplicative lower bound for all labels above each name.

## One outage and one rank calculation

When $`H\lt n^6`$ draw a uniform set of $E$ senders without replacement. For a slot with $`|I|\gt R`$ the probability of no hit is at most $`\exp(-E R/p_0)\le n^{-8}`$. Thus some one legal outage leaves **every** surviving slot of support at most $R$. This also works if the success requirement over such outages is any fixed positive probability of a working algorithm for all masks. Now fix this pattern, all surviving choices, and a retained set $`\mathcal J`$ of queries. Name a query by $`j=(v,i)`$. A parameter pair $`(j,k)`$ specifies the vector perturbation in (1). Use $`1\le k\le D`$ and compare with its own control $`(j,0)`$. For any candidate output $F$ take the binary sum

```math
 \begin{aligned}
 \Delta F(A,B_1,j,k)={}&F(A,B_1,j,k)+F(0,B_1,j,k)\\[0pt]
              &+F(A,B_1,j,0)+F(0,B_1,j,0).
 \end{aligned}
```

Each term is on a genuine promised mask, with the same choice of final sign and weight if desired. The two free one-sided terms vanish. Use rows $`(A,k,j)`$ and columns $`(B_1,d,j')`$, for $`A,d\in[S]`$, $`k,B_1\in[D]`$, $`j,j'\in\mathcal J`$, taking the $`(d,j')`$ output entry at each cell. The true difference is

```math
                 [A=d]\,[k=B_1]\,[j=j'] .                             \qquad (4)
```

Thus this square matrix has rank $`S D|\mathcal J|`$. Tags disappear only in taking differences, and each of the four matrices of requests is internally collision-free. This uses the whole batch at once. Summing a bound proved under separate circuits for different receivers would not justify (4).

For one product with factors $`f,h'`$ and output coefficient matrix $W$, the cell is

```math
  \big(f(A,B_1)+f(0,B_1)\big)
   \big(h'(j,k)+h'(j,0)\big)\,W_{d,j'} .
```

For fixed $`B_1`$ the first difference is a polynomial of degree at most $t$ in the $`|I|`$ bits $`c_i(A)`$ by (2). This remains true for arbitrary per-sender functions, because each sender has just two possible scalar rows at that $`B_1`$. Expand in square-free monomials. The resulting functions of $A$ are the same list for every $`B_1`$, although their coefficients can vary freely with $`B_1`$. Hence the first factor as an $A$ by $`B_1`$ matrix has rank at most the binomial sum in (3). Each separated term multiplied by the remaining factors has rank at most one in the displayed flattening, since $`h'`$ uses only row indices and $W$ only column indices. Subadditivity with the allowed joint correction gives (3).

For $`t=1`$ the rank bound tightens to $R$ since the constant monomial cancels. More generally the proof only needs a small common span of first differences on the chosen masks. If the number of outage modes selectable by a slot is $`m_0`$, expand that many virtual slots before the union bound. For $`m_0=S^{o(1)}`$ one still obtains $`H\ge Q S^{2-o(1)}`$, using $9$ in place of $8$ in $R$ if needed. Unlimited possible supports per paid product can evade the estimate.

## Decode the coefficients first on this same family

Here is a positive escape that handles even arbitrary contradictory reports from any $E$ positions. For each of the $D$ actual $x$ units, take the coded symbols in (2) across the senders. Give silence to the $V$ withheld positions. Apply [the positive tensor decoder](../l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) separately to each unit. Since $`E+V\lt S`$, this produces both true value flags of every entry of $U$ at cost $`D p\,2^{O(\sqrt u)}a=S^{2+o(1)}`$. Here a pair of true flags means the two-wire representation with precisely the actual value asserted. A corrupted input can set either, both or neither. For the actual scan extract a symbol by testing auxiliary zero at complete rows, OR over qualifying labels, vote over maps and OR over lists. At these true indices every projected system in the sending set is bijective on the real span and the auxiliary list is zero. Thus every reliable symbol is genuine and available. This costs at most $`p D 2^{g+O(\sqrt u)}`$ up to polynomial factors in $u$ after the tables are available, besides any shared original row-completeness tests.

Now the repaired coefficients and the actual $X$ vectors have complementary flags. Use binary AND and OR for parity by pairing opposite signs for a one and equal signs for a zero. For multiplication of two bits take AND of the one flags and OR of the zero flags. This is a physical positive implementation of every binary operation in the seven-product recursion, since the flags are exact. Padding blocks of $S$ columns to powers of two, with $`\omega=\log_2 7`$, costs

```math
                  O(Q S^{\omega-1}+S^\omega)                          \qquad (5)
```

for all $`S Q`$ requested bits. Each square step has seven subproducts on halves and quadratically many scalar additions, yielding (5) by summation. The case of further unreliable query names can be handled if a common subrecord flag for an entire position is permitted to suppress its block and the affected blocks are dispensable. Below we state a placement in which even the original receiving **labels** need not be supplied as an external address.

For each fixed requested name and version in (1), at a good receiving map every complete auxiliary-zero row has the same boundary at these true indices. Extract each coordinate of $X$ by OR of the corresponding flags restricted to complete auxiliary-zero rows, vote over maps and OR over lists. Since all versions in this placement have bijective real projections, this returns the actual coordinates on true states. Evaluating the formula at **every label** separately is unnecessary on these true states. Even charging $`O(S)`$ data bits per label and standard short votes, the additional cost for all queries is at most $`QS 2^{g+O(\sqrt u)}`$ up to polynomial factors in $u$, including routing the resulting values back to matching labels if required. This part assumes reliable receivers. Wiping an entire receiver can erase an input of the fast product. The next note addresses incomplete scalar inputs separately.

This construction really escapes (3). It aggregates all senders by a nonlinear positive recovery before the fast gates. Its support can survive outages that meet every large designated set. The argument uses the common coefficient geometry of (2), and exactness of the requested true states. Multiple possible solutions at one name or unrelated sender equations can destroy that feature. The lower test and its escape separate the use of redundancy from an unconditional charge per decoded bit.
