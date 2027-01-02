import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonSquares
open Finset

/-- Orthogonal sign columns, with common squared norm t.
d is the difference of the two binary vectors. -/
theorem price {I J : Type*} [DecidableEq I] (s : Finset I) (u : Finset J)
    (a : J → I → ℝ) (d : I → ℝ) (t b : ℝ)
    (ht : t = (u.card : ℝ))
    (ha : ∀ i ∈ s, ∀ l ∈ s,
      (∑ j ∈ u, a j i * a j l) = if i = l then t else 0) :
    (∑ j ∈ u, ((∑ i ∈ s, a j i * d i)^2 - b)) =
      t * ((∑ i ∈ s, (d i)^2) - b) := by
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, ← ht, mul_sub]
  congr 1
  simp_rw [sq, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [sum_comm]
  have h (l : I) (hl : l ∈ s) :
      (∑ j ∈ u, a j i * d i * (a j l * d l)) =
      (if i = l then t else 0) * (d i * d l) := by
    rw [← ha i hi l hl, sum_mul]
    exact sum_congr rfl fun j _ => by ring
  rw [sum_congr rfl h, sum_eq_single_of_mem i hi]
  · simp
  · intro l _ hli
    simp [Ne.symm hli]

/-- The forbidden center can be chosen separately in each row
of the frame. At every required word the residual is nonnegative. -/
theorem separated (x c b : ℝ) (hd : 1 ≤ |x-c|) (hb : b ≤ 1) :
    0 ≤ (x-c)^2 - b := by
  rcases le_abs.mp hd with h | h <;> nlinarith

/-- A signed mixture of actual readings is tested as one vector.
Affineness of distance to the fixed column is the hypothesis hv. -/
theorem obstruction {I J : Type*} (s : Finset I) (u : Finset J)
    (w H : I → ℝ) (f : I → J → ℝ) (c : J → ℝ) (a h : ℝ)
    (hw : ∑ i ∈ s, w i = 1)
    (hv : ∑ i ∈ s, w i * H i = h)
    (pay : ∀ i ∈ s, H i - a = ∑ j ∈ u, f i j * c j)
    (hc : ∀ j ∈ u, 0 ≤ c j)
    (hf : ∀ j ∈ u, 0 ≤ ∑ i ∈ s, w i * f i j) :
    a ≤ h := by
  have ge : 0 ≤ ∑ j ∈ u, (∑ i ∈ s, w i * f i j) * c j :=
    sum_nonneg fun j hj => mul_nonneg (hf j hj) (hc j hj)
  have eq : (∑ i ∈ s, w i * (H i - a)) =
      ∑ j ∈ u, (∑ i ∈ s, w i * f i j) * c j := by
    simp_rw [sum_mul]
    rw [sum_comm (f := fun j i => w i * f i j * c j)]
    apply sum_congr rfl
    intro i hi
    rw [pay i hi, mul_sum]
    exact sum_congr rfl fun j _ => by ring
  simp_rw [mul_sub, sum_sub_distrib, ← sum_mul, hw, hv, one_mul] at eq
  exact sub_nonneg.mp (eq.symm ▸ ge : 0 ≤ h - a)

#print axioms price
#print axioms separated
#print axioms obstruction
end CommonSquares
