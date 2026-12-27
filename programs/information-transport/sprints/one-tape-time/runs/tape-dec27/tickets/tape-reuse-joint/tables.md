# Testing the actual final bit of a circuit table

**Outcome.** In the natural packing below, every common positive works at both settings of the very last truth-table entry. The logarithm of the intersection exceeds the seed length by $`\Theta(S\log\log S)`$ for typical fixed prefixes. This is too much for the [joint theorem](joint.md), which tolerates a sufficiently small constant times $`S`$ at this packing. More decisively, an exact deterministic continuation can accept **all** these common positives at both settings in $`O(m^{2-\alpha})`$ steps after free prefix preparation for some $`\alpha\gt0`$. This rules out the proposed movement bound on this source.

## One family with a fixed prefix

Take $`N=2^n`$ in increasing binary address order, integer $`S\ge n^2`$ with $`S\log S=o(N)`$, and size at most $`S`$ in binary AND and OR and unary NOT gates. Inputs, fan-out and output choice are free. One may charge for constants. Use the parameters of [the slot packing](../tape-reuse-many/base.md#model-and-shared-packing) at `b9d2fe5f28c69d5d9e1bf7d4231366f5570d1cd8`, based on [UPDATE](../tape-update-edits/packed.md) at `d2639566200a659073e5c1d7261819fc8c8fbe0e`. Rename the packed length $`D_*`$ and the prefix information length $`f`$.

```math
\begin{aligned}
L&=\lfloor\log S\rfloor,\quad H=\lceil\log L\rceil,\quad
u=L-6H,\quad a=2^{3H},\\[0pt]
D_*&=a\left\lfloor S(L-10H)/a\right\rfloor,\quad
d=\lfloor\log D_*\rfloor,\quad m=2^d,\quad f=D_*-m,\\[0pt]
P_X&=X0^{N-1-3m-f},\qquad X\in\{0,1\}^f .
\end{aligned}
```

Eventually $`0\le f\lt m`$, $`m=\Theta(SL)`$, $`d\sim L`$ and $`m/d=\Theta(S)`$. Fix $`X`$ before drawing a fresh uniform $`m`$-bit seed. Define

```math
A_b(X)=\{D:P_X D b\text{ has circuit size at most }S\},\qquad |D|=3m .
```

The selector is the entry at address $`N-1`$. There is no auxiliary input bit or unary header. A common prepared configuration may depend on $`P_X,n,S`$, and must answer correctly on every suffix. We count motion only from first exposure of $`D`$ through the answer, as in the free preparation question.

## Spare gates admit many more joint positives

Use any one fixed choice of $`\rho`$ from [the group construction](groups.md), say $`1/8`$. Let $`J`$ be its omitted shuffled indices. Enlarge them to

```math
K=J\cup[0,a\lfloor SH/a\rfloor),\qquad T=|K| .
```

The chunk length $`B=2^{d-p}`$ there has $`B/2\ge m^\rho/2`$, eventually a multiple of $`a`$. The set $`J`$ is a union of half chunks. Thus $`a`$ divides $`T`$, and $`(1-o(1))SH\le T\le 2SH`$ by $`|J|=O(m/d)=O(S)`$.

Fix arbitrary $`X,y`$ and $`T`$ additional bits $`v`$. Set $`x=y`$. For $`i\notin K`$ put $`z_i=y_{\pi(i)}`$. For $`i\in K`$ use successive bits of $`v`$ in increasing order. We claim the whole table is YES at either value of $`b`$.

1. Use a single lookup of the virtual word $`Xyv`$ of length $`D'=D_*+T`$. Route addresses in $`X`$ directly. Force the following padding to zero. In the interleaving and the $`y`$ interval route to $`y_i`$, $`y_{\pi(i)}`$ or $`v`$ as specified, with the appropriate offsets. Test address $`N-1`$ separately and force the selected constant there. Subtraction of fixed starts, comparisons, parity of the interval offset and rotations use $`O(n)`$ gates by elementary carry circuits. No alignment with the end of the full table is needed.
2. For $`J`$ precompute membership and the count of members below each half chunk, indexed by the high $`p+1`$ bits of $`i`$. Hardwire this small table by an indicator per row and output bit ORs. For a member of $`J`$, add its low offset for the rank. For $`K`$, positions before the extra cutoff are all present. Thereafter add the cutoff and subtract the precomputed number of elements of $`J`$ below that cutoff from the $`J`$ rank. This handles a cutoff inside a half chunk. Total routing cost is $`O(n+2^{p+1}\mathrm{poly}(d))=o(SH/L)`$ since $`p\le(1-\rho)d`$.
3. Decode the low $`\log a`$ bits of the virtual address into $`a`$ indicators. In groups of at most $`u`$, build every subset OR by adjoining one indicator at a time. For each group of $`a`$ successive virtual data bits, at most $`\lceil a/u\rceil-1`$ additional ORs combine its selected subsets. Mask these outputs by the indicators of the high address and combine. Indicator trees of the next power-of-two size cost $`O(a+D'/a)`$ gates. Constants can be synthesized once. The total is at most

```math
D'/u+2\lceil a/u\rceil 2^u+O(n+a+D'/a)+o(SH/L)\le S
```

eventually, since $`D'\le S(L-8H)`$ leaves at least $`2SH/u`$ gates, $`a=\Theta(L^3)`$ and $`2^u\le S/L^6`$. In particular no threshold shift pays for the selector.

For each fixed prefix this yields at least $`2^{m+T}`$ distinct common data words. Taking the additional bits from the shuffled copy itself includes every $`D(y)`$ in the joint question. Allowing them to vary proves that even the intersection bound fails for every fixed $`\delta`$ in (1) of [the theorem](joint.md).

For comparison the full catalogue has log size at most $`SL+O(S)\le D_*+12SH`$ eventually. In a depth-first listing of the reachable cone of $`j\le S`$ gates, at least $`j-1`$ of at most $`2j`$ predecessor slots discover new gates. The remaining at most $`j+1`$ references each use at most $`\lceil\log(S+n+2)\rceil`$ bits. Gate types, flags, counts and a possible direct output cost $`O(S)`$ more bits. Summing the intersection sizes over distinct $`X`$ costs at most this catalogue, by appending zero to each word. Thus except on at most $`2^{-4SH}`$ of uniform $`X`$,

```math
m+T\ \le\ \log |A_0(X)\cap A_1(X)|\ \le\ m+16SH .
```

## A fast exact continuation on this source

Take a common prepared state with a clean work interval, the parameters available near its start, and the prefix retained for any necessary fallback. Run [the grouped layout](groups.md#paying-for-the-layout) on the physical $`3m`$ data bits. Save all data in its tracks. Check the identity and all shuffled comparisons outside $`J`$. After verifying the length, accept for **either** actual selector if both checks pass. This is sound by the construction using $`K\supseteq J`$. In particular every common seed succeeds. Otherwise the stored input and prefix are available to resume unrestricted exact decision, with no cost claim on these failures. One may preserve the original prefix configuration on separate tracks and simulate the given exact decider with the saved suffix. Only a single answer is issued. The fast branch needs no copy of the long prefix and takes $`O(m^{2-\alpha})`$ steps, even generating the ranks afresh. It is available for any fixed $`X`$ with the specified free preparation. There is no assertion of a fast full-table algorithm from blank.

## What would change the conclusion

* A new source needs enough *fresh* common data after one fixed prefix. Freely supplying a full copy of the seed would allow its two completions to be prewritten and compared on one sweep, with fallback elsewhere. When only a subset of seeds survives, the conditional loss in [the theorem](joint.md#tail-and-the-single-charged-run) must fit inside the exponent.
* A direct application with these orders needs a much smaller intersection, or an upper bound on the mixed words available to the paired records in place of the global count. The current construction explicitly places an easily checked superset inside the actual intersection. Sharpening only the upper count for the same prefixes cannot remove it.
* Even a successful charge of order $`m^2/(d\log(2d))`$ at $`m=\Theta(S\log S)`$ is polynomial in the threshold. The [program target](../../../../../../STATE.md) also needs a larger scale or a way to accumulate new charges on a single input.

Run `python3 -B groups.py` for the scaled tests. Comparing symbolic lookup positions at 5,588,992 addresses over both selector values checks routing, including the final entry. The gate estimates, conditioning and exact fallback are analytic.
