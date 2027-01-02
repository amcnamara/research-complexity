import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapShort

/-- Twice the face evaluation at a corner with b hits on a length-k atom. -/
def face (r k b : ℝ) := r*(b-1)*(b-2) + 2*((k-b)*(b-1)+b*(2-b))

theorem valid (r k b : ℝ) (hk : k ≤ r) (hb : b ≤ k)
    (hi : b = 0 ∨ b = 1 ∨ b = 2 ∨ 3 ≤ b) : 0 ≤ face r k b := by
  unfold face
  rcases hi with h | h | h | h
  · rw [h]
    linarith
  · rw [h]
    linarith
  · rw [h] at hb ⊢
    linarith
  · have u : 0 ≤ r*(b-1)-2*b := by
      nlinarith [mul_nonneg (show 0 ≤ r-b by linarith) (show 0 ≤ b-1 by linarith)]
    have v := mul_nonneg u (show 0 ≤ b-2 by linarith)
    have w := mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ b-1 by linarith)
    linarith

/-- The obstruction for a term and its complement. -/
theorem threshold (r k t : ℝ) :
    (1-t)*face r k 0 + t*face r k k =
        (r-2)*k*(k-3)*t - 2*(k-r) := by
  unfold face
  ring

/-- The matching identity after averaging the short subsets and restoring pairs. -/
theorem matchAt (r k t m : ℝ) (ht : (r-2)*k*(k-3)*t = 2*(k-r)) :
    (r-2)*k*((1-t)*(m-1)*(m-2) + t*(k-m-1)*(k-m-2)) =
    2*k*(k-2) - 2*r*(k-2)*m + (r-2)*k*m*(m-1) := by
  linarith [congrArg (fun z => z*(k-2*m)) ht]

/-- Missing fraction of each pair at the short threshold. -/
theorem pairSlack (r k : ℝ) (hr : 3 ≤ r) (hk : r+1 ≤ k) :
    0 ≤ (r-2)*k*(k-1) - (k-2)*r*(r-1) := by
  have u : 0 ≤ (r-2)*(k-2)-2 := by
    nlinarith [mul_nonneg (show 0 ≤ r-3 by linarith) (show 0 ≤ k-4 by linarith)]
  linarith [mul_nonneg (show 0 ≤ k-r by linarith) u]

/-- The integer peak. Consecutive integer products give the two premises. -/
theorem peak (r k : ℝ) (hr : 3 ≤ r)
    (a : 0 ≤ (k-2*r+2)*(k-2*r+1)) (b : 0 ≤ (k-2*r+2)*(k-2*r+3)) :
    2*(k-r)*(r-1)*(2*r-5) ≤ (r-2)*k*(k-3) := by
  linarith [mul_nonneg (sub_nonneg.mpr hr) a]

#print axioms valid
#print axioms threshold
#print axioms matchAt
#print axioms pairSlack
#print axioms peak
end OverlapShort
