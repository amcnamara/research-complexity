import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PositiveReview
open Real Finset

theorem penalty (q : ℝ) (hq : 0 ≤ q) (cap : q ≤ 1/4) :
    exp (-(4*q)*log 2) ≤ 1-2*q := by
  calc
    _ = exp ((1-4*q)*0 + (4*q)*(-log 2)) := by ring_nf
    _ ≤ (1-4*q)*exp 0 + (4*q)*exp (-log 2) :=
        convexOn_exp.2 (Set.mem_univ _) (Set.mem_univ _) (by linarith) (by linarith) (by ring)
    _ = _ := by rw [exp_zero, exp_neg, exp_log (by norm_num : (0:ℝ) < 2)]; ring

theorem factor (q : ℝ) (hq : 0 ≤ q) (cap : q ≤ 1/4) :
    2*q + (1-q)*exp (-(4*q)*log 2) ≤ 1 := by
  have h := mul_le_mul_of_nonneg_left (penalty q hq cap) (by linarith : 0 ≤ 1-q)
  nlinarith [mul_nonneg hq (show 0 ≤ 1-2*q by linarith)]

/-- The posterior w can correlate all counts. -/
theorem score {ι : Type*} (s : Finset ι) (w R : ι → ℝ) (q N D : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (sumw : ∑ i ∈ s, w i = 1)
    (hq : 0 ≤ q) (hN : 0 ≤ N) (hD : D ≤ N/32)
    (hR : (N-D)*q/2 ≤ ∑ i ∈ s, w i * R i) :
    exp ((q*N/4)*log 2) ≤
      ∑ i ∈ s, w i * exp ((R i - 4*q*D)*log 2) := by
  have j := convexOn_exp.map_sum_le hw sumw
    (fun i _ => Set.mem_univ ((R i - 4*q*D)*log 2))
  simp only [smul_eq_mul] at j
  apply le_trans _ j
  apply exp_le_exp.mpr
  simp_rw [← mul_assoc, ← Finset.sum_mul]
  apply mul_le_mul_of_nonneg_right _ (log_nonneg (by norm_num))
  simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, sumw]
  nlinarith [mul_le_mul_of_nonneg_left hD hq, mul_nonneg hq hN]

#print axioms penalty
#print axioms factor
#print axioms score
end PositiveReview
