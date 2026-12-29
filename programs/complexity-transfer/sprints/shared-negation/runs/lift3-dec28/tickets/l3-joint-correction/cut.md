# A joint answer can require all the coefficients

**MERGE · reuse · candidate.** There is no universal $`S^{1+o(1)}2^{O(g)}`$ bound for the following one-center operation on full label-dependent records. Even at a **single fixed receiving name and a fixed receiving label**, one joint answer can require $`\Omega(sS)`$ binary gates. This permits all sharing between the $s$ requested scalars, and arbitrary preprocessing within each of the two centers. The proof uses only a true entrance pair for its lower bound. We also test a false count with a strict omission.

## Operation and quantifiers

Use [the image scan](https://github.com/amcnamara/research-complexity/blob/b2eabb6e61424f6eee2ce8777f3eda50d526f4cb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/scan.md#data-fixed-in-advance), [one joint scalar per sender](https://github.com/amcnamara/research-complexity/blob/f690b576f8e3757d4c98f9882d6422392de2029f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/reply.md#apply-it-to-one-receiving-row) and [a block refresh](https://github.com/amcnamara/research-complexity/blob/d842370f11f12cdda8be34b6606165ffbd541b06/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-common-laws/blocks.md#refresh-only-between-blocks) as the controls. The following specifies a two-scale interface to test, without assuming a complete two-scale induction.

For $n=2M=32P$ ordinary columns, $`s=n^{1/3+o(1)}`$ and $`S=s^2`$, use a common image $Z=CY$ of an enabled prefix vector $`Y\in W`$. Center $c$ has a coarse invertible mixing $`D_c`$ of bandwidth at most $8S$ in both directions. Its versions $j$ have fine mixings $`P_{cj}`$ with the corresponding bound $8s$. At rank $r$ the equations for base name $R$ and list $E$ are

```math
             (P_{cj} D_c (Z+Ez+R))_{[r]}=0 .                     \qquad (1)
```

Names include zero and **all** base units. Auxiliary bits $z$ have dimension $d$. The lists are independent fixed choices in base coordinates, equivalently transported to the center's coordinates. A label $`H_{cjl}`$ of length $q$ reads $z$ and the window $(r-8s,r+8s]$ of $`D_c Z`$. A version stores presence and both signs of each bit at **every** label, including the window, $z$ and that version's coded bit of every consecutive group of $S$ base positions. At refresh even an extra $s$ literal positions after the window are allowed. One center gets the positions of a tensor code for one fixed coarse symbol and all fine symbols. There are $`(S/s)n^{o(1)}`$ centers and $`s n^{o(1)}`$ versions each. [The realization](matrix.md) specifies the code and checks both scales of surplus.

At a true count and rank the tables are exact. At an active understated count require only subrecords of the true fibers, with exactness on good maps at true indices as in the scan. Only complete rows at good maps can be presumed to identify a genuine pair. For one such receiving row require the sending center to return its $s$ independent coded symbols of the **same $Y$** in a specified upcoming group. One can ask for all its symbols instead. At the true indices on good input maps with covering lists, require correct answers. Even the one signs alone suffice for the lower bound. At other active indices the desired implication is only soundness. The zero name, all lists, labels, individual characters and both signs are available.

Grant the receiving side the entire genuine correction through $r+8S$ in both signs, including $Z$ on that interval, the required sender labels at auxiliary zero, and fixed parameters. This grants the long translation for free when available. It does not grant any answer in the next group. Even arbitrary functions of the sending center's records and arbitrary functions of the receiving center's records and correction may be supplied for free **separately**. Wiring is fixed before the permission mask varies. Count binary gates wherever information from the two sides is combined, including any common preprocessing that does this. A shared gate is paid once. The analysis is for an exact routine required to work on all inputs meeting these assumptions. Typical random draws are a separate question.

## A fixed receiving row

Let $`a=\lfloor S/4\rfloor`$. The [single-matrix test](matrix.md#the-records-at-the-boundary) has two independently variable parameters

```math
             A\in\mathbb F_2^{s\times a},\qquad x\in\mathbb F_2^a.
```

Both are set solely by permission bits. All the following statements hold simultaneously.

1. All records of the sending center at the designated indices are functions of $A$ alone, including all names, auxiliary lists and labels. All records of the receiving center at these indices and the long correction are functions of $x$ alone.
2. At one fixed name and label the requested scalar vector, on $s$ specified fine positions, is $Ax$. Its joint sender labels can differ among versions. This is a genuine request for every $A,x$.
3. The whole code and rank conditions used for these requests are valid. Both signs of the final mark are possible with the same entrance tests. The instance belongs to [the exact middle class](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement).

This is a statement about the information present in the records. The circuit need not infer the two parameters. Even supplying each parameter in both signs on its own side leaves the same obstruction.

## Physical count

Give the circuit any Boolean function of $A$ alone and any Boolean function of $x$ alone at no cost. Classify an intermediate wire by its Boolean function on this family. Constants and functions of one side alone are pure. All other wires are mixed. Each mixed binary gate has **at most one** nonconstant pure array input, since two such inputs would make its output a function of $A$ alone. Unary gates cannot first combine the two sides.

Collect the array inputs of mixed gates in a fixed order, repeating them if necessary. This list determines all mixed outputs as functions of $x$. Indeed substitute the list and all pure functions of $x$ at the incident wires, then evaluate the mixed gates in order. Every required one flag depends on both sides. If two arrays had the same list, their replies would agree for all $x$. Taking $x$ to be each unit vector recovers every column, so the two arrays would agree. The list is injective and therefore has length at least

```math
                      sa=s\lfloor S/4\rfloor .                     \qquad (2)
```

This gives (2) distinct physical binary gates, even with arbitrary Boolean operations and unrestricted fan-out. The argument is the deterministic **one-way Index** count. [Cut.lean](Cut.lean) checks the array recovery and communication inequality after extracting the list. The extraction and realization are separate written arguments.

A slightly stronger input convention is possible. Give even the individual full physical coordinate flags of the sending image beyond the stored windows, before combining them across coordinates. In the witness each such wire is still pure in one of the two parameters. The count applies with free preprocessing on each pure side and **charged** combinations of different sides. Under the original coded convention the sender's entire collection is independent of $x$, so the sender alone can preprocess everything for free.

## Consequences and escapes

For growing $`g=o(\log n)`$ the requested bound would be $`n^{2/3+o(1)}`$ while (2) is $`n^{1+o(1)}`$. Even $`g=\lfloor c\log_2 n\rfloor`$ violates a proposed uniform bound $`S^{1+o(1)}2^{C g}`$ for fixed $C$ and sufficiently small fixed $`c\gt 0`$. For a larger width multiplier the width cost itself can absorb this comparison. A common projection followed by version-specific operations on $O(s)$ positions per answer cannot give the proposed bound universally. Even if all those local operations and all translation are included in **one** unrestricted circuit, their mixed binary gates together must satisfy (2).

This argument does not price an arbitrary final mask decision. It also gives no product of (2) with the number of receiving rows, centers or refreshes. A method that processes many requests together could share the mixed gates. A distributional trial might exclude these maps. A receiver that already possesses mixed data from an earlier uncharged stage needs a separate accounting of that stage. In particular the previous [marginal entrance obstruction](https://github.com/amcnamara/research-complexity/blob/64aa18a5274c98b0ebb67e3c53c43a0711f74849/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-block-images/stream.md) could be escaped locally by retaining full labels. Here the labels are retained throughout. The extra price comes from the independent output functions on a shared genuine request.
## Controls

[records.py](records.py) checks the reduced two-by-two graph on every array, request, old unit or zero name, two lists, both auxiliary values, both shears and both extra coefficients. It compares 16,384 pairs of records, sees 16 distinct unit-answer signatures, tests 128 strict holes and obtains 64 wrong replies if a fixed zero label is reused. It checks room at 15 integer sizes separately. These controls evaluate only the displayed coordinate identities. They do not replace the asymptotic rank, distance or circuit arguments.
