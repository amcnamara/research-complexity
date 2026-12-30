import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChangingSplits
open Finset

/-- Both equality cases at a paid slot imply disjointness. -/
theorem disjoint (x y : ℝ) (hp : |x+y| = |x|+|y|)
    (hm : |x-y| = |x|+|y|) : x = 0 ∨ y = 0 := by
  have h : |x+y|^2 = |x-y|^2 := by rw [hp, hm]
  rw [sq_abs, sq_abs] at h
  exact mul_eq_zero.mp (show x*y = 0 by nlinarith)

/-- Tight nonnegative total forces slotwise equality. -/
theorem tight {ι : Type} [Fintype ι] (a b : ι → ℝ) (h : ∀ i, a i ≤ b i)
    (tot : ∑ i, a i = ∑ i, b i) (i : ι) : a i = b i := by
  have h0 : ∑ j, (b j - a j) = 0 := by rw [sum_sub_distrib, tot, sub_self]
  have hi := single_le_sum (f := fun j => b j - a j)
    (fun j _ => sub_nonneg.mpr (h j)) (mem_univ i)
  change b i - a i ≤ ∑ j, (b j - a j) at hi
  rw [h0] at hi
  exact le_antisymm (h i) (sub_nonpos.mp hi)

/-- At any slot in the common direction the correction to the other
leader must vanish, since both versions are disjoint there. -/
theorem leader (a b d : ℝ) (h : a = 0 ∨ b = 0) (k : a = 0 ∨ b+d = 0) :
    a = 0 ∨ d = 0 := by
  rcases h with h|h
  · exact Or.inl h
  rcases k with k|k
  · exact Or.inl k
  · exact Or.inr (by linarith)

/-- A disjoint correction cannot preserve the norm at a positive slot. -/
theorem correction (a d r : ℝ) (hr : 0 < r) (sep : a = 0 ∨ d = 0)
    (he : r*|a+d| = r*|a|) : d = 0 := by
  rcases sep with rfl|h
  · simp only [zero_add, abs_zero, mul_zero] at he
    exact abs_eq_zero.mp ((mul_eq_zero.mp he).resolve_left hr.ne')
  · exact h

/-- A coordinate interval recovers the entire absolute payment,
including arbitrary mixed signs and ties in the row. -/
theorem interval (w l u s : ℝ) :
    max w 0 * (u-s) + max (-w) 0 * (s-l) =
    max w 0 * u - max (-w) 0 * l - w*s := by
  rcases le_total 0 w with h|h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
    ring
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
    ring

/-- Endpoint taking in a slot with a nonnegative coefficient. -/
theorem endpoint (r v l x : ℝ) (h : 0 ≤ r*v) (hl : l ≤ x) (c : ℝ) :
    r*(c+v*l) ≤ r*(c+v*x) := by
  nlinarith [mul_nonneg h (sub_nonneg.mpr hl)]

#print axioms disjoint
#print axioms tight
#print axioms leader
#print axioms correction
#print axioms interval
#print axioms endpoint

end ChangingSplits
