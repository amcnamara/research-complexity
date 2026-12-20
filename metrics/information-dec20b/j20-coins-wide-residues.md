# Wide blocks erase feedback for joint count residues and both exact margins

**COINS · j20-coins-wide · 20 December 2026.** For equal public blocks of size $b$ with $`b/\log n\to\infty`$, consider densities depending arbitrarily on all the block input counts, all the block report counts, and the joint counts in each block modulo $m$. For

```math
m^2\log(n+1)=o(b),\qquad m\ge2,\qquad (1)
```

**vanishing TV at sublinear communication is equivalent to vanishing TV with a single sublinear forward message.** No restriction on the transcript's use of positions is imposed. The proof identifies a criterion for either simulation. A sparse set of exceptional blocks is allowed. It can depend on the entire record and must be retained in the test.

## Model and criterion

There are $l$ blocks and $`n=bl`$. Use the [residue model](j20-coins-symmetry-residues.md) at `b54c1fcde`. In summary, $`X^n`$ is iid under a fixed positive prior $`\pi`$, with positive finite observation channel $A$ and positive reference report channel $B$. Alice sees the inputs, Bob sees the observations $`Y^n`$, and the target pair is input and report $`Z^n`$. The target keeps the prescribed input law. Its density relative to the reference $`\mu^{\otimes n}`$, $`\mu(x,z)=\pi(x)B_x(z)`$, is bounded by a fixed constant. Both private and shared randomness are free, and TV is measured on the full pair after averaging observations and coins. Allow arbitrary interaction of sublinear worst length.

Write $R,C$ for the arrays of input counts and report counts by block. Write $D$ for the joint count tables modulo $m$. Given the margins these residues range formally over an affine space over $`\mathbb Z/m\mathbb Z`$, meaning the coset of tables with zero margins translated by any particular solution. Dropping one reference row and one reference column per block gives free coordinates. All arguments include composite moduli.

A partition $c$ of the report letters is feasible if $`AK=B`$ for some stochastic $K$ whose class probabilities $`K_y(c=j)=\rho_j`$ are independent of $y$. At fixed margins, write $`N_c`$ for the group of residue differences preserving all input-by-class counts and all report totals. These are exactly the sums of alternating rectangles using columns in the same class. Within each class one can use all rows except the reference row and all columns except one class reference column as independent coordinates.

The criterion requires at least one feasible partition, and the following approximation to the target law of $`(R,C,D)`$ in TV.

- Use the true target distribution of $`(R,C)`$.
- Given these margins, mix arbitrary choices of an exceptional block set $E$, exact residues in those blocks and, in every other block, a feasible partition and a coset of its $`N_c`$ compatible with the margins. Require $`\mathbb E|E|=o(l)`$.
- Given this choice use independent uniform residues in the designated cosets outside $E$.

The required approximation error is $`o(1)`$. Necessity holds for every target under our density bound. Sufficiency applies to the lift obtained by replacing the conditional law given $`(R,C,D)`$ by the reference conditional law. Thus equivalence holds for every density depending only on those data. A case of interest has exact product proper projections, enforced for example by a parity of fair extra bits times a function of all the other data, with $m$ even.

## Conditioning on the transcript

For necessity use a successful protocol. Fix the tapes and expose the transcript rectangle. First introduce the latent iid letters $L$ of [the smoothing proof](j20-coins-symmetry-smoothing.md) at `6afbee2b2`, so $X,Y$ are independent given $L$ with all conditional probabilities positive. We use $L$ for the entire latent word when the length is evident. Condition on $L$ and the record of the protocol. The two sides are then independent. The input law is the product given $L$ conditioned on the input side of the rectangle. The report is a function of the observation and the fixed record. The expected divergence in nats of the restricted input law from that product is $`o(n)`$. In fact the restriction costs no more than the negative log conditional probability of the transcript.

The empirical input-report table in every block approaches $`\mu`$ simultaneously in probability by the density bound, Hoeffding and (1). This remains true under the simulated pair. Except on an expected $`o(l)`$ blocks the empirical observation-report laws are near the projection of

```math
\{\pi(x)A_x(y)K_y(z): K\text{ stochastic},\ AK=B\}.\qquad (2)
```

Here and below this means for every fixed positive tolerance. To prove it, fix tapes, observation and a possible transcript, before restricting the input to its rectangle. Conditional on the observation the input is a product under the original law. In any fixed positive fraction of blocks the chance each has a triple frequency differing from its observation-report frequency times $`p(x\mid y)`$ by a fixed positive tolerance is $`\exp(-\Omega(n))`$, by independence and concentration in each block. The $`2^l`$ choices of subsets and $`2^{o(n)}`$ leaves are affordable. Use also the empirical observation marginal in each block and compactness as in the residue proof. This gives (2) and nonemptiness of its set.

## Refining report classes on subsets of blocks

Condition the report side also on the exact block report totals $C$. Start each block with the one-class partition. Fix a small $`a\gt0`$. At a node of the conditioning, if possible, find a nonempty subset $S$ of blocks, and in each of them a partition $`e_i`$ splitting some current class, such that some **joint pattern** has conditional probability

```math
p=\Pr\{(e_i(Z^b_i))_{i\in S}=\text{specified words}\}\gt e^{-ab|S|}.
```

Here $`Z^b_i`$ denotes the report in block $i$. Choose by a fixed tie rule. Split by this event. On success refine each selected partition by intersecting with $`e_i`$. On failure continue without that refinement. A nontrivial split decreases the finite support and success always increases the number of classes, so this terminates. At a leaf the entire final class word is fixed and, for every such choice of $S$ and splitting partitions, the class-word maximum atom is at most $`e^{-ab|S|}`$. This simultaneous bound is the reason for testing subsets.

Given the data before this tree, the entropy of its path is at most

```math
(|\mathcal Z|-1)l(ab+1).\qquad (3)
```

Indeed each binary entropy is at most $`p(\log(1/p)+1)\le p(ab|S|+1)`$ in nats, and the sum of sizes of successful refinements on any path is at most $`(|\mathcal Z|-1)l`$. This is a partition by repeatedly fixing overly probable patterns. Compare the density restoration argument in [Göös, Pitassi and Watson, 2020, Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=7) for a uniform set and full-coordinate atom bounds. Here the projected pattern can change as the class partition grows. The input-side version below uses a nonuniform reference.

### Why most final partitions are feasible

For a fixed positive fraction $`\eta`$, consider the event that at least $`\eta l`$ blocks have an infeasible final partition and observation-report frequencies within a sufficiently small tolerance of (2). On each such block the empirical mutual information between the observation and report class is bounded below by a constant $`c_0\gt0`$, by compactness and the finite set of partitions. Independence at a point of (2) would make the partition feasible. If all partitions are feasible this step is unnecessary.

For fixed tapes, leaf of the original protocol and array of partitions, each particular class word on this event has unconditioned observation probability at most $`\exp(-c_0\eta n/2)`$ for large $n$. Use just the mutual information condition in defining these disjoint events on observation words, without the extra splits or latent conditioning. For fixed class labels, count joint types in each of the required blocks, paying at most $`\mathrm{poly}(b)e^{-c_0b}`$ each. Sum over the block subsets. By (4) of the smoothing proof, except with exponentially small probability in $L$, every such pattern event has conditional probability given $L$ at most $`\exp(-c_3\eta n)`$ for a constant $`c_3\gt0`$. This follows by bounding the sum of squared conditional probabilities with two independent observation copies given $L$. Union over $`2^{o(n)}`$ transcripts and $`\exp(O(l))`$ partition arrays, still at fixed tapes.

On the other hand, given the tapes and $L$, the record comprising transcript, totals and refinement path has entropy at most $`o(n)+(|\mathcal Z|-1)an`$ **on average**, by (3) and the polynomial number of possible totals per block. Its outcome specifies the partitions and the entire class word. Records of conditional probability below $`\exp(-c_3\eta n/2)`$ cost at most $`O(a/\eta)+o(1)`$ probability by Markov, for fixed $`\eta`$. There are at most $`\exp(c_3\eta n/2)`$ other records at each fixed $L$ and tapes. Even if each predicts its pattern using $L$, the preceding conditional bound makes their total intersection with the event negligible. This proves that the expected fraction of infeasible blocks vanishes in the successive limits $`n\to\infty`$, $`a\downarrow0`$, $`\eta\downarrow0`$, using (2) to remove the empirical test.


## Restoring the input probabilities

Mark infeasible blocks exceptional and condition on all their input letters. Condition also on input-by-final-class counts in every remaining block. These are input-side conditions since the class words are already fixed. In the remaining blocks the expected divergence from the original latent product on those blocks is still $`o(n)`$. Indeed the chain rule bounds the expected divergence on the complement after fixing exceptional letters by the original divergence. The additional counts cost at most $`O(l\log(b+1))`$. Independence of the two sides given the record is preserved.

Write $P$ for the current distribution on the unfixed input blocks and $Q$ for the corresponding latent product. For a small fixed $`\kappa\gt0`$, seek any nonempty subset $S$ and word $u$ with

```math
p=P(X_S=u)\gt e^{\kappa b |S|} Q(X_S=u).
```

Split by the indicated input event. On success remove and mark the selected blocks as additional exceptions and fix their letters. On failure continue with the restricted law. As before the procedure terminates. The expected decrease of relative entropy at this step is at least $`p(\kappa b |S|-1)`$. Indeed the chain rule across the event gives the binary divergence, with the other conditional divergence on success exactly that of the remaining letters against their original product. Failure with the original reference retained can cost an additional $`(1-p)\log(1/(1-Q(X_S=u)))`$ beyond the divergence against the conditional reference. Equivalently, writing $q$ for that reference event probability, the precise decrease is

```math
p\log(p/q)+(1-p)\log(1-p)\ge p(\kappa b|S|-1).
```

Thus the expected number of newly removed blocks is $`o(l)`$ at fixed $`\kappa`$. On each final record the input marginal on every subset $S$ of the remaining blocks is at most $`\exp(\kappa b|S|)`$ times the corresponding latent product pointwise.

### Cancellation simultaneously on all unremoved blocks

Work conditional on such a record. In each remaining block retain coordinates on the table by omitting one reference input row and one column in each final class. Input-by-class counts and report totals are fixed. Their free coordinates determine the residual coset as in [the smoothing proof](j20-coins-symmetry-smoothing.md#uniform-smoothing-within-each-surviving-record). Consider a nontrivial character on these free residues, active in the nonempty block set $S$. In each active block, fill reference positions by zero angles and form the unit phase array. Partition the report letters by proportionality of columns of that array. These partitions split some final class in every active block by the presence of a nonzero retained angle. Different parts have phase-ratio distance at least $`2\sin(\pi/m)\ge4/m`$.

Apply (2) of the smoothing proof on these $`b|S|`$ sites, with class-word exponent $a$ from the report tree, choosing $`\kappa`$ small enough afterwards. Three details of this application merit attention.

1. The phase array and partition may depend on the site. In the random exposure proof only the distance between different classes **at the chosen site** enters. Prefix support sizes, entropy bounds and the finite number of input pairs are uniform.
2. The input is dominated by the product times $`\exp(\kappa b|S|)`$. This is sufficient since conditioning there was used only to bound a nonnegative moment by this factor times its expectation under the product.
3. One can multiply by any test of modulus at most one on the report side, even using the other blocks. After raising to the even moment and expanding in independent report copies, bound those tests by one **after averaging over the product input**. Thus the conditional Fourier bound holds jointly with the exceptional residues, since the input on all exceptional blocks has been fixed. It does not require entropy after further conditioning on the exceptional reports.

Consequently the coefficient tested against any such multiplier has modulus at most $`C_4\exp(-c_4 b|S|/m^2)`$. By choosing the conjugate phases separately for each exceptional residue, this also bounds the sum over those residues of absolute unnormalized coefficients. Fourier inversion now gives an absolute mass error at most

```math
C_4\sum_{s=1}^l\binom ls m^{d s}e^{-c_4bs/m^2} =C_4\big((1+m^d e^{-c_4 b/m^2})^l-1\big)=o(1),\qquad (4)
```

where $`d=|\mathcal X||\mathcal Z|`$, on replacing the free residues by independent uniforms with no change of exceptional residues. The limit follows from (1). There is no factor for all characters on the removed part. All constants are uniform for fixed $a$ and the ensuing $`\kappa`$.

Average the records. Take a diagonal sequence sending $a$ to zero sufficiently slowly so that both (4) and the expected exceptional fraction vanish. We have retained the protocol's law of $`(R,C)`$ throughout. Replacing it by the actual target law costs vanishing TV by contraction, with arbitrary exceptional choices on null records. This proves necessity.

## Sampling the product conditional on those choices

It remains to turn the mixture into a one-way protocol. Alice sends all input counts, at cost $`O(l\log(b+1))=o(n)`$. From these and shared randomness both parties can sample $C$ and the mixture choices. All count arrays are finite at each length. Use a sublinear cap on the total number of exceptional sites, with vanishing probability of overflow by Markov. Send all exceptional inputs. There Bob can use the exact reference conditional on the fixed input, the report totals and the required table residue.

For nonexceptional blocks we need two facts. First, with probability tending to one **all** the margins $R,C$ divided by $b$ are in any prescribed fixed small neighborhood of the margins of $`\mu`$, by the bounded density and (1). Second, for all such typical margins the joint residues under the reference conditional on these margins are pointwise uniform on the formal tables to relative error $`o(1/l)`$ in each block. Indeed apply (3) and (4) of [the exponential count transport proof](j20-coins-wide.md) at `ec37dc0b7` to $B$ in the free coordinates dropping just one row and column. Positive curvature gives a characteristic bound $`C_5\exp(-c_5 b\|t\|^2)`$ near zero, and the off-center bound is exponentially small. At the nonzero residue frequencies the sum is at most $`C_6 m^d\exp(-c_6 b/m^2)=o(1/l)`$. In particular all formal residue tables are attainable for large $b$ at typical margins. A feasible coset event has probability at least $`1/(2m^d)`$ for such a block. Therefore we need only sample the **reference conditional on the prescribed coset**, since its residue law is within $`o(1/l)`$ TV of uniform there. The conditional lift given exact residues then agrees with the desired reference conditional.

### Constructing a single block at exponentially high accuracy

Fix a nonexceptional block with feasible $c$ and its witness $K$. Under the product reference, conditional on the input word, the report classes are iid with probabilities $`\rho_j`$ independent of that word. Conditional on these classes the report letters use

```math
B^{(j)}_x(z)=B_x(z)/\rho_j\quad (c(z)=j), \qquad K^{(j)}_y(z)=K_y(z)/\rho_j\quad (c(z)=j).
```

Thus $`AK^{(j)}=B^{(j)}`$. The former channel $`B^{(j)}`$ has all entries positive within its class. Use the following order, first fixing a small positive rate allowance $`\delta`$.

- Draw the **exact** input-by-class counts under the reference given $R,C$ and the coset using shared randomness. These data determine the constraint of the coset entirely. With exponentially small exception the normalized counts are as near $`\pi_x\rho_j`$ as required for the construction below. To see this, first fix the desired tolerance, then take a sufficiently small margin neighborhood. Under the unconditional product reference a violation has exponentially small probability by concentration. The exact event $`R,C`$ has probability at least $`\exp(-\epsilon b)`$ for arbitrarily small fixed $`\epsilon`$ at sufficiently close margins and large $b$. Indeed round a positive joint table close to $`\mu`$ with these margins by rounding the retained entries, completing from the two margins and applying the multinomial formula. Such a real table exists by small row and column corrections. Its relative entropy from $`\mu`$ tends uniformly to zero as the margins approach their means. Conditioning on the coset costs the additional polynomial factor above.
- Conditional on the input word, draw a public class assignment by sending the first matching index among $`\lceil 2^{\delta b}\rceil`$ independent public iid class words of probabilities $`\rho_j`$. Alice checks the assigned counts in each input row. Given the sampled input-by-class counts, the conditional likelihood of the required report totals is constant for all matching assignments, by permutations within rows. Hence this implements the desired conditional assignment on success. Take the count tolerance small enough that the multinomial lower bound for a match exceeds $`2^{-\delta b/2}`$, so failure is negligible even over all blocks.
- In each class, Bob produces iid provisional observations through $`K^{(j)}`$ from his true observation. Given the assignments and input, these are independent with rows $`B^{(j)}`$. The exact final totals within the class are specified by $C$. Use the reserve construction of `ec37dc0b7` in that class to produce the provisional law **conditioned on these totals**. These are near their means for the selected input counts by the previous tolerances. The core is drawn by a fresh uniform permutation within the class, so its input frequencies concentrate exponentially by sampling without replacement. Its observation totals concentrate exponentially by conditional independence. The proof of (2) there therefore works uniformly for these fixed typical inputs and fixed totals. The whole class has linear size since $`\rho_j\gt0`$. If the class is a singleton simply use its only letter.

Use fresh permutations for this last step, averaged out separately from all preceding records. The choice of each assignment uses the input and independent coins only. The desired distribution conditional on the class word, input and totals factors across classes since the coset is already enforced. Alice knows all assignments and reserve inputs before sending, so all fields concatenate into a single forward message. The total cost is $`O(\delta n)+o(n)`$ including the index fields, counts, exceptional inputs and reserves, with a fixed alphabet-dependent constant. Arbitrary completions are allowed on failures, with exponentially small errors at fixed tolerances summable under (1). Finally undo independent common uniform permutations on the original blocks. The pair is then uniform on each blockwise count orbit, as is the reference lift. This proves the full TV conclusion, sending $`\delta`$ to zero slowly. All public choices can be approximated with enough finite seed bits to change total TV by arbitrarily little.

## Scope and checks

The criterion covers [the sparse parity example](j20-coins-blocks.md) at `31e427a0e` if its block rule is used at lengths satisfying (1). Activity is determined by report counts and parity by joint residues with modulus two. It also covers any other dependence on all such data. The [block selector estimate](j20-synth-blockorbit.md) at `523a44e40` allows substantial signal on a sparse set of blocks. This is consistent with retaining all input letters on an exceptional set. Here even the positions used by the original transcript are unrestricted.

A general symmetric density may vary inside these hidden residue classes at the scale of the joint table fluctuations. The [conditional Gaussian criterion](j20-coins-symmetry-gaussian.md) at `f7c1e336c` assumes a separate hidden component on a single block. The current proof leaves unrestricted fluctuations involving the signal itself open. The periodic simulation should not be interpreted as recovering the original hidden table, or as establishing the unrestricted iid feedback comparison.

[Python](j20-coins-wide-residues.py) checks nonuniform input splitting on 68 terminal leaves and binary splitting for report patterns on 96 terminal leaves. There are 40 and 24 splits respectively involving several blocks, plus 127 comparisons retaining an exceptional residue. It uses exact atom and TV calculations and numerical entropy bounds. [Lean](j20-coins-wide-residues.lean) checks the report and input tree recurrences and stability of relative errors under coset restriction using `propext`, `Classical.choice` and `Quot.sound`. The high-moment extension, probabilistic estimates and simulation remain handwritten. Priority and independent review are open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-wide-residues.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-wide-residues.lean)
```
