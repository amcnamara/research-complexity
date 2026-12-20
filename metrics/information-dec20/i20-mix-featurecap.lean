import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace FeatureMix

/-- The three required squared distances, diagonal cap and
nonnegativity on the all-ones vector force a >= 4/3. -/
theorem ambient (a x y z p q r : ℝ)
    (hx : x ≤ a) (hy : y ≤ a) (hz : z ≤ a)
    (hp : x + y - 2*p = 4) (hq : x + z - 2*q = 4)
    (hr : y + z - 2*r = 4)
    (psd : 0 ≤ x+y+z+2*(p+q+r)) :
    4/3 ≤ a := by linarith

/-- Matrix entry decomposition on a group of size r. Put d=1 on
diagonal blocks and d=0 on others. m and l are the local entries. -/
theorem split (m l r d : ℝ) (hr : 1 < r) :
    d*m + (1-d)*l/(r-1) =
    (d-1/r)*(m-l/(r-1))+(m+l)/r := by
  have hn : r ≠ 0 := by linarith
  have hn' : r-1 ≠ 0 := by linarith
  field_simp
  ring

/-- Strict dual separation beats the compensation cost, with entropy
slope b and support function c. -/
theorem surplus {b c g t N m : ℝ} (gap : 2*b = c + 2*g)
    (hg : 0 < g) (ht : 0 < t) (hn : m/2 ≤ N) :
    5*g*t*m/16 ≤ (b-g/4)*t*N-c*t*N/2-g*t*m/16 := by
  have h := mul_le_mul_of_nonneg_left hn (mul_pos hg ht).le
  nlinarith only [h, congrArg (fun x : ℝ => x*t*N) gap]

#print axioms ambient
#print axioms split
#print axioms surplus
end FeatureMix
