import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace DirectOptional

variable {I : Type*}

theorem endpointBox (x δ m : ℝ) (h : 0 ≤ x+δ*m) (h' : x-δ*m ≤ 0) :
    |x| ≤ δ*m := by
  rw [abs_le]
  constructor <;> linarith

def tent (x : ℝ) := min x (1-x)

theorem tentConcave (s : Finset I) (w x : I → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hs : ∑ i ∈ s, w i = 1) :
    ∑ i ∈ s, w i * tent (x i) ≤ tent (∑ i ∈ s, w i*x i) := by
  apply le_min
  · exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (min_le_left _ _) (hw i hi))
  · have h : ∑ i ∈ s, w i * tent (x i) ≤ ∑ i ∈ s, w i * (1-x i) :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (min_le_right _ _) (hw i hi))
    simpa only [mul_sub, mul_one, Finset.sum_sub_distrib, hs] using h

theorem corner (s : Finset I) (x : I → ℝ) (box : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) :
    ∑ i ∈ s, tent (x i) = 0 ↔ ∀ i ∈ s, x i = 0 ∨ x i = 1 := by
  have hn : ∀ i ∈ s, 0 ≤ tent (x i) :=
    fun i hi => le_min (box i hi).1 (sub_nonneg.mpr (box i hi).2)
  rw [Finset.sum_eq_zero_iff_of_nonneg hn]
  constructor
  · intro h i hi
    have hz := h i hi
    unfold tent at hz
    rcases le_total (x i) (1-x i) with hl | hl
    · exact Or.inl ((min_eq_left hl).symm.trans hz)
    · rw [min_eq_right hl] at hz
      exact Or.inr (by linarith)
  · intro h i hi
    rcases h i hi with ht | ht <;> simp [tent, ht]

-- A positive facet slack forces some positive weight off the facet.
theorem offFacet (s : Finset I) (w a ψ : I → ℝ) (z : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hp : ∀ i ∈ s, 0 ≤ ψ i)
    (ha : ∀ i ∈ s, 0 < a i → 0 < ψ i)
    (h : 0 < ∑ i ∈ s, w i*a i) (hc : ∑ i ∈ s, w i*ψ i ≤ z) : 0 < z := by
  apply lt_of_lt_of_le _ hc
  apply Finset.sum_pos' (fun i hi => mul_nonneg (hw i hi) (hp i hi))
  by_contra! h'
  have hn : ∑ i ∈ s, w i*a i ≤ 0 := by
    apply Finset.sum_nonpos
    intro i hi
    rcases (hw i hi).eq_or_lt with e | hwi
    · simp [← e]
    · apply mul_nonpos_of_nonneg_of_nonpos hwi.le
      by_contra! hp'
      exact not_lt_of_ge (h' i hi) (mul_pos hwi (ha i hi hp'))
  exact not_lt_of_ge hn h

theorem threshold (s : Finset I) (f : I → ℝ) (hf : ∀ i ∈ s, 0 < f i) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ i ∈ s, ε ≤ f i := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, zero_lt_one, by simp⟩
  | @insert i s _ ih =>
    obtain ⟨ε, he, h⟩ := ih (fun j hj => hf j (Finset.mem_insert_of_mem hj))
    refine ⟨min ε (f i), lt_min he (hf i (Finset.mem_insert_self _ _)), ?_⟩
    intro j hj
    rcases Finset.mem_insert.mp hj with rfl | hj
    · exact min_le_right _ _
    · exact (min_le_left _ _).trans (h j hj)

#print axioms endpointBox
#print axioms tentConcave
#print axioms corner
#print axioms offFacet
#print axioms threshold
end DirectOptional
