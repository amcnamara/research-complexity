# One error allocation for noisy parity queries

**Verdict on the assigned statement.** All three assertions hold. The read count is averaged over a uniform word, fresh noise and all protocol coins. The upper bounds use the same procedure for every word and question.

| Assertion | Verdict | Independent check |
| --- | --- | --- |
| Report length $`q\ge (1-H_2(1/3))d`$ | Confirmed | Count correct answers to a basis by an exponential moment. |
| Expected reads $`\mathbb E N\ge\Phi/(80\delta^2)`$ | Confirmed | Clipping each posterior error separately gives $`\mathbb E N\ge\Phi/(72\delta^2)`$. |
| Joint $`q\le d`$ and $`T\le 3\Phi/\delta^2`$ | Confirmed | One estimate, a fixed schedule and exact cancellation in the basis. |

I checked the [parent proof](../sb-noise/proof.md#one-allocation-for-a-family-of-questions) at `66d8c5ba3576b0421f23155bc7e284fe23dda9b2`. I read the nine ticket files and [result](../../results/sb-noise.json) using `git show` and checked their pinned digests. The verdict covers only the separately assigned mathematical statement. The early question, example families, exact optima for reports and other extensions in the parent are outside this check.

**Exposure.** This reused review session had seen the opening, public-coin and fractional cover results, the sprint's observation assignment, program records and earlier searches including random access codes. I did not recall a proof or code for this allocation. The freeze records these qualifications and the adverse test. I recorded the clipping argument before reading the parent proof.

## Contract

Fix an integer $`m\ge 1`$ and a nonempty family $`\mathcal F`$ of nonempty subsets of $`[m]`$, with union $U$ and binary incidence rank $d$. Fix $`0\lt\epsilon_S\le 1/3`$ for each row and $`0\lt\delta\le 1/2`$. A word $x$ and question $S$ are fixed before the independent public and private coins and read noise. The observer lacks $S$ and obtains data only from individual reads, each correct independently with probability $`(1+\delta)/2`$. Repetitions, adaptation, early stopping and free local computation are allowed within a cap of $T$ reads on every path. Only the fixed $q$ bits, including all retained control, and the public coins reach the reader with $S$. There is no feedback or later read. Error for the parity must be at most $`\epsilon_S`$ on each pair. Write $N$ for the actual read count and set

```math
\Phi=\min\left\{\sum_{i\in U}\ln(1/e_i)\ \middle|\ e_i\gt0,\quad
\sum_{i\in S}e_i\le\epsilon_S\ \text{for all }S\in\mathcal F\right\}.
```

## Report lower bound

Under uniform input the answers to any row basis are uniform on the $`d`$-bit cube by surjectivity. Sample common public coins, an observer tape, the independent noise sequence and reader tapes for all basis questions. The expected number of correct basis answers is at least $`2d/3`$ by averaging the pointwise guarantees. Fix these choices to retain at least this **mean over words**. The observer now sends a deterministic message $`M(x)`$ and each message $w$ specifies a fixed vector of predictions. Define $`K_w(x)`$ as its number of hits. For each fixed $w$ this is a sum of $d$ independent fair bits. Convexity and counting all possible messages give

```math
2^{2d/3}\le \mathbb E_X 2^{K_{M(X)}(X)}
\le\sum_w \mathbb E_X 2^{K_w(X)}
=2^q(3/2)^d .
```

Taking logarithms in base two proves the stated bound since $`2/3-\log_2(3/2)=1-H_2(1/3)`$. The pinned entropy argument also works. Given the report and public coins, a best predictor for each basis bit has average error at most $`1/3`$ even with private decoding. Its error indicator determines the bit given that information. Conditional subadditivity then bounds the residual entropy by $`dH_2(1/3)`$ bits.

## Joint construction

On the closed feasible set allowing zero, maximize the product of the coordinates. The set lies in $`[0,1/3]^U`$ by coverage, and a sufficiently small constant vector gives a positive product. Thus a maximizer is positive and attains the log minimum.

Use a minimizing vector to schedule $`n_i=\lceil 2\delta^{-2}\ln(1/e_i)\rceil`$ reads per covered coordinate, taking majority with a fixed tie rule. For one correctness sign $`V\in\{-1,1\}`$ with mean $`\delta`$, let $`t=\tfrac12\ln((1+\delta)/(1-\delta))`$. Then $`\mathbb E\exp(-tV)=\sqrt{1-\delta^2}\le\exp(-\delta^2/2)`$. A wrong estimate requires a nonpositive sum of signs. Applying Markov's inequality to the product of these exponentials bounds error by $`\exp(-n_i\delta^2/2)\le e_i`$ for either true bit, including ties. The fixed total obeys

```math
T\le 2\Phi/\delta^2+|U|\le(2+\delta^2/\ln 3)\Phi/\delta^2\lt 3\Phi/\delta^2 .
```

Send exactly the $d$ basis answers on this **one estimated word**. Adding the appropriate rows over the binary field reproduces its parity on $S$. Every error outside $S$ cancels. A union bound over the coordinates of $S$ gives the requested error. The schedule and basis are fixed in advance and require no additional control bits.

## Expected reads

### What a stopped history reveals

Here the latent noise flips **stay hidden**. Give the reader the observer's entire history and the protocol's independent random tapes, including reader randomness if needed. With bounded depth and finite input, question and message alphabets, these tapes can be grouped by the finite deterministic query trees, message rules and answer maps they select. This produces a finite mixture independent of the input. Read the parent's “tapes” in this sense. Revealing the actual correctness indicators would invalidate its posterior calculation.

Take the uniform word prior. At a reached node, let $`p_i`$ be the conditional probability that bit $i$ is one. Initially all are $`1/2`$. If the next read is at $i$ and returns one, write $`a=(1+\delta)/2`$ and $`b=(1-\delta)/2`$. The branch probability and updated parameter are

```math
u=p_i a+(1-p_i)b,\qquad p'_i=p_i a/u .
```

The joint mass of each word and that reply factors as $u$ times the product law with just this replacement. Swap $a$ and $b$ for the other reply. Both are positive. Given the tapes, previous replies already determine the address and whether the procedure stops, so the product law persists through every reached leaf. The compressed message alone need not have this property.

Now evaluate $`p_i`$ at the final history. Put $`r_i=\min(p_i,1-p_i)`$, $`b_i=1-2r_i`$ and $`B_S=\prod_{i\in S}b_i`$. Independence gives absolute conditional parity bias $`B_S`$. A best prediction given the enlarged history has risk $`R_S=(1-B_S)/2`$, hence $`\mathbb E R_S\le \epsilon_S`$ for every fixed $S$. The law of the history is common to all rows because the observer is ignorant of $S$.

### Pay for information on each coordinate

For a parameter $p$ consider the expected signed log odds

```math
L(p)=(2p-1)\ln\frac{p}{1-p},\qquad
c(r)=(1-2r)\ln\frac{1-r}{r},\qquad L(p_i)=c(r_i).
```

For a read at the site with prior $p$, put $`u=pa+(1-p)b`$. Its two posterior charges satisfy

```math
u L(pa/u)+(1-u)L(pb/(1-u))=L(p)+(a-b)\ln(a/b).
```

Indeed the first term is $`(pa-(1-p)b)(\ln(p/(1-p))+\ln(a/b))`$ and the second swaps $a$ and $b$. All other sites keep their charges. Induction on the finite tree, starting from zero charge at a fair bit, and averaging the mixture therefore give, for the count $`N_i`$ of reads at $i$,

```math
D_i=\mathbb E c(r_i)
=\delta\ln\frac{1+\delta}{1-\delta}\,\mathbb E N_i
\le 3\delta^2\mathbb E N_i .
```

The last bound uses $`\ln(1+\delta)\le\delta`$ and $`-\ln(1-\delta)\le\delta/(1-\delta)\le 2\delta`$. This identity also checks the parent's signed-count argument at adaptive stopping times. Each choice precedes its own independent flip and a padded step after stopping contributes zero.

### Clip the errors before averaging

For $`0\lt r\le1/2`$ two scalar bounds suffice.

```math
c(r)\ge 2(1-2r)^2,\qquad -\ln r\le c(r)+2.
```

For the first, $`\ln(1+x)\ge 2x/(2+x)`$ for $`x\ge 0`$ by differentiation. Substitute $`x=(1-2r)/r`$. For the second, $`-\ln r-c(r)=-\ln(1-r)+2r\ln((1-r)/r)\le 2r+2(1-2r)\le 2`$ by the logarithm tangent bound. For each covered $i$ take any row $S$ containing it. Then $`\mathbb E b_i\ge\mathbb E B_S\ge1/3`$, so $`D_i\ge 2/9`$ by the first bound and convexity.

Set $`z_i=\exp(-2-6D_i)`$ and $`Y_i=\min(z_i,r_i)`$. By Markov's inequality $`c(r_i)\le6D_i`$ with probability at least $`5/6`$. On that event the second bound gives $`r_i\ge z_i`$. Thus $`\mathbb E Y_i\ge 5z_i/6`$ separately for each site. Their events can be arbitrarily dependent.

For a fixed row put $`A=\sum_{i\in S}z_i`$ and $`W=\sum_{i\in S}Y_i`$. Pointwise,

```math
B_S\le\exp(-2W)\le\frac{1}{1+2W},\qquad
R_S\ge\frac{W}{1+2W}\ge\frac{W}{1+2A}.
```

Consequently $`5A/6\le(1+2A)\epsilon_S`$. Even at the largest allowed error, $`5/6-2\epsilon_S\ge1/6`$, so $`A\le6\epsilon_S`$. The same deterministic vector $`e_i=z_i/6`$ works for every row. Using $`\ln6\le2`$ and $`D_i\ge2/9`$ gives

```math
\Phi\le\sum_{i\in U}(2+\ln6+6D_i)
\le24\sum_{i\in U}D_i
\le72\delta^2\sum_{i\in U}\mathbb E N_i
\le72\delta^2\mathbb E N .
```

Unused coordinates can only add reads. No step needs a lower bound on the smallest tolerance. The constant here is a check of slack in the assigned bound.

### Audit of the pinned argument

The parent uses a different conversion to feasible tolerances. Its $`\ell_i=\ln((1-r_i)/r_i)`$ gives $`D_i=\mathbb E[b_i\ell_i]`$. Write $`B=B_S`$. In its equation (2), $`\exp(-\ell_i)\le1-b_i`$ and each preceding product in the telescoping expansion of $`1-B`$ is at least $B$. This remains valid when a bit was never read and $`B=0`$. In (3) the tangent at $`3D_i`$ gives

```math
\mathbb E[B\exp(-\ell_i)]\ge
\exp(-3D_i)\big((1+3D_i)\mathbb E B-\mathbb E[B\ell_i]\big)
\ge\exp(-3D_i)/3 .
```

The last step uses $`0\le B\le b_i`$, $`\ell_i\ge0`$ and $`\mathbb E B\ge1/3`$. Summing yields $`\sum_{i\in S}\exp(-3D_i)/6\le\epsilon_S`$. Only the weighting varies with the question. The parent's weaker floor $`D_i\ge1/9`$ suffices since $`3+9\ln6\lt20`$ and its per-read bound is $`4\delta^2`$. This recovers the denominator $`80\delta^2`$ directly.

## Exact attempts to break the implication

Run `python3 -B audit.py` in this directory. The [independent checks](audit.py) use integers and rational arithmetic.

* **Stopping and selection.** For each $`\delta\in\{1/2,1/3,1/9\}`$ the program enumerates all 723 deterministic two-site trees of depth at most three, including an immediate stop. Across their 4,637 leaves it computes likelihoods separately on all four words. It checks posterior factorization, odds, parity error and total probability, and compares the expected signed charge in units of log likelihood per reply against $`\delta\mathbb E N_i`$ for each tree and coordinate.
* **Correlated failures.** Partition seven sites into $`A,B,C`$ of sizes $`1,3,3`$ and leave an eighth unused. Ask all seven nonempty unions. At $`\delta=1/2`$ take 31 reads on the singleton. With public probability $`1/8`$ skip both triples and use independent fair guesses there. Otherwise read each of their bits 13 times. Use majority on read sites. Exact error probabilities, independent of the input by symmetry, are all below $`1/3`$. The full parity's error exceeds the singleton's by a factor greater than 50. Yet each skipped site has conditional Bayes error $`1/2`$ on the skip. The six marginal mean errors therefore sum to at least $`6/16\gt1/3`$. This refutes the shortcut of using mean bit errors as the allocation. It leaves the clipped vector intact.
* **Dependence and rounding.** Send the parities on $`A\cup B`$, $`A\cup B\cup C`$ and $`B\cup C`$. Decoding checks pass on all 256 words and all 128 possible error patterns on used bits. The report moment also checks for all eight prediction vectors. Separately set individual tolerances to $`2^{-12},2^{-5},2^{-4}`$ respectively within the three groups. Use their sums as row caps, loosening only the full row to $`1/3`$. The disjoint tight rows certify optimality by the arithmetic–geometric mean inequality. Rational bounds on the series for $`\ln 2`$ certify the ceilings. The totals are 220, 489 and 4,384 reads in the order of biases above. Exact binomial tails counting every tie as wrong meet all budgets.

## Replay and verification boundary

I ran the parent's pinned `check.py` and `tolerances.py` from `git show`. They reproduced the reported small-instance output and the three counts 32,767, 2,186 and 245. Those experiments do not establish the quantified statement. I checked the toolchain and all nine dependency revisions against the manifest, then ran the pinned `Allocation.lean` from standard input and both files here with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust level zero and warnings as errors. All printed axiom sets contained only `propext`, `Classical.choice` and `Quot.sound`.

* [Parent allocation](../sb-noise/Allocation.lean) checks the weighted finite inequalities and cost floor under its hypotheses.
* [Posterior](Posterior.lean) checks normalization, the product law update, the parity moment and the signed charge identity by recursion on a finite tree.
* [Clipping](Clip.lean) proves existence and total cost of one feasible vector for a finite history distribution given the signed identities, nonnegative expected counts and bounds on mean Bayes risk.
* The passage from arbitrary protocol coins to a mixture of trees, the connection between the two Lean files, the Bayes comparison, optimization, report proof and construction are hand arguments. There is no end-to-end formal theorem about protocols here.

From the repository root with the sibling project's dependencies built at the pinned revisions, the following checks replay the sources.

```sh
set -eo pipefail
pin=66d8c5ba3576b0421f23155bc7e284fe23dda9b2
tickets=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
parent=$tickets/sb-noise
review=$tickets/sb-check-allocation
export LEAN_PATH="$(find ../math/.lake/packages -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain="$(cat lean/lean-toolchain)"
for f in check.py tolerances.py; do
    git show "$pin:$parent/$f" | python3 -B -
done
python3 -B "$review/audit.py"
git show "$pin:$parent/Allocation.lean" |
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j 2 -DwarningAsError=true --stdin
for f in Clip.lean Posterior.lean; do
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j 2 -DwarningAsError=true "$review/$f"
done
```

## Scope, antecedents and handback

The report lower bound is a random access argument. [Nayak, v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the same entropy factor for random access coding. The direct averaging proof above accounts for shared coins here. [Evans and Pippenger, equations (3.1)–(3.4)](https://www.cs.ubc.ca/~will/papers/dectree.pdf#page=8) give posterior factorization, and [Theorem 5.1](https://www.cs.ubc.ca/~will/papers/dectree.pdf#page=11) treats the depth of a reliable leaf for one parity. A single favorable leaf need not pay the average cost of producing reliable evidence near fair noise. [Zhu and coauthors, v1, Lemma A.3](https://arxiv.org/pdf/2306.11951v1#page=13) gives adaptive divergence decomposition, which accounts for the expected counts in the signed identity. [Gu, Li and Xu, v1, Theorem 1](https://arxiv.org/pdf/2606.11448v1#page=2) uses total influence for one function at fixed noise. Applying single-function bounds separately can charge a shared coordinate repeatedly. The implication checked here is feasibility of one vector across overlapping questions with unequal caps.

The local program, historical and academic searches included noisy decision trees and random access codes. Citation checks included [the journal article](https://doi.org/10.1137/S0097539796310102), [its conference version](https://doi.org/10.1145/237814.238013), [the coding result](https://doi.org/10.1109/SFFCS.1999.814608) and [the noisy computation study](https://doi.org/10.1109/ISIT54713.2023.10206881). Historical and DOI vector coverage was stale and some citation records lacked references. These checks establish antecedents only. Priority for the family statement remains open.

**Decision for the prediction obligation.** Accept the separate allocation statement under this observation and disclosure contract. It supplies the converse and joint construction for this family. The observation argument needs the full pre-compression posterior to remain a product and the same acquisition law for every row. Reopen the check if the pinned argument or these hypotheses change. For any proposed transfer to a new observation model, first test whether its conditional parity bias still factors. The broader prediction obligation remains open.
