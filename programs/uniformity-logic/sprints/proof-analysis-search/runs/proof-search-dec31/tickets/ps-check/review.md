# Unit clauses and final source lists

**Confirmed.** This review of `ps-transfer` covers only section C, lines 37–43 of
`programs/uniformity-logic/sprints/proof-analysis-search/TRANSFER.md` at
`1c425a91aa4f12e37289ac0b0c274f1499eefa34`.
I froze the collision test before seeing the proof, with only the statement,
workflow instructions and general familiarity with finite counting.

## Can varying the unset positions create a collision?

Fix $`n\ge 1`$ and label each input by the unique word $x$ prescribed by
its unit clauses. All $`2^n`$ Boolean words occur. For each word choose
a successful final list produced for that input and a consistent entry.
Record the list index, the position of the entry, and the bits of $x$ at
its unset coordinates in increasing order.

The first two indices recover a particular partial assignment in source
coordinates. They determine both the positions and the number $k$ of
missing bits. Filling those positions from the record recovers $x$,
since every assigned bit agrees with its unit clause. Thus distinct
words have distinct records even if the choices depend on the input
and several entries work.

For each index pair there are $`2^k\le 2^r`$ possible suffixes. Counting
records gives

```math
2^n \le 2^h n^b 2^r, \qquad h+b\log_2 n+r\ge n.
```

The second inequality follows by taking base-two logarithms. The count
uses cardinalities directly, so no rounding of index lengths is needed.

## Small check and scope

For $n=2$ and $r=1$, the entries `0*` and `*0` together cover only
`00`, `01` and `10`. The entries `0*` and `1*` cover all four words,
attaining equality with $h=0$ and $b=1$. Run `python3 check.py`
in this directory to test decoding for all 36 unordered pairs with
repetition, including complete entries. Among pairs with exactly one
unset bit per entry, four duplicate pairs cover two words each, four
crossing pairs cover three each and two parallel pairs cover four each.

Section C counts lists **after** all source-dependent decoding and
relabeling. Counting templates earlier would break the reconstruction
step. For example, a single instruction to copy the unit polarities
produces $`2^n`$ different singleton lists. Applying the bound to any
particular analyzer still requires a bound on its actual final lists.
This is a direct proof with a finite check. It makes no claim about
running time, other sections, later work, formal verification or priority.
