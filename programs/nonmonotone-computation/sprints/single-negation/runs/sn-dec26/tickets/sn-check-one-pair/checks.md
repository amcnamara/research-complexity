# Evidence for the one-pair CHECK

The [verdict](review.md) concerns exactly the two universal statements in `sn-check-one-pair`. It uses the default eight-file pin of `sn-exterior` at `853d4be6a49018576e1a5166b0de816763069373` including the result record. The frozen test and exposure survive in the run's review record.

## Exposure and alternatives

This review is background-exposed. I previously reviewed the historical simultaneous-pair argument, adjacent budgets, signed lists and three-block success in this session. I knew the sprint background, prime tables, common uses of one guard, positive cofactors, restrictions on disjoint copies and the edge-label count. After the freeze I revisited the simultaneous-pair proof and saw short search excerpts giving the parent title and proposed conclusion. I developed the cycle plus matching test and the basis of [the counting injection](Count.lean) before reading the pinned argument. I learned the marked exterior construction and its probe restoration from the parent. The independent finite tests and the formal column argument below check that construction.

A dummy pair alone just recovers a potentially superpolynomial cover bound on the old answer. Packing many copies risks many failed columns. In a direct attempt to reuse the historical selector with one switch, a proof using the full marker bank and a conflicting route can raise every routed input at once. Projecting its chosen leaves back to the old gate then need not preserve the guard. In the verified construction these mixtures are rejected. This requires controlling the number of failures after tagging. A sibling supplying only a constant one still constrains the mode. I checked this separately from the values of the raw inputs.

## Independent tests

[products.py](products.py) imports no ticket code.

* It enumerates 286 profiles on three proofs, allowing any family of nonempty columns and, when a maximum exists, allowing a bare representative alone or together with a representative having a sibling. For each of the 511 nonempty three-by-three relations, each section obtained by fixing one opposite proof must occur with a sibling. I deduplicated pairs of original and lifted prime lists and checked 123,843 combinations. The test covers each pure block and their combined diagonal using actual primes. All passed the comparison, including 600 original failures. This tests abstract local profiles, including ones that might have no circuit realization.
* For an explicit shared gate let $`L,R`$ be ORs of three labels each on disjoint lists, $`V=LR`$ and $`D_0=sV\lor tV\lor u((VV)V)`$. All occurrences use the same physical $V$. Put $`G=((s\lor t)\land(\bigvee_i L_i R_i))\lor stL_1`$ with one-based indices. Complete the answer by $`(D_0\land\neg G)\lor(GF_+)`$, where $`F_+`$ is a private positive DNF of the accepted supports of $`D_0`$. This is increasing because on low-guard inputs $`D_0=F_+`$. The private branch has no accepted proof. At $V$ the contexts with $s$ and $t$ give the same inequality relation $K$. The $u$ branch gives the full relation. The prime child columns are two-element sets. Any two intersect, so no product of these primes fits inside $K$. Their products cover the full relation.
* In the $u$ branch I included every choice of the failed or full query at each occurrence. This allows a marked occurrence to have siblings using the ordinary full query. The test found 48 exterior support and hole-count pairs. It checked 2,646 independent good fills in the triple branch. In 702 partial replacements an ordinary sibling still used a pair in $K$. Replacing all occurrences by the enabled bad pair gives an accepted proof at zero formal input on the low-guard word. The test checks the disabled reply on every applicable word and the full guard identity on all 262,144 pairs of data and exterior words.
* Using only $`G(a\cup e)`$ gives 138 wrong decisions on pairs of marked records and product supports. Using only $`G(T\cup x)`$ with $`T=\{s\}`$ in the active-region identity fails on 48 full word pairs. For example, take data containing $t$ and the labels $`L_1,R_2`$, with exterior $`\{t\}`$. The guard on the actual union is low, the disabled answer is zero, but introducing $s$ into the data raises the guard. Both terms in the pinned test give the correct answer together.

## Pinned replay and formal limits

* The pinned `exterior.py` reproduced the essential sibling and redundant constant sibling cases. Direct tagging gave two failures, and rebuilding followed by tagging gave one. Each used 24 probes. The repeated case gave 30 disagreements for the union test alone. The pinned `templates.py` retained 84 disjoint, 160 identical-child and 167 nested cases, all passing. The scripts use support-level representations and finite examples.
* Pinned `Exterior.lean` checks exact filled support, synchronized substitution, the disabled-answer implication, proof membership and the active-region identity. It assumes valid filling, the needed compiler properties and cofactor or guard hypotheses. Pinned `Columns.lean` checks restoration, restriction, chain pullback and two local substitution rules using the specified family maps and decompositions.
* [Products.lean](Products.lean) proves availability of a column under a sibling, the shapes of possible new prime columns and preservation of product covers. The data supplied to these lemmas include the column maps, decomposition, containment by a bare maximum and availability of single-mode lifts from sibling contexts. [Count.lean](Count.lean) proves the group-dependent injection, the count given splice occupancy and agreement, the price inequality and numerical checks. All four files replayed under Lean 4.19.0 with trust zero and warnings as errors. Axiom reports use subsets of `propext`, `Classical.choice` and `Quot.sound`.
* The compiler induction on circuits, gate construction, realization of these maps, graph existence, physical splice interpretation, full costs and asymptotic quantifiers remain hand arguments.

## Dependencies and priority

The [mixed compiler](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) supplies the row and column rules. The [earlier single-pair proof](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md) treats a failure with only bare representatives. The [simultaneous-pair proof](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md#after-identifying-the-pairs) supplies the guard restrictions. The [two-path estimate](https://github.com/amcnamara/research-complexity/blob/91f4257d4dbf29a4b5ed9284020b743333d289f8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md) supplies a graph for the parent's count. No external lower bound enters the equivalence.

[Carme et al., Definition 2 and Theorem 2, p. 7](https://arxiv.org/pdf/cs/0609015v1#page=7) give prime bottom-up residuals and containment transitions for tree automata. [Green, Karvounarakis and Tannen, Definition 5.1, p. 5](https://www.cs.ucdavis.edu/`green/papers/pods07.pdf#page=5) aggregate products of leaf annotations over derivation trees. These are parallels for row substitution and marking a formal input. The one-pair claim additionally requires the circuit-level restoration of contexts and control of a new guard under unrestricted redesign.

I checked the primary passages, local semantic and program searches, and sampled academic citations and references under `cs/0609015`, `10.1007/3-540-45007-6_13` and `10.1145/1265530.1265535`. The local graph flagged stale vectors. The academic graph was partial, with S2AG CS dated 2026-11-10, citation years from 2020, Crossref mapping through July 2026 and arXiv metadata through 2026-12-25. Reference lists were empty in these local results. Priority is unresolved.

## Replay

Run in Bash from the repository root. The two Python programs use their historical imports at the separate revision stated in the pinned result. The temporary directory keeps the relative imports intact. The [counting note](cut.md#scope-of-the-formal-check) gives the Mathlib replay for `Count.lean`.

```sh
set -eo pipefail
r=853d4be6a49018576e1a5166b0de816763069373
i=640ea620da892d365c9f51e798d19d838450962f
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
p="$s/tickets/sn-exterior"
q=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire
python3 -B - "$r" "$i" "$s" "$p" "$q" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import check_output, run
import sys
r,i,s,p,q = sys.argv[1:]
with TemporaryDirectory() as tmp:
    for rev, folder, files in [(i, s + "/tickets/sn-pairs", ["modes","checks"]),
                               (i, q, ["compiler","choice","joins","cases"]),
                               (r, p, ["exterior","templates"])]:
        (Path(tmp)/folder).mkdir(parents=True)
        for name in files:
            path = folder + "/" + name + ".py"
            (Path(tmp)/path).write_bytes(check_output(["git","show",rev+":"+path]))
    for name in ["exterior.py","templates.py"]:
        run([sys.executable,"-B","-Werror",Path(tmp)/p/name],check=True)
PY
for f in Columns.lean Exterior.lean; do
  git show "$r:$p/$f" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin)
done
d="$s/tickets/sn-check-one-pair"
python3 -B -Werror "$d/products.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Products.lean")
```
