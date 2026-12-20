import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace HeaderHierarchy

/-- The labels may be chosen anew at each request and table. -/
theorem collision (L : ℕ) (modal : Fin (L+1) → Fin L) :
    ∃ i j, i ≠ j ∧ modal i = modal j := by
  by_contra h
  have hi : Function.Injective modal := by
    intro i j he
    by_contra hn
    exact h ⟨i,j,hn,he⟩
  have hcard := Fintype.card_le_of_injective modal hi
  simp at hcard

/-- A quantized frequency T has an upper edge t. Only a word
requiring the refinement must approach the specified type. -/
theorem estimate (a g c T t u : ℝ)
    (ha : 0 ≤ a) (hu : 0 ≤ u) (hg : g ≤ 1)
    (err : -u ≤ T - (a+g) ∧ T - (a+g) ≤ u)
    (bin : T+u ≤ t ∧ t ≤ T+2*u)
    (need : c < g ∧ a ≤ u) :
    g ≤ min 1 (max c t) ∧ min 1 (max c t) ≤ g + 4*u := by
  constructor
  · exact le_min hg (le_max_of_le_right (by linarith))
  · exact min_le_of_right_le (max_le (by linarith) (by linarith))

/-- Forward ceiling after the redraw. Noise e flips both kinds of
letters; z is the allowance for the per-site header bits. -/
theorem ceiling (a g e b c q z : ℝ) (he : e < 1) (hg : 0 < g)
    (budget : (1-e)*(a+g*q)+(1+b)*(1-((1-e)*a+e*(1-a))) ≤ 1+b+c+z) :
    q ≤ (c+z+(1+b)*((1-e)*a+e*(1-a))-(1-e)*a)/((1-e)*g) := by
  rw [le_div_iff₀ (mul_pos (sub_pos.mpr he) hg)]
  linarith only [budget]

/-- Uniform linear gain in the false-positive spacing. -/
theorem spacing (x y c : ℝ) (hx : 0 < x) (hy : x < y)
    (h1 : y ≤ 1) (hc : 0 < c) :
    c*(y-x) ≤ c/x-c/y := by
  have hy' := hx.trans hy
  have h : x*y ≤ 1 := (mul_le_of_le_one_right hx.le h1).trans (hy.le.trans h1)
  have hmul := mul_le_mul_of_nonneg_left h
    (mul_nonneg hc.le (sub_nonneg.mpr hy.le))
  rw [div_sub_div _ _ hx.ne' hy'.ne', le_div_iff₀ (mul_pos hx hy')]
  linarith only [hmul]

#print axioms collision
#print axioms estimate
#print axioms ceiling
#print axioms spacing
end HeaderHierarchy
