# SQUARE · What varying the cut cannot force from a single vector

[Tensor prices](../../../../SPRINT.md#two-independent-receiving-tests) · [transfer](../../../../../../OBLIGATIONS.md) · 1 January 2027 · candidate method obstruction

**Decision.** The Boolean version of [Loconte, Mengel and Vergari, Section 6, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) remains open here. We can defeat two proposed ways to reach a field-valued lower bound. The stronger real construction starts with an existing compatible solution. It does not construct one from a general monotone source. There is no implication for the geometry bound or decision problems.

## Main candidate for review

Fix any strictly positive Boolean table $f$ on $n$ bits with an exact compatible real solution of size $S$, including compiled self-products and final sum. The designer can use **one** real vector of polynomial cost in $`n+S+2`$ such that the following holds for **every** partition into two or more blocks on which $f$ factors. On all but at most one block $A$, even independent complex left and right restrictions through the joint row span can attain pairing rank at most **one** if they keep the observed exterior length equations.

Concretely write $`f(a,d)=P(a)D(d)`$ and $`r_a=(v_j(a,d))_{d,j}`$. For any two complex subspaces of the span of the $`r_a`$, if for every pair $`u,v`$ from the two spaces

```math
 \sum_j u_{d,j}v_{d,j}=\frac{D(d)}{\sum_e D(e)}\sum_{e,j}u_{e,j}v_{e,j}
 \quad\text{for every }d,
```

then the form on the right has rank at most one between them on each covered block. The scalar case of a single observed row always attains one. The designer may regroup the tree in the small-component case. See [the mixed proof](mixed.md) and [exterior polynomial encoding](controllers.md).

There is a stronger simultaneous statement, with a tradeoff. Preserve the original solution tree, fix $`d_0\ge1`$, and allow polynomial cost in $`n+S+d_0+2`$. One can set the output count in advance so that for any finite list of polynomial tests using at most $`d_0`$ different words per monomial, one real solution has **all** these properties.

* Every test nonzero anywhere on the product of spheres of the required lengths is nonzero here. In particular all feasible minors through order $`d_0`$ can be required at once.
* On every bit cut after arbitrary pins the common real zero set of the homogeneous quadrics through the joint rows consists exactly of the observed row lines.
* On every product partition the displayed exterior condition admits no real plane with identical left and right space on all but at most one block. Independent complex restrictions have pairing rank at most one on all but at most three blocks, or all but at most one in the large-component case.

See [the synthesis](synthesis.md) and [the determinant refinement](mixed.md#applying-the-lemma-to-exterior-lengths). The last bullet concerns original product partitions. Pinning can create new ones. Claims about avoiding polynomial zeros alone [also hold for nonnegative tables with zeros](rotations.md) given a first real solution. Positivity in the other claims is substantive.

## What would have been charged?

Pair two copies of the actual vector, place the output index with the exterior and contract it. A joint tree rank $r$ gives squared-table rank at most $`r^2`$ there. The source itself already has small ranks on its tree. Even many independent binary choices of product terms admit a two-coordinate real solution by complex multiplication, [the first adverse test](probes.md#adverse-cases-and-transfer-boundary).

A stronger proposal would extend the norms to $q$ independent directions per block. After polarization on $t$ blocks, each orientation pays the actual output count in cut rank on a cut crossing all $t$ pairs. The $`2^t`$ orientations fit [G379, 24 November 2026](../../../../SOURCES.md#euclidean-prices) on $`2t`$ slots with alphabet $q$. **Conditional on this external preprint**, the comparison would require at least $`q^{\sqrt t/2}`$ outputs for sufficiently large $q$ with $`2t\le(\log_2 q)^{1/3}`$. The alphabet is a whole slot dimension. The real obstruction is unconditional and prevents even two such directions per block when the readout must continue to agree at ordinary exterior words.

A separate [algebraic obstruction](probes.md#consequence-for-varying-cuts) does start at the source. For positive sources, or with an inexpensive compatible support indicator, the field comparison cannot give a superpolynomial bound by the specified rational identities on **all** real solutions, with polynomially many words per branch-test monomial and cost valid over the complex bilinear form. A single inexpensive **complex** vector follows a branch containing an open real patch. This makes no real length or Hermitian claim.

## First missing implication and next decision

A proof can seek a composition law **only** on selected linear combinations of the exterior rows. The [centered two-factor example](controllers.md#why-synthetic-exterior-inputs-are-a-genuine-escape) admits large spaces of that kind while failing the observed test. A proof may also change the output map to preserve only the actual lengths. [One fixed projection](mixed.md#escape-by-changing-the-output-map) restores arbitrarily large spaces in the example. Thus neither the mere existence of a norm identity on synthetic inputs nor membership in a polynomial size class forces the extension hypothesis used above.

The next discriminating test is whether a cost-controlled choice of output map before cutting can force **simultaneous** composition on many blocks without agreement on mixed observed and synthetic tuples. A projection for a single cut does not suffice. An upper bound still needs a first real representation of polynomial cost **in the source**. No approximation, parameter bit bound, optimizer or randomness is part of the target.

## Comparisons and evidence

* [The AAAI paper](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) and [preprint](https://arxiv.org/pdf/2408.11778v3#page=6) pose the monotone simulation direction. Their Theorem 5 permits subtraction. The new algebraic point is simultaneous nonvanishing on a prescribed branch, beyond the underlying difference of squares. The real result uses no subtraction in the final sum.
* [Separate cut witnesses](https://github.com/amcnamara/research-complexity/blob/04b0b387252f636e6a411056314732a2681aa4a7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/cuts.md) use different vectors. [The earlier tree test](https://github.com/amcnamara/research-complexity/blob/4b9d193cf33ffe3422889ec97237110433dc53f1/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-paired-chain/tree.md) used formal real inputs. Here the input words are Boolean and the actual vector can be changed on its entire tree. The [fourth-power defect](https://github.com/amcnamara/research-complexity/blob/0314ffca1c88029f2c2bc79f733201fbd62f1ee6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond/fourth.md) is reused to expose intermediate gates. The [positive limit argument](https://github.com/amcnamara/research-complexity/blob/0669c5d9937e94db635d4e95c3d74c44fa842342/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/tilt.md) explains why positive simulation would matter. It does not extend the obstruction to arbitrary zeros.
* The mechanism comparisons are linked at the proofs. These include [classical orthogonal transvections](https://arxiv.org/pdf/0810.1614#page=7), [equations on secants](https://arxiv.org/pdf/math/0311388#page=2), [joint scalar compressions](https://www.theta.ro/jot/archive/2011-066-002/2011-066-002-004.pdf#page=2) and [Fourier expansion of rotation layers](https://arxiv.org/pdf/2008.08605#page=2). The new candidate concerns simultaneous realization on a single Boolean circuit tree at polynomial edge overhead. No priority claim.

The search used program and local semantic and lexical results for compatible squares, row extension, rotations, isotropic spaces and matrix compressions, with primary proofs checked separately. The local history index flagged staleness. Academic coverage used S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026, arXiv metadata through 29 December and selected OpenAlex and S2 updates. For `2408.11778` the graph had 23 incoming and 59 outgoing S2AG links. The published DOI `10.1609/aaai.v39i18.34100` lacked that match. OpenAlex supplied 33 incoming links per identifier on 26 December. Both editions of Landsberg–Manivel and Schuld–Sweke–Meyer were queried. The former had no outgoing S2AG edges here. The transvection and higher-rank compression comparisons had incomplete or unresolved citation records, including the journal identifier for Li–Poon. Current public versions were checked where available. No database miss establishes absence.

## Reproduction and status

| Checkpoint on main | Evidence | Lean claims |
|---|---|---|
| `443ece45d`, citation text corrected in `fd713e0ce` | [Complex probes](probes.md) | [4](Probes.lean) |
| `1c596f3b0` | [Row lines](lines.md) · [replay](lines.py) | [5](Lines.lean) |
| `fd713e0ce` | [Exterior lengths](controllers.md) · [replay](controllers.py) | [4](Controllers.lean) |
| `90b0ba589` | [Real rotations](rotations.md) · [replay](rotations.py) | [3](Rotations.lean) |
| `eb21a024e` | [Same vector](synthesis.md) · [replay](walsh.py) | [4](Synthesis.lean) |
| `90bda1ae4` | [Independent restrictions](mixed.md) | [3](Mixed.lean) |

The four exact scripts, sprint controls and Markdown checks passed. Lean 4.19.0 with sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only subsets of `propext`, `Classical.choice` and `Quot.sound` on 23 local lemmas. These cover specific identities and implications as detailed in the notes. The main theorems, resource accounting and transfer boundaries are hand arguments. No independent review has been performed here.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
for script in "$ticket"/*.py; do python3 -B "$script" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for src in "../$ticket"/*.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src" || exit 1; done)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
