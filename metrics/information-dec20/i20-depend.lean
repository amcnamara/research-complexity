import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TypicalDependence
open Finset

/-- Count forbidden next indices using the two row budgets. Degree and load
are restricted to the unused indices. No independence assumption. -/
theorem skipBudget {I : Type} (unused : Finset I) (deg load : I → ℝ)
    (B δ D M : ℝ) (hb : 0 < B) (hd : 0 < δ)
    (pos : ∀ i ∈ unused, 0 ≤ deg i ∧ 0 ≤ load i)
    (rows : ∑ i ∈ unused, deg i ≤ D)
    (spent : ∑ i ∈ unused, load i ≤ M) :
    ((unused.filter fun i => B < deg i ∨ δ < load i).card : ℝ) ≤ D / B + M / δ := by
  let bad := unused.filter fun i => B < deg i ∨ δ < load i
  have hs : bad ⊆ unused := filter_subset _ _
  calc
    _ = ∑ _i ∈ bad, (1 : ℝ) := by simp [bad]
    _ ≤ ∑ i ∈ bad, (deg i / B + load i / δ) := by
      refine sum_le_sum fun i hi => ?_
      obtain ⟨hu, h⟩ := mem_filter.mp hi
      obtain ⟨h1,h2⟩ := pos i hu
      rcases h with left | right
      · exact (one_le_div hb |>.mpr left.le).trans
          (le_add_of_nonneg_right (div_nonneg h2 hd.le))
      · exact (one_le_div hd |>.mpr right.le).trans
          (le_add_of_nonneg_left (div_nonneg h1 hb.le))
    _ ≤ ∑ i ∈ unused, (deg i / B + load i / δ) := by
      refine sum_le_sum_of_subset_of_nonneg hs fun i hi _ => ?_
      exact add_nonneg (div_nonneg (pos i hi).1 hb.le) (div_nonneg (pos i hi).2 hd.le)
    _ ≤ _ := by
      simp only [sum_add_distrib, div_eq_mul_inv, ← sum_mul]
      exact add_le_add (mul_le_mul_of_nonneg_right rows (inv_nonneg.mpr hb.le))
        (mul_le_mul_of_nonneg_right spent (inv_nonneg.mpr hd.le))

/-- A fixed set of designated steps may all be skips with probability at
most q^k. The one-step bound only needs to hold conditional on earlier
designated skips. The events may be arbitrarily dependent. -/
theorem designated {Ω : Type} [Fintype Ω] (p : Ω → ℝ)
    (mass : ∑ x, p x = 1) (skip : ℕ → Ω → Prop) [∀ i, DecidablePred (skip i)]
    (q : ℝ) (hq : 0 ≤ q) (steps : List ℕ)
    (cond : ∀ i (tail : List ℕ), i :: tail <:+ steps →
      (∑ x, if skip i x ∧ (∀ j ∈ tail, skip j x) then p x else 0) ≤
        q * ∑ x, if ∀ j ∈ tail, skip j x then p x else 0) :
    (∑ x, if ∀ j ∈ steps, skip j x then p x else 0) ≤ q ^ steps.length := by
  induction steps with
  | nil => simp [mass]
  | cons i tail ih =>
    have h := cond i tail (List.suffix_refl _)
    have t := ih fun j l hsub => cond j l (hsub.trans (List.suffix_cons _ _))
    simp only [List.forall_mem_cons, List.length_cons, pow_succ']
    exact h.trans (mul_le_mul_of_nonneg_left t hq)

#print axioms skipBudget
#print axioms designated
end TypicalDependence
