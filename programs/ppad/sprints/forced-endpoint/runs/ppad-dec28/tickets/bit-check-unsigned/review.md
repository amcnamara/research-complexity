# Independent check of unsigned choice from agreement on triples

**Confirmed under the stated premise.** This review concerns the [pinned argument](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/evidence.md) of `bit-unsigned-choice` at `390219167ba0be009429305fcb5c067df08b8cef`, for the promise obligation only.

## Scope and verdicts

Fix a Boolean oracle $O$ throughout, or work without oracle gates. Let $W$ be the accepted words of one fully printed circuit of arity $m$. Assume a single deterministic polynomial time bit test on all such descriptions and proposed members. On every triple it picks one genuine word, with the same pick for every description of that triple at that width. This includes circuits containing compiled executions of the test. Answers at all other sizes may depend arbitrarily on syntax and probe. The argument needs no answer guarantee at nonmembers. All clocks include input bits, wire references and oracle traffic.

| Claim | Verdict | Scope |
|---|---|---|
| Unsigned choice | Confirmed | On each description with one, two or three members, precisely one member passes. Nonmembers always fail. |
| Direct calls for $`m\ge1`$ | Confirmed | At most $`12m(16m^2+18m^3)`$ per proposed word, including failures. Nested work fits one polynomial time bound. |
| Supplied positive unary $K$ | Confirmed | One algorithm works at every size from one through $K$ in time polynomial in the whole input length. |
| Shared oracle | Confirmed implication | For every fixed $O$ satisfying the premise, $`\mathrm{FewP}^{O}=\mathrm{UP}^{O}`$. |
| Ordinary computation | Confirmed implication | The oracle-free premise implies $`\mathrm{FewP}=\mathrm{UP}`$. |

**External premises.** The only complexity hypothesis is the existence of the assumed test with a polynomial clock in each model. No premise about a different oracle, oblivious access, nonuniform advice or class equality is needed. Neither existence of the original test nor an unconditional class equality follows. The conclusion tests a proposed word. It need not supply an initial word, agree across equivalent input descriptions, retain an old winner or implement graph routing.

**Independence.** Prior work in this session included choice, small ambiguity, agreement and circuit costs. The public review record contains the full exposure and adverse test frozen before opening this parent. I allowed conflicting choices between overlapping triples, completely uninformative replies at other sizes, incorrect prefixes, repeated discoveries and distinct histories with equal outputs. I checked the argument by reducing the possible replies to independent Boolean variables, parsing raw payloads and proving the switch and isolation statements separately in Lean.

## Where agreement enters

Fix distinct genuine words $x,y$ at positive width. From $x$ exclude $x$ and intersect the input predicate with a coordinate and value. With at most three words, one of the $2m$ trials isolates $y$ by separating it from the remaining third word, or by matching any bit if there is no third word. Independently isolate $x$ from $y$. A proof may fix these two trials without identifying them to the observers. Write $G$ for the target test on one side.

At fixed proper prefix lengths $j,k$ of $x,y$, respectively, the [seven spellings](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/choice.md) have width $2m+3$. Tags distinguish $`P,X,Q,R,Y,H_1,H_2`$ even with all-zero fields. The two joint fillers contain both full words. Complete each nonempty subset $S$ of at most three ordinary names with the first $`3-\lvert S\rvert`$ fillers. Denote the resulting triple by $C(S)$. The same $S$ always uses the same fillers regardless of generation order. Distinct ordinary subsets have distinct completions. An explicit disjunction of three equalities supplies a reference description for each triple in the proof. No observer needs to print this reference.

Compare $C(S)$ with $`C(S\cap V)`$ at $`u\in S\cap V`$ for a view $V$. A circuit includes the fixed visible words in $`S\cap V`$. For a hidden word it checks its entire spelling, recovers a target and uses the target bit at position $i$ to test the tag against the first or second pattern. Suppose all certified hidden words give the true target $z$, and all required hidden spellings are certified. Then on **every** auxiliary input the circuit is extensionally the first triple if $`z_i=0`$ and the second otherwise. This includes fillers common to the two patterns. The probe is always present.

Consequently for two fixed reference bits $a,b$ the observations are $a$ on zero positions of $z$ and $b$ on one positions. If they differ, the resulting word or its complement passes $G$, including on constant words. A miss forces $a=b$. [Switch.lean](Switch.lean) proves both the set identity and this inference using agreement only on members of triples. Its switch hypotheses are semantic conditions on the printed codes. They are verified below. Arbitrary replies on unrelated queries could add verified discoveries but cannot justify any preservation equation.

A control illustrates the role of agreement. With code-specific winners one could mark the probe in dead gates and always designate a different member on each marked triple. All probes could then read zero. At width two neither $01$ nor $10$ is constant, so trying both polarities alone would miss both. This is a test of the inference, with no assertion of an efficient primitive or an oracle separation.

## Testing simultaneous failure

Suppose both outer trials miss. On the correct prefixes of $y$ let $L(k)$ indicate success of the supplied-prefix pass at $x$. Use $D(j)$ at $y$ for the prefixes of $x$. A success always passes $G$, so for our singleton masks it returns the target. Each pass loops over all proper lengths on the observer's own side. Thus these are one-variable predicates. At zero they fail by the initial empty-prefix runs. At $m$ they succeed by direct membership. Take the predecessor of the first success on each side. This gives $j,k$ without requiring monotonicity or that either observer can find those indices.

* At $x$ with the true prefix of length $k$, the view is $PXQR$. The hidden $Y$ and both fillers contain the full target. Checking the second field by $G$, the prefix, the tag and the remaining fields certifies exactly the required spellings. At $y$ the view is $PQRY$ and the hidden $X$ and fillers have the full target in the first field.
* Without a supplied prefix, $x$ sees $PX$. The extra hidden names $Q,R$ give an alleged prefix of length $k$. Require zero padding. Try **both** one-bit extensions by the same deterministic supplied-prefix procedure, and recheck the returned word by $G$, the extended prefix and the complete spelling. An incorrect extension cannot pass these checks even if an arbitrary intermediate reply suggests the real target. The true extension succeeds by $L(k+1)$. Repeating this argument at $y$ with $D(j+1)$ certifies $P,R$ for the view $QY$. Direct checks still cover the other hidden names.

This verifies soundness and completeness at the chosen pair of lengths, including the case of a full-length extension. Calls in a compiled pass use the same input, code construction, order and oracle as the standalone pass. False prefixes can give arbitrary replies. The proof only uses the success on a true extension and the final rechecks. Thus the four misses impose all four [preservation conditions](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/views.md) on one table at these lengths.

### Independent enumeration of the equalities

For an ordinary name $u$ let $B(u)$ be the intersection of the views containing it. Under preservation the bit for $u$ on $C(S)$ depends only on the key $`(u,S\cap B(u))`$. Indeed, intersect successively with all those views. Every intermediate row still contains $u$. Conversely a key is unchanged by any required intersection. This characterizes **all** simultaneous equalities, without imposing a total order or independence between winners.

| Name $u$ | $B(u)$ | Number of keys |
|---|---|---|
| $P$ | $P$ | 1 |
| $Q$ | $Q$ | 1 |
| $X$ | $PX$ | 2 |
| $Y$ | $QY$ | 2 |
| $R$ | $PQR$ | 4 |

Each ordinary triple must have bit sum one. Each shorter row needs sum at most one, since a filler can take the remaining pick. [audit.py](audit.py) enumerates $`2^{10}=1024`$ assignments to these keys. None passes. Omitting either two-name view leaves 85 viable ordinary-bit assignments, and omitting either four-name view leaves nine. These counts allow arbitrary filler choices and count each ordinary-bit table once. They concern this particular system of comparisons.

The contradiction also follows directly from the pinned eight rows. With $p,q$ the constant bits for $P,Q$, the triples $PXQ,PXY,PXR$ force the last bits to agree. The row $PRY$ then gives $p+2q=1$ since $R$ has the same key for $PXR$ and $PRY$, and $Y$ has the same key for $PXY$ and $PRY$. Transposition gives $q+2p=1$. No bits satisfy both equations. Hence every distinct pair has a verified discovery in at least one direction.

## From discoveries to a single winner

Fix the original printed description. For each observer run both roles and all masks in fixed order, keeping at most one checked target per trial. A trial used to prove pair coverage has just one legal target, so taking the first success is harmless. Even for nonisolating trials, use only the observer, description and fixed public parameters to decide the outgoing edges. In particular these decisions cannot depend on the starting proposal or traversal history.

Reject malformed encodings and nonmembers first. At $m=0$ membership already suffices. Otherwise explore once per distinct reached word, including the proposal. Abort with zero as soon as a new word would exceed the cap. On a promised set this cannot occur. Write $R(a)$ for the set reachable from $a$, including $a$. The test checks that every reached word can return and that $a$ is least in $R(a)$. All edges needed for the return check start inside the explored set.

For an independent argument, choose an inclusion-minimal reachable set $M$. Every word in $M$ has reachable set $M$ since it reaches only a subset and minimality forbids a proper subset. Every outside word points into $M$ by pair coverage and closure, and no word there can return to it. Thus precisely the least word of $M$ passes. This covers cycles, singleton sets and extra verified edges. The empty set gives no positive bit. On larger sets there is still a clock and no false member, with no promised total.

## Resource audit

For a fixed visible probe, choose one or two additional ordinary names, at least one hidden. From four other names there are $`4+\binom{4}{2}`$ choices before excluding all-visible ones. The four-name view excludes six per probe and the two-name view excludes one. Thus the counts are $`4(10-6)=16`$ and $`2(10-1)=18`$. A comparison costs $m$ direct primitive calls and at most two checks by $G$. One supplied prefix uses at most $m$ lengths, or a single full-word check. One role and mask uses this initial pass and at most $`m^2`$ pairs of lengths.

| Charge per proposed word, $`m\ge1`$ | Upper bound at cap three |
|---|---|
| Observers times roles times masks | $`3\cdot2\cdot2m=12m`$ |
| Direct calls to the primitive | $`12m(16m^2+18m^3)`$ |
| Direct membership checks including initial and optional endpoint rechecks | $`1+12m(32m+2+36m^2)`$ |

These bounds hold even on a losing proposal, a dense input or a run of failed trials. There are no calibration calls. One evaluation of an outer predicate can execute both extension passes, at most $`32m^2`$ inner calls and $64m+2$ membership checks in those passes. Share the extension computations across the two partial tags. Three additional checks cover the full target field and both returned words. This per-evaluation bound gives no bound on how often a primitive inspects or evaluates a predicate.

For the [printed cost](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/cost.md), let $L$ cover the original description and public data, and choose a fixed nondecreasing polynomial $T$ dominating both input length and the test's running time on every valid description with this oracle. With $A=L+m+2$ the following bounds suffice for a sufficiently large encoding constant $C$.

```math
\begin{aligned}
 B_0 &= C A^3,\\[0pt]
 U &= C(m+1)^2(B_0^2+T(B_0)),\\[0pt]
 B_1 &= C(A+U+2)^6 .
\end{aligned}
```

* The inner code copies the original predicate, a mask, comparisons and tag checks. $`B_0`$ covers explicit references, headers, fields and the proposed word. Quadratic time in this bound suffices for scans, renumbering, copies, evaluation of $G$ and writes. $U$ covers a full supplied-prefix computation including decoding and failures.
* The outer predicate uses two such computations with prefixes read from its **input**. Unroll a deterministic $s$-step computation, with $`s=O(A+U)`$, into configuration layers with $O(s+1)$ cells per tape. The computed description of an inner circuit is ordinary tape data to the simulated primitive. At a variable-length oracle call, wire one gate for every possible length through $s$, including zero, and select by the actual length. All gates use the same total Boolean oracle. Their unused answers cannot change a selected answer. Even with scans for each position and length, $`O((s+1)^4)`$ references suffice over the layers. Indexed wires and the candidate fit $`B_1`$, with quadratic printing time in this bound.
* There is one level of embedded passes. Only the supplied-prefix procedure is embedded, and its inner predicates use $G$ directly. Each primitive invocation is priced on its actual expanded description, including any repeated evaluation, internal execution and every oracle write. The resulting bound at cap three is $`O((m+1)^4(B_1^2+T(B_1)))`$. No oracle-call count is inferred from the direct-call bound.

## Supplied bound and path classes

For [the unary extension](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/bounded.md), set $D=4mK$ for positive $m,K$ and try every modulus from one through $D$ with every residue. Interpret words of width $m$ as integers, preserving leading zeroes when decoding. For any target $y$ in the nonempty set $W$ of size at most $K$, put

```math
 b=\prod_{u\in W\setminus\{y\}}\lvert y-u\rvert .
```

We have $`1\le b\le(2^m)^{\lvert W\rvert-1}\lt 2^{mK}`$, including the empty product. If every modulus collides at $y$, every one divides $b$. Let $n=2mK$. For each prime, the largest power needed in $`\binom{2n}{n}`$ is at most $2n=D$. Indeed, each successive prime power contributes zero or one in the factorial valuation difference, with no contribution past $2n$. Therefore the coefficient divides $b$. The coefficient at $n=0$ is one and the ratio from $n$ to $n+1$ is $`2(2n+1)/(n+1)\ge2`$. Hence $`b\ge 2^n`$, a contradiction. The residue of $y$ for a noncolliding modulus singles it out. Removing the observer still preserves this distinct target. [Isolation.lean](Isolation.lean) verifies this statement for arbitrary finite sets of width-bounded integers, using Mathlib's prime-power bound and the central binomial recurrence.

There are $`D(D+1)/2`$ masks. Update a running remainder by doubling, adding a bit and conditionally subtracting the modulus once. This costs $`O(m\log(D+2))`$ gates and references per mask, and even after including reference lengths fits the inner bound with $A=L+m+K+2$. There are at most $K$ observers. This gives both bounds below.

```math
\begin{aligned}
 \text{direct calls} &\le KD(D+1)(16m^2+18m^3),\\[0pt]
 \text{total time} &\in O((K+D+m+1)^9(B_1^2+T(B_1))).
\end{aligned}
```

The role and mask count has degree three in $K,D,m$ and the per-trial direct call count has degree three. A list of at most $K$ distinct words and a Boolean adjacency matrix suffice. Scans for duplicates and updates fit the remaining factors, and transitive closure costs cubic time in $K$ with indexed access or polynomial scans within this bound. All these loops are capped on arbitrary inputs. Unary $K$ pays for them. There is no such estimate here in the bit length of binary $K$.

**Path encoding.** Fix one polynomial time nondeterministic machine with a known polynomial bound on accepting paths, raised to at least one. Supply that bound in unary. Print a predicate on one fixed-width history with a constant-width transition index per clock tick. Index distinct transitions even when they lead to the same configuration. Reject out-of-range choices, require the unique zero padding on deterministic and post-halt steps, and accept only a valid accepting run. Forward simulation, including the same oracle, is deterministic from these bits and has a polynomial circuit by the previous accounting. Every accepting path gives exactly one code, and every accepted code reconstructs that path. Different lengths and coincident outputs create no multiplicity error.

Guess each bit once by binary branching and run the deterministic test at that word. A no-instance has zero accepting branches. A yes-instance has exactly one. This proves the inclusion in $`\mathrm{UP}^{O}`$ for a machine in $`\mathrm{FewP}^{O}`$, with the reverse inclusion by a bound of one. Omitting oracle operations throughout gives the ordinary implication under its own premise. The polynomial ambiguity bound belongs to the fixed machine, so the simulation needs no estimate of the actual number of paths on a given instance.

## Related work and limits

The comparison is for attribution only. The proof above uses no refinement or separation theorem.

* Hemaspaandra, Ogihara and Wechsung study [finite cardinality types of distinct nondeterministic outputs](https://www.sciencedirect.com/science/article/pii/S002200000191815X). Their sufficient condition as reproduced in [Faliszewski and Hemaspaandra, Theorem 2.16](https://arxiv.org/pdf/cs/0606009#page=12) needs strictly increasing positive output counts. One output at each of several input counts cannot meet that condition. The present setting assumes a deterministic agreement test on proposed members across codes.
* [Grochow, before Open Question 3.7](https://arxiv.org/pdf/2301.07123#page=8), obtains a transversal in $`\mathrm{DP}`$ for honestly nonempty disjoint polynomial time collections. Here a deterministic proposal test checks a minimum inside a bounded reachable set under the extra agreement hypothesis.
* [Beigel's oracle hierarchy](https://www.cis.temple.edu/~beigel/papers/ukp-structures.html) separates the two ambiguity classes in a relativized world. The verified implication excludes the premise in such a world. [Linked Fates, Theorem 3.8 and Corollary 3.9](https://arxiv.org/pdf/2606.20399#page=8), compare equalities with $`\mathrm P`$ across ambiguity bounds. The path argument here assumes no such equality.

I searched the program records for unsigned triple choice and the cumulative and DOI collections for unambiguous refinement and polynomial cardinality. The program matches included this parent and the earlier signed comparison. The local graph and DOI vectors had staleness warnings. The academic search used S2AG CS v2 of 2026-11-10, citing years from 2020 and abstracts from 2018, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv from 2026-07. I checked both citation directions for the [refinement article](https://doi.org/10.1006/jcss.2001.1815), the [survey](https://doi.org/10.1016/j.cosrev.2008.02.001), [choice article](https://doi.org/10.1007/s00224-023-10118-y), [path proceedings](https://doi.org/10.1109/SCT.1989.41827), the linked survey and choice preprints and both identifiers of [Linked Fates](https://doi.org/10.48550/arXiv.2606.20399). Some older reference lists were empty. I checked the sufficient criterion in the survey and the separation in the author's abstract. Editions and later citations remain incompletely reconciled. **Priority remains open.**

## Verification and replay

Run from the checkout root with Lean 4.19.0 and the prebuilt Mathlib revision checked below. The script extracts only the assigned proof modules and tests from the pin. All twelve recorded source digests were checked separately.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-unsigned
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice
pin=390219167ba0be009429305fcb5c067df08b8cef
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
unset PYTHONOPTIMIZE
check_lean_file --version
python3 -B - "$pin" "$parent" <<'PY'
from pathlib import Path
import os, subprocess, sys, tempfile
_, pin, parent = sys.argv
tool = Path("lean/lean-toolchain").read_text().strip()
def check(*args):
    subprocess.run([Path.home()/".elan/bin/lean", "+"+tool, "-j", "2",
                    "--trust=0", "-DwarningAsError=true", *args], check=True)
with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    for file in ["Views.lean", "Pair.lean", "Terminal.lean", "check.py"]:
        data = subprocess.check_output(["git", "show", f"{pin}:{parent}/{file}"])
        (tmp/file).write_bytes(data)
    os.environ["LEAN_PATH"] = folder + os.pathsep + os.environ["LEAN_PATH"]
    check("--root="+folder, "-o", tmp/"Views.olean", tmp/"Views.lean")
    check(tmp/"Pair.lean")
    check(tmp/"Terminal.lean")
    subprocess.run([sys.executable, "-B", "-Werror", tmp/"check.py"], check=True)
PY
check_lean_file "$here/Switch.lean"
check_lean_file "$here/Isolation.lean"
python3 -B -Werror "$here/audit.py"
```

* The pinned proofs checked the contradiction, stream decoding, transition and prefix reasoning and terminal rule. My two additional Lean files check the semantic switch implication and the isolation lemma for arbitrary finite sets. All reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. Construction of the switches from fields and calls, execution costs, exploration implementation and path reduction remain hand arguments.
* The pinned simulation reproduced 760 graphs, 232 set and table cases, 430 pair checks, 3,247 repeated triples with distinct codes, 2,558 disagreeing off-size blocks and 9,216 isolated targets. In its boundary case both supplied passes failed at every shorter prefix, then both outer passes succeeded.
* The independent audit checked the key assignments above and 109,480 coordinate predicates through width three for all ordered distinct targets and proper lengths. It parses both fields and all eight possible tags at a successful extension. On incorrect extensions it permits failure and every possible claimed word before rechecking. It also checks all 4,166 loopless directed graphs on zero through four labelled vertices at caps three and four with repeated edges and two traversal orders. A three-path example has exactly three valid encodings and 24 if padding is ignored. These are finite checks of the proof conditions. No finite experiment substitutes for the uniform argument.

**Next decision.** Retain the implication under the full printed-circuit premise. A separate review would be needed for a transformation required to preserve the original triple winner. The pair argument tolerates extra edges from unrestricted replies and gives no such guarantee.
