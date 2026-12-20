import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountFeedback

/-- Scalar form of the summed squared norm difference at the projected step. -/
theorem change (v w d : ℝ) :
    (v+d)^2 + (w-d)^2 - (v^2+w^2) = 2*d*(d-(w-v)) := by ring

/-- Rounding on opposite signs keeps the fiber swap an involution. -/
theorem swap (v w d e : ℝ) (opp : e = -d) :
    v+d+e = v ∧ w-d-e = w := by
  constructor <;> linarith

/-- Variance-weighted allocation across two rows. Moving an additional
amount h within the kernel changes the squared cost by a nonnegative term. -/
theorem weighted {a b d u v h : ℝ} (ha : 0 < a) (hb : 0 < b)
    (sum : u+v=d) (normal : a*u=b*v) :
    a*(u+h)^2 + b*(d-u-h)^2 = a*u^2 + b*v^2 + (a+b)*h^2 ∧
    a*u^2 + b*v^2 ≤ a*(u+h)^2 + b*(d-u-h)^2 := by
  have eq : a*(u+h)^2 + b*(d-u-h)^2 = a*u^2 + b*v^2 + (a+b)*h^2 := by
    rw [← sum]
    nlinarith [congrArg (fun z : ℝ => z*h) normal]
  exact ⟨eq, by rw [eq]; exact le_add_of_nonneg_right (mul_nonneg (add_pos ha hb).le (sq_nonneg _))⟩

#print axioms change
#print axioms swap
#print axioms weighted
end CountFeedback
