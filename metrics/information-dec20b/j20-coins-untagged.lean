import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Untagged

def shown (r t b x w : ℝ) := 2*t*(w-r*x)+x*b
def blank (b x : ℝ) := -x*b

theorem extension (r t b x w : ℝ) :
    (shown r t b x w + blank b x)/2 = t*(w-r*x) := by
  unfold shown blank
  ring

theorem centered_input (r t b x : ℝ) :
    ((1+r*x)/2 * shown r t b x 1 + (1-r*x)/2 * shown r t b x (-1) + blank b x)/2 = 0 := by
  unfold shown blank
  ring

theorem centered_output (r tp tm w : ℝ) (hr : r ≠ 0) (hw : w*w = 1) :
    let b := -(1-r^2)*(tp+tm)/r
    (1+r*w)/2 * shown r tp b 1 w + (1-r*w)/2 * shown r tm b (-1) w = 0 := by
  dsimp only [shown]
  field_simp
  have hh : w^2 = 1 := by rw [pow_two, hw]
  ring_nf
  rw [hh]
  ring

/-- The two edited categories (erasure vs reveal and opposite reveals)
each cost at least r in the conditional score difference. -/
theorem edit (r costly cheap : ℝ) (hr : 0 ≤ r) (hc : 0 ≤ costly) :
    r*(costly+cheap) ≤ 2*r*costly+r*cheap := by
  nlinarith

/-- Solving the binary recurrence for the next elementary symmetric term. -/
theorem recurrence (z b N j prev cur next : ℝ)
    (identity : z*cur = (j+1)*next + b*j*cur + (N-j+1)*prev)
    (hj : 0 ≤ j) :
    next = ((z-b*j)*cur - (N-j+1)*prev)/(j+1) := by
  apply (eq_div_iff (by linarith : j+1 ≠ 0)).mpr
  linarith

#print axioms extension
#print axioms centered_input
#print axioms centered_output
#print axioms edit
#print axioms recurrence
end Untagged
