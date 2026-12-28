import Mathlib.Analysis.MeanInequalitiesPow
import Mathlib.Tactic.Linarith

namespace SharedReference
open Finset

theorem midpoint (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (a : ℕ) :
    ((x + y) / 2) ^ a ≤ (x ^ a + y ^ a) / 2 := by
  have h := Real.pow_arith_mean_le_arith_mean_pow ({false,true} : Finset Bool)
    (fun _ => 1/2) (fun i => if i then x else y)
    (by intros; norm_num) (by norm_num) (by intro i _; cases i <;> simpa) a
  simp only [mem_singleton, Bool.false_eq_true, not_false_eq_true, sum_insert,
    sum_singleton, if_false, if_true] at h
  convert h using 1 <;> ring

variable {ι : Type} (I : Finset ι) (w : ι → ℝ)
  (hw : ∀ i ∈ I, 0 ≤ w i) (unit : ∑ i ∈ I, w i = 1)

include hw unit in
theorem positiveMass (q : ι → ℝ) (hq : ∀ i ∈ I, 0 ≤ q i) (p mean : ℝ)
    (avg : (p - mean) / 2 ≤ ∑ i ∈ I, w i * q i) (a : ℕ) :
    (max ((p - mean) / 2) 0) ^ a ≤ ∑ i ∈ I, w i * (q i)^a := by
  have h : 0 ≤ ∑ i ∈ I, w i * q i :=
    sum_nonneg (fun i hi => mul_nonneg (hw i hi) (hq i hi))
  exact (pow_le_pow_left₀ (le_max_right _ _) (max_le avg h) a).trans
    (Real.pow_arith_mean_le_arith_mean_pow I w q hw unit hq a)

include hw unit in
theorem spread (q back : ι → ℝ)
    (hq : ∀ i ∈ I, 0 ≤ q i) (hb : ∀ i ∈ I, 0 ≤ back i)
    (d : ℝ) (hd : 0 ≤ d)
    (triangle : d / 4 ≤ ∑ i ∈ I, w i * ((q i + back i) / 2)) (a : ℕ) :
    (d / 4)^a ≤ ∑ i ∈ I, w i * ((q i ^ a + back i ^ a) / 2) := by
  refine (pow_le_pow_left₀ (by positivity) triangle a).trans ?_
  refine (Real.pow_arith_mean_le_arith_mean_pow I w (fun i => (q i + back i) / 2)
    hw unit (fun i hi => by
      exact div_nonneg (add_nonneg (hq i hi) (hb i hi)) (by norm_num)) a).trans ?_
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left
    (midpoint (q i) (back i) (hq i hi) (hb i hi) a) (hw i hi)

#print axioms midpoint
#print axioms positiveMass
#print axioms spread
end SharedReference
