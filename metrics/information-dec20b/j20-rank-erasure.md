# What robust single-pair learning would imply for missing terminal labels

RANK · `j20-rank-aggregate` · 20 December 2026 · [linked tests](j20-rank-linked.md) `db59365cc` · [exact decoder](j20-rank-decoder.md) `17a669243`

## A reduction on actual samples

Assume a learner for fixed alphabets and fixed ordinary rank bounds. For every word law with hidden independent joint probability fits at the full cuts, if the sum of their TV errors is $U$, the learner produces a paid rational sequential generator within whole-word TV $`\varepsilon+f(U)`$ with probability $`1-\beta`$. The modulus $f$ tends to zero at zero, including $`f(0)=0`$. Sample count, width and bit work are polynomial in word length, $`1/\varepsilon,\log(1/\beta)`$ and input lengths. It uses at most one extra independent continuation at a predetermined cut per independent original. The cut can depend on previous records. It gets all the original letters. There is no chosen address, further repeat or descendant.

**Consequence.** Let $`P(X,Y)`$ have $n$ input letters and one terminal label in a fixed alphabet. Suppose the full prefix cuts of $P$ have hidden joint probability fits of ordinary rank at most $r$ with aggregate TV error $A$. Assume the marginal $R$ of $X$ has exact ordinary rank at most $b$ at its cuts. Use a learner as above at rank $`r+b`$, with one extra label symbol and binary padding letters. Then one can learn a sampler of the full labelled law with error
```math
\varepsilon+C\sqrt A
\qquad (1)
```
at the same type of polynomial costs, using labelled originals and **only unlabelled siblings**. A sibling may continue the input $X$ from the designated input cut but supplies no fresh $Y$. The extra unlabelled continuation starts at a prefix of the **same labelled draw**, at a cut chosen before that draw. If a public conditional input sampler is supplied which can continue the observed input prefix, in particular for uniform independent inputs, the labelled data can be **purely iid originals**. The learner need not know the fits or $A$. The reduction may hardwire a single constant threshold for the modulus.

For exact $P$ rank $r$ use just this rank in the hypothesis. The binary-label case includes predicting an unknown conditional distribution of the label under uniform inputs. In that case normalize the learned joint probabilities over the labels on each input with any fallback for a zero row. The mean conditional TV is at most twice (1) by inserting the learned input marginal and applying marginal contraction. This is a conclusion for an arbitrary stochastic label channel in the stated rank class.

Both classical kernels and rational quantum instruments yield paid rational generators under the corresponding conditioning operations below. In the quantum case use [SYNTH's normalization](j20-synth-condition.md). Assume explicit rational instruments, including rational initial state, in either convention.

## Erasing a label while cancelling paired terms

At a scale $`0\lt s\le1/2`$ choose
```math
p=\lceil n+1/s+10\rceil^2,\qquad
d=p^{-4},\qquad L=\left\lceil 2^{12}/(ds^2)\right\rceil .
```
We can increase the constant in $p$ once. Let $B$ be the label alphabet size including a new erasure symbol $`*`$. Each of $L$ independent blocks has an initial uniform $p$-bit address and the clean continuation law
```math
C=(1-d)(R\otimes[*])+dP .
\qquad (2)
```
Here $`[*]`$ is a point law. At the cuts inside $X$ and just before the label, the two terms admit a sum fit of rank at most $`b+r`$ and TV error at most $d$ times the corresponding error for $P$. When $P$ is exact, (2) itself is a stochastic operation on the last symbol and hence keeps the original rank. The joint law on $X$ need not be uniform.

A learner might try to sample two labels at the same $X$. The probability is small for one observation but a polynomial sample budget could find such pairs. We perturb a small fraction of addresses, with the perturbation drawn once and fixed for that block. The resulting paired law, **after averaging over the table entry**, will have a sampler needing at most one label. Exponentially many possible addresses permit replacement of the fixed tables by these averages for an adaptive polynomial training transcript.

At a positive input prefix $w$ of length $j$, put $`a_w=R(\cdot\mid w)\otimes[*]`$ and $`b_w=P(\cdot\mid w)`$, both on the remaining input and terminal symbol. The conditional clean law is $`c_w=(1-d)a_w+db_w`$. Define the required signed correction by
```math
D_w=-R(w)d^2(b_w-a_w)^{\otimes2}.
```
Write $`R(w)`$ for prefix mass. The marginals of $`D_w`$ vanish. A direct expansion gives
```math
R(w)c_w^{\otimes2}+D_w
=R(w)\big((1-2d)a_w^{\otimes2}
          +d\,b_w\otimes a_w+d\,a_w\otimes b_w\big).
\qquad (3)
```
To sample the second or third term requires one labelled path with its unlabelled sibling on the **same** input prefix. We address that access point explicitly below.

Use the [signed lift](j20-rank-linked.md#constructing-the-table-distribution) at every input prefix, including the empty and full ones. For clarity the general-alphabet construction follows. Missing prefixes have zero correction. For continuation cells $`y=(v,z),y'=(v',z')`$ let
```math
\Xi_w=\sum_{y,y'}2D_w(y,y')[(e_y+e_{y'})/2].
```
Here each $`e_y`$ is the point distribution at $y$, and the brackets denote an atom of a mixture of row laws. Use the envelope $`E_w`$ replacing $`D_w`$ by $`R(w)d^2 R(v\mid w)R(v'\mid w)`$. It dominates atomwise since both label-augmented laws have the same input marginal. Its mass is $`2B^2d^2R(w)`$.

For $`w=vi`$ nonempty, let $`T_i`$ consume letter $i$ in a row law, multiplying its weight by the probability of that letter and replacing the law by its conditional remainder. Define $`L_w`$ by forcing $v$ then branching to $i$ followed by the argument law with probability $t$, and to a fixed different letter and deterministic continuation otherwise. Combine these atoms with coefficients $`-3,4,-1`$ at $`t=0,1/2,1`$, respectively. Use absolute coefficients in $`L_w^+`$. Single-symbol alphabets may be padded. With sums over the nonempty input prefixes take
```math
\begin{aligned}
\Lambda&=\Xi_{\varnothing}+\sum_{w=vi}L_w(\Xi_w-T_i\Xi_v),\\[0pt]
E&=E_{\varnothing}+\sum_{w=vi}L_w^+(E_w+T_i E_v),\\[0pt]
e&=\mathrm{mass}(E)=2B^2(1+16n)d^2 .
\end{aligned}
\qquad (4)
```
Indeed the first moment and mass of each signed argument vanish. The derivative formula annihilates all earlier pair laws, acts by identity at $w$ and contributes zero in the alternative branch. Summing the ancestors leaves exactly $`\Xi_w`$ at that node before taking its pair law. Later terms vanish in that law, so the signed correction is exactly $`D_w`$. The sum over all children of the consumed positive mixtures preserves total mass, giving the stated $e$. Alternative branches reaching a missing prefix contribute only through the positive envelope in that prefix's pair law.

Independently for each address in each block, use $C$ with probability $`1/(1+e)`$ and otherwise use a row drawn from $`(E+\Lambda)/e`$. This is a positive probability mixture by (4) and the zero signed mass. The first moment of $`\Lambda`$ vanishes. In particular each single continuation after averaging its address entry has law $`(C+\mathrm{mean}(E))/(1+e)`$. No conditional probability of $P$ needs to be evaluated to define the following simulation.


## Simulating training without the tables

The following are samplers of complete records. They use independent source data on different calls, including calls made while answering one long query. The source cut for an unlabelled repeat is always specified before the corresponding source draw.

**Sampling the positive envelope.** We can draw a small explicit atom of $`E/e`$.

* For the root or any fixed depth $j$, a draw from the normalized sum of $`E_w`$ at that depth uses one input record with a repeat at $j$. The realized prefix gives $w$. Append independent uniform terminal symbols from the enlarged alphabet to the two remaining inputs, ignoring their true labels. Take the equally weighted law on the two continuations. This samples exactly the weights in (4).
* For the sum of $`T_i E_v`$ at depth $j$, perform the preceding step at depth $`j-1`$. Pick $i$ by sampling the first letter of the resulting two-point law and condition that law on the letter. This samples the consumed mixture including the correct node $`vi`$.
* Choose the root or one of these two terms at each positive depth according to their masses in (4). At a positive depth select the parameter of the absolute lift with probabilities $`3/8,4/8,1/8`$ and form its row. The resulting atom has at most three words. Its joint original and sibling law at any requested cut is easy to draw by finite conditioning on that explicit support, always drawing an original first.

This operation never asks for an input conditioned on a lifted word. In particular sampling a rare $w$ incurs no inverse marginal cost.

**At or after the address.** Given the initial uniform address and requested input cut $j$, use the envelope sampler just described with probability $`e/(1+e)`$. Otherwise sample (3) summed over $w$. Draw one source record with repeat at $j$. With probability $`1-2d`$ erase both terminal symbols. With probability $d$ retain the original label, and with probability $d$ retain it but exchange the two input continuations and move that label with the original continuation. Always erase the other terminal. This is the averaged original-plus-sibling record at the cut by (3) and (4). It includes the full observed original prefix. A cut after the entire block needs just a single original.

**Before the address is complete.** Share the specified address prefix between the two copies and complete independently. For different addresses use two independent single continuations from the mean law, by (2) or the positive envelope with the same mixture probabilities. For equal addresses use the preceding shared-address procedure at $`j=0`$. Use this rule also for two fresh blocks after a cut in an earlier block. A record at any cut of the long word is assembled by independence of the blocks, taking single copies before the cut block and shared histories exactly as specified at that block.

**Transcript rather than expectation.** If the hypothetical learner uses at most $J$ records, its transcript under fixed random tables is coupled to this simulation except with probability at most $`4LJ^2 2^{-p}`$. Indeed one can defer choosing the table rows at new addresses. Regardless of earlier choices the next record has at most two fresh marginally uniform addresses in each block. Within-record coincidences were already handled. The union bound concerns only coincidences with earlier records at the same block. The bound is negligible for any fixed polynomial time learner. There is no analogous bound for chosen addresses.

At the same time, except with probability at most $`L\exp(-2^{p+1}e^2)`$, every block has exceptional fraction at most $`2e`$ by Hoeffding. Write $`P_*`$ for the product of clean blocks including addresses, and $`P_T`$ for the true law with the fixed random tables. On this event
```math
\mathrm{TV}(P_T,P_*)\le2Le,\qquad
U\le LdA+2L(n+p+1)e.
\qquad (5)
```
Use exact products at block boundaries. For an internal cut replace just its own block by its clean version, apply that cut's fit and keep all other blocks unchanged. The second term in $U$ tends uniformly to zero as $p$ grows, since $`s^{-2}\le p`$, $`L\le 2^{13}p^4/s^2`$ and $`e=O_B((n+1)p^{-8})`$. In particular the unscaled cost of representing the input marginal in the erasure branch matters. An approximate marginal fit would introduce its own error at every copy.

Invoke the hypothesized learner at accuracy $`1/512`$ and failure probability $`1/1000`$. For some fixed $`c\gt0`$, when $`A\le cs^2`$ and $p$ is sufficiently large, with probability at least $`0.98`$ the simulated output $G$ satisfies
```math
\mathrm{TV}(G,P_*)\le 1/64.
\qquad (6)
```
Indeed $`LdA\le2^{13}c`$ and only a fixed accuracy of the modulus is needed. The learner guarantee is applied **for each fixed good table** before averaging and coupling the training transcript. This does not require a common deterministic good table independent of the training coins.

## Extracting an accurate labelled block

The retained label in (2) is too rare to condition one arbitrary marginal of (6) without loss. Instead choose a uniform block position and sample its preceding history from $G$. For each position and common positive history $h$, write $`V_h`$ for the next block law of $G$ and $V$ for a clean block. If the probability $t$ of a non-erased output in $`V_h`$ is positive, let $`Q_h`$ be its law of $`(X,Y)`$ conditional on this event, dropping the address. Treat all symbols outside the target supports by a fixed local map into the allowed alphabets first, if necessary.

Call a history bad if $`t=0`$ or $`\mathrm{TV}(P,Q_h)\gt s`$. Write $`J(F,H)=\sum\sqrt{FH}`$ for affinity. Grouping on the erasure event and using monotonicity under dropping the address, bad histories satisfy
```math
J(V,V_h)\le \sqrt{(1-d)(1-t)}+\sqrt{dt}\sqrt{1-s^2}
\le\sqrt{1-ds^2}\le1-ds^2/2.
\qquad (7)
```
Use $`\mathrm{TV}\le\sqrt{1-J^2}`$ by Cauchy–Schwarz, and apply Cauchy–Schwarz once more between the two terms. The same upper bound applies at $`t=0`$.

At each block position give $h$ weight $`\sqrt{P_*(h)G(h)}`$. Multiplying the conditional affinity deficit by these weights and summing over histories gives precisely the decrease of prefix affinity across the block. Thus the total weighted bad mass over all positions is at most $`2(1-J(P_*,G))/(ds^2)`$. Under $G$ each prefix event has probability at most its weighted mass plus $`1/64`$, because the weights dominate the pointwise minimum and prefix TV contracts. Histories outside clean support can all be declared bad at no extra cost. Therefore the sampled history is bad with probability at most
```math
1/64+\frac{2}{64Lds^2}\lt 1/32 .
\qquad (8)
```
In particular a good output law $`Q_h`$ can be obtained with constant probability. We never need to test which histories are good.

## Resource accounting, conditioning and validation

With rational time-indexed classical kernels or rational quantum maps, compute prefix states and all continuation probabilities by matrix multiplication, keeping a common denominator per step. Normalize only on positive probability histories. These computations and the ratios for a specified candidate word have polynomial bit lengths by keeping the products of the per-step denominators, with unnormalized prefix mass bounded by one. On a zero-probability conditioning event use a fixed candidate. A positive but extremely small acceptance probability does not require rejection sampling. At each new letter compute its continuation probability with the last-symbol constraint included and sample by these rational probabilities. To hide the address sum its channel over emissions before predicting the first input letter.

For an explicit paid classical implementation use the backward acceptance vector on the remaining block. On every positive component reweight each allowed labelled transition by its target component divided by its source component in the two successive vectors. Omit forbidden last labels and complete unused rows arbitrarily. Initialize with the state after the skipped address reweighted by the corresponding vector and normalized. This telescopes and preserves the number of paid states.

For quantum instruments the needed operation is a paid normalization after a fixed positive history, summing the skipped letters and retaining the final non-erasure event. Use [SYNTH (1)–(4)](j20-synth-condition.md) at `a848740f3` on the selected candidate. For clarity, if the backward acceptance effects are $`C_t^*C_t`$ in rectangular rational factors, pad them to a common height and transform each retained Kraus matrix $K$ to $`C_t K C_{t-1}^+`$. A separate complementary projector Kraus matrix on one allowed output completes the sum of effects. The rejected kernel vanishes in every continuation by positivity. Starting from the hidden-prefix state conjugated by $`C_0`$ and normalized gives the candidate exactly. For original dimension $D$ and expanded rational bit length $H$, that result gives paid dimension $`O(D^2(H+\log(2D)))`$ with polynomial bit work. The probability and validation proof here uses only the exact rational evaluation and sampling operations just given.

Use scales $`s=1/2,1/4,\ldots`$ down to the first at or below $`\varepsilon/16`$. At each scale make $`O(\log(1/\beta))`$ independent trials including the block extraction. If $A$ is small enough that a scale with $`A\le cs^2`$ exists, the smallest such scale satisfies
```math
s\le\max(\varepsilon/16,2\sqrt{A/c}).
```
With probability at least $`1-\beta/3`$ it contributes a candidate within $s$ of $P$. When there is no such scale, (1) follows trivially for sufficiently large $C$.

Select among all candidates by the [Yatracos comparison sets](https://proceedings.mlr.press/v99/bousquet19a/bousquet19a.pdf#page=4) where one candidate probability exceeds another. Estimate their masses under $P$ from fresh originals and under the candidates by fresh samples, all within $`\varepsilon/40`$ by Hoeffding and a union bound at failure budget $`\beta/3`$. Minimize the largest estimated absolute difference from the target over these sets. Against a candidate within $s$ this discrepancy is at most $`s+\varepsilon/20`$. The true difference for the selected candidate on any comparison set is at most $`s+\varepsilon/10`$. Using the set comparing the two candidates themselves, their mutual TV is at most $`2s+\varepsilon/10`$. This proves (1) with room for rounding.

All lengths, table-atom supports, samples and work are polynomial in $`n,1/\varepsilon,\log(1/\beta)`$ and the source learner costs. Rational coins can be sampled by rejection from a binary interval with acceptance at least one half. Cap the attempts so the sum of failure probabilities over the polynomial call bound is at most $`\beta/3`$. An exact public continuation sampler can likewise be used if supplied with polynomial bit cost or with numerical errors charged to this same budget. The sufficiently large $p$ in (6) can be enforced by increasing its constant for a fixed learner. In addition to a polynomial call bound, the construction can hardwire a single threshold $`u_0\gt0`$ below which $`f(U)\le1/512`$. The claim is existence given the hypothetical bound. There is no algorithm here for finding $`u_0`$ from the code of an arbitrary learner. No rate of convergence at finer accuracy is used.

## A composition test at fixed error

For two labelled laws $`P,Q`$ sharing the input marginal $R$, put $`H=1-J(P,Q)`$. The clean erasure operation with a visible erasure symbol has affinity $`1-dH`$ between its outputs. It scales TV by $d$ as well. With independent gates of known probabilities $`d_1,\ldots,d_L`$ the affinity is exactly $`\prod_i(1-d_i H)`$. These identities are unchanged by adding independent common addresses or reversible relabelling, and affinity can only increase after further common stochastic processing. For the paired observations, at any cut after the address the quadratic remainder removed in (3) has half absolute sum, across all prefixes, equal to $`2d^2`$. Indeed the two conditional laws have disjoint terminal symbols, so $`\|b_w-a_w\|_1=2`$ on every positive prefix. Thus the first-order exposure $`\sum_i d_i`$ and the second-order cost $`\sum_i d_i^2`$ can be varied separately. These are retrospective calculations on the simulation above.

A further prediction recorded before testing the converse was that exposure of order $`s^{-2}`$ is necessary to infer TV accuracy $s$ **from a fixed-error fitted product alone**. Take a common uniform input and independent binary labels with probabilities $`1/2\pm 2s`$ for $`0\lt s\lt1/8`$. Their TV separation is $`4s`$. Against a fair label, either law has affinity deficit at most $`8s^2`$, by bounding each absolute difference of roots by its probability difference divided by the fair root. Thus the clean product with fair labels lies within TV $`4s\sqrt{\sum_i d_i}`$ of both products. At exposure $`o(s^{-2})`$ the same rational competitor works for any fixed positive TV tolerance, so even unrestricted postprocessing of that competitor alone cannot guarantee TV $s$ for both laws with success greater than half. The argument persists under additional perturbations of vanishing TV. Conversely (7)–(8) attain this order, also for variable $`d_i`$ by choosing the block proportionally to $`d_i`$ and replacing $`Ld`$ by $`\sum_i d_i`$. This is a converse for extraction, without access to new labelled samples. It is not a lower bound on all possible learners.

## A converse on the same family of perturbed products

Here is a matched formulation, using the uniform input case. This test was suggested by (2)–(8) and recorded before checking the reverse direction. Keep the input and terminal alphabets of the source fixed. Fix an ordinary rank bound $r$. Use one output convention throughout, classical stochastic kernels, or quantum instruments using the paid conditioning operation above. Include arbitrary rational output descriptions with polynomial paid width and bit costs. Require training in polynomial samples and bit work at prescribed whole-word TV, and confidence $`1-\beta`$ with logarithmic dependence on $`1/\beta`$.

The following are equivalent.

1. For exact joint laws of ordinary cut ranks at most $r$ $`P(X,Y)`$ with uniform independent input letters and one terminal label, there is a **uniform passive learner** over this class achieving TV $`\varepsilon`$ from iid labelled words only.
2. For some fixed positive integer $a$, the following family has a **uniform one-sibling learner** with TV guarantee $`\varepsilon+f(U)`$ for some vanishing modulus as above. Supply integers $`n,p,L`$, with $`p\ge2`$, $`d=p^{-4}`$, $`n,Ld\le p^{1/a}`$. Use $L$ independent blocks, each within TV
```math
\rho=64 B^2(n+1)d^2
```
of the same unknown clean block, namely the initial uniform address of length $p$ followed by (2) for one law from part 1. The perturbations may differ across blocks and are unrestricted within the radius. All alphabets and the block layout are known. Measure $U$ by the actual sum of TV distances to the nearest joint probability tables of ordinary rank at most $r$ at the full cuts of the perturbed law. Equivalently one may require the bound for all such hidden fits with a nondecreasing modulus.

The first condition means one algorithm for all sources and sizes. No table, word probability or conditional query is supplied to it. The second condition uses the same success quantifiers as the hypothesis at the beginning of this note, except for restriction to this product family. The radius bound alone does not define its error budget. In particular a clean member has $U=0$ even for fixed $p$.

**From 2 to 1.** Increase $p$ in the simulation to a polynomial in $`n,1/s`$ large enough that $`n,2^{13}/s^2\le p^{1/a}`$, keeping $d,L$ as defined from $p,s$. The good tables all satisfy the radius bound since $`2e\le\rho`$. At every cut the appropriate clean block has rank at most $r$, as the map to (2) acts on the label alone. Thus $`U\le 2L(n+p+1)e`$, which tends to zero. Use the simulation at $`s=\varepsilon/16`$, repeated extraction and validation. The input continuation can be generated by independent uniform letters. This gives part 1, including the fixed threshold convention for the unknown modulus.

**From 1 to 2.** Take $a$ sufficiently large that one passive trial at confidence $`0.99`$ and accuracy $`1/t^2`$ uses at most $p$ labelled words for all large $p$, with $`t=\lceil p^{1/a}\rceil`$. This is possible because $`n\le t`$ and the passive algorithm has a fixed polynomial bound. Use only the first block on fresh independent training words, dropping the initial address and keeping the input and terminal symbol on acceptance. At large $p$ the acceptance probability is at least $`d-\rho\ge d/2`$. Conditional TV from $P$ is at most $`2\rho/d`$, by comparing the sublaws and normalizing. We can therefore couple all the required inputs to the passive learner with failure probability at most
```math
2p\rho/d=O_B(p^{-3+1/a}).
```
Use at most $`\lceil16p/d\rceil`$ attempts in a trial, with exponentially small probability of insufficient acceptances by the binomial lower tail. No probability value or cut error is assumed. This argument does not treat the accepted law as an exact rank member.

With constant probability the passive trial returns a generator within $`1/t^2`$ of $P$. Build the clean product using that generator **only on the branch retained with probability $d$**. On the erased branch sample the exact uniform input and emit the erasure. A single initial branch choice per block, retained until the last letter, and branch memory are all charged. Reset at block boundaries. The TV error of this candidate is at most
```math
L\rho+Ld/t^2=O_B(p^{-1/a}).
```
Use independent trials and the preceding validation rule to increase confidence. Small $p$ can be covered by a larger constant in this estimate with a fixed fallback. For the quantum convention one can use a direct sum with a classical one-state erased branch. Initial rational branch weights and resets admit rational Kraus representations by writing positive rationals as sums of rational squares.

This estimate by itself would be insufficient at tiny actual $U$. Include among the candidates the general [one-sibling grouping learner](../information-dec20/i20-rank-sibling.md) at TV target $`\varepsilon/16`$ and the same rank $r$. Its bound is $`\varepsilon/16+21r\sqrt{NU}`$ by Cauchy–Schwarz, with $`N=L(n+p+1)\le 3p^6`$. A stochastic generator can also be represented by quantum instruments in the label basis. Allocate a constant fraction of the failure budget to that learner, the trials and the validation samples respectively. Validation then gives
```math
\mathrm{TV}\le\varepsilon+O_{r,B}\big(\min(p^{-1/a},p^3\sqrt U)\big)
\le\varepsilon+O_{r,B}(U^{1/(6a+2)}).
```
The last estimate uses the first term when $`p\ge U^{-a/(6a+2)}`$ and the second otherwise, including $U=0$ by the second term. Constants can also depend on the fixed algorithms. This proves the stated equivalence on the prescribed class.

Thus the cost controlled by the exposure calculation changes with the access. In one direction it buys statistical amplification from a fixed accuracy, with quadratic corrections affordable inside the approximate-cut budget. In the other, the sparse perturbations permit passive training on raw accepted labels, and small actual cut errors require the additional paired guarantee. A learner on this restricted class is not shown sufficient on general approximate cuts.

## Scope

[The exact decoder](j20-rank-decoder.md) requires full siblings and exact rank. [The robust repeated learner](../information-dec20/i20-check-robustposterior.md) uses many repetitions at the same original prefix. Its access is not simulated by (3). Two non-erased labels at one prefix already need a second-order term that the first-order simulator omits. Across two distinct records the required address coincidences are negligible in the present construction. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) use chosen prefix addresses. The transfer here concerns one continuation at a realized address and loss of the last label only. It neither assumes nor proves that passive learning is impossible. It gives a necessary consequence of the open aggregate guarantee, beyond the earlier restricted-query obstruction.

[Python](j20-rank-erasure.py) checks the local probability identities, exposure test and interpolation in the converse. [Lean](j20-rank-erasure.lean) checks scalar parts of the cancellation and extraction. The transcript coupling, matrix interpretation and computational reduction are hand proofs. No priority claim.
