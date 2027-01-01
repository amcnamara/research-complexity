import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Scalar margins for three-mask blends. See levels.md.
R is the scalar list, D an observed entry attaining each maximum.
The last possible transition is used only in the contradiction. -/
namespace ThreeMask

theorem eight (u b : ℝ) (R D : ℕ → ℝ) (band : ℕ → Fin 8)
    (hb : 0 < b) (hu : 2*u < b)
    (same : ∀ i j, band i = band j → D i ≤ D j + 2*u)
    (start : b ≤ R 0)
    (high : ∀ j, 2*b ≤ R j → b ≤ R (j+1))
    (entry : ∀ j, R j ≤ D j)
    (step : ∀ j, R (j+1) ≤ R j - D (j+1)) :
    ∃ i < 8, b ≤ R i ∧ R i < 2*b := by
  by_contra hn
  have lower : ∀ j ≤ 8, b ≤ R j := by
    intro j
    induction j with
    | zero => exact fun _ => start
    | succ j ih =>
      intro hj
      apply high
      exact le_of_not_gt (fun lt => hn ⟨j, by omega, ih (by omega), lt⟩)
  have gap : ∀ i j, i < j → j ≤ 8 → D j + b ≤ D i := by
    intro i j
    induction j with
    | zero => omega
    | succ j ih =>
      intro hij h8
      have one : D (j+1) + b ≤ D j := by
        linarith [lower (j+1) h8, step j, entry j]
      by_cases h : i = j
      · simpa [h] using one
      · linarith [ih (by omega) (by omega)]
  obtain ⟨i, j, ne, he⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun a : Fin 9 => band a.val) (by simp)
  change band i.val = band j.val at he
  rcases lt_or_gt_of_ne ne with h | h
  · linarith [gap i.val j.val h (by omega), same _ _ he]
  · linarith [gap j.val i.val h (by omega), same _ _ he.symm]

/-- A prefix of up to three failures, padded with trailing zeroes. -/
theorem light (x y z u : ℝ) (hx : x ≤ 8*u) (hy : y ≤ 2*x+8*u)
    (hz : z ≤ 2*(x+y)+8*u) : x+y+z ≤ 104*u := by
  linarith

theorem next (x y total u : ℝ) (hx : 8*u < x)
    (ht : total ≤ 2*x) (hy : y ≤ 2*total+8*u) : y < 5*x := by
  linarith

/-- b is the smallest observed distance across classes. -/
theorem cut (w m p u b : ℝ) (hp : 0 ≤ p) (hu : 0 ≤ u) (hm : 2*p+8*u < m)
    (hw : w ≤ 25*m) (hb : m-u ≤ b) :
    7*u < b ∧ p+u < b/2 ∧ w/500 ≤ b/10 := by
  constructor
  · linarith
  constructor <;> linarith

theorem thresholds (w b R : ℝ) (hb : w/500 ≤ b/10) (h : b ≤ R) (h' : R < 2*b) :
    (b/2+w/500 ≤ 2*R/5 ∧ 2*R/5 ≤ b-w/500) ∨
    (b/2+w/500 ≤ 3*R/5 ∧ 3*R/5 ≤ b-w/500) := by
  by_cases hR : 3*b ≤ 2*R
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- Cost left after the interval changes in the permutation product. -/
theorem reserve (b : ℝ) (hb : 3 ≤ b) :
    512*(2*b-1) ≤ 2048*(b-1)*(b-2) - 2*b*(b-1) := by
  nlinarith [sq_nonneg (b-3)]

#print axioms eight
#print axioms light
#print axioms next
#print axioms cut
#print axioms thresholds
#print axioms reserve
end ThreeMask
