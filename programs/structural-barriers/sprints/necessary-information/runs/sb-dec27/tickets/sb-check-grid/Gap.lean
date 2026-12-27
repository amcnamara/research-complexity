import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Order.Basic
import Mathlib.Tactic.Linarith

/-!
An edge mask records the parities on which a candidate differs from
the truth. Its excess disagreement count is the sum of signed votes.
Geometry supplies a separating cycle inside a wrong mask. In particular
every such cycle missing the designated edge has length at least six.
-/
namespace GridReview

variable {E : Type*} [DecidableEq E]

def score (w : E → ℤ) (x : Finset E) : ℤ := ∑ e ∈ x, w e

def witness (w : E → ℤ) (cycle : Finset E → Prop) (k : ℕ) (h : ℤ) : Prop :=
  ∃ q, cycle q ∧ k ≤ q.card ∧ score w q ≤ h

def separates (ok wrong cycle : Finset E → Prop) (edge : E) : Prop :=
  ∀ x, ok x → wrong x → ∃ q, cycle q ∧ q ⊆ x ∧ 4 ≤ q.card ∧
    (edge ∉ q → 6 ≤ q.card) ∧ ok (x \ q) ∧ ¬wrong (x \ q)

theorem remove (w : E → ℤ) (x q : Finset E) (h : q ⊆ x) :
    score w (x \ q) + score w q = score w x :=
  Finset.sum_sdiff h

/-- f is a best fit constrained to the false label. t is one
    constrained to the true label. Their absolute gap is observable
    without knowing which of the two is correct. -/
theorem gap (w : E → ℤ) (ok wrong cycle : Finset E → Prop) (edge : E)
    (geo : separates ok wrong cycle edge)
    (f t : Finset E) (hf : ok f) (hbad : wrong f)
    (ht : ∀ y, ok y → ¬wrong y → score w t ≤ score w y) (h : ℤ) :
    (|score w f - score w t| ≤ h → witness w cycle 4 h) ∧
    (¬(|score w f - score w t| ≤ h) → score w f ≤ score w t →
      witness w cycle 4 (-h)) := by
  obtain ⟨q, hc, sub, len, _, valid, good⟩ := geo f hf hbad
  have c := remove w f q sub
  have m := ht _ valid good
  constructor
  · intro hit
    exact ⟨q, hc, len, by linarith only [c, m, (abs_le.mp hit).2]⟩
  · intro miss err
    rw [abs_of_nonpos (sub_nonpos.mpr err)] at miss
    exact ⟨q, hc, len, by linarith only [c, m, lt_of_not_ge miss]⟩

/-- A new comparison is needed only at a requested site. Fixing
    one incident edge protects it against every length-four error. -/
theorem repair (w : E → ℤ) (ok wrong cycle : Finset E → Prop) (edge : E)
    (geo : separates ok wrong cycle edge)
    (x : Finset E) (valid : ok x) (bad : wrong x) (fixed : edge ∉ x)
    (best : ∀ y, ok y → edge ∉ y → score w x ≤ score w y) :
    witness w cycle 6 0 := by
  obtain ⟨q, hc, sub, _, long, allowed, _⟩ := geo x valid bad
  have miss : edge ∉ q := fun e => fixed (sub e)
  have m := best _ allowed (fun e => fixed (Finset.mem_sdiff.mp e).1)
  exact ⟨q, hc, long miss, by linarith only [remove w x q sub, m]⟩

#print axioms remove
#print axioms gap
#print axioms repair
end GridReview
