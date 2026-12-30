import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace OverlappingColumns

open Finset

variable {ι : Type*} [DecidableEq ι]

/-- A single class of signs avoids all unbalanced choices. -/
theorem abundant (F bad : Finset (Finset ι)) (h : bad.card < F.card) :
    ∃ U, F.Shatters U ∧ U ∉ bad := by
  by_contra hnone
  have hsub : F.shatterer ⊆ bad := by
    intro U hu
    by_contra hx
    exact hnone ⟨U, mem_shatterer.mp hu, hx⟩
  exact (not_le.mpr h) ((card_le_card_shatterer F).trans (card_le_card hsub))

def halfDiff (a b : Finset ι) (i : ι) : ℝ :=
  (if i ∈ a then 1 else 0) - (if i ∈ b then 1 else 0)

/-- For each dual vector the signs can be chosen anew from this
same class. A diameter bound is needed on every pair in it. -/
theorem mass (F : Finset (Finset ι)) (U W : Finset ι) (v : ι → ℝ)
    (hs : F.Shatters U)
    (h : ∀ a ∈ F, ∀ b ∈ F,
      (∑ i ∈ U, v i * halfDiff a b i) + (∑ i ∈ W, v i * halfDiff a b i) ≤
        ((∑ i ∈ U, |v i|) + (∑ i ∈ W, |v i|))/4) :
    (∑ i ∈ U, |v i|) ≤ 2 * (∑ i ∈ W, |v i|) := by
  obtain ⟨a, ha, ea⟩ := hs (filter_subset (fun i => 0 ≤ v i) U)
  obtain ⟨b, hb, eb⟩ := hs (filter_subset (fun i => ¬ 0 ≤ v i) U)
  have exactOn : (∑ i ∈ U, v i * halfDiff a b i) = ∑ i ∈ U, |v i| := by
    refine sum_congr rfl ?_
    intro i hi
    have pa : i ∈ a ↔ 0 ≤ v i := by
      simpa [hi] using (show i ∈ U ∩ a ↔ i ∈ U.filter (fun j => 0 ≤ v j) by rw [ea])
    have pb : i ∈ b ↔ ¬ 0 ≤ v i := by
      simpa [hi] using (show i ∈ U ∩ b ↔ i ∈ U.filter (fun j => ¬ 0 ≤ v j) by rw [eb])
    by_cases hn : 0 ≤ v i
    · simp [halfDiff, pa, pb, hn, abs_of_nonneg hn]
    · simp [halfDiff, pa, pb, hn, abs_of_neg (lt_of_not_ge hn)]
  have rest : (∑ i ∈ W, -|v i|) ≤ ∑ i ∈ W, v i * halfDiff a b i := by
    refine sum_le_sum ?_
    intro i hi
    have h1 := le_abs_self (v i)
    have h2 := neg_le_abs (v i)
    by_cases ha' : i ∈ a <;> by_cases hb' : i ∈ b <;>
      simp [halfDiff, ha', hb'] <;> linarith
  rw [sum_neg_distrib] at rest
  have nonneg : 0 ≤ ∑ i ∈ W, |v i| := sum_nonneg fun _ _ => abs_nonneg _
  linarith [h a ha b hb]

/-- The support available from complementary payments pays every
balanced change in the small block. -/
theorem pay (s capacity inside outside : ℝ) (hs : 0 ≤ s)
    (ho : 0 ≤ outside) (hm : inside ≤ 2 * outside) (hp : 2*s ≤ capacity) :
    s*inside ≤ capacity*outside := by
  linarith [mul_le_mul_of_nonneg_left hm hs, mul_le_mul_of_nonneg_right hp ho]

#print axioms abundant
#print axioms mass
#print axioms pay

end OverlappingColumns
