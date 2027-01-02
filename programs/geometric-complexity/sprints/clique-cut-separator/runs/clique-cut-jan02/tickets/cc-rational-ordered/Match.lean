import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace OrderedSupports
open Finset

/-- The two ties with one complementary marker force support alignment
    without an assumed upper bound on a pair by a singleton. -/
theorem alignment (x y c d : ℝ)
    (h : |x+c-1| + |y+c-1| < d)
    (sx : x = 0 ∨ d ≤ x) (sy : y = 0 ∨ d ≤ y) :
    (x = 0 ↔ y = 0) := by
  have a := (abs_le.mp (le_refl |x+c-1|))
  have b := (abs_le.mp (le_refl |y+c-1|))
  constructor
  · intro ex
    exact sy.elim id (fun ey => by exfalso; linarith)
  · intro ey
    exact sx.elim id (fun ex => by exfalso; linarith)

/-- From the unused singleton mass, select one good support covering
    enough unused labels, allowing bad supports a small total weight. -/
theorem progress {I : Type*} [Fintype I] (w count : I → ℝ)
    (good : I → Prop) [DecidablePred good] (s m : ℝ)
    (hs : 0 ≤ s) (pw : ∀ i, 0 ≤ w i) (total : ∑ i, w i = 1)
    (maxcount : ∀ i, count i ≤ m)
    (rare : ∑ i, (if good i then 0 else w i*m) < s/12)
    (mass : 7*s/12 ≤ ∑ i, w i*count i) :
    ∃ i, good i ∧ 0 < w i ∧ s/2 < count i := by
  by_contra bad
  have h (i : I) : w i * count i ≤
      w i * (s/2) + (if good i then 0 else w i*m) := by
    by_cases g : good i
    · rw [if_pos g, add_zero]
      rcases (pw i).eq_or_lt with eq | pos
      · simp [← eq]
      apply mul_le_mul_of_nonneg_left _ pos.le
      exact le_of_not_gt (fun a => bad ⟨i, g, pos, a⟩)
    · rw [if_neg g]
      linarith [mul_le_mul_of_nonneg_left (maxcount i) (pw i),
        mul_nonneg (pw i) hs]
  have v := sum_le_sum (s := (univ : Finset I)) (fun i _ => h i)
  rw [sum_add_distrib, ← sum_mul, total] at v
  linarith

#print axioms alignment
#print axioms progress
end OrderedSupports
