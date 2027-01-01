import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureSupports
open Finset

/-- A negative minimizer is impossible for a strictly scaled residual. -/
theorem order {t a b : ℝ} (ht : 1 < t) (hm : a ≤ b)
    (he : 0 ≤ t*a-b) : 0 ≤ a := by
  by_contra! h
  linarith [mul_neg_of_pos_of_neg (sub_pos.mpr ht) h]

theorem average_min {I : Type*} [Fintype I] (a m : I → ℝ) (i : I)
    (hm : ∀ j, 0 ≤ m j) (hs : ∑ j, m j = 1)
    (ha : ∀ j, a i ≤ a j) :
    a i ≤ ∑ j, m j * a j := by
  calc
    a i = ∑ j, m j * a i := by rw [← sum_mul, hs, one_mul]
    _ ≤ ∑ j, m j * a j := sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_left (ha j) (hm j)

/-- The new column at i dominates each column in the support of its match. -/
theorem inherit_zero {I : Type*} [Fintype I] (a m : I → ℝ) (i j : I) (t : ℝ)
    (hm : ∀ u, 0 ≤ m u) (ha : ∀ u, 0 ≤ a u)
    (he : 0 ≤ t * a i - ∑ u, m u * a u) (hi : a i = 0)
    (hp : 0 < m j) : a j = 0 := by
  have hz : 0 ≤ ∑ u, m u * a u :=
    sum_nonneg (fun u _ => mul_nonneg (hm u) (ha u))
  rw [hi, mul_zero] at he
  have eq : ∑ u, m u * a u = 0 := by linarith
  have h := (sum_eq_zero_iff_of_nonneg (s := univ)
    (f := fun u => m u * a u) (fun u _ => mul_nonneg (hm u) (ha u))).mp eq j
    (mem_univ j)
  exact (mul_eq_zero.mp h).resolve_left hp.ne'

theorem incidence {I : Type*} [Fintype I] (a b : I → ℝ)
    (ha : ∀ u, 0 ≤ a u) (hb : ∀ u, 0 ≤ b u) :
    (∑ u, a u * b u) = 0 ↔ ∀ u, a u = 0 ∨ b u = 0 := by
  rw [sum_eq_zero_iff_of_nonneg (fun u _ => mul_nonneg (ha u) (hb u))]
  simp [mul_eq_zero]

theorem proportional {x y c C : ℝ} (hc : 0 < c) (hC : c < C)
    (hlo : c*x ≤ y) (hhi : y ≤ C*x) :
    0 ≤ x ∧ 0 ≤ y ∧ (x = 0 ↔ y = 0) := by
  have hx : 0 ≤ x := by
    by_contra! hn
    linarith [mul_neg_of_pos_of_neg (sub_pos.mpr hC) hn]
  have hy : 0 ≤ y := (mul_nonneg hc.le hx).trans hlo
  refine ⟨hx, hy, ?_⟩
  constructor
  · intro h
    rw [h, mul_zero] at hhi
    linarith
  · intro h
    by_contra hn
    linarith [mul_pos hc (lt_of_le_of_ne hx (Ne.symm hn))]

theorem factor_bound {a b k : ℝ} (hb : 0 ≤ b)
    (hk : k ≤ b+2*a) : a+k ≤ 3*(a+b) := by linarith

#print axioms order
#print axioms average_min
#print axioms inherit_zero
#print axioms incidence
#print axioms proportional
#print axioms factor_bound
end MixtureSupports
