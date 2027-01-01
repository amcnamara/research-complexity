import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace DirectMarked
open Finset

/-- A single first violation serves the whole face when every later
violation also disappears at its zero scale. -/
theorem oneScale {X : Type*} (x : X) (g : X → ℝ)
    (a : ℝ) (ha : 0 ≤ a) (neg : 0 < a → g x < 0)
    (zero : a = 0 → ∀ i, 0 ≤ g i) :
    (∀ i, 0 ≤ g i) ↔ a = 0 := by
  refine ⟨fun h => ?_, zero⟩
  by_contra hn
  exact not_lt.mpr (h x) (neg (lt_of_le_of_ne ha (Ne.symm hn)))

/-- One coefficient simultaneously over the finite generator-vertex pairs,
without a positivity requirement on the off-graph scale readings. -/
theorem common {I : Type*} (s : Finset I) (t a : I → ℝ)
    (ht : ∀ i ∈ s, 0 ≤ t i)
    (hz : ∀ i ∈ s, t i = 0 → a i = 0) :
    ∃ e : ℝ, 0 < e ∧ ∀ i ∈ s, 0 ≤ t i - e * a i := by
  classical
  let f : I → ℝ := fun i => if 0 < a i then t i / a i else 1
  by_cases h : s.Nonempty
  · obtain ⟨j,hj,least⟩ := exists_min_image s f h
    have hf : 0 < f j := by
      dsimp [f]
      split
      · rename_i hjp
        exact div_pos (lt_of_le_of_ne (ht j hj)
          (fun e => (ne_of_gt hjp) (hz j hj e.symm))) hjp
      · norm_num
    refine ⟨f j, hf, ?_⟩
    intro i hi
    by_cases hp : 0 < a i
    · have le := least i hi
      rw [show f i = t i / a i by simp [f,hp]] at le
      exact sub_nonneg.mpr ((le_div_iff₀ hp).mp le)
    · exact sub_nonneg.mpr ((mul_nonpos_of_nonneg_of_nonpos hf.le
        (not_lt.mp hp)).trans (ht i hi))
  · refine ⟨1, one_pos, ?_⟩
    exact fun i hi => (h ⟨i, hi⟩).elim

/-- Positivity of the gate flows means zero total gap forces zero
on every selected side, including when other gates tie. -/
theorem tight {I : Type*} (s : Finset I) (w a : I → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (ha : ∀ i ∈ s, 0 ≤ a i)
    (h : (∑ i ∈ s, w i * a i) = 0) :
    ∀ i ∈ s, a i = 0 := by
  intro i hi
  have hle := single_le_sum (f := fun j => w j * a j)
    (fun j hj => mul_nonneg (hw j hj).le (ha j hj)) hi
  rw [h] at hle
  exact le_antisymm (nonpos_of_mul_nonpos_right hle (hw i hi)) (ha i hi)

theorem flag (a b : ℝ) (h : 1 ≤ a+b) (hzero : b ≤ 0) : 0 < a := by
  linarith

/-- Normalization in the reverse implication at a positive scale. -/
theorem cap (a x b : ℝ) (ha : 0 < a) (hx : x ≤ a)
    (hb : b = 0 ∨ b = 1) (h : b = 0 → x ≤ 0) :
    x/a ≤ b := by
  rw [div_le_iff₀ ha]
  rcases hb with h₁ | h₁
  · rw [h₁, zero_mul]
    exact h h₁
  · rw [h₁, one_mul]
    exact hx

#print axioms oneScale
#print axioms common
#print axioms tight
#print axioms flag
#print axioms cap
end DirectMarked
