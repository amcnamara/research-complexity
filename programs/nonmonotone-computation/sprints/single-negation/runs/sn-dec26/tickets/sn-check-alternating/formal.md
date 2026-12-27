# Lean scope for the three extraction costs

[Projection.lean](Projection.lean) uses the two reviewed files [Interval.lean](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/Interval.lean) and [Outer.lean](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/Outer.lean) at `3b8ac43697bb651373fdc06509e7a8b0f3c77249`. It discharges the group and enumeration assumptions for the assigned comparisons. The price model and the two main circuit lemmas come from those pinned files.

## Interface

A word is a predicate on a finite type. A wire is a proposition depending on the input. In `Build`, a pool starts with raw input projections and input-independent constants. A single step adds the AND or OR of two available wires while retaining all previous wires. `Cost` asks for one specified wire in a final pool built in at most the budget. `Bank` asks for all output wires in **one** such pool. Thus the construction accounts for sharing. To interpret this in the question, order the gates of a positive DAG topologically for the forward direction. In the reverse direction store an input, constant or earlier gate computing each needed wire, and realize a step with one gate. Extensionally equal wires may use the same source. Arbitrary constant propositions denote fixed Boolean values in this nonuniform interpretation.

`System` uses the short-proof hypotheses on the label list `List.finRange m`. The lemmas `allLabels` and `distinctLabels` check coverage and the absence of repetitions. Equal functions at different output indices still have different indices. The field `rightImage` denotes $`X\mapsto Q(\bar X)`$ as a mathematical function. The circuit never needs to construct it. The only paid inputs to the Lean result are separate caps $c$ on $P$, $U$ and $V$, each implied by the joint cap. The field `spec` requires disjointness, global short intersection and the two coverages. Supplying these data is an assumption of the result.

## Conclusions

* `tripleBound` instantiates `Alternating.alternating` on the full three-word cube, deriving the two endpoint values from monotonicity and nonconstancy of $f$. Its conclusion is a positive decision at cost at most $`2c+2^d`$.
* `gridBound` starts with $`r^2`$ blocks indexed by pairs from `Fin r`, for any $`r\ge2`$. It specializes the first two rows by `rows`, checks the resulting function in `gridRows`, and transfers both the proof system and the costed bank by `pull`. It obtains the same bound.
* `outerBound` starts with arbitrary $k$ and monotone $G$ on `Fin k`. The hypotheses exclude AND and OR on arbitrary subsets, including empty subsets. `choosePoint` finds a minimal true set $T$, a member $i$ with false singleton and a true word omitting $i$. In detail, if every true word contained a true singleton then those singletons would give an OR. Minimize a true word containing none, using `minimize` on the list of all outer words. If every true word contained the resulting $T$ then $G$ would be its conjunction. This yields the required omission. `groupRaw` and `pull` check that the identifications cost no gates. The proof verifies the three section identities and supplies an enumeration of all $`2^n`$ words to `Alternating.grouped`. The resulting cost is at most $`\max\{c+2^d,(2n+1)(2c+1)\}`$.

The printed dependencies of `distinctLabels` are `propext` and `Quot.sound`. Those of `tripleBound`, `gridBound`, `choosePoint` and `outerBound` also include `Classical.choice`. These are Lean proofs in the stated model. The correspondence with physical DAGs above, including the implication from joint cost to separate caps, is by hand. The [independent selection argument](derivation.md#checked-finite-selection-lemma) uses its own proof and is unnecessary for compiling this file.

## Reproduce

Run from the checkout root with the pinned Lean toolchain. Only the two named parent sources are imported. The temporary directory contains the sources and freshly built objects.

```sh
set -eo pipefail
r=3b8ac43697bb651373fdc06509e7a8b0f3c77249
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
d=$s/tickets/sn-check-alternating
p=$s/tickets/sn-alternating-copies
export PATH="$HOME/.elan/bin:$PATH"
python3 -B - "$r" "$p" "$d" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys
rev, parent, ticket = sys.argv[1:]
with TemporaryDirectory() as temp:
    build = Path(temp).resolve()
    for name in ("Interval","Outer","Projection"):
        src = build / (name + ".lean")
        if name == "Projection":
            src.write_bytes((Path(ticket) / src.name).read_bytes())
        else:
            src.write_bytes(subprocess.check_output(["git","show",f"{rev}:{parent}/{src.name}"]))
        cmd = ["lean","--trust=0","-DwarningAsError=true","-j","2",
               "--root="+str(build),"-o",str(src.with_suffix(".olean")),str(src)]
        result = subprocess.run(cmd, cwd="lean", env=dict(os.environ, LEAN_PATH=str(build)),
                                text=True, stdout=subprocess.PIPE)
        print(result.stdout, end="")
        result.check_returncode()
        if "sorryAx" in result.stdout:
            raise ValueError("incomplete Lean proof")
PY
```
