import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Profiles
open Finset

/-- When the outside degrees have a gap, the displayed set is independent
    of which matching was suppressed. -/
theorem stableSet (K observed actual : ℕ)
    (le : observed ≤ actual) (step : actual ≤ observed + 1)
    (gap : observed + 3 ≠ K) :
    K ≤ observed + 2 ↔ K ≤ actual + 2 := by
  omega

/-- Bound the fraction of entries acquiring mandatory negatives by
    charging each to one incidence with a common set of missing pairs. -/
theorem charge {I E : Type} [DecidableEq E]
    (bad : Finset I) (holes : Finset E) (pairs : I → Finset E) (d : ℕ)
    (hit : ∀ i ∈ bad, ∃ e ∈ holes, e ∈ pairs i)
    (load : ∀ e ∈ holes, (bad.filter (fun i => e ∈ pairs i)).card ≤ d) :
    bad.card ≤ holes.card * d := by
  classical
  calc
    _ = ∑ _i ∈ bad, (1 : ℕ) := by simp
    _ ≤ ∑ i ∈ bad, ∑ e ∈ holes, if e ∈ pairs i then 1 else 0 := by
      apply sum_le_sum
      intro i hi
      obtain ⟨e, he, hp⟩ := hit i hi
      rw [← sum_filter]
      simpa using (show 1 ≤ (holes.filter (fun e => e ∈ pairs i)).card from
        card_pos.mpr ⟨e, mem_filter.mpr ⟨he, hp⟩⟩)
    _ = ∑ e ∈ holes, (bad.filter (fun i => e ∈ pairs i)).card := by
      rw [sum_comm]
      apply sum_congr rfl
      intro e _
      rw [← sum_filter]
      simp
    _ ≤ ∑ _e ∈ holes, d := sum_le_sum load
    _ = _ := by simp

/-- Selecting only distinct entries can only decrease an all-miss
    probability, since the conditional failure fraction goes down. -/
theorem withoutReplacement (fail total i : ℝ)
    (lo : 0 ≤ i) (hi : i < total) (few : fail ≤ total) :
    (fail-i)/(total-i) ≤ fail/total := by
  apply (div_le_div_iff₀ (by linarith : 0 < total-i) (by linarith : 0 < total)).mpr
  nlinarith [mul_le_mul_of_nonneg_left few lo]

#print axioms stableSet
#print axioms charge
#print axioms withoutReplacement
end Profiles
