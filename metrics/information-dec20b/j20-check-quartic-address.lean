import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CheckQuartic

-- j >= 2. M = E X^(j-1), N = E X^(j-2), b = squared imaginary offset.
theorem momentStep (m M N b d a T H : ℝ)
    (hb : b ≤ m) (hN : 0 ≤ N) (hc : m*N ≤ M)
    (hy : 2*H ≤ 3*M + b*N) (ha : 0 ≤ a*d)
    (h : T = m*M + 2*a*d*H) :
    T ≤ (m + 4*a*d)*M := by
  have h' : H ≤ 2*M := by
    linarith only [hy, hc, mul_le_mul_of_nonneg_right hb hN]
  linarith only [h, mul_le_mul_of_nonneg_left h' ha]

-- The second terminal value can differ on the stopped trajectories.
theorem stopped (x y t a e u : ℝ) (h : |x-t| ≤ a) (g : |t-y| ≤ e*u) :
    |x-y| ≤ a + e*u :=
  (abs_sub_le x t y).trans (add_le_add h g)

-- For one coordinate, s = sqrt(1-b^2).
theorem affinitySq (s b : ℝ) (h : s^2 = 1-b^2) :
    (1+s)/2 ≤ 1-b^2/4 := by
  nlinarith only [h, sq_nonneg (1-s)]

theorem overlapSplit (p q r : ℝ) (h : 0 ≤ q) :
    min p (q+r) ≤ q + min p r := by
  rcases le_total p r with hpr | hrp
  · rw [min_eq_left hpr]
    exact (min_le_left _ _).trans (by linarith)
  · rw [min_eq_right hrp]
    exact min_le_right _ _

#print axioms momentStep
#print axioms stopped
#print axioms affinitySq
#print axioms overlapSplit
end CheckQuartic
