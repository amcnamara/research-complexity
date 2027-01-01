import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Guards

-- The centered remapping used when h < 0 preserves every edge sign.
theorem edge_sign (g : ℝ → ℝ) (inc : StrictMono g)
    (odd : ∀ x, g (-x) = -g x) (s t : ℝ) :
    (-s-t ≤ 0 ↔ -g s-g t ≤ 0) ∧ (0 ≤ -s-t ↔ 0 ≤ -g s-g t) := by
  have left := inc.le_iff_le (a := -s) (b := t)
  have right := inc.le_iff_le (a := t) (b := -s)
  rw [odd s] at left right
  refine ⟨?_, ?_⟩
  · rw [sub_nonpos, sub_nonpos, left]
  · rw [sub_nonneg, sub_nonneg, right]

-- Sum contacts force equality on both components for the same point.
theorem shared (a b x y : ℝ) (hx : x ≤ a) (hy : y ≤ b) (h : x+y = a+b) :
    x = a ∧ y = b := by
  constructor <;> linarith

-- Both endpoint choices at an actual node tie are allowed.
theorem legal (u v t : ℝ) (hu : u ≤ 1) (hv : 0 ≤ v)
    (node : 0 < u → 0 ≤ t) (old : v < 1 → t + 5 ≤ 0) :
    u ≤ v := by
  by_cases h : 0 < u
  · have good := node h
    have hv' := le_of_not_gt (show ¬ v < 1 from fun H => by linarith [old H])
    exact le_trans hu hv'
  · exact le_trans (le_of_not_gt h) hv

theorem incompatible (u v t p : ℝ) (hp : 0 < p) (ht : 0 < t) (bound : t ≤ p)
    (node : 0 < t → u = 1) (old : t-5*p < 0 → v = 0) :
    ¬ u ≤ v := by
  rw [node ht, old (by linarith)]
  exact not_le.mpr zero_lt_one

#print axioms edge_sign
#print axioms shared
#print axioms legal
#print axioms incompatible
end Guards
