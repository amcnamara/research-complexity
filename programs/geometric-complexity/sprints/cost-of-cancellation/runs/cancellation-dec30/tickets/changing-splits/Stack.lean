import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChangingStacks
open Finset

/-- Total positive decreases dominate each net decrease. -/
theorem dropBound {ι : Type} [Fintype ι] (b x : ι → ℝ) :
    (∑ i, b i) - (∑ i, x i) ≤ ∑ i, max (b i - x i) 0 := by
  rw [← sum_sub_distrib]
  exact sum_le_sum fun _ _ => le_max_left _ _

/-- The same base payments cover both decreases. -/
theorem overlap {ι : Type} [Fintype ι] (a b c : ι → ℝ) (u v g : ℝ)
    (ha : ∀ i, a i ≤ c i) (hb : ∀ i, b i ≤ c i)
    (hu : u ≤ ∑ i, a i) (hv : v ≤ ∑ i, b i) (hg : ∑ i, c i ≤ u+v-g) :
    g ≤ ∑ i, min (a i) (b i) := by
  have h : (∑ i, a i) + (∑ i, b i) ≤
      (∑ i, c i) + ∑ i, min (a i) (b i) := by
    rw [← sum_add_distrib, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rcases le_total (a i) (b i) with hi | hi
    · rw [min_eq_left hi]
      linarith [hb i]
    · rw [min_eq_right hi]
      linarith [ha i]
  linarith

/-- A box corner outside the body bounds absolute variation even
when the coordinate changes are redistributed after the row is known. -/
theorem variation {ι : Type} [Fintype ι] (a b : ι → ℝ) (s u v g : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hu : ∑ i, a i = s-u) (hv : ∑ i, b i = s-v)
    (hg : s ≤ u+v-g) :
    ∑ i, |a i - b i| ≤ u+v-2*g := by
  have h : ∑ i, |a i - b i| ≤ (∑ i, a i) + ∑ i, b i := by
    rw [← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rw [abs_le]
    constructor <;> linarith [ha i, hb i]
  linarith

/-- Eliminate the two adjustable totals in the supporting inequality.
Here l is MK, d is the deficit at h, t is the mark count and
r is the count omitting both labels. -/
theorem gap (x y e f k k₀ h h₀ l m d a t r u v : ℝ)
    (hl : 0 ≤ l) (hd : d = 1+h₀-h)
    (hk : a ≤ k-k₀+t+m*d)
    (hxy : x+y ≤ e+f+u+v+2*m*d+l*(a+r)) :
    x+y-l*k+(2*m+m*l)*h ≤ (e+l*t)+(f+l*t)-l*k₀+(2*m+m*l)*h₀ -
      (l*(t-r)-(u+v)-(2*m+m*l)) := by
  rw [hd] at hk hxy
  linarith [mul_le_mul_of_nonneg_left hk hl]

#print axioms dropBound
#print axioms overlap
#print axioms variation
#print axioms gap
end ChangingStacks
