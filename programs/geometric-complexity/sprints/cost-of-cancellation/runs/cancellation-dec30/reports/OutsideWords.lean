import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OutsideWords

/-- A linear price on a row touching the outside word can be read on the bit. -/
theorem crossing (b u x v : ℝ) : b*u + v*(u*x) = u*(b+v*x) := by ring

/-- An extra exposure cannot restore a discarded vertex for small step. -/
theorem refine (p q a b e : ℝ) (gap : e*(b-a) < p-q) :
    q+e*b < p+e*a := by linarith

/-- A nonzero row on one external word detects separation of two spans. -/
theorem separate (witness weight : ℝ) (hw : witness ≠ 0)
    (ha : weight ≠ 0) : weight*witness ≠ 0 := mul_ne_zero ha hw

/-- At a group for which a unique benchmark winner would exceed the
available exception rank, every generic price must leave a tie. -/
theorem mustTie (t k actual exceptional : ℕ) (need : t ≤ actual + k)
    (small : exceptional+k < t) (unique : Prop)
    (implies : unique → actual ≤ exceptional) : ¬ unique := by
  intro h
  have := implies h
  omega

/-- Each uncharged group costs at least t-k in the exception space. -/
theorem groups (a t k c : ℝ) (ha : 0 < a) (hk : k ≤ a*t/4)
    (ht : 0 < t) (small : c ≤ (1-a)*t) (used : (1-a/2)*(t-k) ≤ c)
    (he : a ≤ 1) : False := by
  nlinarith [mul_pos ha ht, mul_le_mul_of_nonneg_left hk
    (show 0 ≤ 1-a/2 by linarith), mul_nonneg (sq_nonneg a) ht.le]

/-- Double counting the word-group incidences. -/
theorem manyGroups (d good : ℝ) (upper : d/2 ≤ good+d/4) :
    d/4 ≤ good := by linarith

/-- For the tractable control the two exterior signs select either the
whole change or none. The prices may approach a tie from either side. -/
theorem onSide (a d : ℝ) (h : 0 ≤ a) (k : 0 ≤ a+d) :
    max 0 (a+d) - max 0 a = d := by rw [max_eq_right k, max_eq_right h]; ring

theorem offSide (a d : ℝ) (h : a ≤ 0) (k : a+d ≤ 0) :
    max 0 (a+d) - max 0 a = 0 := by rw [max_eq_left k, max_eq_left h]; ring

theorem sumControl (u a b : ℝ) :
    max (u+a) b - b = max 0 (u+(a-b)) := by
  rcases le_total (u+a) b with h | h
  · rw [max_eq_right h, max_eq_left (show u+(a-b) ≤ 0 by linarith)]
    ring
  · rw [max_eq_left h, max_eq_right (show 0 ≤ u+(a-b) by linarith)]
    ring

#print axioms crossing
#print axioms refine
#print axioms separate
#print axioms mustTie
#print axioms groups
#print axioms manyGroups
#print axioms onSide
#print axioms offSide
#print axioms sumControl
end OutsideWords
