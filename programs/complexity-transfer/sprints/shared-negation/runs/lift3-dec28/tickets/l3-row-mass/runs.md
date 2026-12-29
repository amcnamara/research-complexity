# A guaranteed path with a small total loss

Use [the model and conventions](law.md) at `63eadfcd65438ac4690d4f293cdf156bb8ea35db` with the three Lift2 premises, $`K\le 2P`$, and **any** correct separator of size at most $`P^8`$. There is no restriction on its NOT producers. Here is a constructive baseline that does not assume a previously known hard endpoint. All word scores below are just the empty-prefix score with $j=0$, $`W=\alpha=1`$.

## One fixed law and three guarantees

Take one raw piece $U$ on **all** skeleton owners with every internal edge available, including links between different smaller pieces. At the start all its ports are high. There are $`M=\lfloor cP/\ell\rfloor`$ disjoint test regions **inside** this piece for a fixed $`c\gt0`$. We give one law on the coherent rows of $U$. It has property (2) with $`a=\Theta(P)`$ under **any** adaptive restrictions. The following are separate guarantees of the **same** law after seeing the physical circuit.

* For any order of test regions and any prescribed decreasing sequence of compatible exterior settings, there is a predetermined choice of rows giving all $M$ strict drops with loss $`O(\ell)`$ bits **in total**.
* Fix $`0\lt\epsilon\lt1`$. For any such schedule there is a choice giving at least $`M-\lceil\epsilon M\rceil+1`$ drops at cost $`O(\log\ell)`$ bits **in total**. Holding a single arbitrary exterior throughout gives the same count at $O(1)$ total loss.
* Even if the order and the next exterior are chosen **adaptively** in response to earlier choices, the same count is guaranteed online with total loss $`O(M\log\ell)=o(P)`$. The policy uses the current circuit and reached setting, without seeing any future choice. This is a total bound for the mixed law. The independent component used to prove it has a bound of $`O(\log\ell)`$ bits per successful step as well.

Each order uses each test region once. A schedule may be selected with full knowledge of the law. Prescribed schedules must be specified before the row choices. The adversary can use all ports outside $U$, provided these only decrease and still admit a coherent exterior row with crossing bits zero. All such orientations are allowed. No unprocessed test region is edited by the adversary. One may also change ports within $U$ outside the test regions if the changes are decreasing and retain every star permitted there by the law's fixed edge restrictions below. Arbitrary extra deletions in this last part could consume the hard comparison.

### Initial hardness and the charge paid by conditioning

Use the [guest vertices and trees](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) and [simultaneous words](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#simultaneous-witnesses) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The packing at the full skeleton order includes the entire skeleton since the guaranteed number of sets is positive. On the resulting connected $U$ use uniform independent internal edge addresses. Use all internal slope columns with arbitrary odd local right sides. They include the old marked ones and are covered at the fixed charge by paths. The [boundary and lifting calculation](../l3-selected-runs/filters.md#hard-columns-with-many-different-repairs) at `f2449d46778af62890a731e346e8b93980333b17` gives hardness greater than $`2^{8a}`$ for a sufficiently small fixed linear $a$. At the full scale use the same inequality $`768\lceil\log_2(4\cdot 2^{8a}+2)\rceil\lt\lambda T`$ with $T$ the full skeleton order. No room for further exterior probes is needed.

Every monotone test of cost at most $`B=2^{2a}`$ rejecting all these columns accepts at most $`2^{-4a}`$ of the uniform rows. Translating internal edge bits permutes the tuple ports and the column class since the changes to right sides sum to zero. Independent translations of a row give uniform rows. If the bound failed, the OR of $`(P+1)2^{4a}`$ translated copies could cover all rows by a union bound and would cost less than $`2^{8a}`$. See [Lift2's uniform tests](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/relative.md#uniform-one-sided-tests) at the brief's pin.

At scale $`t=\lceil C\ell\rceil`$ choose $M$ disjoint packed owner sets with their raw test regions $`U_i\subseteq U`$. These contain exactly the relevant tuples, anchors, unit trees and internal cell trees. Disjointness and containment hold with the actual split trees. Choose $C$ large enough for local monotone hardness greater than $`P^{15}`$ by the same boundary calculation. Choose $c$ small enough for the packing and for at most $a$ internal edges of $U$ to touch the union of the $`U_i`$, since each region has $O(t)$ vertices. Fix every edge leaving each $`U_i`$ to zero in the **row law**, and choose any joint distribution on the internal addresses of the test regions. Keep independent uniform bits on the remaining edges of $U$. Every resulting law is pointwise bounded by $`2^a`$ times the original uniform law. Thus a monotone test of size at most $B$ rejecting the columns accepts at most $`2^{-3a}`$, implying (2) with slack. This applies to all mixtures and every sampled list below. Hardness is measured on the whole original comparison.

## The local test at an actual attempted step

Freeze the physical context with a fresh $`U_i`$ still completely enabled. Earlier saves are either the original high words or one raw row each. Every internal coherent row of $`U_i`$ extends to a promised positive. Indeed edges leaving each test region are zero, all saved addresses agree with this and the remaining settings admit the common completion. A single negative column of $`U_i`$ extends to a full negative in the same context, by the old path offsets. It can also be regarded as a column of $U$ clipped by the current top, using zero slopes elsewhere and a single mark in $`U_i`$.

Compare the actual label of a candidate raw row there with the maximum label on these local columns in this context. A win means strictly lower. A uniform internal address row loses with probability at most $`P^{-4}`$. To see this, use the monotone comparison at the maximum column label, with the original $s-k$ binary gates and at most $k$ more for the backward sweep. It rejects the columns and accepts all losses. Include all odd right sides locally to apply the same translation argument as above. More than $`P^{-4}`$ losses would yield a separator of size at most $`(P+1)P^4(P^8+1)\lt P^{15}`$. This uses the [row estimate](../l3-formula-front/proof.md#a-row-rarely-misses-a-drop) at `69abc1771c4cc9967053ec15ec55f2b5eab2b547` on physical coherent rows.

Save a winning row exactly. On a miss keep the region high. Repeat in the selected order. Omitting the misses gives **one** physical sequence. Indeed between saved words further restrictions can only decrease the old top. The winning negative was below that old top, so (1) holds even across skipped steps. With clipped original columns it suffices to unclip the witnessing column to the old top, which can only increase its label. The first comparison also works if the first exterior was restricted from all ones. There is no use of averages from unrelated paths as if they belonged to one path.

## Paying for arbitrary schedules

Set $`h=\lceil\epsilon M\rceil`$. A prescribed trace of the port settings outside the tests can be described by the first removal time of each port, using at most $`(M+2)^P`$ choices. A constant setting needs only $`2^P`$ choices. The order needs at most $M!$. Write $`S=M!(M+2)^P`$, $`S_0=M!2^P`$, so $`\log_2 S=O(P\ell)`$ and $`\log_2 S_0=O(P)`$.

**Prescribed schedules.** Sample a whole vector of independent uniform trial rows, one per region. Process the prescribed schedule by the above rule. At each exposure the fresh row is independent of the past. The chance of any miss is at most $`MP^{-4}\le P^{-3}`$. The chance of at least $h$ misses is at most $`\binom Mh P^{-4h}\le P^{-3h}`$ by conditioning at the specified indices. Use independent vectors, and select the first successful vector by simulating the deterministic rule **before** using the schedule. It suffices to take the following list lengths for the three demands. Here $`\log`$ is base two.

```math
 L_1=\left\lceil\frac{\log S+4}{3\ell}\right\rceil,\qquad
 L_2=\left\lceil\frac{\log S+4}{3h\ell}\right\rceil,\qquad
 L_3=\left\lceil\frac{\log S_0+4}{3h\ell}\right\rceil.             \qquad (9)
```

For each demand the chance that even one schedule lacks a successful vector is at most $1/16$. Use separate lists. In the law put weight $1/4$ on the uniform choice from each list. The chosen vector's entire component survives all saves including misses. Thus its path costs at most $`2+\log L_i`$ bits, giving the first two assertions.

**Adaptive schedules.** For the last quarter of the law choose independently in each region from a list of $L$ independent trial rows, with repetitions allowed. Use the first winning entry at each attempt. Skip only if the whole list loses. Choose for example

```math
 L=\left\lceil\frac{\log S+2M\ell+4}{4h\ell}\right\rceil
   = O(\ell).
```

For each fixed exterior trace and order, the event of at least $h$ misses has probability at most $`\binom Mh P^{-4Lh}`$. Indeed each list is fresh for that fixed trace, and all $L$ independent draws would have to lose at the reached context. Multiplying by $S$ gives at most $1/16$. This union argument fixes lists working for **all** traces. Even a trace selected by observing the lists and the path is one of the counted traces. Replaying it with the fixed rule gives exactly the same choices, proved by induction. Conditioning directly on a trace chosen with knowledge of future rows would be unjustified. All four demands hold simultaneously for some fixed lists.

Each successful save retains at least $1/L$ of the independent component's remaining mass. Thus the full law pays at most $`2+M\log L`$ bits, regardless of correlations in its other components. Nothing is resampled at run time. This proves the online claim. The simultaneous-list step builds on the [socket exposure argument](../l3-formula-front/sockets.md#paying-for-adaptation) reviewed at `a787a2e65d747394d476c6532ed6a6bf488869fe`. The orientation traces and mixed-law conclusions here are additional hand deductions.

## Count and first limitation

With $m$ successful saves, $`\alpha(m+1)/W=m+1`$. This gives $M+1$ in the first guarantee and at least $M-h+2$ in the other two. The universal lower count remains $`\Omega(P/\ell)`$. Each total loss is $o(P)$, so $`M(z)\gt 2^{-a}`$ and the whole comparison stays harder than $B$ at every reached top for sufficiently large orders. Here $M(z)$ is surviving mass, distinct from the integer $M$ counting test regions.

The same large piece persists but the proof of each win consumes a fresh logarithmic region. Distributions concentrate on the intended rows of these regions while retaining entropy elsewhere. Cheap loss alone does not force another eligible region after they run out. The [one-law reduction](law.md) also applies here when the admissibility rules are fixed, with a smaller initial exponent if needed. The two constructions of a law need not coincide.
