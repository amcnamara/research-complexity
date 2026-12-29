# Common cuts for comparisons pooled across placements

Use the [experiment and moving tests](fall.md), [census](census.md) and [interval convention](../l3-certified-windows/plateaus.md#fixed-decision-and-quantifiers) at `4569bdde7ae25970862d40225bc4b9f29a3c50fb` for the last item. Write $`D(p,B_0;X,Y)`$ for the maximum number of disjoint nonempty integer intervals $`(l,r]`$ such that no positive circuit of size $`B_0`$ accepts $`X_{p\ge l}`$ and rejects $`Y_{p\le r}`$. Here $p$ is the actual NOT-input integer of a single full physical implementation in the indicated topological order. We allow **smaller** test sets in these tails in each comparison, chosen after the implementation. There is just one comparison budget per interval.

At the fixed scale the same implementation has both properties below.

* The moving cut test fails as in [the reversal proof](fall.md) across **all** placements of that test with arbitrary control weights and carrier rows.
* A common $`O(P/\ell)`$ integers hit all hard intervals obtained by using only covered positives against any negatives, or only covered negatives against any positives. One may mix the two methods, change layouts between comparisons, or use the whole pool of qualifying layouts simultaneously in a comparison. The two one-sided coverage classes are [specified here](census.md), with an enlargement allowing even the additional certificates to be picked after the circuit. The interval conclusion has a control restriction. We do not infer it for arbitrary large masks solely from the moving-order failure.

## Realize both tests at the reviewed NOT count

Use $`J`$ with positive cuts from [(8)](census.md#joint-price-and-scaling), including the small-task weight band, and the perturbed full index $`n=u+\lfloor M/2^{24}\rfloor`$ from [the carrier count](fall.md#the-physical-word). Let $J$ have at most $H$ levels counting zero. Let $n$ have at most $`N_*`$ levels including zero. Use a power of two $t$ of order $`\ell`$ with a sufficiently small fixed multiplier so $`t\le w`$ and

```math
    t(H+\lceil N_*/t\rceil)
       \le N_*+t(H+1)\le v/8192
       \le 2^{\lceil\ell\rceil-17}.
```

This uses $`H=O(P/\ell)`$ and the strictly positive linear slack [computed there](fall.md#the-physical-word). All rounding terms are included eventually. Take the first selector on

```math
                 S=J+\lfloor n/t\rfloor .
```

Use one physical NOT at each binary level by flagged bisection. Given the exact flag of $S$, AND lower thresholds at guesses summing to $S$ to recover exact flags for both summands. Thus the [certificates](census.md) $A,B$ are available. Select the last $`\log_2 t`$ digits by bisection using the following positive wires given those flags, for $`1\le i\lt t`$,

```math
     A\lor\left(B\land\bigvee_j
     ([\lfloor n/t\rfloor=j]\land[n\ge jt+i])\right).
```

These are thresholds of a remainder $d$. It equals $t-1$ if $A$ passes, zero if $A$ fails and $B$ fails, and the true remainder otherwise. Assemble the candidate $n$ from the selected digits and the exact quotient. Split it at the two lower thresholds for $u$ and $`\lfloor M/2^{24}\rfloor`$ as before. Return $`A\lor(B\land G)`$ with $G$ the single reviewed full decision using those flags, dropping nonexistent slots. On $U$ and $V$ any wrong candidate index is irrelevant because $A$ and $B$ are safe there. This is the [two-stage search](../l3-opposite-cuts/branches.md#one-physical-search-and-a-full-fallback) with different ranks and guards.

All sums, flags, bisections and routing cost at most $`O(P^3)`$ beyond the $`O(P^4)`$ certificates and the **one** $`O(P^6)`$ full implementation. Total cost is $`O(P^6)=o(P^8)`$. There is no unpriced hard complement or independent negation bank for a branch. Every stage is deterministic. The actual word in level order is

```math
                          p=tS+d .                            \qquad (9)
```

This is precisely the suffix allowance in [(4)](fall.md#the-physical-word). At $`\lambda\le w`$ the fresh substitution increases $J$ by at most one, so the fall holds even on inputs outside certificate coverage. For larger allowed lags $`\lambda\le\ell`$, the same conclusion follows from the increment bound after (8) since $`(1+\lceil\ell/w\rceil)t\le3\ell`$ and the fall in $n$ exceeds this too. In particular the larger-scale guards and their menus need not know any pinned failure. On the covered restriction $A=B$ the entire word assumes at most two values per $S$.

## What the interval adversary can combine

Choose the multiples of $t$ through the actual word range, including a last multiple if there are padded labels. Their number is $`O(P/\ell)`$. If $`(l,r]`$ misses them then $`\lfloor l/t\rfloor=\lfloor r/t\rfloor=j`$. At $`S=j`$, positive gates alone suffice to compute the two certificates by using the proposed value in the split flags. Call these circuits $`A_j,B_j`$. Outside this value they can do anything. For either such circuit $F$ use

```math
                [S\ge j+1]\lor([S\ge j]\land F).             \qquad (10)
```

On the upper positive tail $`S\ge j`$, and on the lower negative tail $`S\le j`$. With $`A_j`$ this accepts every covered positive on its tail and rejects every negative on its tail. With $`B_j`$ it accepts every positive on its tail and rejects every covered negative on its tail. These statements include the full $U,V$ tails outside the residual. The gates are positive on the entire raw cube without any supplied sign or flag. In particular moving a small trial, changing the core tree or reindexing the logical roles inside a comparison does not defeat the common hit set.

Here is extra freedom **after seeing the word**. At a large, viable, clean root, both signs of the shape are computed inside the bin, independently of the menu tests. Thus in (10) the additional lower and upper tests of [the census](census.md#soundness-even-with-arbitrary-other-words) may be chosen *afresh for that comparison* on top of the original tests. Take the OR of any such success tests and AND of necessary tests. Require the respective one-sided implications for every valid shape. In particular a success test can demand any specified successful mask as a subset, and an upper test can require a bit outside any specified failed mask. Gate these by equality to the intended shape, passing outside it for the upper test. These provide certificates at **every weight**. They pay for all the gates used. This has two useful quantifiers.

1. The gates may be chosen by one common circuit on the recovered shape with both signs and on raw permissions positively. This can handle exponentially many different controls, for example matching families. The permission-count menus used in (7) remain fixed in the physical implementation.
2. For any single comparison, take arbitrary lists of up to $`P^2`$ actual successes and failures with their associated shapes. Enumerating and guarding their subset or excess tests costs $`O(P^3)`$ per root. Thus **every** individual compensated sweep, even with arbitrary successful controls, arbitrary failed right control and arbitrary coherent carrier base, is hit by the same multiples. A polynomial pool within this budget can be combined on that interval. The choices can change without limit from interval to interval. No list, even a short one, must be provided to the physical circuit. A hard comparison on a much larger unstructured mixture is a different issue.

Both forms have $`O(P^4)`$ total comparison cost. One can also simply increase the per-comparison slate up to the remaining gate budget at its actual cost. Even using $`O(P^3)`$ gates per root, the positive comparisons for **all** coarse bins with their separate choices fit $`O(P^5)`$ jointly. This extra flexibility is about which interval can be certified hard. It does not make the selected comparison programs simultaneous outputs of (9).

For any fixed choices covering sets $`X_c,Y_c`$, write $`X'=X\setminus X_c`$, $`Y'=Y\setminus Y_c`$. On the **same** $p$,

```math
 D(p,P^8;X,Y)
 \le O(P/\ell)+D(p,P^8-c_0P^4;X',Y')                        \qquad (11)
```

for a large enough constant $`c_0`$. Indeed if a missed interval had a positive separator $F'$ at that reduced price on the uncovered tails, use $`A'\lor(B'\land F')`$ with the two versions of (10). Disjoint intervals meeting the common hit set use distinct hits. The same survival statement applies separately at each missed interval to any new choice of the additional tests at the same price. This is a reduction, with no estimate of the second term in general.

## Genuine location changes in a common pool

Even without the extra comparison programs, the fixed coverage assertion involves exponentially many incompatible placements of a **linear** control. Here is a direct verification. Use the [three disjoint linear reserves, pruning, small packing and core connection](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep), retaining $`\Theta(P/\ell)`$ hard small trials and a linear carrier. In the pruned left reserve of order $N=\Theta(P)$, expansion $`\sigma`$ and maximum degree $`\Delta`$, delete a further $`\lfloor\eta N\rfloor`$ vertices for sufficiently small fixed $`\eta\gt0`$ and prune again. The same removed-shores estimate leaves an induced expanding backbone $B_0$ on more than half the reserve, with at least $`\lfloor\eta N\rfloor`$ vertices outside. Thus there are $`\Omega(N)`$ distinct outside neighbors by expansion of the reserve and the degree bound.

Attach any subset of those neighbors, using the induced graph. Expansion stays bounded below uniformly. Assign each new vertex to an adjacent backbone vertex. For a cut of boundary $a$, at most $a$ added vertices are on the wrong side of their assignments. The smaller side has size at most $`(1+\Delta)`$ times the smaller backbone side plus $a$, so the backbone expansion gives the claim. Fix the left contact in the backbone before routing the core as in the cited construction. Nothing about a new neighbor modifies the core tree. The other reserves, the small tasks and all contacts can be held fixed. In the census choose $`\beta`$ below the minimum linear fraction and include the number of member sockets as one entry of the shape menu.

Take the all-zero label **coherent** left mask on each shape. At every backbone socket this enables the nonzero role of the zero-label tuple. If two added subsets differ at a neighbor, one of these sockets uses the link in one layout and omits it in the other. These are different nonzero physical stars, each forbidden by the opposite layout. One fixed direct permission template at this contact cannot model both by toggling permissions. More intrinsically, starting at the common marked socket a successful direct reading must use a nonzero role at every visited socket, and the unique offered role forces the next neighbors all the way through the connected task. It therefore recovers the distinct shape. This proves $`2^{\Omega(P)}`$ genuine placements with extensive overlap. The small tasks too may range over the entire expanding class, using arbitrary subsets and orders of the available trials. No assumption of independent disjointness between two placements was used.

The same count of layouts can support **hard control slices**. For each large expanding shape take the [one-sided laws](../l3-weak-guards/law.md#control-laws). Conditioning on modal weight loses a factor at most $`P+1`$ per control in their exponentially small exceptional bounds. Even a fixed common modal value for the varying left control leaves exponentially many shapes by pigeonholing. Keep the right one fixed or do the same with a second varying reserve. Include these weights in the menu. The laws can still avoid any fixed polynomial bank of the indicated filters by choosing controls after it. This use of the laws does not presume failure remains hard against a tester supplied with both signs of a matched weight.

## A strictly increasing raw record

There is also a separate single implementation in the style of [the raw construction](../l3-certified-windows/raw.md) at `b1ecab80017e7723e527e53c65800afd5c4cfe4a`. Allow any increasing integer $`b_0\in[0,O(P)]`$ with positive cuts of joint price $`O(P^7)`$, including the actual word of any $`O(P^6)`$ circuit with $O(P)$ label capacity by the first-difference comparisons. Choose an integer $`d_0\ge1`$, and select the binary digits of

```math
             p_*=wJ+e,\qquad e=n+|x|+\lfloor b_0/d_0\rfloor .  \qquad (12)
```

The total is $O(P)$, using repeated wires and triangular counts. Recover $n$ by splitting the sum, then $u$ as before and reuse the one full decision. This costs $`O(P^7)`$ gates and $`\ell+O(1)`$ NOTs. Every one-port addition strictly increases the actual word. No saving in label capacity is attributed to this variant.

For each bin $`[l,r]`$ of length at most $w$ and each candidate $i$ for $J$ use the positive certificates $`A_i,B_i`$ at $`J=i`$ (here subscripts refer to $J$, not $S$). Use the two tests

```math
 \bigvee_i([J\ge i]\land[e\ge l-wi]\land A_i),\qquad
 \bigwedge_i([J\ge i+1]\lor[e\gt r-wi]\lor B_i).             \qquad (13)
```

The first takes $i=J$ on a covered positive. A passing term on a negative in the lower tail forces $J=i$, else $`p_*\ge l+w`$. The second takes $i=J$ to reject a covered negative. Any failed clause on a positive in the upper tail forces $J=i$, since $`J\le i-1`$ would give $`e\ge l-wi+w\gt r-wi`$. Thus the same coverage and comparison freedom work with the common multiples of $w$, including with $`d_0=1`$ and the full arbitrary bypass. Even separate copies per candidate cost $`O(P^5)`$ per bin in addition to the shared tables. Equation (11) holds for this word with a subtraction of $`c_0P^7`$. No reindexing of an interval between words is used.

The moving reversal still holds at $`b_0=0`$, since $`w\lceil\lambda/w\rceil+\lambda\le3\ell`$ cannot erase the fall. It also holds outside a vanishing fraction of centers for **any** $`b_0`$ if $`d_0\to\infty`$. Indeed the failed substitute uses a shorter prefix by (1), so $`b_0(y(f))`$ is bounded by the pre-step value at $i$. To compensate a remaining fall of $`\Omega(\ell)`$ requires a pre-to-post drop at that prefix of $`\Omega(d_0\ell)`$. These drops telescope down the successful trajectory to $O(P)$ per prefix. The affected fraction is $`O(1/d_0)`$ since $`h=\Theta(P/\ell)`$. We use only the interval conclusion for a completely unscaled arbitrary extra bypass.

## Scaling limits

More generally put $`H=O(1+P G_0/\ell+(m+1)/\beta)`$ as [in the growing price](census.md#joint-price-and-scaling). For $`H=o(P)`$ take $t$ a power of two of order $`P/H`$ with small constant and $`t\le w`$, using a bound $H$ at least $`P/w`$. Both versions have $O(H)$ common hits, the same fixed gate exponents, and (9) still fits the reviewed NOT count. In (12) use $t$ in place of the multiplier $w$ if necessary. The restricted decision alone needs $`\log_2 H+O(1)`$ NOTs, saving $`\log_2(P/H)-O(1)`$ there. No claim of that saving on the full promise is made. All statements use sufficiently large orders and so persist on any subsequence.
