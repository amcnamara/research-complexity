import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace AccuracyReview
variable {I X Y : Type*} [Fintype I]

/-- The squared coefficient budget for a weighted reconstruction. -/
theorem weighted (w t : I → ℝ) (h : ℝ) (nw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (variance : ∑ i, w i * t i ^ 2 ≤ h) :
    (∑ i, |w i * t i|)^2 ≤ h := by
  have c := sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
    (r := fun i => |w i * t i|) (fun i _ => nw i)
    (fun i _ => mul_nonneg (nw i) (sq_nonneg (t i)))
    (fun i _ => by rw [sq_abs]; ring)
  rw [mass, one_mul] at c
  exact c.trans variance

/-- The explicit shift left over is positive even at equality in the
off-block error estimate. -/
theorem reserve (h ε c : ℝ) (hh : 0 ≤ h) (pe : 0 < ε) (cost : c^2 ≤ h) :
    0 < ε/(2*(h+1)) ∧ ε / Real.sqrt (h+1) * c ≤ ε - ε/(2*(h+1)) := by
  have hp : 0 < h+1 := by linarith
  let η := ε / Real.sqrt (h+1)
  let e := ε/(2*(h+1))
  have de : e*(2*(h+1)) = ε := div_mul_cancel₀ _ (by positivity)
  have eq : η^2 * (h+1) = ε^2 := by
    unfold η
    rw [div_pow, Real.sq_sqrt hp.le, div_mul_cancel₀ _ hp.ne']
  have cross : 2*ε*e = η^2 := by
    apply mul_right_cancel₀ hp.ne'
    rw [eq, show 2*ε*e*(h+1) = ε*(e*(2*(h+1))) by ring, de]
    ring
  have u : (η*c)^2 ≤ ε^2 - η^2 := by
    rw [mul_pow]
    linarith [mul_le_mul_of_nonneg_left cost (sq_nonneg η)]
  refine ⟨div_pos pe (by positivity), ?_⟩
  change η*c ≤ ε - e
  apply le_of_mul_le_mul_left _ pe
  linarith [sq_nonneg (ε - η*c)]

/-- Exact nonnegative correction on the chosen block from a covariance
certificate. The output at left costs one constant-column term and two
products per support point. Inputs t and v are shared across the block. -/
theorem correction (w : I → ℝ) (t : I → X → ℝ) (v : I → Y → ℝ)
    (P D : X → Y → ℝ) (h ε : ℝ) (hh : 0 ≤ h) (pe : 0 < ε)
    (nw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (variance : ∀ x, ∑ i, w i * t i x ^ 2 ≤ h)
    (bounded : ∀ i y, |v i y| ≤ ε / Real.sqrt (h+1))
    (reconstruct : ∀ x y, ∑ i, (w i * t i x) * v i y = P x y - D x y + ε) :
    0 < ε/(2*(h+1)) ∧
    ∃ (r : X → ℝ) (a b : I → X → ℝ) (f g : I → Y → ℝ),
      (∀ x, 0 ≤ r x) ∧ (∀ i x, 0 ≤ a i x ∧ 0 ≤ b i x) ∧
      (∀ i y, 0 ≤ f i y ∧ 0 ≤ g i y) ∧
      ∀ x y, P x y + r x + ∑ i, (a i x * f i y + b i x * g i y) =
        D x y - ε/(2*(h+1)) := by
  let η := ε / Real.sqrt (h+1)
  let c (i : I) (x : X) := w i * t i x
  let r (x : X) := ε - ε/(2*(h+1)) - η * ∑ i, |c i x|
  refine ⟨div_pos pe (by positivity), r, (fun i x => (|c i x| + c i x)/2),
    (fun i x => (|c i x| - c i x)/2), (fun i y => η - v i y),
    (fun i y => η + v i y), ?_, ?_, ?_, ?_⟩
  · intro x
    exact sub_nonneg.mpr (reserve h ε _ hh pe
      (weighted w (fun i => t i x) h nw mass (variance x))).2
  · intro i x
    constructor <;> linarith [neg_le_abs (c i x), le_abs_self (c i x)]
  · intro i y
    have hv : -η ≤ v i y ∧ v i y ≤ η := abs_le.mp (bounded i y)
    exact ⟨sub_nonneg.mpr hv.2, by
      change 0 ≤ η + v i y
      rw [add_comm]
      exact neg_le_iff_add_nonneg.mp hv.1⟩
  · intro x y
    have split (i : I) :
        (|c i x| + c i x)/2 * (η - v i y) + (|c i x| - c i x)/2 * (η + v i y) =
          η * |c i x| - (w i * t i x) * v i y := by
      unfold c
      ring
    simp_rw [split]
    rw [sum_sub_distrib, ← mul_sum, reconstruct]
    unfold r
    ring

#print axioms weighted
#print axioms reserve
#print axioms correction
end AccuracyReview
