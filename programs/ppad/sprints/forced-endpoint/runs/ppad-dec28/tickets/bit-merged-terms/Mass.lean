import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Two local estimates and the dual step for signed tests of pure inputs.
   No positivity of the input weights is assumed. -/
namespace MergedMass

open Finset

variable {I X : Type}

/-- One cube test expressed on the assignments to touched blocks.
    Its two values can differ only when some constraint fails there. -/
theorem repair_error (atoms : Finset X) (weight before after : X → ℝ) {δ : ℝ}
    (hp : 0 ≤ δ) (hbad : ∀ x ∈ atoms, after x ≠ before x → |weight x| ≤ δ)
    (hrange : ∀ x ∈ atoms, |after x - before x| ≤ 1) :
    |(∑ x ∈ atoms, weight x * after x) - ∑ x ∈ atoms, weight x * before x| ≤
      (atoms.card : ℝ) * δ := by
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ x ∈ atoms, |weight x * after x - weight x * before x| :=
      abs_sum_le_sum_abs _ _
    _ ≤ ∑ _x ∈ atoms, δ := by
      refine sum_le_sum (fun x hx => ?_)
      rw [← mul_sub, abs_mul]
      by_cases he : after x = before x
      · simpa [he] using hp
      · exact (mul_le_of_le_one_right (abs_nonneg _) (hrange x hx)).trans (hbad x hx he)
    _ = _ := by simp

/-- A uniform choice of preimage for every complete pair supplies the
    power of one half. The input to this lemma is the total weighted
    Walsh bound from the disjoint local factors. -/
theorem lifted_price (chars : Finset I) (moment coeff bound : I → ℝ)
    (s : ℕ) (C : ℝ)
    (hm : ∀ i ∈ chars, |moment i| ≤ bound i)
    (hcost : (∑ i ∈ chars, |coeff i| * bound i) ≤ C ^ s) :
    |(1/2 : ℝ) ^ s * ∑ i ∈ chars, coeff i * moment i| ≤ ((1/2 : ℝ) * C) ^ s := by
  have hscaled : 0 ≤ (1 / 2 : ℝ) ^ s := pow_nonneg (by norm_num) _
  rw [abs_mul, abs_of_nonneg hscaled, mul_pow]
  refine mul_le_mul_of_nonneg_left (le_trans (abs_sum_le_sum_abs _ _) ?_) hscaled
  refine le_trans (sum_le_sum (fun i hi => ?_)) hcost
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hm i hi) (abs_nonneg _)

/-- Equalities only on the two supports suffice. In particular the values
    at every mixed assignment are unobserved. -/
theorem pure_dual (terms : Finset I) (red blue : Finset X)
    (r b : X → ℝ) (coeff : I → ℝ) (cube : I → X → ℝ) {δ : ℝ}
    (hr : ∑ x ∈ red, r x = 1)
    (ones : ∀ x ∈ red, (∑ i ∈ terms, coeff i * cube i x) = 1)
    (zeros : ∀ x ∈ blue, (∑ i ∈ terms, coeff i * cube i x) = 0)
    (price : ∀ i ∈ terms,
       |(∑ x ∈ red, r x * cube i x) - ∑ x ∈ blue, b x * cube i x| ≤ δ) :
    1 ≤ (∑ i ∈ terms, |coeff i|) * δ := by
  let val (t : Finset X) (w : X → ℝ) (i : I) := ∑ x ∈ t, w x * cube i x
  have swap (t : Finset X) (w : X → ℝ) :
      (∑ i ∈ terms, coeff i * val t w i) =
        ∑ x ∈ t, w x * ∑ i ∈ terms, coeff i * cube i x := by
    simp only [val, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl (fun x _ => sum_congr rfl (fun i _ => mul_left_comm _ _ _))
  have one : (∑ i ∈ terms, coeff i * val red r i) = 1 := by
    rw [swap, ← hr]
    exact sum_congr rfl (fun x hx => by rw [ones x hx, mul_one])
  have zero : (∑ i ∈ terms, coeff i * val blue b i) = 0 := by
    rw [swap]
    exact sum_eq_zero (fun x hx => by rw [zeros x hx, mul_zero])
  calc
    (1 : ℝ) = |(∑ i ∈ terms, coeff i * val red r i) -
        ∑ i ∈ terms, coeff i * val blue b i| := by rw [one, zero, sub_zero, abs_one]
    _ ≤ ∑ i ∈ terms, |coeff i * val red r i - coeff i * val blue b i| := by
      rw [← sum_sub_distrib]
      exact abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      rw [sum_mul]
      refine sum_le_sum (fun i hi => ?_)
      rw [← mul_sub, abs_mul]
      exact mul_le_mul_of_nonneg_left (price i hi) (abs_nonneg _)

#print axioms repair_error
#print axioms lifted_price
#print axioms pure_dual
end MergedMass
