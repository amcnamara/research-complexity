# What changes if no negative may be accepted?

**One-sided control.** Require rejection with probability one on each negative, including every malformed word, and acceptance with probability at least $`2/3`$ on each positive. With the same signed task and profile there are matched pairs with linear paid gates and linear exact source movement for which every such fixed target reader eventually needs worst movement greater than
```math
 mF,\qquad F=\lfloor a^{1/1000000}\rfloor .
```
The target has an arbitrary distribution of initial states, tapes and origins independent of the input. It uses a single physical permutation per size fixed before that choice and deterministic control afterwards. Charge the worst movement over all inputs and preparations through halt. In particular this lower bound permits unbounded support. The [universal two-sided transfer](transfer.md) uses false positives.

## Inherited construction

Use the [matched family and notation](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md) up to and including the linear source and gate constructions. Make a new choice of the array and mask below. Write $`m=2^a`$, $`w=a^2`$, $`k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor`$, $`c=a+1+w`$, $`N=5m+4c`$. Logs are binary. We recall the facts needed to check the parameter change.

* There are $`n=2^{a-\lceil2\log\log a\rceil}`$ active positions $j$, with $`t=16^{2\lfloor(\log a)/32\rfloor}=\Theta(a^{1/4})`$ probes per position of an $n$-bit array $P$. The probe maps $`f_i`$ are permutations. Their averaging operator and its transpose have norm at most $`\lambda=F^{-2000}`$ on mean-zero functions with uniform measure. Indeed this is the same exponent $`2000/1000000=40/20000`$ as in the [operator calculation](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#permutations-compatible-with-the-source-scan). Use the norm calculation before rounding, which gives exponent strictly larger than $`0.002`$.
* For uniform independent $P$ the balance conditions in the [name construction](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#names-and-masks) hold with probability tending to one. Fix the prescribed corrections. At every clean position the reference digits are $`X_i=P(f_i(j))`$. At most $`n/a^6`$ positions are exceptional. Given any balanced array after correction, there are at least $`2^{n/3}`$ choices of the red set with mutual Hamming distance at least $`n/8`$ and exactly half the positions red. They give different namings. The full profile agrees between source and target **for each choice**.
* For each $i$, in addition to the reference column, the target has tests masking $`X_i`$ by the activity bit, each digit of a high part $y$ of $j$, and the parity of $y$ plus the red indicator on active names. The activity test is $`X_i`$ on inactive names. The other masks need only be used on active names. Call these types, including reference as a type. On blue active positions $`\lfloor w/2\rfloor`$ additional columns encode the position $j$, with at most $`2^{\lceil5\log a\rceil}`$ messages in every fiber on any $8a$ coordinates. See [the column definitions](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#columns-and-the-full-comparison). We use “blue” below only for active nonred positions.

The [linear upper resources](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#gates-and-a-linear-exact-source) hold uniformly for these choices. Only the lower-bound calculation changes.

## Reports from sound preparations

Call a mask fast if the one-sided requirements hold at the given size for some reader with at most $a$ states and work symbols and worst movement at most $`T=mF`$. The set of finite negatives is countable. With probability one the sampled preparation rejects **all** of them. Restrict to this event. A sound preparation can still miss positives.

Use payload-zero positives, one for each signed row and each base column, with its unique accepting column sign. Let $z$ denote the earlier physical slot of the signed row. Every preparation for this mask uses the same $z$ for every test of that signed row. In a sound preparation the [window lemma](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/local.md#exact-recovery-in-a-window) recovers exactly the **accepted** positives meeting its spatial and crossing conditions. Its proof needs only that acceptance implies validity. In particular every spliced acceptance has length $N$, and after pinning the first hit it has at most $2c$ possibilities. Completeness of decoding is required only for the words that the preparation actually accepts. A report identifies $z$, the base column and the actual column sign, equal to the entry plus the row sign.

Independently sample a preparation and a uniformly shifted partition of width $`L=\lceil T/a^{1/8}\rceil`$ each time. Keep the windows meeting the radius-$`T`$ interval with crossing budget $`s=\lfloor\sqrt a\rfloor`$. A fixed positive is reported with probability at least
```math
 2/3-T/(L(s+1))\ge 0.66
```
eventually. Conditional on acceptance the crossing loss follows by averaging over shifts, counting every move through halt. One window costs $`O(mF\log a/a^{1/8})`$ bits including its exterior lists since the remaining overhead is $`2^{O(\sqrt a\log a)}`$.

Take $`G=\lceil C\log a\rceil`$ independent groups of $r=24$ such trials with a sufficiently large absolute $C$. Define
```math
 g=0.65^{24}/2,\qquad e=2(0.34)^{24},\qquad 128e/g\lt1/4096 .
```
Call a slot regular if for **each** test at the slot, at least $gG$ groups report it in every trial of the group and at most $eG$ groups miss it in every trial of the group. For a fixed test the respective group probabilities are at least $`0.66^{24}`$ and at most $`0.34^{24}`$. By binomial tails, choose $C$ so the failure probability for one test is at most $`a^{-12}`$. The expected number of irregular slots is at most $`2mc a^{-12}=o(n/F)`$. This costs logarithmically many preparations because we can discard some slots. There is no union over all $m$ rows.

In every trial retain also the window index reached on first arrival at each physical input slot on each of the $2t$ dummy words with just one signed reference column pair set. Mark absent arrivals. The total number of changes of index over those dummy trajectories is bounded by the total partition crossings plus $2trG$ for early stops. Its expectation is at most $`2trG(1+T/L)`$. Fix trials with a polynomial number of changes and at most $`n/F`$ irregular slots by Markov's inequality. The endpoints of constant runs and their indices take polynomially many bits. This **route record** applies at any earlier row slot with the declared column sign up to the instant of first arrival, since the input prefix agrees with the dummy. A path that halts before that slot cannot accept the positive. Record distinct indices for distinct trials even for identical preparations.

Pad to a common $`K=\Theta(a^{1/8}\log a)`$ fields with a fixed range of indices per trial. A sample selecting each field independently with probability $u$ and containing at most $2uK$ fields costs
```math
 O(umF(\log a)^2+\mathrm{poly}(a)) \qquad (1)
```
bits including indexing. For $`u=\gamma=F^{-3}`$ or $`u=\rho=F^{-180}`$ the probability of exceeding the cap is at most $`\exp(-uK/3)`$, smaller than any inverse polynomial. At every regular blue slot, some single window gives at least $8a$ code coordinates by pigeonhole. Fix such an identity window. As in the parent, given the slot, this field, a sign and $`\lceil5\log a\rceil`$ more bits for the index in the fiber, one recovers $j$.

## Two forbidden descriptions of a random array

Set
```math
 H=\lfloor n/F^{366}\rfloor,\qquad J=\lceil t/F^{84}\rceil,\qquad
 \delta=\gamma^{24}=F^{-72}.
```
A list of $H$ distinct physical slots in increasing order costs $`\lceil\log{N\choose H}\rceil=O(H\log a)`$ bits. We will use such a list with $`O(\log a)`$ extra bits per slot, at most two samples of rate $`\rho`$ within the cap, and polynomially many bits of routing information. By (1) the combined length is at most
```math
 O(m(\log a)^2/F^{179}+H\log a+\mathrm{poly}(a))
 =o(n/F^{144}). \qquad (2)
```
One can fix all field widths and decoding conventions before drawing $P$, since the graph and code are fixed independently. In the counts below enumerate all such strings, ignoring those that fail to give the required numbers of distinct indices, identities or slots. A string specifies constraints on array bits. We do not have to verify that any preparation realizes it.

**First description.** For each listed slot decode a clean blue identity $j$ and its sign using an indicated field of the sample and the short hints. The positions must be distinct. A second field of that sample gives at least $J$ reports for distinct indices of one type indicated per slot. Use the first $J$. Since $j$ determines the masks on blue, we know $`P(f_i(j))`$ by removing the mask and sign. If the slots have density $`\alpha=H/n`$ among the $n$ positions and their probe images have density $`\beta`$, the parent mixing calculation gives
```math
 F^{-84}\le \beta+\lambda/\sqrt\alpha
 \le \beta+\sqrt2 F^{-1817}.
```
Thus at least $`n/(2F^{84})`$ independent bits are prescribed. For a fixed string the probability is at most $`2^{-n/(2F^{84})}`$.

**Second description.** Use two samples of rate $`\rho`$ for two sets of blue identities $`j_z,j'_z`$ at the same physical slots, with signs $`\sigma_z,\sigma'_z`$. Require each list separately injective and $`j_z\ne j'_z`$ pointwise. This time the short record includes both possible dummy routes in each trial and a subset of the $K$ fields, specified by its index mask only. At each $z$ a triple $`(i,h,b')`$ consists of a reference index, a group number and a column sign. Select this triple if all 24 dummy routes for $`(i,b')`$ at $z$ in group $h$ are present and belong to the subset. All selected triples can be determined without the contents of those fields. For each, form the same equation for this $z,i$,
```math
 P(f_i(j_z))\oplus P(f_i(j'_z))=\sigma_z\oplus\sigma'_z. \qquad (3)
```
Count with multiplicity, at most $2G$ per $z,i$. Define $Z$ to be the number of satisfied equations minus half the number selected. The forbidden event for this description is
```math
 Z\ge (g/16)H\delta tG. \qquad (4)
```
Thus a few wrong equations are allowed. Simply listing which ones are wrong could exceed the length in (2).

For a fixed string every equation has mean satisfaction $`1/2`$, since each permutation separates $`j_z,j'_z`$. We bound the upper tail without assuming independent equations. For either identity set $A$ of size $H$, let $`d_A(v)`$ count all $`(j,i)\in A\times[t]`$ with $`f_i(j)=v`$. Then $`d_A/t`$ is the transpose averaging operator applied to its indicator. Separate the constant part and use the mean-zero norm bound to get
```math
 \sum_v d_A(v)^2
 \le t^2\left(H^2/n+\lambda^2 H\right)
 \le 2t^2 H^2/n .
```
The last step uses $`H/n\ge F^{-366}/2`$. Writing the two sets as $A,A'$ gives the following bounds on single-bit changes of $Z$ and their squared sum,
```math
 c_v=2G(d_A(v)+d_{A'}(v)),\qquad
 \sum_v c_v^2\le 32G^2t^2H^2/n .
```
Consequently (4) has probability at most $`\exp(-g^2n\delta^2/4096)`$. Indeed expose the array one bit at a time. Each conditional-expectation increment takes two opposite values of magnitude at most $`c_v/2`$ by averaging the same unexposed bits. Its conditional exponential moment at $x$ is bounded by $`\exp(x^2c_v^2/8)`$, using the hyperbolic cosine bound. Multiply the conditional bounds and optimize Markov's inequality to get the tail $`\exp(-2u^2/\sum_v c_v^2)`$ at deviation $u$. If the sum is zero the positive deviation is impossible.

Union bounding over (2) excludes both descriptions with probability tending to one, since $`\delta^2=F^{-144}`$. In particular there is a $P$ satisfying balance and excluding both descriptions. The descriptions do not include the red masks, row orders or lists of true reports in a larger sample. Their possible dependence on $P$ is handled by counting all strings **before** choosing $P$.

## Producing a large common sample

For each fast mask on this $P$ take the fixed trials above. Call a regular clean blue slot concentrated if a window reports at least $J$ indices of any one type there. Fewer than $`n/F`$ slots are concentrated. Otherwise choose one witness window and type for each, retaining one sign per position, leaving at least $`n/(2F)`$ positions. At rate $`\rho`$ the expected number with both witness and identity windows selected is at least $`n\rho^2/(2F)`$. Samples above the cap contribute at most $`2m\exp(-\rho K/3)=o(H)`$. A bounded sample therefore gives $H$ slots as in the first forbidden description.

Now sample at rate $`\gamma`$. Call a selected triple at a slot bad for this layout if its declared sign is the actual reference answer there and **none** of the trials in its group reported that positive. We need three properties.

1. At most $`n/F`$ regular clean nonconcentrated blue slots fail either of the following requirements. First, every masked type has a report paired in the sample with its reference report at the same $i$. Second, at least $`(g/4)\delta tG`$ triples are selected at the slot.
2. Among all regular blue slots at most $`n/512`$ have more than $`(g/64)\delta tG`$ bad selected triples.
3. The sample is within the cap.

For the first requirement of item 1, fix the slot and type. Choose one reporting field per test and pair it with one reporting reference field at the same index. Regard the $t$ pairs as edges on the fields. Since the slot is nonconcentrated each field meets fewer than $2J$ incidences, counting loops twice. A greedy disjoint subcollection has size at least $`t/(4J)`$. Its pairs are retained independently with probabilities at least $`\gamma^2`$. The chance of no pair is at most $`\exp(-t\gamma^2/(4J))`$, smaller than any inverse polynomial in $a$. Union over the polynomially many types.

For the second requirement use the triples with the actual reference sign in groups where **all** trials report that reference. There are at least $g tG$ such triples at the slot. Each uses 24 distinct fields and each field belongs to fewer than $J$ of these triples, since a field fixes its group and trial and actually reports all the corresponding indices. Greedily color the triples with at most $24J$ colors so that triples of the same color use disjoint fields. Each triple meets fewer than $24J$ others. Color classes of size below $`F^{78}`$ contain in total at most $`24JF^{78}=o(t)`$ triples. In each larger class selections are independent with probability $`\delta`$. A lower tail bound gives failure probability at most $`\exp(-F^6/8)`$ for retaining half the mean in one such class. Union over the classes leaves at least $`(g/4)\delta tG`$ selected triples except with probability smaller than any inverse polynomial. Hence by expectation and Markov, item 1 holds with probability tending to one.

For item 2 at a fixed regular blue slot at most $etG$ triples have the actual sign but no reports throughout that group. Each is selected with probability at most $`\delta`$, including zero if any route is absent. Markov gives probability at most $`64e/g`$ of exceeding the stated bad count. Among at most $2n$ slots the expected number exceeding it is less than $`n/4096`$. The probability of violating item 2 is at most $`1/8`$. Item 3 follows with high probability from (1). The three properties therefore hold simultaneously for some choice.

Record this sample **with** contents, indices and route records. It costs $`O(m(\log a)^2/F^2+\mathrm{poly}(a))=o(n)`$ bits.

## Two layouts give the bias

If all masks from the separated collection were fast, two would have identical such records. For at least $`n/16`$ positions blue in the first mask and red in the second, take the sign-zero earlier slot in the first layout. Discard irregular, exceptional and concentrated slots, and failures of item 1. This loses at most $`3n/F+n/a^6`$. For each retained slot the paired reports certify an active blue row also in the second layout. Indeed the printed column pair leaves exactly a matched row pair by soundness. The physical earlier slot fixes the signed row within a layout. Subtracting its two reported column signs for a masked test and its reference cancels the row sign and the reference digit. The resulting tests give activity, all of $y$ and its parity plus color. Because the layouts are fixed across trials, even reports from **different** starts use the same signed row at this slot. The second position must differ from the first, now red under the second mask.

Discard irregular and exceptional slots in the second layout costing at most $`n/F+2n/a^6`$, and discard item 2 exceptions for both layouts costing at most $`2n/512`$. At least $`n/32`$ slots remain eventually. Keep one representative per second position, leaving at least $`n/64`$ since each position has two signs.

For each such slot the route record selects the same triples in both layouts. Suppose (3) fails. The actual column signs then differ. For a selected triple with this index its declared sign must be the actual sign in exactly one of the layouts. If any trial in its group reported that positive there, its field would belong to the sample by the route test. The identical report in the other layout would contradict soundness there. Therefore the triple is bad for the layout with that actual sign. At most $`(g/32)\delta tG`$ selected triples at this slot can have false equations, whereas at least $`(g/4)\delta tG`$ triples are selected. Thus the excess over half is at least $`(g/16)\delta tG`$ at **each retained slot**.

Independently take smaller samples of rate $`\rho`$ in the two layouts. At least $`n\rho^2/64`$ of these slots in expectation have both identity fields selected. The contribution of pairs above either cap is $`o(H)`$, so some two bounded samples give $H$ slots with distinct identities on each side. Their hints, the common route record and **only the field index mask** of the larger sample give the second forbidden description. The per-slot estimate implies (4). This contradiction yields a nonfast mask for every sufficiently large size.

Fix those masks and their source tables. Every fixed control eventually has at most $a$ states and symbols. Thus the lower bound is simultaneous against arbitrary layouts and distributions at each sufficiently large size. The group argument allows missed positives and does not extend to preparations that can accept negatives. In particular the false reports used by the three-start transfer preclude the soundness step even when all reader layouts are fixed.
