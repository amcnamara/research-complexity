import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace PairedSlack

/-- One scale works for every generator and every column.  f and e
are worst-case deficits before and after adding the common term. -/
theorem uniformScale {ι : Type*} (s : Finset ι) (f e : ι → ℝ)
    (he : ∀ i ∈ s, 0 ≤ e i) (h : ∀ i ∈ s, e i = 0 → 0 ≤ f i) :
    ∃ B : ℝ, 0 < B ∧ ∀ M ≥ B, ∀ i ∈ s, ∀ x y : ℝ,
      f i ≤ x → e i ≤ y → 0 ≤ x + M*y := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert a s ha ih =>
    obtain ⟨L, hL, prev⟩ := ih
      (fun i hi => he i (Finset.mem_insert_of_mem hi))
      (fun i hi => h i (Finset.mem_insert_of_mem hi))
    refine ⟨max L (-f a / e a), lt_of_lt_of_le hL (le_max_left _ _), ?_⟩
    intro M hM i hi x y hx hy
    have hm := (max_le_iff.mp hM)
    rcases Finset.mem_insert.mp hi with rfl | hi
    · have hm0 : 0 ≤ M := le_trans hL.le hm.1
      have hea := he i (Finset.mem_insert_self _ _)
      have hmul := mul_le_mul_of_nonneg_left hy hm0
      rcases hea.eq_or_lt with hz | hp
      · have hf := h i (Finset.mem_insert_self _ _) hz.symm
        exact add_nonneg (le_trans hf hx) (mul_nonneg hm0 (le_trans hea hy))
      · have hr := (div_le_iff₀ hp).mp hm.2
        linarith
    · exact prev M hm.1 i hi x y hx hy

/-- Nonnegative values on generators pass to their whole cone. -/
theorem extendScale {ι : Type*} (s : Finset ι) (x y c : ι → ℝ) (M : ℝ)
    (hc : ∀ i ∈ s, 0 ≤ c i) (h : ∀ i ∈ s, 0 ≤ x i + M*y i) :
    0 ≤ ∑ i ∈ s, c i * (x i + M*y i) :=
  Finset.sum_nonneg fun i hi => mul_nonneg (hc i hi) (h i hi)

/-- At an exact absolute value the two inequalities restrict the
selector to the appropriate endpoint. This includes the zero tie. -/
theorem mask (a z s r : ℝ) (hz : z = |a|) (hs : 0 ≤ s)
    (hr : s ≤ r) (hp : s ≤ z+a) (hn : r-s ≤ z-a) :
    (0 ≤ a ∧ s = r) ∨ (a ≤ 0 ∧ s = 0) := by
  rcases le_total 0 a with h | h
  · rw [abs_of_nonneg h] at hz
    exact Or.inl ⟨h, by linarith⟩
  · rw [abs_of_nonpos h] at hz
    exact Or.inr ⟨h, by linarith⟩

#print axioms uniformScale
#print axioms extendScale
#print axioms mask

end PairedSlack
