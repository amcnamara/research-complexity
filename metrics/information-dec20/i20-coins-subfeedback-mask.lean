import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MaskFeedback

theorem threshold {u v z e : ℝ} (hz : z ≤ 1) (he : 0 ≤ e)
    (target : u ≤ z+e) (sim : z*(1-e) ≤ v) : u-v ≤ 2*e := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hz) he]

theorem pin {p zero one mean : ℝ} (law : mean = p*one+(1-p)*zero) :
    one-mean = (1-p)*(one-zero) := by
  nlinarith

theorem projection {a b c d : ℕ}
    (first : c ≤ a+b) (second : d ≤ a+b)
    (both : c + d ≤ 2)
    (single : a+b = 1 → c+d = 1) : c+d ≤ a+b := by
  omega

#print axioms threshold
#print axioms pin
#print axioms projection
end MaskFeedback
