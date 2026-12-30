import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ModeCap

def cap (s b h r : ℝ) := min s (b - h + 2 * max r 0)

theorem safe {s b h r v : ℝ} (hl : b-h ≤ v) (hc : 0 < r → s = v) :
    cap s b h r ≤ v := by
  unfold cap
  by_cases hp : 0 < r
  · exact le_trans (min_le_left _ _) (hc hp).le
  · rw [max_eq_right (le_of_not_gt hp)]
    exact le_trans (min_le_right _ _) (by linarith)

theorem tight {s b h r v : ℝ} (hu : v ≤ b+h) (hh : 0 ≤ h)
    (hc : 0 < r → s = v) (hr : h < r) : cap s b h r = v := by
  have hr' : 0 < r := lt_of_le_of_lt hh hr
  unfold cap
  rw [hc hr', max_eq_left hr'.le]
  exact min_eq_left (by linarith)

theorem cover {g b h r v s : ℝ} (hu : v ≤ b+h) (hh : 0 ≤ h)
    (hc : 0 < r → s = v) (hm : cap s b h r ≤ g)
    (ht : 0 < max (r-h) (g-b-h)) : v ≤ g := by
  rcases lt_max_iff.mp ht with h₁ | h₂
  · rw [tight hu hh hc (by linarith)] at hm
    exact hm
  · linarith

theorem bypass {f g d : ℝ} (hg : g ≤ f) (hd : 0 ≤ d)
    (he : 0 < d → g = f) :
    f-d + max (g-f+d) 0 = f ∧ (0 < d → 0 < g-f+d) := by
  rcases hd.eq_or_lt with h | h
  · rw [← h, max_eq_right (by linarith : g-f+0 ≤ 0)]
    constructor
    · linarith
    · intro h'
      linarith
  · rw [he h, max_eq_left (by linarith : 0 ≤ f-f+d)]
    constructor
    · linarith
    · intro
      linarith

theorem zeroLoad (a : ℝ) :
    a + (-1:ℝ)*1*a = 0 ∧ (-1:ℝ)*a + 1*1*a = 0 := by
  constructor <;> linarith

#print axioms safe
#print axioms tight
#print axioms cover
#print axioms bypass
#print axioms zeroLoad
end ModeCap
