import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar steps only. The random encoding, face and overlap arguments are in the note. -/
namespace Coded

theorem contraction (s u v : ℝ) (hu : u ≤ s) (hv : v ≤ s)
    (h : u ≤ s / 2 ∨ v ≤ s / 2) : (u+v)/2 ≤ (3/4:ℝ)*s := by
  rcases h with h|h <;> linarith

theorem pair_total (x y z : ℝ) (hz : z*z=z) :
    (x-z)*(y-z)+(x-(1-z))*(y-(1-z)) = 2*x*y+1-x-y := by
  linarith [show (x-z)*(y-z)+(x-(1-z))*(y-(1-z)) =
      2*x*y+1-x-y+2*(z*z-z) by ring]

theorem transfer (u v d e r : ℝ) (hu : 0 ≤ u) (he : 0 ≤ e)
    (ha : u+d ≤ r) (hb : v+e ≤ r) : v+d ≤ 2*r := by
  linarith

theorem crosses (x y z w t : ℝ) (ht : 0 < t) (hx : t ≤ x) (hy : t ≤ y)
    (hz : z ≤ t / 2) (hw : w ≤ t / 2) (hn : 0 ≤ w) (h : x*y=z*w) : False := by
  have lo := mul_le_mul hx hy ht.le (le_trans ht.le hx)
  have hi := mul_le_mul hz hw hn (show (0:ℝ) ≤ t / 2 by linarith)
  nlinarith [mul_pos ht ht]

theorem criterion (n b d f : ℝ) (hn : 0 ≤ n) (hd : 0 ≤ d)
    (hdf : d ≤ f) (hf : f^2*n^3 ≤ 2*b) : d^2*n^3 / 2 ≤ b := by
  have h : d^2 ≤ f^2 := by nlinarith
  have h' := mul_le_mul_of_nonneg_right h (pow_nonneg hn 3)
  linarith

#print axioms contraction
#print axioms pair_total
#print axioms transfer
#print axioms crosses
#print axioms criterion
end Coded
