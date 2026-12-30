import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AllContinuations

/-- A controller with zero passed coefficient on both open rays
    cannot be replaced in situ by any affine signal majorizing both
    guard inputs. Already two points, depending on the intercept, suffice. -/
theorem no_bypass (a c : ℝ) :
    ¬ ∀ x : ℝ, x/3 ≤ a*x+c ∧ 2*x/3 ≤ a*x+c := by
  intro h
  have pos := (h (6*c+1)).2
  have neg := (h (-(6*c+1))).1
  linarith

theorem guard (x : ℝ) (h : x ≠ 0) :
    x/3 < max 0 x ∧ 2*x/3 < max 0 x := by
  rcases lt_or_gt_of_ne h with z|z
  · rw [max_eq_left z.le]
    constructor <;> linarith
  · rw [max_eq_right z.le]
    constructor <;> linarith

/-- The slack of a threshold cut is itself binary at each word. -/
theorem cut (i j x : ℝ) (hi : i = 0 ∨ i = 1)
    (hj : j = 0 ∨ j = 1) (hx : x = 0 ∨ x = 1) :
    let f := i*(1-j)-i*x+j*x
    f = i*(1-j)*(1-x)+(1-i)*j*x ∧ (f = 0 ∨ f = 1) := by
  dsimp
  constructor
  · ring
  · rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
      rcases hx with rfl | rfl <;> simp

/-- The total length of levels separating two readings gives exactly
    the one-coordinate advantage lost by the chosen word. -/
theorem level_sum (l r x : ℝ)
    (a : ℝ) (left right both : ℝ)
    (hl : left = l-a) (hr : right = r-a)
    (hb : both = max 0 (l-r)) :
    both - left*x + right*x = max 0 (l-r) - (l-r)*x := by
  rw [hl, hr, hb]
  ring

/-- At zero residual and a strict binary control, the two
    comparisons necessarily give the same branch and cancel. -/
theorem binary_pair (tau bit left right : ℝ) (pos : 0 < tau)
    (binary : bit = 0 ∨ bit = 1)
    (hit : 0 < 2*tau*bit-tau → left = 1 ∧ right = 1)
    (miss : 2*tau*bit-tau < 0 → left = 0 ∧ right = 0) :
    left = bit ∧ left-right = 0 := by
  rcases binary with rfl|rfl
  · obtain ⟨h,k⟩ := miss (by linarith)
    simp [h,k]
  · obtain ⟨h,k⟩ := hit (by linarith)
    simp [h,k]

#print axioms no_bypass
#print axioms guard
#print axioms cut
#print axioms level_sum
#print axioms binary_pair
end AllContinuations
