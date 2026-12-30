import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedPayment
open Finset

theorem guardBox (p lam d t z : ℝ) :
    ((d + t)/2)*(p*lam + z) + ((d - t)/2)*(p*lam - z) =
    p*d*lam + t*z := by ring

theorem guardPositive (p lam z : ℝ) (hp : 1 ≤ p) (hl : 0 ≤ lam)
    (h : -p*lam ≤ z) (h' : z ≤ lam) :
    0 ≤ p*lam+z ∧ 0 ≤ p*lam-z := by
  constructor <;> nlinarith

/-- One bit has m copies. The residual center loss is constant in price. -/
theorem splitLoss (m rho mismatch t y : ℝ) :
    (1 - m*rho)*mismatch + m*rho*mismatch + t*mismatch*y =
    mismatch + t*mismatch*y := by ring

/-- Length of the intersection of two initial intervals, times the
height of the column function. A zero column can be omitted. -/
theorem clip (a b : ℝ) (hb : 0 < b) :
    min a (1/b) * b = min (a*b) 1 := by
  rw [min_mul_of_nonneg _ _ hb.le, div_mul_cancel₀ _ hb.ne']

/-- Summing the norm products of the finitely many threshold slices.
Their lengths can be absorbed as square roots in both vectors. -/
theorem thresholdCS {ι : Type*} (s : Finset ι) (f g : ι → ℝ)
    (A B : ℝ) (ha : ∑ i ∈ s, (f i)^2 = A) (hb : ∑ i ∈ s, (g i)^2 = B) :
    (∑ i ∈ s, f i * g i)^2 ≤ A*B := by
  rw [← ha, ← hb]
  exact sum_mul_sq_le_sq_mul_sq s f g

/-- Expected number of mistakes predicting the column sign using a
constant majority bit versus an independent random row sign. -/
theorem majority (x q : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 1) :
    min x (1-x) ≤ x*(1-q) + (1-x)*q := by
  rcases le_total x (1-x) with h | h
  · rw [min_eq_left h]
    nlinarith
  · rw [min_eq_right h]
    nlinarith

/-- Clipping loss R and clipped weight D on matches of the chosen bit
are nonnegative. Compare both spectral tests. -/
theorem signal (C K R D : ℝ)
    (one : 3/32 - (3/4)*(C/2 - R - 3/8) + D/2 ≤ K)
    (two : 3/32 ≤ K + (3/4)*R + (3/2)*(D+R)) :
    3/128 * (1-12*(C-1)) ≤ K := by linarith

theorem fullRadius (K width pd : ℝ) (hpd : 0 ≤ pd) (hs : 3/128 ≤ K)
    (h : K^2 * pd ≤ 3/32 * width) :
    3/512 * pd ≤ width := by
  have hk : (3/128 : ℝ)^2 ≤ K^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_right hk hpd]

#print axioms guardBox
#print axioms guardPositive
#print axioms splitLoss
#print axioms clip
#print axioms thresholdCS
#print axioms majority
#print axioms signal
#print axioms fullRadius
end MixedPayment
