import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/-! Products of reply indicators and the passage from a scalar spectral
    bound to correlation against matrices of vector inner products. -/

namespace TapeReplies
open Finset
variable {I J L K : Type} [Fintype I] [Fintype J] [Fintype L] [Fintype K]

theorem product_coordinates (a b : L → ℝ) (c d : K → ℝ) :
    (∑ h : L × K, (a h.1 * c h.2) * (b h.1 * d h.2)) =
    (∑ l, a l * b l) * ∑ k, c k * d k := by
  rw [Fintype.sum_prod_type, sum_mul]
  simp only [mul_sum]
  exact sum_congr rfl fun l _ ↦ sum_congr rfl fun k _ ↦ by ring

theorem squared_norm_product (a : L → ℝ) (c : K → ℝ) :
    (∑ h : L × K, (a h.1 * c h.2)^2) = (∑ l, (a l)^2) * ∑ k, (c k)^2 := by
  simpa only [sq] using product_coordinates a a c c

theorem vector_pairing (H : I → J → ℝ) (R : ℝ) (hr : 0 ≤ R)
    (scalar : ∀ (a : I → ℝ) (b : J → ℝ),
      (∑ j, (∑ i, a i * H i j) * b j)^2 ≤
      (R * ∑ i, (a i)^2) * ∑ j, (b j)^2)
    (x : I → L → ℝ) (y : J → L → ℝ) :
    (∑ j, ∑ i, H i j * ∑ l, x i l * y j l)^2 ≤
      (R * ∑ i, ∑ l, (x i l)^2) * ∑ j, ∑ l, (y j l)^2 := by
  let a (l : L) := R * ∑ i, (x i l)^2
  let b (l : L) := ∑ j, (y j l)^2
  let t (l : L) := ∑ j, (∑ i, x i l * H i j) * y j l
  have pa (l : L) : 0 ≤ a l :=
    mul_nonneg hr (sum_nonneg fun _ _ ↦ sq_nonneg _)
  have pb (l : L) : 0 ≤ b l := sum_nonneg fun _ _ ↦ sq_nonneg _
  have piece (l : L) (_ : l ∈ univ) : |t l| ≤ Real.sqrt (a l) * Real.sqrt (b l) := by
    rw [← Real.sqrt_mul (pa l)]
    apply Real.le_sqrt_of_sq_le
    rw [sq_abs]
    exact scalar (fun i ↦ x i l) (fun j ↦ y j l)
  have h := (abs_sum_le_sum_abs t univ).trans ((sum_le_sum piece).trans
    (Real.sum_sqrt_mul_sqrt_le univ pa pb))
  have h' := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs, mul_pow, Real.sq_sqrt (sum_nonneg fun l _ ↦ pa l),
    Real.sq_sqrt (sum_nonneg fun l _ ↦ pb l)] at h'
  have ht : (∑ j, ∑ i, H i j * ∑ l, x i l * y j l) = ∑ l, t l := by
    simp only [t, sum_mul, mul_sum]
    rw [sum_comm (f := fun l j ↦ ∑ i, x i l * H i j * y j l)]
    refine sum_congr rfl fun j _ ↦ ?_
    rw [sum_comm]
    exact sum_congr rfl fun l _ ↦ sum_congr rfl fun i _ ↦ by ring
  have ha : R * (∑ i, ∑ l, (x i l)^2) = ∑ l, a l := by
    rw [sum_comm, mul_sum]
  have hb : (∑ j, ∑ l, (y j l)^2) = ∑ l, b l := by rw [sum_comm]
  rw [ht, ha, hb]
  exact h'

#print axioms product_coordinates
#print axioms squared_norm_product
#print axioms vector_pairing
end TapeReplies
