import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExceptionalWidth
open Finset

noncomputable def score (p q i : ℝ) := i*p - i*(i+1)*q/2

/-- Consecutive vertices determine the price at a tie. -/
theorem jump (p q i : ℝ) : score p q i - score p q (i-1) = p-i*q := by
  unfold score
  ring

theorem pin (p q i : ℝ) (h : score p q i = score p q (i-1)) : p = i*q := by
  linarith [jump p q i]

theorem scale (p q i : ℝ) (h : score p q i = score p q (i-1))
    (next : score p q (i+1) ≤ score p q i) : 0 ≤ q := by
  have hx := jump p q (i+1)
  rw [show i+1-1=i by ring] at hx
  linarith [pin p q i h]

theorem bottom (p q i : ℝ) (h : score p q i ≤ score p q (i-1)) :
    p ≤ i*q := by
  linarith [jump p q i]

/-- The fixed norm of every profile removes the common-height term. -/
theorem normSlack {I : Type*} [Fintype I] (w v x : I → ℝ) (h L : ℝ)
    (hn : ∑ i, (v i)^2 = ∑ i, (w i)^2) :
    h + 2*L*(∑ i, (w i)^2) - (∑ i, w i*(x i+2*L*v i)) =
      h - (∑ i, v i*x i) + ∑ i, (L*(w i-v i)^2 - x i*(w i-v i)) := by
  have aux : (∑ i, (L*(w i-v i)^2 - x i*(w i-v i))) =
      L*(∑ i, (w i)^2) + L*(∑ i, (v i)^2) + (∑ i, v i*x i) -
      ∑ i, w i*(x i + 2*L*v i) := by
    rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl (fun i _ => by ring)
  rw [aux, hn]
  ring

#print axioms jump
#print axioms pin
#print axioms scale
#print axioms bottom
#print axioms normSlack
end ExceptionalWidth
