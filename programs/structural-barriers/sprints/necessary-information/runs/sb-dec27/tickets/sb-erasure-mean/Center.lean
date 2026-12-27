import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! Two pointwise and finite-sum steps in the comparison through one receiver. -/
namespace MeanCenter
open Finset

/-- Product minus one bounds the sum of the lower logarithm estimates. -/
theorem reciprocal {I : Type} (s : Finset I) (z : I → ℝ) (hz : ∀ i ∈ s, 0 < z i) :
    ∑ i ∈ s, (1 - (z i)⁻¹) ≤ (∏ i ∈ s, z i) - 1 := by
  calc
    _ ≤ ∑ i ∈ s, Real.log (z i) := by
      apply sum_le_sum
      intro i hi
      have g := Real.log_le_sub_one_of_pos (inv_pos.mpr (hz i hi))
      rw [Real.log_inv] at g
      linarith
    _ = Real.log (∏ i ∈ s, z i) := (Real.log_prod s z (fun i hi => (hz i hi).ne')).symm
    _ ≤ _ := Real.log_le_sub_one_of_pos (prod_pos hz)

/-- Compare a center score f and a leaf score g without dividing by either.
Here w is the prior law on the intersection rank. -/
theorem ratio {I : Type} [Fintype I] (w f g : I → ℝ)
    (wn : ∀ x, 0 ≤ w x) (fn : ∀ x, 0 ≤ f x) (gn : ∀ x, 0 ≤ g x)
    (one : ∑ x, w x = 1)
    (ord : ∀ x y, (f x * g y - f y * g x) * (g x - g y) ≥ 0) :
    (∑ x, w x * (f x / g x)) * (∑ x, w x * g x) ≤ ∑ x, w x * f x := by
  have pair (x y : I) :
      f x / g x * g y + f y / g y * g x ≤ f x + f y := by
    by_cases hx : g x = 0
    · simp only [hx,div_zero,zero_mul,mul_zero]
      linarith [fn x,fn y]
    by_cases hy : g y = 0
    · simp only [hy,div_zero,zero_mul,mul_zero]
      linarith [fn x,fn y]
    apply le_of_mul_le_mul_right _ (mul_pos (lt_of_le_of_ne (gn x) (Ne.symm hx))
      (lt_of_le_of_ne (gn y) (Ne.symm hy)))
    field_simp
    nlinarith only [ord x y]
  have h := sum_le_sum (s := univ) (fun x _ =>
    sum_le_sum (s := univ) (fun y _ => mul_le_mul_of_nonneg_left
      (pair x y) (mul_nonneg (wn x) (wn y))))
  have formula (a b : I → ℝ) :
      ∑ x, ∑ y, w x * w y * (a x * b y) =
        (∑ x, w x * a x) * (∑ y, w y * b y) := by
    rw [sum_mul]
    simp only [mul_sum]
    apply sum_congr rfl
    intro x _
    apply sum_congr rfl
    intros
    ring
  have lhs (x y : I) : w x*w y*(f y/g y*g x) = w x*w y*(g x*(f y/g y)) := by ring
  have rhs (x y : I) : w x*w y*(f x+f y) = w x*w y*(f x*1) + w x*w y*(1*f y) := by ring
  simp only [rhs,mul_add,lhs,sum_add_distrib] at h
  rw [formula (fun x => f x / g x) g, formula g (fun x => f x / g x),
      formula f (fun _ => 1), formula (fun _ => 1) f] at h
  simp only [mul_one, one, one_mul] at h
  linarith only [h]

#print axioms reciprocal
#print axioms ratio
end MeanCenter
