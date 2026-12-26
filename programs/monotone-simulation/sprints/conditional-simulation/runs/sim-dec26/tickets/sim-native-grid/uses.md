# A separate obstruction to a small number of uses

The [earlier two-partition theorem for arbitrary sizes](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/reads.md) allows small parts if one only needs $`O(Pk^a)`$ uses of increasing inner answers for a fixed $`a\lt 1/6`$. The [array](array.md) rules out that alternative, too. This is an exact **representation** bound on the specified required outputs. The positive circuit constructed for them is still polynomial.

Take any two partitions of the $P$ labels. Give each variant $e$ a list of Boolean inner answers, each increasing and reading just one part of one of the partitions. The distinct parts used by the list have total size at most $`Ck`$ for fixed $C$. From this list the variant must compute $`g_e`$ of (1) on **all** words. The combining rule may be arbitrary. Count an inner answer once in each list using it even if its gates are shared, and denote the list length by $`t(e)`$. Then
```math
\sum_e t(e)=\Omega_C(Pu)=\Omega_C(Pk^{1/4}). \qquad (7)
```
In particular charging shared gates once in a circuit says nothing comparable about lists of local answers. The order in (7) is attainable by listing raw bits separately for each output, using singleton parts.

## If many labels have at most one medium part

Discard unused parts larger than $`Ck`$ by splitting them first. Use [the counting lemma (5)](covers.md#a-counting-lemma-on-the-probe-stars) at $`d=2`$ and $`\eta=1/1000`$. Suppose at least $`\eta b^2`$ first-copy labels lie in at most one medium part. Use them for $Z$ there. For all but $`O_C(b(\ln u)^2)=o(bu)`$ variants, at least $`\gamma b`$ labels of $D$ belong to the selected probe stars in the indicated direction.

Every label of every probe star is essential for that variant. Put $`t_j-1`$ ones elsewhere in that star and zeros everywhere else. Raising the specified label now meets the threshold. No other same-direction probe meets its threshold, opposite-direction probes see at most one bit each by simplicity, and $`H_p\le s\lt r_j`$. Consequently the input parts of the list must cover all these labels. By (5), its non-tiny parts can cover at most $`\gamma b/16`$ of the indicated labels. The remaining labels require at least $`15\gamma b/(16L)`$ tiny parts and at least as many answers. This gives (7).

## Otherwise separate a variable set and a reserve

All but at most $`b/100`$ bundles have at least $`9b/10`$ labels belonging to medium parts in **both** partitions, by the choice of $`\eta`$. Fix any such bundle $p$ and any variant $`e=(p,j)`$. Omit all labels in its probe stars. At least $`0.89b`$ labels remain in the bundle with both parts medium by [property 3](array.md#fixing-the-lists). Denote these by $F$.

Independently mark each medium part of the two proposed partitions, and each **original row** in the bundle, with probability $`1/16`$. Take labels of $F$ with all three marks for a set $X$ and those with none for $Y$. There exist choices with
```math
|X|\ge b/10000,\qquad |Y|\ge 7b/10.
```
Indeed the expected sizes are $`|F|/16^3`$ and $`(15/16)^3|F|`$ respectively. The membership indicators for two labels are independent unless they share some part or original row. Each label has at most $`(2A+1)s`$ such neighbors counting itself. Both variances are therefore $`O_C(bs)=o(b^2)`$, giving simultaneous concentration by Chebyshev. Trim $X$ down to at most $`b/4`$ if necessary. No input part in either partition and no original row meets both sets.

Fix every outside bit low, including the private bits. All probes stay low. The count $`H_p`$ is the sum over original rows of the row count less the number of exported ranks reached in that row. It increases by zero or one per insertion. Since $`X,Y`$ occupy different rows their contributions add. Along any chain filling $X$, at least $`|X|-su=\Omega(b)`$ steps increase $`H_p`$ by one. The total contribution of $X$ is at most $`b/4`$. Independently, along a chain filling $Y$ the contribution takes every value from zero to at least $`7b/10-su\gt r_j`$ for large sizes.

At each increasing step of the first chain, say from count $a$ to $`a+1`$, set the reserve $Y$ to a prefix contributing $`r_j-1-a`$. With this reserve the step changes $`g_e`$ from zero to one. Hence some local answer in its list must change. That answer involves the inserted input, so it cannot involve any reserve bit. It therefore changes also at the same step on the chain with $Y$ constantly empty. Each increasing Boolean answer changes at most once along that fixed chain. Thus the different steps require different answers, and $`t(e)=\Omega(b)`$. There are $`\Omega(bu)`$ such variants, proving (7).

The choices of the three sets of marks and the reserve are proof devices for individual lower bounds. The partitions, lists and functions are common to all inputs. The proof does not constrain an alternative computation of the final conjunction that omits the specified outputs.
