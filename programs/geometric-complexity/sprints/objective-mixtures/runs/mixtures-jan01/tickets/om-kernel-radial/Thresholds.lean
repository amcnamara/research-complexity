import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RadialThresholds

-- The actual score v = D*p_i lies in [0,D]. The uncut rounded count
-- s is the floor of the shifted prediction, minus two.
theorem lower_count (D v z eps s : ℝ)
    (hv : 0 ≤ v) (hd : v ≤ D) (lo : v - 1 ≤ z) (hi : z ≤ v+1)
    (he : 0 < eps) (he' : eps < 1)
    (hs : s+2 ≤ z+eps) (hs' : z+eps < s+3) :
    max 0 (min D s) ≤ v ∧ v - max 0 (min D s) ≤ 4 := by
  constructor
  · exact max_le hv ((min_le_right _ _).trans (by linarith))
  · have h : v - 4 ≤ min D s := le_min (by linarith) (by linarith)
    have h' := h.trans (le_max_right 0 _)
    linarith

theorem threshold (D r : ℝ) (hd : D = 36*r) (hr : 3 ≤ r)
    (E : ℝ) (bound : (D+1)*E ≤ (D+1)*(3*r)-D*(r-1/3-2)) :
    E ≤ 2*r + 5/2 := by
  apply le_of_mul_le_mul_left _ (show 0 < D+1 by linarith)
  rw [hd] at *
  nlinarith

theorem cap (r E p : ℝ) (hr : 3 ≤ r) (bound : E ≤ 2*r+5/2)
    (tail : (2*r+3)*(1-p) ≤ E) : 1 ≤ 6*r*p := by
  have hp : 0 ≤ p := by
    by_contra! h
    nlinarith [mul_neg_of_pos_of_neg (show 0 < 2*r+3 by linarith) h]
  nlinarith [mul_nonneg (show 0 ≤ r-3 by linarith) hp]

theorem projection (a b : ℝ) :
    ((a-1)*(a-2) - (b-1)*(b-2))/2 = (a-b)*(a+b-3)/2 := by ring

theorem deletion (m h : ℝ) :
    h * ((h-2)*(h-3)/2) + (m-h)*((h-1)*(h-2)/2) =
      (m-2)*((h-1)*(h-2)/2) + 2 - h := by ring

#print axioms lower_count
#print axioms threshold
#print axioms cap
#print axioms projection
#print axioms deletion

end RadialThresholds
