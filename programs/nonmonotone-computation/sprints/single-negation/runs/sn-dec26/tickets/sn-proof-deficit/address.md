# Trace lists can charge redundant witnesses

This tests [the sufficient condition (5)](https://github.com/amcnamara/research-complexity/blob/32534ef1588b275e82f3b41349632ecb02f92cbe/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/traces.md) on [the omission construction (2)–(4)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs). The raw bit, the positive map, the independent labels, the short budgets and the deficit will all stay fixed. Changing which ordinary witnesses the verifiers accept changes whether polynomial lists can pay the deficit.

## The two presentations

Let $`p=2^u`$ with $u$ sufficiently large. Use $`2p`$ independent raw bits as the core, split into two halves. The target is zero below weight $p$, one above weight $p$ and at weight $p$ it is the parity of the weight in the first half. This is increasing. It already has a polynomial positive circuit. Compute parity on the exact layer by propagating both polarities with thresholds on all other bits, AND with weight at least $p$ and OR with weight at least $`p+1`$. Thus the target admits a polynomial total code using a positive output port, with all ports, gates and majority paid.

Apply (2)–(4) with the following parameters. Here $M$ denotes the length of **each** private group.

```math
\ell=2p,\quad k=p-1,\quad w=1,\quad L=0,\quad H=1,\quad
g=u,\quad J=p,\quad m=2p^2,\quad d=2u+1,\quad
D_L=D_R=u,\quad M=p^2-p-1 .
```

Then $`d=\lceil\log_2 m\rceil`$, $`M\ge up+1`$ and $`a=b=p^2-u-1`$. Each private group has $u$ blocks of length $p$, fixed filler and one further unused position outside the blocks. Use the dual right tests. All binary gates, both test banks, every distinct label and all verifier simulations in (4) fit polynomial cost in $p$.

At the middle layer the left flag $s$ is one and $t$ is zero. Thus neither side has the two-flag option on its respective word, and the exterior alternatives vanish. Each enabled short proof there uses its mandatory flag, the whole enabled core on its side, all but one label per private block and all the fixed filler. Indeed these counts already exhaust its budget. The omitted labels encode $`u^2`$ bits. The two presentations differ only as follows.

* **Free choices.** On its designated answer, a verifier accepts every witness. Use one fixed choice on each side for all middle inputs. At other weights the relevant side can always use the two flags.
* **Forced choices.** Designate $`u^2`$ addresses in the first half of the core and $`u^2`$ in the second half, meaning distinct coordinates in each. On a one require the left witness to equal the first field. On a zero require the right witness to equal the second field of the **original** word. Partition each into $u$ strings of length $u$, encoding one missing position apiece. Either verifier still checks the required parity answer. The enabled short set is now unique on the middle layer.

In both cases coverage and global intersection, including on words with inconsistent blocks, follow from (2)–(4). Both presentations allow arbitrary DAG sharing. The encoder has no negative input wires.

## Quantitative contrast

For free choices take $B$ to be all private labels on both sides. Each list has only the fixed trace and the empty trace. Two middle traces leave $`2u+2=d+1`$ positions unused, and the other pairs leave at least as many. Thus (5) gives $`e=0`$.

For forced choices take **any** $B$ and any covering lists. As in (5), put $`t=1+|\mathcal I|+|\mathcal J|`$. For large enough $u$,

```math
t\ge 2^{p/2}\quad\text{or}\quad
e\ge d-2-2\log_p t\quad\text{and}\quad m-|B|\ge p .
\qquad (11)
```

If $B$ contains at least $`p/2`$ core labels, fix that many. Every pattern there occurs on the middle layer by filling to weight $p$. The left trace determines the pattern on a one, and the right trace determines its complement on a zero. This yields the first bound.

Otherwise let $`q_L,q_R`$ count the private blocks **wholly** in $B$ on the two sides and put $`q=q_L+q_R`$. Every pair of address fields can be completed to a middle word of **either** parity. Indeed at least one non-address position in each half lies outside $B$ since $`u^2\lt p/2`$. Reserve one such position in each half, fill the remaining free positions to weight $`p-1`$, then set exactly one reserved position. This is feasible for any address values since $`2u^2\le p-1`$. The two completions agree on every core position in $B$ and have opposite answers.

Varying the fields freely therefore forces $`|\mathcal I|\ge p^{q_L}`$ and $`|\mathcal J|\ge p^{q_R}`$. Also choose the two fields simultaneously so each block only partly in $B$ omits a position outside $B$. Use the two opposite completions just constructed. The two forced traces are disjoint. They cover every core position of $B$, both flags if present and every selected filler. At most two permanently unused private positions and one missing position per whole block can be left uncovered. Thus $`e\ge d-2-q`$, and $`q\le 2\log_p t`$ proves (11). The core alone leaves more than $p$ positions outside $B$.

With polynomial list lengths, the residual is $`d-O(1)`$. Even splitting it optimally, the binomial sum **in the sufficient bound** (6) has superpolynomial size since it includes $`\binom{p}{u-O(1)}`$. Bounded residual instead requires $`p^{\Omega(u)}`$ entries. These are statements about the trace test for a fixed presentation. The target has the same easy positive circuit in both cases. In particular the trace construction can make an avoidable witness expensive. This is why a successful test need not survive adding restrictions to witnesses that preserve all prescribed answers.

## Finite test

[address.py](address.py) separates the core half length from the block length to allow exhaustive projection. Use six bits per half, two blocks of length two on each side, two one-bit indices per field, $`m=32`$ and $`d=5`$. It checks 924 middle words, 4,017 core masks containing at least three positions and the remaining 79 core masks with all 256 selections from the four blocks. For these 20,224 combinations the minimum number of uncovered **selected variable** positions in a disjoint pair is precisely $q$. Even including both permanently unused positions, 19,197 combinations force a positive residual from the middle traces alone. Selecting or omitting flags and required filler cannot change that count, since the two middle traces cover them. For free choices the fixed pair leaves six positions unused. The script works from the proved support description. It checks the finite count, not a universal cost lower bound.
