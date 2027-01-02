import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleSpans
open Finset

/-- A corrupted coordinate in a measuring set determines that set uniquely. -/
theorem contaminated {ι κ : Type*} (bad : Finset ι) (S : ι → Set κ) (D : Finset κ)
    (disjoint : ∀ i j, ∀ x ∈ S i, x ∈ S j → i = j)
    (hit : ∀ i ∈ bad, ∃ x ∈ S i, x ∈ D) :
    bad.card ≤ D.card := by
  classical
  obtain hempty | ⟨i, hi⟩ := bad.eq_empty_or_nonempty
  · simp [hempty]
  obtain ⟨x, _, _⟩ := hit i hi
  haveI : Nonempty κ := ⟨x⟩
  choose! f h g using hit
  exact card_le_card_of_injOn f (fun i hi => g i hi)
    (fun i hi j hj e => disjoint i j _ (h i hi) (e.symm ▸ h j hj))

/-- Subtract the background at an unmeasured coordinate using any
measuring basis with zero contamination. -/
theorem recover {ι : Type*} (S : Finset ι) (w b v : ι → ℝ) (z x : ℝ)
    (span : z = ∑ i ∈ S, w i * b i)
    (clean : ∀ i ∈ S, v i = 0) :
    (z+x) - ∑ i ∈ S, w i * (b i + v i) = x := by
  have eq : ∑ i ∈ S, w i * (b i + v i) = ∑ i ∈ S, w i * b i :=
    sum_congr rfl (fun i hi => by rw [clean i hi, add_zero])
  rw [eq, ← span]
  ring

/-- A charged triple may lose one of its pairs. The unhalved
incidence still dominates its mass at every label. -/
theorem incident (a b c w : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : (w ≤ a ∧ w ≤ b) ∨ (w ≤ a ∧ w ≤ c) ∨ (w ≤ b ∧ w ≤ c)) :
    w ≤ a+b ∧ w ≤ a+c ∧ w ≤ b+c := by
  rcases h with h|h|h <;> obtain ⟨_, _⟩ := h <;> constructor
  all_goals first | linarith | constructor <;> linarith

/-- At least one extra hit makes the padded cut loss a nonnegative
combination of the mass, old hit count and old pair count. -/
theorem padding (j d : ℝ) (hd : 1 ≤ d) (hgap : d = 1 ∨ 2 ≤ d) :
    (d+j-1)*(d+j-2)/2 =
      (d-1)*(d-2)/2 + (d-1)*j + j*(j-1)/2 ∧
      0 ≤ d-1 ∧ 0 ≤ (d-1)*(d-2)/2 := by
  refine ⟨by ring, by linarith, ?_⟩
  rcases hgap with h|h
  · rw [h]
    norm_num
  · exact div_nonneg (mul_nonneg (by linarith) (by linarith)) (by norm_num)

#print axioms contaminated
#print axioms recover
#print axioms incident
#print axioms padding
end TripleSpans
