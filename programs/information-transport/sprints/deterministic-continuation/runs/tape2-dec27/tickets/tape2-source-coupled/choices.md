# Where the choices disappear

Use [the four readers](readers.md), with the following spacing and recording details. The controls distinguish three tests on one planted reference.

| Test | Genuine NOs within $33Z$ |
|---|---|
| Common input and simultaneous replay through marker **arrival** | At least $`2^{16Z}-2^{8Z}`$ for every reference |
| Replay through the movement stop, one reader at a time | At least $`2^{16Z}-2^{8Z}`$ per reader, simultaneously off mass $`2^{-\Omega_\mu(D)}`$ |
| Common input and simultaneous replay through that stop | None, even with the weaker tests in [the obstruction](readers.md#quantifiers-and-costs) |

All statements use sufficiently large even $n$. Take arbitrary fixed positive budget coefficients in the last two rows. The first two rows use separate planted donors for whole work tiles. The through-read row makes no claim on the cost of the later decision.

## Layout and replay convention

Use zones whose lengths are multiples of $D$. Put their near arrays, lists and local work inside the middle half of a common aligned tile of width $D$ per zone. Keep every other input-taking location outside these tiles at least $2D$ away from each near array, allowing extra padding per zone and group. This costs $O(D)$ per zone or group, already covered by [the motion estimates](readers.md#total-steps-from-the-cut). Lay out the groups used by a reader from left to right. During the read, finish one checked group and its following windows before entering a new near array. On transfers to the sequential copies, pass into each new copy region from the left in a designated state. No future copy region is used for earlier data. Use ordinary storage for the part of a message group from its last window through the next aligned input block of $U$ letters. Then put remaining consecutive $U$-letter blocks each in the interior of one aligned work tile of width $D$, with one forward pass. Their total space and travel are $O_\mu(B)$.

Use the [full observation scheme](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/conditional.md#observations). Count visits in order, splitting at marker arrival and at the stop. Include entrance and exit states, sides and exposed input symbols, start and end positions for internal endpoints, input intervals for visits with advances, phase flags and all terminal flags, including any landing. For this argument one can even include the input cursor on every visit including holds, and the move count of each visit. On any fixed grid the cut configuration and cut head are common, and the cut is before the first suffix inspection. Charge crossings to the departing tile.

If a tile's donor has these same records on that tile, use its successive visits in the reference interleaving. At each visit the tile contents agree with what its own preceding visits left there. The state and location agree on entry. Every advancing visit gets the specified interval, and any further exposed letter is fixed at exit. A visit consisting only of holds sees the recorded entry symbol. Writes are at departure, so the next entry state, letter and side suffice without reading the previous tile again. The marker is permanent. This proves replay by induction through the finite observations. In particular a true halt retains its verdict. Stationary work is allowed to use a different number of steps. In the read controls, paths have actually been padded to make schedules agree. No compatibility with a single seed across tiles is required.

## All four through the read

Use the final group. Its left and right checkers compute all the checks but send none until after the marker. The even readers use only $o(T)$ initial positions of the group for their windows and first partial block. All full copy blocks late in the group are the same on both even readers, since they are aligned to the original input. Use a traversal $t$ strictly in the last quarter, avoiding the last traversal. All its rows are therefore copied as part of full blocks in the even readers, for large lengths.

Take one interior row per $U$-letter block in that traversal. These rows lie on distinct left sites and distinct right sites by the matching at $t$. The number available is at least $`KLH/U-2=L-2`$, which exceeds $`\lceil32Z/H\rceil`$ eventually since $`\log_2 L=12q-O(m)`$. For a chosen row keep the two checking tiles and the two copy tiles. Their only advances during the read are respectively at most $K$ rows each and one block each. All sets consist of complete chunks. Their union has at most $`4U/Q`$ chunks.

A position of the chosen row is usable if its seed coordinate is unique in that union, and is absent from all symbols held at entry and exit ports of the four tiles through the read. Each chunk loses at most $`4dQ/A`$ positions by the root bound. There are $O(K+1)$ held symbols to exclude over the four tiles. Indeed each checking site has a bounded number of passes per traversal including on skips and returns, with all local data work inside the tile. The copy blocks have one pass. Since $`K/H=1/(As^2)=o(1)`$, at least $H/2$ positions are usable, and their coordinates are distinct.

Assign arbitrary bits there. For each tile of this row take a planted seed with exactly the required flips of these usable coordinates. Then the new input to that tile differs only as desired. In the two checkers this affects stored symbols and accumulators inside a near array but cannot alter any read boundary event. The schedule starts each new group in a prescribed state, earlier windows always end at their fixed cursors, and all passes clear data before exits. In the even readers the late copy starts in a fixed state and retains no raw letter across block boundaries. Possible changes elsewhere in a donor run do not affect these tiles. Held letters are explicitly protected, including on the skips and on entering from another zone. The marker landing is preserved.

Take $`\lceil32Z/H\rceil`$ rows. No two of their designated tiles coincide in any one reader. Use these independent choices, keeping every other tile at reference. This gives the same modified word on all four executions. Even if the same seed coordinate is used on two different selected rows, its two occurrences are in different tiles for each reader and the donors are separate. There are at least $`2^{16Z}`$ distinct words differing in at most $`32Z+H\le33Z`$ positions. Subtract the YES catalogue. This proves the first control and shows that the added marker test really changes compatibility on this example.

## Each reader through the movement stop

Now let each reader have its own shift of the $D$ grid. There are at least $D/4$ possible shifts still keeping every near array intact in its own tile and away from all other advances except the near portions of that site's windows. Average over them on the reference execution. A unit move crosses a grid boundary for at most one shift, so some shift has at most $`4P_i/D=O_i(B/Q)`$ observed crossings. Select the first qualifying shift in a fixed order. Splitting at the marker and including endpoints adds only a constant to the total visits. We account for **all** post-marker work through the stop even if the fallback has begun.

There are $`\Theta_\mu(B/D)`$ checking sites. Every left site takes $K$ data rows. On the right the average number of incident rows is $`KL/L'=(1-o(1))K`$ and the maximum is $K$, so all but a vanishing fraction have at least $`9K/10`$ rows. Also all but a vanishing fraction of sites have at most $`Q^{3/2}`$ visits, since $`(B/Q)/Q^{3/2}=o(B/D)`$. Call sites satisfying both conditions good for this count. It is immaterial how the work after the marker is distributed.

For each of their tiles use a description including the reader, shift, identity, complete observation record and every consumed nondatum letter on this tile, in particular every near portion of a following window. These last letters number at most $`M_0R_0=o(D)`$. Fields take $O_i(n)$ bits per visit because locations are relative to the cut head, input positions are bounded by $N$, and move totals are at most $`P_i`$. The terminal flags prevent confusing a halt with a movement stop. All counts and widths are decodable before their lists. Thus the complete description length is

```math
O_i(n(1+Q^{3/2}))+o(D)=o(U).
```

Fix a description. Its data positions are specified. They use at least

```math
9U/10-d(U/Q)^2/2\ \ge\ 4U/5
```

distinct seed bits. A fixed data pattern there has probability at most $`2^{-4U/5}`$ under the **original** law. If fewer than $`2^{U/2}`$ patterns occur with this description, occurrence has probability at most $`2^{-3U/10}`$. Sum over the $`2^{o(U)}`$ possible descriptions and the four readers. This argument does not condition the seed on a selected shift or favorable computation. Outside mass $`2^{-\Omega_\mu(D)}`$ every good tile of every reader supports at least $`2^{U/2}`$ local data patterns with exactly the same records and the same consumed side letters. This is a statement about most data tiles, without requiring alternatives on empty, terminal or unusually heavily visited tiles.

For **one** reader at a time take any $`\lceil32Z/U\rceil`$ good tiles. This many exist eventually. Vary the data patterns there independently, with each supplied by a planted donor realizing the description. The affected positions are disjoint. Held letters are preserved by the ports. All nondata inputs are fixed. The same replay argument gives $`2^{16Z}`$ or more distinct continuations within $`32Z+U\le33Z`$ positions, preserving that reader's observation. A true halt below the threshold on the reference would make them all YES by exactness, contradicting the catalogue. The reference and every one of these continuations therefore incur at least $`P_i`$ actual moves from the cut. At least $`2^{16Z}-2^{8Z}`$ of the continuations are genuine NOs. The high-probability event is common to the four readers. The resulting sets of NOs have empty four-way intersection under the specified replay requirements.
