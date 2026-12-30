import Buckets
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/- The varying binary column is b. The support T b can contain
   multiple different words and also the original word. -/
open Finset PortBuckets
namespace AffinePivot
variable {h K : ℕ} {W : Type}
abbrev Pattern (h : ℕ) := Finset (Fin h)

/-- On a tied word, a single test works across all choices of the pivot column.
    The other columns determine u and remain fixed. -/
theorem evaluate (a b : Pattern h) (u : Fin h → ℝ) (v : ℝ)
    (tie : ∀ i, u i = if i ∈ b then v else 0) :
    (∑ i ∈ a, u i) - v = (((a ∩ b).card : ℝ) - 1) * v := by
  have e : a.filter (· ∈ b) = a ∩ b := by ext; simp
  simp_rw [tie]
  rw [← sum_filter, e, sum_const, nsmul_eq_mul, sub_mul, one_mul]

/-- The support of a nonnegative square expectation sees a witness
    with nonzero test value. Require only one changed word per support. -/
theorem pivot (F : Finset (Pattern h)) (T : Pattern h → Set W)
    (u : Fin h → W → ℝ) (v : W → ℝ)
    (tie : ∀ b ∈ F, ∀ w ∈ T b, ∀ i, u i w = if i ∈ b then v w else 0)
    (change : ∀ b ∈ F, ∃ w ∈ T b, v w ≠ 0)
    (cover : ∃ L R : Fin K → Pattern h → Prop, ∀ a b, b ∈ F →
      ((∃ w ∈ T b, (∑ i ∈ a, u i w) - v w ≠ 0) ↔ ∃ j, L j a ∧ R j b)) :
    F.card ≤ (univ.filter (fun s : Pattern h => 3^s.card ≤ K * 2^s.card)).card := by
  obtain ⟨L,R,ok⟩ := cover
  have thin : HasCover F K := by
    refine ⟨L,R,?_⟩
    intro a b hb
    rw [← ok a b hb]
    constructor
    · intro hn
      obtain ⟨w,hw,hv⟩ := change b hb
      refine ⟨w,hw,?_⟩
      rw [evaluate a b (fun i => u i w) (v w) (tie b hb w hw)]
      exact mul_ne_zero (sub_ne_zero.mpr (by exact_mod_cast hn)) hv
    · rintro ⟨w,hw,hw'⟩ he
      apply hw'
      rw [evaluate a b (fun i => u i w) (v w) (tie b hb w hw), he]
      simp
  apply (card_le_card_shatterer _).trans
  apply card_le_card
  intro s hs
  exact mem_filter.mpr ⟨mem_univ _, shattered thin (mem_shatterer.mp hs)⟩

#print axioms evaluate
#print axioms pivot
end AffinePivot
