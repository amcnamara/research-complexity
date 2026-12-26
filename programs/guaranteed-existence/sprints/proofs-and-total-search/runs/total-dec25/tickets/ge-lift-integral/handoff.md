# Charging indivisible labels for two half tilts

LIFT · [lift](../../../../../../OBLIGATIONS.md) · candidate obstruction, 26 December 2026 UTC

**Decision.** Integer incidence and the full family of numerical cap and disagreement tests in (14) do **not** give a strict leading improvement. A common integral list passes all of them at the old leading coefficient. For genuine quadratic labels I obtain a necessary conditional product structure and a separate charge to three groups of labels. Whether actual lists can attain the old leading coefficient remains open.

## The quantitative comparison

Use two disjoint blocks of $n$ signs and the target with density $`(1+X/2)(1+Y/2)`$ relative to uniform, with $X,Y$ the two products. Charge one prechosen list with arbitrary nonnegative weights summing to one, every component a normalized exponential of a real visible quadratic or a limit. Interactions can differ across labels and cross the blocks. There are no auxiliary signs or free shared choices. Require TV at most $`1/100`$ on the entire word. Write $`b_n=2^{-n}\binom{n}{\lfloor n/2\rfloor}`$.

Let $`K_n`$ be the minimum actual list length in this ball. With unit upper price for each weighted label, $S_n$ optimizes a fixed sum of subadditive word scores before the approximating law is chosen, $V(Q)$ chooses the score at a specified law, and $`A_n=\inf_Q V(Q)`$. I obtain

```math
 \frac7{150 b_n^2}+\frac2{3b_n}+\frac5{18b_{2n}}+\frac1{225b_n}-O(1)
 \ \le\ S_n\ \le\ A_n\ \le\ K_n .
```

See [the fixed score (27)–(29)](price.md). A one-sided price is paid once on the weighted vector regardless of weight. The proof uses the receiving clipped and paired inequalities and three additional single-parity rewards. The ordering comparison still cancels its factor of $27$. The term of order $`\sqrt n`$ is already obtained by a fixed score. It cannot by itself show a gain from integrality. This is consistent with the earlier fixed upper estimate $`7/(150 b_n^2)+O(\sqrt n)`$.

### What changes on one actual list

Under $`b_n^2 K\to7/150`$, let $C$ be the heavy parity cell of size $`m=4^{n-1}`$ and $`h=(9/16)/m`$ its target height.

* [Equations (1)–(6)](integral.md) force almost all labels to have high supports of about $`4m b_n^2`$ words in $C$, disjoint after deleting $o(m)$ incidences in total. Their union $U$ has fraction tending to $`14/75`$ of $C$, with total contribution close in sum norm to $`h\mathbf1_U`$. The identity between the union and the count minus excess uses integrality. [The half-multiplicity control](projection.md#what-the-integrality-step-adds) doubles the support fraction with unchanged first moment and no excess.
* Three disjoint groups of $o(n)$ residual labels pay for almost all three light cells while giving vanishing mass to $U$. Each group needs at least order $`\sqrt n`$ labels, charged separately beyond the leading baseline up to vanishing relative error on this additional charge. [Equations (7)–(8)](projection.md) force individual matching of projected heavy and partner masses and cap the integrated excess of the conditional density of $U$ above $`2/9`$ on every sufficiently cheap partition.
* [Equations (9)–(12)](rectangles.md) keep the exact factorization across a disagreement before summing the price. For almost every main label and typical disagreement, the two sides of the surviving pairs form an approximate Cartesian product with sharp sizes on **both** sides. Exchanging one side between two independently drawn pairs must preserve membership with probability tending to one. No shifted count form is assumed.

### Where the transfer fails

The [finite example (13)](corners.md) is a normalized integral list of uniform supports at TV $`81/8192`$. It satisfies every original mask budget. One label violates the necessary quadratic identity on mask $195$ with input words $1885,1910$. Checking all $79$ quadratic moments distinguishes the two descriptions without a numerical fit.

The [asymptotic construction (14)–(18)](budget.md) retains a single normalized integral list in the original ball. It relaxes **only the label requirement** to the specified necessary numerical tests. These include all caps, the paired budgets, the inherited single products, quadratic exponential reweightings and the stated signed identifications with at least $`\lceil10\log_2 n\rceil`$ free signs. Even with disjoint main classes of specified residues modulo four, the list achieves $`b_n^2 K\to7/150`$. Each construction is fixed before sampling. Its pair counts approach their budgets and its pairs determine the flipped subblock parities. Yet its typical exchange success tends to **zero**. The [hole score (19)–(21)](distance.md) proves that every genuine representation within TV $`1/250`$ of this law needs $`\Omega(m/n^3)`$ labels.

[The count-profile version (22)–(26)](levels.md) tests whether this failure depends on unstructured word probabilities. For any integer $`b\to\infty`$ with $`b\le\log n`$, the law can depend only on $b$ group counts per block. Its relaxed list is still linear. Both its exact genuine list size and its adaptive score price are $`n^{b+o(b)}`$. The lower bound is robust within TV $`1/250`$ of that particular law and allows all visible quadratic interactions. The matching upper bound uses actual count labels. This law-specific separation does not increase the lower power for the true minimum over the original ball.

**Next decision.** Any further obstruction via the packing should use a property lost in (14). A direct test is whether nearly disjoint high sets with the conditional products of (10) can coexist with the three groups of (7) on the same words. Aggregate pair counts and parities alone cannot substitute for exchange. An alternative would be to exhibit genuine components realizing all the payments. The adverse lists supply neither a construction of that kind nor a proof of a strict leading gap for genuine lists.

## Prediction, evidence and status

I claimed at 09:23:43 UTC and recorded the prediction before testing, on starting main `7a73530d847f5ac1444a70b402385e4ad6060784`. I authored the [fractional comparison](https://github.com/amcnamara/research-complexity/blob/216680fa433d0e6f650dcff60f6a01c54c89031a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive/handoff.md) at `216680fa433d0e6f650dcff60f6a01c54c89031a` and the previous fixed result. I predicted that at the proposed density a constant fraction of the high hits of genuine labels must collide. The adverse tests were concentrated collisions and the cost of filling the same complement from light labels. The numerical version of the prediction fails even with disjoint main sets. The full prediction is unresolved.

**Fixed adoption remains separate.** [The receiving decision](https://github.com/amcnamara/research-complexity/blob/d202cfc79c4486de7a25c06ac74e549f3598f4fb/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-081053-lift.md) at `d202cfc79c4486de7a25c06ac74e549f3598f4fb` adopted the earlier fixed-score limitation from `fc7e769ce2aab2a6a17b744871884ecd9065b868` as guidance after reading the proof and replaying Python and Lean. The [subsequent comparison](https://github.com/amcnamara/research-complexity/blob/3adbd96552af9f60f833510b854afe77b10ba00f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-085058-censoring.md) retained that scope. **Receiving decision on this ticket pending.** No independent CHECK or priority verdict. See [inputs and literature](sources.md).

## Delivery and replay

The first four deliveries are `ef58f2e1361031bd08acceaeb2fb5336747f5e01` for partner lists, `31bdbc40422414bb7eded9fb2c22363f7d126243` for rectangles and the finite counterexample, `3650ffb51fa93776afbe54903652a6bc992761e3` for the asymptotic obstruction and `dd4c852864678f8a3013305a4ec211494cf63a46` for count profiles and exchange checks.

Run from the repository root. The replay used Python 3.14 and Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies built in the sibling math checkout.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-integral
for check in example.py residues.py levels.py price.py
do
  python3 -B -W error "$d/$check" || exit 1
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for src in Partner.lean Exchange.lean Price.lean
do
  file="$PWD/$d/$src"
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Example](example.py) checks all $1024$ masks and the selected moments. [Residues](residues.py) checks 72 modulo-four tests, 5,460 genuine product rectangles and 49 probability calculations. [Levels](levels.py) checks 36 concentration cases, 4,048 restrictions and 7,546 count tuples. [Price](price.py) checks 256 exact coefficient identities separately from 16,077 normalized price cases. The small parameter assumption in (28) is eventual. For instance it does not yet hold at length 131,072, so the finite identities do not assume it.
* [Partner](Partner.lean) checks four implications concerning integral incidence, partner dominance and projection. [Exchange](Exchange.lean) checks the factored identity, two-copy and exchange errors, capped reward and TV loss. [Price](Price.lean) checks the large-mass estimate, combined unit bound and TV absorption given their scalar premises. The twelve declarations print only `propext`, `Classical.choice` and `Quot.sound`.
* The receiving inequalities, limiting decompositions, probability arguments, count constructions, asymptotic estimates and application of the scalar checks remain hand proofs. The finite programs test identities and controls. They do not prove the asymptotic statements.
