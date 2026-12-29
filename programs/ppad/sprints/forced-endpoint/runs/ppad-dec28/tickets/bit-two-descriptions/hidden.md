# A mandatory hidden endpoint and an optional correction

[Selection criterion](joint.md) · [Formal replay lemmas](Hidden.lean) · [Finite supports](hidden.py)

The following finite argument distinguishes a default certified on the actual input from one whose generator always has **some** output, even on auxiliary oracles. All oracle calls are Boolean. A transcript records the nondeterministic choices, queries and replies on one computation path. Preserving those replies preserves the path by induction on its steps, including negative answers and adaptive choices.

## A larger class of competing defaults

Write $`\mathcal R(O)`$ for the languages strongly reducible to the Boolean oracle $O$ by a robustly overproductive nondeterministic machine, in the sense of [Cai, Hemaspaandra and Wechsung, v1, Definition 2.1(4), pp. 4–5](https://arxiv.org/pdf/cs/9906033v1#page=5). A polynomially clocked machine $D$ can output zero, one or no decision on a path.

* For **every** oracle and input, at least one path decides.
* For the designated oracle $O$, all deciding paths agree on every input.

There is no requirement that the machine agree with itself on other oracles. Consider a competing representation of a decision $v$ by an exclusive default $d$ from $D$ and an arbitrary $`J\in\mathrm{NP}^O`$ with $`v=d\oplus J`$. Both machines may query every part of the same oracle.

Every $`U^O`$ bit from [a unanimous graph](joint.md#conventions) belongs to $`\mathcal R(O)`$. Run the constructor under its clock, check syntax and source validity by evaluation and return a constant if either fails. Otherwise guess a vertex, return its first bit for a nonzero degree-one vertex and abstain for any failed guess. A source-valid graph always provides some such vertex. Its existence uses parity of the degree sum and the known source. Verification uses at most four full proposal evaluations at the candidate and its two proposals. Thus

```math
 E_{\parallel}^O = U^O\triangle\mathrm{NP}^O
 \ \subseteq\ \mathcal R(O)\triangle\mathrm{NP}^O
 \ \subseteq\ S_1^O.
```

The first equality is the [earlier column argument](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/order.md#an-ordinary-equality), which accepts a mixed original graph and arbitrary postprocessing. The last inclusion follows by witnessing a deciding path of the desired value. Robustness of **existence** will be used only on specific auxiliary blanks.

## Removing an annotation from a finite comparison

Fix one block with all other data held fixed. A base instance has a nonempty set of eligible names $u$ verifiable from the base. Its target bit $v$ is independent of the annotation. In a legal extension exactly one Boolean cell $`X(u,l)`$ is one, for an eligible $u$ and an arbitrary index $l$ in a pool of size $`M_X`$. Call the version with every $X$ cell zero the blank. This is **not a legal extension**.

Suppose the same pair $`D,J`$ works on every legal extension. Assume there is a deciding path on the blank and each such path touches at most $a$ indices of $X$, counting an index even if the queried name is ineligible. If $`M_X\gt2a`$, the following hold.

1. All blank deciding paths agree. Given any two, choose any eligible $u$ and place its entry outside the union of the two inspected index sets. Both paths survive on the same legal extension and must agree there.
2. For their common bit $d$, the condition $`v\ne d`$ has a positive test on the base. Guess a deciding path of $D$ on the blank, an eligible $u$, and an index $l$ uninspected by that path. Verify them, then guess an accepting path of $J$ **with** the entry $`X(u,l)`$ present. The blank path survives, so a positive test forces a flip. Conversely, if the blank decision needs a flip, any one blank path and an eligible insertion avoiding it give a legal instance on which $J$ must accept.

This uses one default transcript, one name check and one positive transcript. Oracle answers in the local $X$ block are simulated by zero or comparison with the guessed pair. Other queries pass through unchanged. In polynomial sizes this is a single existential test. The argument is for one varying block with other strings fixed. It does not infer a uniform simulation from correctness on just a single fixed filling.

The uninspected-index condition matters. Suppose the target is zero and the blank default is zero. A generator that tests one specific $X$ cell can change its default to one if that cell is occupied. Using that same event as $J$ always gives zero. Guessing an arbitrary legal placement for $J$ now produces a spurious flip on the blank. Also the strict capacity inequality cannot in general be replaced by equality. With two indices and one eligible name, two blank paths can each output their own index if its cell is empty. On every singleton exactly one survives. A positive test reading the first cell can restore the constant zero target.

## Forcing a colour

Use a control graph with sole eligible endpoint $t$ of bit $v$. Take an independent second array $`Y(z,j)`$ with one pool of $`M_Y`$ indices per bit $z$. Permit $Y$ empty, with target $v$, or containing exactly one entry in either bank $z$, with target $z$. Always install exactly one $X$ entry for an eligible endpoint. Later we also allow marked graphs with mixed endpoints. The algorithm for the decision will have both descriptions below.

* In $`E_1`$ ask for any endpoint bit $b$ of the graph, test whether $`Y(1-b,j)`$ holds for some $j$ and flip $b$ if so. This ignores $X$. With an override in bank $z$ it outputs $z$ for **both** values of $b$.
* In $`S_1`$ guess the unique pair $`(u,l)`$ in $X$ and use the first bit of $u$ as the default. Test for an opposite $Y$ entry as above. Equivalently the independent flip predicate guesses both entries and checks their disagreement. This is a legal selection of the first graph's bit. Each default value has an unambiguous test and the flip is unambiguous, using canonical guesses of the two addresses.

Now take **any competing** $`D,J`$. For each control fix one deciding path of $D$ with both arrays blank. Call the output $d$. On that path let the number of distinct $X$ indices be at most $a$ and of $Y$ indices at most $s$. Count across all names and both banks respectively. Let $q$ bound the $Y$ indices read by an accepting path of $J$ with $X$ present and $Y$ absent.

If $`M_X\gt a`$ and $`M_Y\gt s+q`$, then $`d=v`$. Insert $`X(t,l)`$ at a fresh index for this path. It still gives $d$. If $`d\ne v`$ then $J$ has a positive path. Keep $X$ exactly as it is, even if the positive path read the new entry. Insert $`Y(d,j)`$ at an index unseen by either path. The output is still $`1-d`$ but the required answer is $d$, a contradiction. This proof uses no uniqueness of the deciding path and no correctness premise on the blank. In particular a certified selector that simply guesses the compulsory $X$ entry can abstain everywhere on the blank and avoids this argument.

## Opposite colours cannot replay together

Suppose two controls have opposite terminal bits. If there is any graph preserving their respective inspected rows on which a $Y$ mark is allowed, pick **one eligible endpoint of that graph**. This endpoint may differ from both earlier choices. Place an $X$ entry for it and one $Y$ mark away from the two blank paths, using

```math
 M_X\gt 2a,\qquad M_Y\gt\max(2s,s+q).
 \qquad (1)
```

Both deciding paths now replay on one legal input. The two colours forced above contradict exclusivity. This second use of the mark does not need the event verifier at all.

For example take the [earlier unmarked paths and unrestricted marked rows](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/marked.md#one-finite-block) and require the new annotation everywhere. If each blank trace inspects at most $r$ whole graph rows, opposite traces must disagree on a common row. Otherwise paste their prescriptions and fill the remaining rows, preserving the three fixed source fields. Some endpoint of the combined table exists. By [successive restriction](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/marked.md#from-conflicting-certificates-to-reads) the path colour has a decision tree of depth at most $`r^2`$. The [unread-tip adversary](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/marked.md#the-path-lower-bound-for-the-literal-first-bit) then gives $`r^2\ge2^{m-1}-2`$ on $m$-bit vertices. A raw Boolean query to a field costs at most one whole row for this argument. This example allows arbitrarily many ends and gives a square-root bound. The forcing and joint replay statements above only need the particular marked completions used, so they can also be applied on smaller domains.

## Checks

[Hidden.lean](Hidden.lean) proves `erase` for abstract traces, `force` for the two insertions and `tree` for the unrestricted product using [the pinned conflict lemma](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/Conflict.lean). The seed in `tree` is a choice of one eligible endpoint for each underlying table, the same choice for every possible override. Its existence, machine transcripts, replay premises, resource and adversary bounds are hand arguments. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

[hidden.py](hidden.py) checks two names and three indices with at most one index per trace. It finds 32 conflicting pairs, 100 legal profiles, 52 with the default forced at every cell and 18 on which dropping the avoidance check gives a wrong event. It also checks 972 pairs of insertions with 486 forced contradictions. Replay from the repository root using the [pinned environment](joint.md#scope-of-the-checks). The imported file is built in a temporary directory from its published bytes.

```sh
T=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-descriptions
python3 -B -Werror "$T/hidden.py"
set -eo pipefail
python3 - "$T" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import sys, subprocess, os
root = Path.cwd()
target = root / sys.argv[1] / 'Hidden.lean'
pinned = '2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/Conflict.lean'
pkgs = Path.home() / 'Workspace/math/.lake/packages'
lean = [Path.home() / '.elan/bin/lean','-j2','--trust=0','-DwarningAsError=true']
with TemporaryDirectory() as tmp:
    d = Path(tmp).resolve()
    (d/'Conflict.lean').write_bytes(subprocess.check_output(['git','show',pinned]))
    os.environ['LEAN_PATH'] = os.pathsep.join(map(str,[d,*pkgs.glob('*/.lake/build/lib/lean')]))
    subprocess.run([*lean,'--root='+str(d),'-o',d/'Conflict.olean',d/'Conflict.lean'],cwd='lean',check=True)
    subprocess.run([*lean,target],cwd='lean',check=True)
PY
```
