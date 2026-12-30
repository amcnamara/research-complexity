import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace MatchingPenalty

open Finset

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

noncomputable def charge (l : ι → κ → ℝ) (y : ι → ℝ) (e : κ) :=
  ∑ j, max 0 (-y j) * l j e

theorem splitTerm (x y b : ℝ) :
    y*x + max 0 (-y)*b = max 0 y*x + max 0 (-y)*(b-x) := by
  rcases le_total y 0 with h | h
  · rw [max_eq_left h, max_eq_right (neg_nonneg.mpr h)]
    ring
  · rw [max_eq_right h, max_eq_left (neg_nonpos.mpr h)]
    ring

/-- The row is a nonnegative vector a. The proof needs the cover bound,
    even if a is the indicator of a very small edge set. -/
theorem complement (l : ι → κ → ℝ) (y f : ι → ℝ) (a : κ → ℝ)
    (cost : ∀ j e, 0 ≤ l j e)
    (cover : ∀ j, 0 ≤ f j ∧ f j ≤ ∑ e, a e * l j e) :
    ((∑ j, y j * f j) + ∑ e, a e * charge l y e =
      ∑ j, (max 0 (y j) * f j +
          max 0 (-y j) * ((∑ e, a e * l j e) - f j))) ∧
    (∀ e, 0 ≤ charge l y e) ∧
    (∀ j, 0 ≤ f j ∧ 0 ≤ (∑ e, a e * l j e) - f j) := by
  refine ⟨?_, ?_, fun j => ⟨(cover j).1, sub_nonneg.mpr (cover j).2⟩⟩
  · have swap : (∑ e, a e * charge l y e) =
        ∑ j, max 0 (-y j) * (∑ e, a e * l j e) := by
      simp only [charge, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro e _
      ring
    rw [swap, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => splitTerm _ _ _
  · intro e
    exact sum_nonneg fun j _ => mul_nonneg (le_max_left _ _) (cost j e)

/-- After averaging, a common nonnegative correction per edge plus a
    nonnegative row term suffices for an exact constant shift. -/
theorem residual (a b : κ → ℝ) (s ε θ : ℝ)
    (row : ∀ e, 0 ≤ a e)
    (budget : (∑ e, a e) * θ ≤ ε)
    (small : ∀ e, b e ≤ θ) :
    (s + (∑ e, a e * b e) + (∑ e, a e * (θ - b e)) +
       (ε - (∑ e, a e) * θ) = s + ε) ∧
    (∀ e, 0 ≤ a e ∧ 0 ≤ θ - b e) ∧ 0 ≤ ε - (∑ e, a e) * θ := by
  refine ⟨?_, fun e => ⟨row e, sub_nonneg.mpr (small e)⟩, sub_nonneg.mpr budget⟩
  simp only [mul_sub, sum_sub_distrib, sum_mul]
  ring

#print axioms MatchingPenalty.complement
#print axioms MatchingPenalty.residual

end MatchingPenalty
