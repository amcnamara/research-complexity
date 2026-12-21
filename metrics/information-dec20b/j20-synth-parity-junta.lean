import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ParityJunta
open Finset

theorem projection {ι : Type} (s : Finset ι) (f : ι → ℝ) (a b : ℝ)
    (h : ∑ i ∈ s, (f i - a) = 0) :
    ∑ i ∈ s, (f i - a)^2 ≤ ∑ i ∈ s, (f i - b)^2 := by
  calc
    _ ≤ ∑ i ∈ s, ((f i - a)^2 + (a-b)^2) := by
      exact sum_le_sum (fun _ _ => le_add_of_nonneg_right (sq_nonneg _))
    _ = ∑ i ∈ s, ((f i - b)^2 - (f i - a)*(2*(a-b))) := by
      apply sum_congr rfl
      intros
      ring
    _ = _ := by rw [sum_sub_distrib, ← sum_mul, h, zero_mul, sub_zero]

theorem tilt (x y p : ℝ) (hp : p^2 = 1) :
    ((1+p*x/2)-(1+p*y/2))^2 = (x-y)^2/4 := by
  calc
    _ = p^2 * ((x-y)^2/4) := by ring
    _ = _ := by rw [hp, one_mul]

theorem offCell (a b : ℝ) (ha : 1 ≤ a) (hb : 0 ≤ b) (hc : b ≤ 1/16) :
    b/(a+b) ≤ 1/16 := by
  rw [div_le_iff₀ (by linarith : 0 < a+b)]
  linarith

#print axioms projection
#print axioms tilt
#print axioms offCell
end ParityJunta
