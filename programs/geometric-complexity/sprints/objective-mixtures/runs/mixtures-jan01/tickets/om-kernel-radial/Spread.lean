import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CenteredSpread
open Finset

/-- Equality of the weighted squares transfers an annihilator to the other list. -/
theorem transfer {n m : ℕ} (a x : Fin n → ℝ) (b y : Fin m → ℝ)
    (pos : ∀ j, 0 < b j)
    (eq : ∑ i, a i * (x i)^2 = ∑ j, b j * (y j)^2)
    (ann : ∀ i, x i = 0) : ∀ j, y j = 0 := by
  have hz : ∑ j, b j * (y j)^2 = 0 := by
    rw [← eq]
    simp [ann]
  have h := (sum_eq_zero_iff_of_nonneg
    (fun j _ => mul_nonneg (pos j).le (sq_nonneg (y j)))).mp hz
  intro j
  have zero := (mul_eq_zero.mp (h j (mem_univ j))).resolve_left (pos j).ne'
  exact sq_eq_zero_iff.mp zero

/-- The first moments prevent a linear functional from isolating one column. -/
theorem redundant {n : ℕ} (weight x : Fin n → ℝ)
    (nz : ∀ i, weight i ≠ 0)
    (eq : ∑ i, weight i * x i = 0)
    (j : Fin n) (other : ∀ i, i ≠ j → x i = 0) : x j = 0 := by
  have hz : ∑ i ∈ univ.erase j, weight i * x i = 0 := by
    apply sum_eq_zero
    intro i hi
    rw [other i (mem_erase.mp hi).1, mul_zero]
  have all := sum_erase_add _ (fun i => weight i * x i) (mem_univ j)
  simp only [hz, zero_add, eq] at all
  exact (mul_eq_zero.mp all).resolve_left (nz j)

/-- Passing to two arbitrary linear combinations of the active rows. -/
theorem combine {n m : ℕ} (w : Fin n → ℝ) (p q : Fin m → ℝ)
    (B : Fin m → Fin n → ℝ)
    (h : ∀ i j, ∑ l, w l * B i l * B j l = 0) :
    ∑ l, w l * (∑ i, p i * B i l) * (∑ j, q j * B j l) = 0 := by
  have expand (l : Fin n) (i j : Fin m) :
      w l * (p i * B i l) * (q j * B j l) =
        p i * q j * (w l * B i l * B j l) := by ring
  simp only [mul_sum, sum_mul, expand]
  rw [sum_comm]
  apply sum_eq_zero
  intro j _
  rw [sum_comm]
  refine sum_eq_zero fun i _ => ?_
  rw [← mul_sum, h, mul_zero]

#print axioms transfer
#print axioms redundant
#print axioms combine
end CenteredSpread
