# How much width does the one-sided guarantee force?

**Density · partial answer.** In the full model I obtain a lower bound of $`\Omega(m^{4/3}/w^{10/3})`$ distinct nonaffine output functions up to complement. The bound holds even for their binary dimension modulo affine input functions on successful lists. A free decoder can use $`m(m-1)`$ such functions. I get the exponent two under the additional hypotheses below. Whether the full model permits a fixed power saving from two remains open.

Let $`m=2^w`$, $`b=2w`$ and $`P=\binom m2`$. A map of polynomial length in $m$ acts on ordered lists of $m$ words of $b$ bits. A seed independent of the input fixes each output's adaptive tree of at most $`r=b-1`$ affine observations and the decoder that sees only the seed and output. For each seed at most $`K=2^{w^4}`$ distinct images occur on correctly accepted lists. Write $W$ for the number of different nonaffine output functions modulo complement at a seed. The question concerns the maximum of $W$ over supported seeds.

Every list with a duplicate is rejected almost surely. Each distinct list is rejected with probability at most $`m^{-3}`$. For the lower bounds, fix a seed with no false acceptance and false rejection $`\alpha\le m^{-3}`$ averaged over uniform distinct lists. Such seeds exist by averaging and finiteness of the input domain. For a continuous law we may take the support on induced deterministic procedures. A conclusion at that seed suffices for the maximum. The upper bounds use fresh per-pair randomness and hold for each input. The seed law may be nonuniform on a finite set, as for uniform nonzero directions. The lower bounds require no restriction on its bit cost.

## Unrestricted bounds

| Destination | Lower bound at a seed | Upper bound at every seed |
|---|---|---|
| Arbitrary decoder | $`W=\Omega(m^{4/3}/w^{10/3})`$ | $`W=2P`$ with at most $`2^{8w^2}`$ correctly accepted images. |
| One exact quadratic MCSP query | $`W=\Omega(m^{4/3}/(w^{8/3}(\log w)^{1/3}))`$ | $`W=O(Pw)`$ with $`O(m^2w^2)`$ preprocessing. |

The [degree argument](spectral.md), (16)–(17), applies to just one accepted image of sufficient probability. Random placement and independent filler words suppress Fourier characters involving many positions. An injective relabeling of the real words makes the exact average of that fiber proportional to element distinctness on a half-length list. This enables a small-error approximate degree comparison even if the chosen seed rejects almost every distinct list of some particular shape. The [binary degree and rank argument](rank.md), (30)–(31), shows that a nonzero binary polynomial of degree below $`2w`$ must be nonzero on some successful inputs. Thus all affine relations on the successful inputs extend to the whole space, and the spectral argument needs only a basis of the outputs modulo affine functions. The independent [pruning argument](dense.md), (12), gives a weaker linear bound directly from parity trees. The [two upper controls](upper.md) give the map, decoder and cost in each case.

## Where the exponent is two

These are separate sufficient hypotheses at the selected seed. A common prefix is a tree of affine observations charged once along the reached path, including the rank of the affine outputs when required. A prefix used just in a proof does not grant the map extra tests.

| Additional hypothesis | Consequence | Evidence |
|---|---|---|
| Rejection on collisions has certificates given by forbidden singleton and pair patterns, with at most $`m^{1+o(1)}`$ tests per representative after a prefix of depth $`m^{1-\zeta}`$ for fixed $`\zeta\gt0`$. | $`W\ge m^{2-o(1)}`$. Allowing every possible pair test still forces $`W\ge m^{3/2-o(1)}`$. | [Charge joint tests](quadratic.md), (33)–(35). |
| After the same prefix a nonvanishing fraction of uniform single collisions have Euclidean distance at least $`m^{-o(1)}`$ from the real affine span of the successful representative vectors in their cell. | $`W\ge m^{2-o(1)}`$. Works with arbitrary simultaneous linear checks at this distance. | [Real affine spans](quadratic.md), (32). |
| After a prefix of depth $`m^{1-\zeta}`$ for fixed $`\zeta\gt0`$, at most $`Wm^{o(1)}`$ statistics each read subpolynomially many representatives. Their active count $S$ relative to a center has $`\mathbb E[(1+\theta)^S\mid D]=m^{o(1)}`$ for fixed $`\theta\gt0`$. | $`W\ge m^{2-o(1)}`$ even if the statistics distinguish uniform distinct lists $D$ from uniform single collisions with only constant advantage. The weaker truncated moment (24) also suffices. | [Transfer the output distribution](thinning.md), (23)–(26), and [observe a typical collision](variation.md), (28). |
| After depth at most $`m/(32r)`$, at most $`m^3/w^{12}`$ accepted patterns remain per cell. | $`W=\Omega(m^2/w^2)`$ for arbitrary masks and decoder. A fraction $`m^{-o(1)}`$ of distinct inputs in such cells still forces exponent two. | [Charge disagreements before isolating an image](controlled.md), (13)–(14). |
| Subpolynomial mean cube of the number of disagreements on accepted lists, and a quadratic penalty with optional nonnegative cubic terms as specified in the proof. | $`W\ge m^{2-o(1)}`$. This includes any selection of accepted weight-three patterns, potentially $`\binom W3`$ images. | [Compare joint hits](moments.md), (18)–(22). |
| Subpolynomial shared depth and subpolynomial mean square number of word positions used per representative path on accepted inputs. | $`W\ge m^{2-o(1)}`$ for an arbitrary decoder. | [Unary restrictions](supports.md), (11). |
| A threshold on $`Wm^{o(1)}`$ signed terms with coefficients of magnitude $`m^{o(1)}`$ and a unit gap. After a prefix of depth $`m^{1-\zeta}`$, each term reads subpolynomially many representatives. | $`W\ge m^{2-o(1)}`$ even with cancellations between terms. | [Compare normalized laws](#signed-scores), (36). |
| One short rejection test per representative after a common prefix of depth $`m^{1-\varepsilon}`$, for fixed $`\varepsilon\gt0`$. Each test reads subpolynomially many entries. | $`W\ge m^{2-o(1)}`$ if tests vanish on successes and collectively detect every collision. | [Fixed and random pairs](paths.md), [shared costs and overlapping certificates](shared.md), (1)–(10). |

In particular (11) forces $`m^{\varepsilon-o(1)}`$ mean **square** support at width $`W\le m^{2-\varepsilon}`$ and common depth $`h=m^{o(1)}`$. One dense sketch is permitted. On the other hand, a linear number of [optional dense outputs](obstruction.md) can make this sum much larger than required. A different [padding test](padding.md), (15), defeats even prediction by $`m^3`$ guesses per short prefix cell. Both adverse examples have quadratic total width and allow removal of the extra outputs. Neither is a construction saving a power.

## Signed scores

Here is a direct consequence of [the path comparison (19)](moments.md) for the threshold row. Let a common affine prefix of depth $`m^{1-\zeta}`$ for fixed $`\zeta\gt0`$ include the affine outputs. The following choice of two input laws works for **every** real statistic $`g\in[0,1]`$ of a parity tree of depth at most a given $`d=m^{o(1)}`$, even if the tree and its leaf values are chosen after the prefix.

Refine the prefix as [before (34)](quadratic.md) with $`B=(2d+1)(20w+2)`$ and without any further exposures. Among cells with positive distinct mass, select one with conditional error on the distinct inputs at most $`\alpha`$. This is possible by weighting by distinct mass. Its fixed labels are distinct. On this cell let $u$ be the uniform law and $`\nu`$ the measure of a uniform planted pair among the remaining positions, retaining only lists with exactly that collision. Write $`\eta=8\cdot2^{-10w}`$, $`\rho=(1-(m-1)/m^2)^{-1}`$ and $`\Delta=\binom B2/\binom{|I|}2=m^{-2+o(1)}`$, where $I$ consists of the remaining positions.

On each path external to the planted pair, (19) compares the retained mass with $`\rho`$ times its distinct mass to within $`\eta`$ times the distinct mass. Each path is internal for at most a $`\Delta`$ fraction of the pairs. On the planted side its **total** internal probability, summed over paths and averaged over pairs before retaining, is also at most $`\Delta`$ by complementation of all external paths for each pair. Thus
```math
\left|\nu[g]-\rho\mathbb E_u[\mathbf1_D g]\right|
\le \eta+(1+\rho)\Delta .
```
The same comparison for the total masses has error at most $`\eta`$ by taking the empty path. Since $`u(D)\ge1/2`$ by remaining pairwise uniformity and distinct fixed labels, $`\nu[1]\ge1/4`$. Both numerator and denominator differ from their reference quantities by at most $`\delta=\eta+(1+\rho)\Delta`$. Thus the normalized means differ by at most $`8\delta`$. Passing from distinct to successful lists changes the expectation by at most $`\alpha`$. We have proved
```math
\left|\nu[g]/\nu[1]-\mathbb E_u[g\mid A]\right|
\le 8\delta+\alpha=m^{-2+o(1)}.\qquad (36)
```

Suppose a score $`a+\sum_i c_i g_i`$ is at least one on successes and nonpositive on all single collisions, allowing the offset and coefficients to depend on the prefix. A term reading $`m^{o(1)}`$ representatives has $`d=m^{o(1)}`$ by concatenating their paths. Take one common depth bound. The expectations of the score differ by at least one. By (36) the sum $`\sum_i|c_i|`$ must be at least $`m^{2-o(1)}`$ on the selected prefix. This pays for the prefix once and permits arbitrary signs. The comparison uses a random remaining pair. A tree dedicated to a fixed pair can see its equality directly.

## What a collision can reveal

With a common affine prefix of depth $`h=o(m)`$, the chance that a uniform single collision lies outside the **binary** affine hull of successful images in its cell is $`O(h/m+m^2\alpha)`$ at the chosen seed. [Equation (29)](hull.md) charges errors on corrected cubes after the supervisor's rank deletion. With no prefix, each prescribed single collision has failure probability at most $`(m^2-1)m^{-3}`$ over seeds. The stronger [global conclusion](rank.md) at the selected seed covers every collision simultaneously, even with several repeated pairs. None of these binary hull results requires a bound on $W$. The [real distance estimate](quadratic.md) uses the proposed saving in $W$ and handles many linear constraints at once. Neither membership in an affine span nor proximity to one determines an arbitrary decoder.

## What the adverse tests change

The [indispensable flag construction](essential.md), (27), rules out a general proof by discarding coordinates while preserving the errors. It has $`2^{\lfloor3w/2\rfloor}`$ dense flags for which dropping any $d$ forces at least $`d/(3m^2)`$ conditional rejection of uniform distinct lists at every seed, even with a new sound decoder. Keeping these flags prevents the small-support, prediction and truncated moment hypotheses. The typical-collision criterion (28) can discard them at negligible cost.

Even for that weaker criterion, a [masked encoding](masking.md) defeats **every raw-coordinate selection** satisfying (24), including selections depending on the affine prefix. XORs of two coordinates restore a sparse statistic distinguishing perfectly. With an explicit choice of the first forms, [three raw observations](triples.md) on a typical single collision always have a successful match in that prefix cell, even if the three observations are chosen after seeing the whole input. Four observations suffice to witness the repeated pair. A signed nonnegative quadratic penalty from (35) detects every collision with bounded coefficient sums. Thus that comparison can apply even when all raw tests of arity three fail. The examples themselves have quadratic width. Neither disproves an implication that specifically uses a power saving in width.

**Next decision.** Test whether the cap and the error guarantee force a distinguishing family of short functions of the outputs as in (28) whenever $`W\le m^{2-\varepsilon}`$. This would settle the exponent without preserving every collision after projection. The first missing step is controlling activity on distinct inputs, including high-count errors. In (13) the count of surviving images can be too large. In (18) the third moment of errors is affordable while the same sampling rule can lose control of the fourth. Another route would use (35) to show that any narrow encoder admits a nonnegative quadratic test of small coefficient sums that vanishes on the successes and charges typical collisions. No universal recombination, higher-moment bound or such quadratic representation has been shown.

## Transfer accounting

The one-query target is the set of $`2^n`$-bit tables of functions with at most $`n^2`$ De Morgan gates, charging constants and negation and allowing fan-out. At polynomial length $`n=O(w)`$. A description with a type and two wire references per gate and one output selector gives at most $`2^{O(w^2\log(w+2))}`$ yes strings. The lower bounds apply to a direct yes-to-yes map at this threshold. The free decoder with two directions uses a separate acceptance predicate. To reach the decision slice the grouped construction exhibits one small witness for each successful entire table and forces a hard restriction on every duplicate.

The [rank bound](rank.md) charges a shared nonlinear gate just once, even with free affine gates and fan-out. It holds for a circuit required to reproduce the selected **map** only on successful inputs. If the target decision costs $C$, the grouped implementation costs at most $`O(m^2w^2)+C`$ gates at fixed seed. This only upper-bounds one composition, whose correctness is statistical over seeds. Neither the decision alone nor a redesign of the composition inherits the encoder lower bound. The [program endpoint](../../../../../../STATE.md) remains open.

See [checks and attribution](verification.md) for replay instructions, prior work and the scope of verification.
