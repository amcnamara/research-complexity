import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ColumnPrice

/-- Matching intercepts and the two log ratios also matches slopes. -/
theorem slopes (a C s t u : ℝ) (h : a*u = C*(1-a)-s) (ht : t = C) :
    a*(t+u) = C-s := by rw [ht]; linarith

/-- Upper dual error from changing the normalized high posterior.
The remainder B controls squared displacement. -/
theorem high (B E d k : ℝ) (hk : 0 < k) (h : E^2 ≤ 4*k*B) :
    d*E-B ≤ k*d^2 := by
  apply le_of_mul_le_mul_left _ hk
  nlinarith only [h, sq_nonneg (2*k*d-E)]

/-- Nonnegative residual and information, strict unless both vanish. -/
theorem middle (q X L : ℝ) (hq : 0 < q) (hu : q < 1)
    (hn : 0 ≤ X) (hB : L ≤ X) (sep : X = 0 → L < 0) :
    q*L-X < 0 := by
  rcases hn.eq_or_lt with e | e
  · nlinarith [sep e.symm]
  · nlinarith

/-- Symmetric pair about c. Cross multiplication compares the product
of odds to the square of the odds at their midpoint. -/
theorem odds (c d : ℝ) (hc : c < 1/2) (hd : 0 < d) :
    (c-d)*(c+d)*(1-c)^2 < (1-c+d)*(1-c-d)*c^2 := by
  nlinarith only [mul_pos (show 0 < 1-2*c by linarith) (sq_pos_of_pos hd)]

#print axioms slopes
#print axioms high
#print axioms middle
#print axioms odds
end ColumnPrice
