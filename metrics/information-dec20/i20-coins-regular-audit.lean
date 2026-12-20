import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseAudit

theorem population {var factor sumSq sum n p d : ℝ}
    (hv : var = factor*(sumSq - sum^2/n))
    (hn : 0 < n) (f : 0 ≤ factor) (fp : factor ≤ p)
    (hs : sumSq ≤ d) (hd : 0 ≤ d) :
    var ≤ p*d := by
  have le : sumSq - sum^2 / n ≤ d :=
    sub_le_self _ (div_nonneg (sq_nonneg _) hn.le) |>.trans hs
  rw [hv]
  exact (mul_le_mul_of_nonneg_left le f).trans (mul_le_mul_of_nonneg_right fp hd)

theorem smoothing {n d a variance : ℝ}
    (ha : 0 < a) (v : variance * a ≤ d)
    (h : d ≤ n*a^4) :
    variance ≤ (n*a)*a^2 := by
  apply le_of_mul_le_mul_right _ ha
  linarith

theorem mass {d p q e w : ℝ} (he : 0 ≤ e)
    (atom : d * p ≤ q) (cap : q ≤ e * w)
    (low : 1 ≤ e * p) (hd : 0 ≤ d) :
    d ≤ e^2 * w := by
  calc
    d ≤ d * (e*p) := by nlinarith
    _ = e * (d*p) := by ring
    _ ≤ e * (e*w) := mul_le_mul_of_nonneg_left (atom.trans cap) he
    _ = _ := by ring

#print axioms population
#print axioms smoothing
#print axioms mass
end SparseAudit
