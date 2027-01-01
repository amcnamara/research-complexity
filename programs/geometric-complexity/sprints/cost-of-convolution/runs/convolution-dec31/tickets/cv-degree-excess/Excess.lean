import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Arithmetic for the bounded-excess comparison. -/
namespace Excess

open Finset

/-- The four nonnegative masses and the estimate used for both layer bounds. -/
theorem pair_section (p r : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1)
    (hr : 0 ≤ r) (hs : r ≤ 1) :
    let z := max 0 (p+r-1)
    0 ≤ z ∧ z ≤ p ∧ z ≤ r ∧ 0 ≤ 1-p-r+z ∧ 2*z ≤ p+r := by
  dsimp
  rcases le_total 0 (p+r-1) with h | h
  · rw [max_eq_right h]
    constructor
    · exact h
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  · rw [max_eq_left h]
    refine ⟨le_rfl, hp, hr, ?_, ?_⟩ <;> linarith

/-- Each forced equality outside the designated cells consumes another row. -/
theorem free_cell {α : Type} [DecidableEq α] {cells I : Finset α} {j : α}
    (small : I.card ≤ cells.card) (listed : j ∈ I) (outside : j ∉ cells) :
    ∃ i ∈ cells, i ∉ I := by
  by_contra! h
  have sub : cells ⊆ I := fun i hi => h i hi
  exact not_lt_of_ge small (card_lt_card ⟨sub, fun back => outside (back listed)⟩)

/-- A positive change of both heights and one mass at an intermediate layer.
The other masses remain zero. The aggregate bounds at the ridge have slack. -/
theorem ridge_escape (p r t : ℝ) (hp : 0 < p) (hr : 0 < r) (low : 0 < t)
    (high : t < 1) :
    ∃ e : ℝ, 0 < e ∧ e < p ∧ e < r ∧ e < 1/4 ∧
      3*e/2 < e+t ∧ 3*e/2 < e+1-t := by
  obtain ⟨e, he, bound⟩ := exists_between
    (show (0:ℝ) < min (min p r) (min (1/4) (min t (1-t))) from
      lt_min (lt_min hp hr) (lt_min (by norm_num) (lt_min low (by linarith))))
  simp only [lt_min_iff] at bound
  rcases bound with ⟨⟨a,b⟩,c,d,f⟩
  exact ⟨e, he, a, b, c, by linarith, by linarith⟩

/-- At the endpoint of a ridge, any list missing at least one of the two
marker rows can be preserved while lifting into the interior. -/
theorem short_ridge (V T : Prop) (not_both : ¬(V ∧ T)) (e : ℝ)
    (pos : 0 < e) (small : e < 1/8) :
    ∃ v t : ℝ, e ≤ v ∧ v < 1/4 ∧ 0 ≤ t ∧ t < 1 ∧
      (V → v = e) ∧ (T → t = 0) ∧ v+t = 3*e/2 ∧ 3*e/2 < e+1-t := by
  by_cases ht : T
  · refine ⟨3*e/2, 0, ?_, ?_, le_rfl, by norm_num,
      fun hv => (not_both ⟨hv,ht⟩).elim, fun _ => rfl, ?_, ?_⟩ <;> linarith
  · refine ⟨e, e/2, le_rfl, ?_, ?_, ?_, fun _ => rfl,
      fun h => (ht h).elim, ?_, ?_⟩ <;> linarith

/-- The chart displacement misses zero wherever the bump is positive. -/
theorem chart_shift (s t b : ℝ) (positive : 0 < b)
    (side : (0 ≤ s ∧ t = 0) ∨ (s ≤ 0 ∧ t = 1)) :
    s + b*(1-2*t) ≠ 0 := by
  rcases side with ⟨h, rfl⟩ | ⟨h, rfl⟩ <;> intro contra <;> linarith

/-- A two-sign table has no mixed difference exactly when it is a sum of
a constant and the two signed terms. Nonnegativity controls their absolute sum. -/
theorem pair_table (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (zero : a+d = b+c) :
    ∃ m x y : ℝ, a = m+x+y ∧ b = m+x-y ∧ c = m-x+y ∧ d = m-x-y ∧ |x|+|y| ≤ m := by
  let m := (a+b+c+d)/4
  let x := (a+b-c-d)/4
  let y := (a-b+c-d)/4
  refine ⟨m,x,y,?_,?_,?_,?_,?_⟩
  · dsimp [m,x,y]; linarith
  · dsimp [m,x,y]; linarith
  · dsimp [m,x,y]; linarith
  · dsimp [m,x,y]; linarith
  rcases le_total 0 x with hx | hx <;> rcases le_total 0 y with hy | hy
  · rw [abs_of_nonneg hx, abs_of_nonneg hy]
    dsimp [x,y,m]; linarith
  · rw [abs_of_nonneg hx, abs_of_nonpos hy]
    dsimp [x,y,m]; linarith
  · rw [abs_of_nonpos hx, abs_of_nonneg hy]
    dsimp [x,y,m]; linarith
  · rw [abs_of_nonpos hx, abs_of_nonpos hy]
    dsimp [x,y,m]; linarith

#print axioms pair_section
#print axioms free_cell
#print axioms ridge_escape
#print axioms short_ridge
#print axioms chart_shift
#print axioms pair_table
end Excess
