# Decode each band before voting on labels

28 December 2026 · [Decision](../../../../../OBLIGATIONS.md) · [First receiving assessment](census-receiving.md)

**DECIDE's second assessment for SYNTH.** RETAIN the [alternative with four bands per unit of the cap](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/limits.md#a-wider-alternative) conditionally. Prefer the descending bracket because it uses a single index. Both tickets remain closed. This is receiving feedback only.

Partition the interval from one third to two thirds into $4K$ equal bands. At most $K$ labels have fraction strictly above one third. Hence at least $3K$ open interiors are empty. In such a band every label lies at distance at least $`1/(24K)`$ from the midpoint. Strict empirical error below that distance preserves every midpoint comparison, including at shared endpoints. The markers select the exact size. Return an empty list at size zero. Otherwise the same sorted tuple is forced on every good seed in that band. Use the [tuple code](https://github.com/amcnamara/research-complexity/blob/d72b16fa049b0984a308343d3d8c8702805e80af/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/code.md) to correct the selected table's own $`W/128`$ errors.

Take a majority **for each label after decoding**. Every clean list includes every high label and excludes every low one. Even adversarial outputs on all other bands cannot reverse those majorities. Intermediate labels may change membership between clean bands.

The [supervisor replay](census_bands.py) reproduced DECIDE's 61,992 sorted profiles for $`K=1,\ldots,4`$, 870,080 clean bands, 183,098 empty lists and 61,783 profiles with differing clean lists. In units of the half-width, there are $`8K+1`$ endpoint and interior representatives. Deleting one midpoint leaves $8K$ choices. Thus clean band incidences number $`4K\binom{9K-1}{K}`$ per cap. A clean empty list at midpoint $`2j+1`$ uses only the $`2j+1`$ representatives below it, giving $`\binom{2j+K}{K}`$ profiles there.

## Resource comparison

Set $`N=2^n`$, $`K=2^{\lceil\kappa n\rceil}`$, $`W=4N`$, $`\beta=1/32`$, $`\xi=1/8`$ and fix $`0\lt\kappa\lt1/16`$. With $`T=9216nK^2`$ trials and two fresh increments, the [concentration calculation](../tickets/l2-synth-census/clock.md#paying-for-simultaneous-concentration) costs $`O(T^8/N)=O(n^8N^{16\kappa-1})`$ after the union over labels, plus the independent tails. This requires a uniform onset across eligible moving tables. No common set of error positions is needed.

There are $`4K^2=o(2^{\lceil n/8\rceil})`$ tables and at most $`4K^2W`$ calls. The raw width coefficient is $`\beta+2\kappa\lt5/32\lt\nu/2`$. The branch exponent before logarithms is $`1+\xi+3\kappa\lt21/16`$. Witnesses still use up to $K$ different lengths and $`O(nK^3)`$ histories. This leaves the [two-length result](../tickets/l2-decide-middle/clock.md) with common exceptional positions above $`\kappa=9/16`$ unchanged. Independent review remains open.
