# Both descriptions matter with limited access

The [two descriptions](seam.md#the-two-inputs) are a graph with an optional correction to each endpoint and a majority of one or three tagged words. Neither alone can supply the other with few probes, even though only their bit must agree. The second direction below permits **dissent** and even arbitrary decoding from the entire set of accepted names.

A procedure is deterministic and exact on the promise. It can adapt its queries. All finite name spaces, advice fixed at a size and computation on replies are free. Input-dependent information is charged, including setup. Probes get a pair of graph proposals at one vertex, an activity and tag pair at one word, or a vertex colour for a grid, as appropriate. These are unrestricted tables, without a printed circuit. Source and endpoint conventions are [the exact ones](../../../../../../CONTROL.md). With different access one must account separately for reading the description.

## From a majority to a graph

Consider $M$ possible words and an output graph with a valid source. Every other endpoint has an initial bit and a test for an optional flip. Even allowing **many** witnessing words for a flip, a reduction from the majority decision requires

```math
M\le u+4v+c+r+2 .
```

Here $u$ probes suffice for setup including graph width, $v$ for one proposal pair, $c$ for the initial bit of one endpoint and $r$ for testing one flip word. These are worst-case bounds. A first-coordinate label costs zero. The desired output is the corrected bit itself.

Suppose more than two positions would remain. Extend bounded procedures arbitrarily on malformed inputs. Run on a blank table with every tag zero. Setup and source validity can be tested with at most $u+2v$ probes. Failure would persist on an untouched singleton. Thus on blank the graph has a valid source and, by following its path, some other endpoint $x$. Fix any such $x$ for the argument. Its being an answer and its initial bit $a$ are preserved by freezing setup and at most four proposal pairs and the initial bit test. The cost of discovering $x$ is irrelevant. We preserve its incidence status directly.

Make an untouched position the only active one and give it tag $1-a$. On this legal singleton some flip witness at $x$ must accept. Freeze that test as well. Activate two further untouched positions with tag $a$. This legal triple has majority $a$ but preserves the initial bit, the endpoint and a flip, a contradiction. The necessary graph condition is therefore stronger in this model than having a one-or-three majority table alone.

## From a graph to a small set of names

Consider even an **uncorrected** graph with all answer bits equal. For each name a test either rejects or accepts with a tag. At most $L\ge1$ names accept on each promised graph. Assume the requested bit is a fixed function of the set of accepting names and their tags. Arbitrary tags, arbitrary finite name space and arbitrary dependence on that set are allowed. Include any input-dependent parameters in the name tests or in their tags. A decoder with its own probes can include its setup transcript in the tags when the set is always nonempty. Here the set itself must specify the bit with no further input access.

There are graphs on $O(m)$ vertices, for every positive integer $m$, such that a worst-case bound of $q$ probes per test including setup must satisfy

```math
m\le (20L-4)q. \qquad (1)
```

In particular $m\le56q$ for the majority of at most three names. A proof that relied on every accepted tag being correct would miss the case where two tags outvote a third.

### Symmetric controls

Use $4m$ rows, half of each colour. Use $4m$ columns, including a special zero. Of the positive columns reserve $m$ for blue and $m$ for red. The other $2m-1$ are free. A control $f$ is a bijection from columns to rows taking each reserved column to a row of its colour. Write $b$ for the colour of $f(0)$. Both values of $b$ occur. Exactly $m$ free columns go to rows of the opposite colour. Let $N$ be the number of controls.

Use a forward table $A$ from rows to columns with $A(f(j))=j$, interpreting zero as missing. The inverse table $P$ on positive columns gives $P(j)=f(j)$. Deletion of a positive column sets its row's forward entry to zero and its inverse entry to a missing symbol. Whole-entry probes suffice to simulate the following graph.

Use blue source $s=0$, a vertex $`U_i`$ for each row in its colour, and $`V_j`$ for each positive column, of the reserved colour if reserved, otherwise blue. Rows and columns are numbered from zero. Use mutual edges

```math
s\to U_0,\qquad V_j\to U_j\quad(j\ne0),\qquad
U_i\to V_{A(i)}\quad(A(i)\ne0).
```

There is space in a power of two of order $m$ with colour the first bit. Missing proposals point to self. Spare vertices loop. Source validity is fixed. A proposal pair needs at most one entry of $A$ or $P$. The only answer on a control is $`U_{f(0)}`$. Deleting any subset of the columns reserved for $b$ adds a source at each deleted column and a sink at its former row, all of colour $b$. Every graph used below is promised.

### Forcing a read when some names may dissent

Mark a control if **some** accepting test reads $A(f(0))$. Write $p$ for the number marked. For a free column $j$ going to an opposite-colour row, exchange its row with the missing row, obtaining $`g=f\circ(0\ j)`$. The exchange is an involution on the $Nm$ directed choices. It changes only

```math
A(f(0)),\quad A(f(j)),\quad P(j).
```

The two controls give opposite bits. Their tagged acceptance sets differ. Hence some accepting test on at least one side must read a changed entry. Otherwise every acceptance and tag replays in both directions by induction on the adaptive runs, forcing equality of sets. No assumption about rejected tests is needed.

A marked control pays for all its $m$ choices. On any other control the union of all accepting probes covers at most $Lq$ free columns via their row or inverse entries. Each directed choice is covered at one end or its reverse, giving

```math
Nm\le 2(pm+NLq). \qquad (2)
```

### Limiting the marked controls

Choose one accepting test reading the missing row on each marked control. Fix the choice **before** selecting a deletion block. Arrange each colour's $m$ reserved columns in cyclic order. Delete $h$ consecutive columns of the control's colour starting at any of $m$ offsets, with $1\le h\le m$. Write $J$ for the block. For a given $f$ and start, the $h+1$ controls

```math
f\circ(0\ j),\qquad j\in\{0\}\cup J
```

use the same colour and all give the same deletion. The zero swap is identity. For fixed start and swap offset the transformation permutes the controls, since it preserves the colour and is its own inverse.

There are $`p(h+1)m`$ trials in which the swapped control is marked. Count by the control where the chosen test runs. One test touches at most $q$ reserved columns of its colour, via a row or an inverse entry, losing at most $hq$ starts. A surviving test replays on the deletion. Among the $h+1$ distinguished forward rows $f(j)$ it reads exactly the formerly missing one. Indeed all others were on deleted columns. Thus a deterministic name on that same deletion cannot survive from two different swaps. There are at most $L$ surviving tests per group. Allowing the loss budget even for unmarked controls gives

```math
p(h+1)m\le NmL+N(h+1)hq. \qquad (3)
```

This adapts the [earlier cyclic deletion argument](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls) to partial coverage. In that argument a red extension forced every selected blue acceptance to read the missing row. Here the symmetric switches force enough marked controls without relying on unanimity of individual names.

Take $h=4L-1$. Equations (2) and (3) give

```math
\frac12-\frac{Lq}{m}\ \le\ \frac pN\ \le \frac14+\frac{hq}{m},\qquad m\le4(h+L)q.
```

If $m\lt4L-1$, opposite controls already force $q\ge1$, which suffices. This proves (1). The order is sharp for a bounded **set** of names with arbitrary decoding. Partition the vertices into $L$ blocks and use one name per block, accepting when a scan finds some nonzero endpoint there and tagging with its first bit. This uses $`O(\lceil m/L\rceil)`$ proposal pairs per name for these widths. All active tags agree. The count need not be odd, so this upper bound does not enforce the exact majority format. With at most three names a full scan and one acceptance already match the order.

Together the two directions show that projecting away either description can lose information needed for a cheap reduction back. Composing with the [per-answer correction and majority tests](result.md#from-the-grid) gives the same obstruction to implementing the missing description through a label oracle. No implementation of oracle gates by fixed-locality tables is assumed.

## Verification scope

[Switch.lean](Switch.lean) proves (2) given a permutation of directed choices, the clash condition and exceptional sets of size at most $Lq$. It proves (3) given the column shifts, control permutations, touched sets and replay condition. A deletion slot is the rank of a surviving name among at most $L$ acceptances. Its observed rows identify the unique swap in the group. The Lean proof decodes this index from a slot and bounds lost starts by inverse images. `generalPrice` and `price` check the algebra. Construction of the graphs, the adaptive replay implications and the uniformity of the permutations used to instantiate these hypotheses are by hand.

[The finite checks](access.py) enumerate $3464$ controls at $m=1,2$, checking $13832$ directed switches including repetitions across block lengths and $34576$ deletion trials. They test the distinguished-row property for probe sets containing the missing row and two further forward reads. For $m=13$ they check another $4992$ trials with $h=11$ on $32$ reproducibly sampled controls. These checks enumerate graphs and incidences for verification only.
