# What exactness adds for the same columns

[The sweep control](sweeps.md) realizes the proposed bill and all the local charges on the original donors. Can an exact decision reuse the same query family by changing the order, polarity, timing, work-tape computation or final rule? There is a restricted negative answer. This part **uses completeness on additional inputs**. Its lower bound concerns a translate of the original law, without any change to the law used in the control.

## A restriction on a small part of each query

Use [the parameters, columns and masks](columns.md) with any of the three choices in [the comparison](sweeps.md). Fix the allowed $`fff`$ prefix. Let $`p=\lceil 3sn\rceil`$ and take the first $`p`$ groups **after** group zero. There is room since $`2^h/(sn)\to\infty`$. Let $`I`$ be all raw suffix positions in these groups. Let $`\pi`$ project a length-$`M`$ query to the unit masks reading the $`b`$ field coordinates in each of these groups. Then

```math
|I|=pvb=O(Sn^2)=o(N),\qquad
|\pi|=pb=O(sn^2)=o(M).
```

In particular no selected position is the pending first bit. Write $`E_\ell(z)`$ for the actual encoded column of suffix $`z`$. Impose the following restriction on **every real run on this slice**, at every submitted query of length $`M`$.

```math
\pi(\text{query})\in
\{\pi(E_\ell(z)):0\le\ell\lt v\}. \qquad (6)
```

The same $`\ell`$ must work on all the selected coordinates of that one word. It can depend on all the data and history. Even $`\ell`$ itself need never be announced. Other bits of the query can be arbitrary. The assertion includes the case of asking only whole original column words. The machine can use unboundedly many calls and make any other local computation in the [one-tape model](../tape-scale-queries/queries.md).

**Candidate bound.** For any exact decision of $`A`$ obeying (6) with only length-$`M`$ queries, worst-case work displacement after the three-quarter cut is $`\Omega(NS)`$. In fact this holds on all but $`2^{-\Omega(Sn)}`$ mass of one translated YES law chosen before the machine. Other lengths are also allowed if on the runs in question their total log positive catalogue is $`o(Sn)`$, counting multiplicities, as specified below. This is a movement bound even at unit reply cost. Its exponent $`1+\mu`$ is strictly greater than $`2\mu`$. The restriction in (6) is an extra assumption on data. Local travel and high packet incidence alone leave it unforced. See [the monitor comparison](monitors.md) for versions assuming it only on observed calls.

## One offset for all donors and calls

For each group in $`I`$, mark the first bit of its first row. Let $`e`$ vary over the $`2^p`$ strings supported on these marks. For any fixed donor $`z`$ and $`\ell`$, the map

```math
e\longmapsto \pi(E_\ell(z\mathbin{\oplus}e))
```

is injective. A toggled bit changes the field element by a nonzero basis vector, multiplied in (1) by $`x^\ell\ne0`$ at a nonzero node, and the changed position belongs to a separate group. The field coordinates are all read by $`\pi`$. Moreover, at a fixed $`\ell`$ the projected unshifted vector has at most $`2^{bm}`$ possibilities over the entire donor law, by (2) with $`m=\lceil J/v\rceil+1`$. Addition of a given offset acts on this vector independently of the donor by linearity. It is essential here to count possible **columns**, since the number of whole donors could be far too large.

For fixed $`\ell`$, donor column description and positive target word, at most one offset gives its projected value. The number of forbidden offsets is thus at most $`v 2^{bm}|B_M|`$. Using $`J\le\delta N^\mu/2^{18}`$, $`v\ge CN^\rho`$, $`s\ge(3/4)N^\sigma`$, $`b\lt2n`$ and $`\delta\le64C\sigma`$ gives

```math
\begin{aligned}
bm &\le 2n\left(\frac{4\delta}{3\cdot 2^{18}C}s+2\right)
\le (\sigma/1536+o(1))sn,\\[0pt]
\log(v 2^{bm}|B_M|) &\le
(\sigma/1536+\sigma+o(1))sn\lt p .
\end{aligned}
```

The last line uses [circuit counting](../tape-scale-stream/cut.md#model) and $`\log v=O(n)`$. Choose one remaining offset $`e_*`$ at each length. Its existence is enough. No uniform search or advice to the machine is used. For **every** original donor $`z`$ and **every** $`\ell`$,

```math
\pi(E_\ell(z\mathbin{\oplus}e_*))\notin\pi(B_M). \qquad (7)
```

The shifted suffix is still easy. The original row circuit costs at most $`U/128+o(U)`$ by [the row proof](../tape-scale-stream/travel.md#source-parameters-and-gate-cost). The offset costs $`O(np)=o(U)`$ by OR of address tests and XOR costs at most four more gates. Therefore $`z\mathbin{\oplus}e_*\in Y_{n-2}(U)`$ and $`fff(z\mathbin{\oplus}e_*)\in A`$. Translation leaves the law exactly uniform on every fixed set of at most $`J`$ rows. On the physical schedule of [the control](sweeps.md) each packet's joint projection of written bits over all calls consequently has the same marginal distribution as before. The actual replies change from all YES to all NO. We do not claim equality of the states after a reply.

## Fixing input bits once suffices for replay

For each shifted donor tail $`z'`$, every tail agreeing with it on $`I`$ has the very same projected vectors in (7), because each group is calculated separately. Condition (6) forces a NO reply to **every** length-$`M`$ query on any of these tails. Take the union of these restrictions over all shifted donors. On this union the original machine agrees step for step with the machine using the empty length-$`M`$ catalogue and the true oracle at every other length. This follows by induction up to each actual submission. Even if the new machine behaves quite differently elsewhere, the first different reply on one of these inputs would contradict (6) and (7) on the real path. This reasoning covers work before the cut and a submission spanning it.

Apply the [packet argument](../tape-scale-queries/queries.md#replay-and-count) at `69e938735126c4e58ee2eac0151020e14805ebc2` to this modified machine. On the counted shifted donors its paths are accepting by completeness. For clarity, use the following adjustment.

* In the local record of a packet with consumed positions $`J_p`$, append the actual bits on $`I\cap J_p`$ in increasing order. Here $`p`$ as a subscript indexes packets. The visit fields already specify the positions, so the record stays prefix-free. Scan any unread input to the marker with stationary work head as in the earlier proof. Over the whole path the extra length is exactly $`|I|`$, with no factor for the number of calls or visits.
* The same cuts and entry and exit symbols, slab snapshots and local visits give accepting splices for the modified machine. Every selected packet preserves its assigned bits in $`I`$. Consequently **each entire splice** lies in the union above, and its acceptance is sound for the real machine. This uses (6) on arbitrary inputs there, including longer hybrid runs. An assertion about just the words issued on the donors would fail at this step.
* Let $`T_p`$ be the distinct consumed tuples for a local record among counted paths, $`\ell_p`$ its enlarged length, and $`d_0=\lfloor k/16\rfloor`$. Thus $`\prod_p|T_p|\le |A|`$. A deficient record satisfies $`|T_p|2^{\ell_p+d_0}\lt2^{|J_p|}`$. It has $`Fv_p\le\ell_p\lt|J_p|`$ for its $`v_p`$ visits and a fixed field cost $`F=O(n)`$ at least $`2b`$. As before its positions meet at most $`|J_p|/b+2v_p\le4k/b\le J`$ rows. The shifted law gives occurrence probability below $`2^{-\ell_p-d_0}`$ without conditioning. Prefix-freeness bounds the mass with a deficient record by $`2^{-d_0}`$.

For all other counted paths of post-cut displacement $`D_{\rm work}\le N^2`$ one obtains

```math
L\le \log |A|+F(1+D_{\rm work}/W+L/k)+2gWL/k+
(1+L/k)d_0+|I|+H_{\rm other} . \qquad (8)
```

Here $`k=\lfloor Jb/4\rfloor`$, $`W=\lfloor k/(16g)\rfloor`$ as in the control, now with the actual machine alphabet. The empty length-$`M`$ catalogue needs no labels. In the single-length case $`H_{\rm other}=0`$. The two terms for snapshots and deficiency allowance sum to at most $`3L/16+o(L)`$. Since $`\log|A|+|I|=o(L)`$, $`W=\Theta(Sn)`$ and $`F=O(n)`$, (8) forces $`D_{\rm work}=\Omega(NS)`$. The paths above the cap already meet this movement bound.

With other lengths, take any fixed polynomial length cap on the donor runs being counted and the corresponding $`F`$ from [the finite proof](../tape-scale-queries/queries.md). Suppose their other calls have $`\sum_{i:M_i\ne M}\lceil\log(|B_{M_i}|+1)\rceil\le r_n=o(Sn)`$. The label bound gives $`H_{\rm other}\le(1+L/k)r_n=o(L)`$. Thus the mass satisfying those conditions and having less than a sufficiently small constant times $`NS`$ moves is still at most $`2^{-d_0}`$. No cap on hybrid durations or their other catalogue prices was used.

## Boundary of this result

The [Lean checks](Pins.lean) isolate the simultaneous exclusion count, the sum of charges on pinned coordinates and the agreement of the assembled input there. The argument would also work for other query families with a shared small set of input positions certifying constant answers on rich easy inputs. In this case the small set certifies a reply across **all possible completions** of the query outside its projection.

For an exact fast reduction the projected behavior on the shifted slice and its arbitrary continuations would have to escape (6), or comparable information would have to flow through other calls. High local rank on the original donors alone forces no such projection template on the rest of the domain. Arbitrary adaptive queries, the cost of implementing a substitute oracle and the general [scale question](../../../../../../OBLIGATIONS.md) remain open.
