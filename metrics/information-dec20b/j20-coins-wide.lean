import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountTransport
open Finset

/-- Positive Hessian slack when retaining a fixed reserve. -/
theorem gap (v d a b : ℝ) (hv : 0 < v) (hd : 0 < d)
    (whole : v - d*v/4 ≤ a) (core : b ≤ (1-d)*v + d*v/4) :
    0 < d*v/2 ∧ d*v/2 ≤ a-b := by
  constructor <;> linarith [mul_pos hd hv]

/-- The rate on a connecting face and the rate at the shifted center. -/
theorem face (m f gap A : ℝ)
    (central : -A ≤ m) (side : f ≤ A-gap) (small : 4*A ≤ gap) :
    f ≤ m-gap/2 := by linarith

/-- Sign of the single-coordinate exterior shift gives a uniform bound. -/
theorem outside (x u h v a C : ℝ)
    (upper : x ≤ v*u + C*u^2-a*u)
    (tail : v+h ≤ a) (size : 2*C*u ≤ h) (pos : 0 ≤ u) :
    x ≤ -h*u/2 := by
  nlinarith [mul_le_mul_of_nonneg_right tail pos,
             mul_le_mul_of_nonneg_right size pos]

/-- If discarded Fourier coefficients have small total absolute mass,
normalizing the retained positive coefficients costs at most this much. -/
theorem normalize {I : Type*} (s : Finset I) (p : I → ℝ) (a : ℝ)
    (hs : ∑ i ∈ s, p i = a) (hp : 0 < a)
    (hn : ∀ i ∈ s, 0 ≤ p i) :
    ∑ i ∈ s, |p i/a - p i| = |1-a| := by
  calc
    _ = ∑ i ∈ s, p i * |1/a - 1| := by
      apply sum_congr rfl
      intro i hi
      have e : p i/a - p i = p i * (1/a - 1) := by ring
      rw [e, abs_mul, abs_of_nonneg (hn i hi)]
    _ = |1-a| := by
      have e : a*(1/a-1)=1-a := by
        rw [mul_sub, mul_one, ← mul_div_assoc, mul_one, div_self hp.ne']
      have f := congrArg abs e
      rw [abs_mul, abs_of_pos hp] at f
      rw [← sum_mul, hs, f]

#print axioms gap
#print axioms face
#print axioms outside
#print axioms normalize
end CountTransport
