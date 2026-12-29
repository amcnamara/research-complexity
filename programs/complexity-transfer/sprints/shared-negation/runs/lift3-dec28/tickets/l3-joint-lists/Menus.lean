import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Data.Finset.Union

/-! The adversarial pinning step and the ambiguity budget in one live
count table. The event bounds and choice of colors are hypotheses. -/
namespace JointMenus
open Finset
open scoped Classical

variable {Ω I : Type*} [Fintype Ω]

/-- If each old live name fits few trials, a comparable endpoint must
change its record. Its live name would otherwise have persisted. -/
theorem strict (start : ℕ) (record : Ω → ℕ) (live : Finset I)
    (fits : I → Finset Ω)
    (desc : ∀ w, record w ≤ start)
    (persist : ∀ w, record w = start → ∃ i ∈ live, w ∈ fits i)
    (rare : ∑ i ∈ live, (fits i).card < Fintype.card Ω) :
    ∃ w, record w < start := by
  by_contra! h
  have covers : univ ⊆ live.biUnion fits := by
    intro w _
    exact mem_biUnion.mpr (persist w (Nat.le_antisymm (desc w) (h w)))
  have cost := (card_le_card covers).trans (card_biUnion_le)
  rw [card_univ] at cost
  exact Nat.not_lt_of_le cost rare

variable [Fintype I]

/-- A cap vector has few loose groups. -/
theorem slack (p c : I → ℕ) (u : ℕ) (dom : ∀ i, p i ≤ c i)
    (gap : (∑ i, c i) < (∑ i, p i) + u) :
    #{i | p i < c i} < u := by
  have h : (∑ i, p i) + #{i | p i < c i} ≤ ∑ i, c i := by
    calc
      _ = ∑ i, (p i + if p i < c i then 1 else 0) := by
        rw [sum_add_distrib, ← sum_filter]
        simp
      _ ≤ _ := sum_le_sum fun i _ => by
        have := dom i
        split <;> omega
  omega

/-- All possible caps of the same input have small pairwise distance.
The bound also holds if their totals differ. -/
theorem nearby (p c d : I → ℕ) (u : ℕ)
    (cp : ∀ i, p i ≤ c i) (dp : ∀ i, p i ≤ d i)
    (cGap : (∑ i, c i) < (∑ i, p i) + u)
    (dGap : (∑ i, d i) < (∑ i, p i) + u) :
    (∑ i, ((c i - d i) + (d i - c i))) < 2 * u := by
  have h : (∑ i, ((c i - d i) + (d i - c i))) + ((∑ i, p i) + ∑ i, p i)
      ≤ (∑ i, c i) + ∑ i, d i := by
    rw [← sum_add_distrib, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    have := cp i
    have := dp i
    omega
  omega

#print axioms strict
#print axioms slack
#print axioms nearby
end JointMenus
