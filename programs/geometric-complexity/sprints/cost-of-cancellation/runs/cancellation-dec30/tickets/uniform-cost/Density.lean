import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactDensity
open Finset

/-- For one fixed word, averaging over the unique possible shift.
    'full' counts weight choices times shifts. For one fixed mask,
    the polynomial zero count bounds the eliminated weight choices. -/
theorem retain {M : Type*} [Fintype M] (lost : M → ℝ) (full bad : ℝ)
    (one : ∀ i, lost i ≤ bad)
    (budget : 3 * (Fintype.card M : ℝ) * bad ≤ full) :
    2 * full ≤ 3 * (full - ∑ i, lost i) := by
  have h : (∑ i, lost i) ≤ ∑ _ : M, bad := sum_le_sum (fun i _ => one i)
  simp only [sum_const, card_univ, nsmul_eq_mul] at h
  linarith

/-- Incidence averaging without an additive failure term. -/
theorem someTrial {X T : Type*} [Fintype X] [Fintype T] [Nonempty T]
    (I : X → T → ℝ) (p : ℝ)
    (perWord : ∀ x, (Fintype.card T : ℝ) * p ≤ ∑ t, I x t) :
    ∃ t, (Fintype.card X : ℝ) * p ≤ ∑ x, I x t := by
  by_contra! h
  have hi : (∑ t, ∑ x, I x t) < ∑ _ : T, (Fintype.card X : ℝ) * p :=
    sum_lt_sum_of_nonempty univ_nonempty (fun t _ => h t)
  have lo : (∑ _ : X, (Fintype.card T : ℝ) * p) ≤ ∑ x, ∑ t, I x t :=
    sum_le_sum (fun x _ => perWord x)
  rw [sum_comm] at hi
  simp only [sum_const, card_univ, nsmul_eq_mul] at hi lo
  linarith

/-- Terminal averaging with a common bound on each flip's disjoint mass. -/
theorem terminal {X T : Type*} [Fintype X] [Fintype T]
    (mass : X → T → ℝ) (total budget : ℝ)
    (each : ∀ x, ∑ t, mass x t = total)
    (cover : ∀ t, ∑ x, mass x t ≤ budget) :
    (Fintype.card X : ℝ) * total ≤ (Fintype.card T : ℝ) * budget := by
  have h : (∑ t, ∑ x, mass x t) ≤ ∑ _ : T, budget :=
    sum_le_sum (fun t _ => cover t)
  rw [sum_comm] at h
  simpa only [each, sum_const, card_univ, nsmul_eq_mul] using h

#print axioms retain
#print axioms someTrial
#print axioms terminal

end ContactDensity
