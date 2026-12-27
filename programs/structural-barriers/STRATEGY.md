# Strategy · Seek a cheap way to falsify an expensive claim

The project pursues a rigorous resolution of [P versus NP](../../GOAL.md). The current [information objective](../../PROGRAM.md) asks for predictive laws of conversion between computational settings. A barrier that rules out a method can be valuable even if the underlying computational problem remains open.

## Work backwards from a proposed consequence

Suppose a quantity $L$ is large. To use it against a class of implementations, fix an input family, exact answer relation, layout freedoms, permitted advice, length conventions, error and physical cost $S$. Require a theorem saying that **every** correct implementation of cost $S$ induces a witness of cost at most $g(S)$ in the model in which $L$ is a lower bound. Include all new costs and prove the same answer is required. Then $L\le g(S)$ is meaningful. A map from witnesses to implementations has the wrong direction for this argument.

**Test three ways the implication can fail.**

1. **Observation.** The witness may contain more information than an answer. Hold the task fixed, permit every legal answer and try an implementation that never materializes the proposed witness.
2. **Consistency.** Each cut may admit a short independent description. Ask whether one family of states realizes them all with valid transitions. Remove one layer of temporal dependence and price the change.
3. **Redesign.** A proof about one schedule, diagram or normal form may charge work that an equivalent implementation avoids. Change the order, duplicate a cheap signal, retain one old answer, or remove a required output. State which change is free in the target.

A new barrier must specify the information it allows an argument to see. For a proposed statistic $T$ and two tasks with the same $T$ but different optimum cost, every universally sound lower bound depending only on $T$ is capped by the cheaper optimum on that pair. State the attainable gap, the input convention and the first extra observation distinguishing them. The [renaming example](BARRIER.md) prices exactly what is lost in this case. The elementary implication alone is not a discovery.

## Asymmetric priorities

* **First investment.** A two-cut promise can be exhaustively tested at small sizes. It forces agreement on when the reader learns the question, on the amount of sharing and on answer validity. The [matched family](BASELINE.md) provides both a checkable upper construction and a universal converse under that contract.
* **Highest potential.** A conversion that survives arbitrary reordering, or a proof that every statistic in a named family loses a quantified factor. Require an efficient hard-side witness or a restricted conclusion with its exact overhead. Favor removal of an assumption over improvements to constants.
* **Independent alternative.** Replace existence of a short description by an explicit law about whether two reports can be updated using the same observations. The receiver must state the predicted change in cost before seeing the held-out comparison. Preserve the prior prediction even if the analogy fails.
* **Stop early.** Park a route when a published theorem already covers the same quantifiers, when it depends on a known false substitution, or when its entire gain is lost in conversion. A clean counterexample ends that formulation. Protect genuinely distinct attacks through their agreed review.

## Decision standard

At the hour-two and hour-six comparisons carry separate records for the exact claim, closest external theorem and version, independent verification, transferred premise, and ticket activity. Pin subsequent corrections. The supervisor should report the strongest result *against* continuation alongside the strongest case for it.

A positive continuation requires a cheaper universal conversion, a new separation between two precise hypotheses, or a successful quantitative prediction in a second model. A chain restated as a three-item stream counts once. A verified statement may be known. A locally original argument may lack independent review. Neither warrants a class claim. Keep [question-level standing](OBLIGATIONS.md) current at reassessment.
