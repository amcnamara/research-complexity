import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Convex.Radon
import Mathlib.Analysis.Convex.Function
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

open Module
namespace WinnerVariation
variable {ι ω E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

/-- A small set of marks meets every witness if their zero constraints are
covered by convex sets with empty total intersection. -/
theorem smallHit (s : Finset ι) (F : ι → Set E) (pt : ω → E) (slot : ω → ι → ℝ)
    (hc : ∀ i ∈ s, Convex ℝ (F i))
    (hempty : ¬ (⋂ i ∈ s, F i).Nonempty)
    (hz : ∀ a i, i ∈ s → slot a i = 0 → pt a ∈ F i) :
    ∃ J ⊆ s, J.card ≤ finrank ℝ E + 1 ∧ ∀ a, ∃ i ∈ J, slot a i ≠ 0 := by
  classical
  by_contra! h
  apply hempty
  apply Convex.helly_theorem' hc
  intro J hJ hn
  obtain ⟨a,ha⟩ := h J hJ hn
  refine ⟨pt a, Set.mem_iInter.mpr fun i => Set.mem_iInter.mpr fun hi => ?_⟩
  exact hz a i (hJ hi) (ha i hi)

/-- Gives the empty intersection on a convex hull once the two scalar
bounds have been verified. -/
theorem incompatible {α : Type*} (s : Finset ι) (F : ι → Set α) (score : α → ℝ) (δ : ℝ)
    (hδ : 2*δ < 1)
    (lower : ∀ v, (∀ i ∈ s, v ∈ F i) → 1-δ ≤ score v)
    (upper : ∀ v, (∀ i ∈ s, v ∈ F i) → score v ≤ δ) :
    ¬ (⋂ i ∈ s, F i).Nonempty := by
  rintro ⟨v,hv⟩
  have h : ∀ i ∈ s, v ∈ F i :=
    fun i hi => Set.mem_iInter.mp (Set.mem_iInter.mp hv i) hi
  linarith [lower v h, upper v h]

/-- The marks may be chosen per disjoint pair. Every resulting rectangle
still avoids all winning incidences. -/
theorem avoid {ρ χ : Type*} (win : ρ → χ → Prop) (mark : ρ → Set ι)
    (slot : ρ → χ → ι → ℝ)
    (hz : ∀ b x, win b x → ∀ j ∈ mark b, slot b x j = 0)
    (J : Set ι) (b : ρ) (x : χ) (hJ : J ⊆ mark b)
    (hit : ∀ c, win c x → ∃ j ∈ J, slot c x j ≠ 0) : ¬ win b x := by
  intro h
  obtain ⟨i,hi,hn⟩ := hit b h
  exact hn (hz b x h i (hJ hi))

/-- A uniform coordinate error fits the half-unit budget on all but one position. -/
theorem simplexThreshold {k : ℝ} (hk : 1 < k) :
    (k-1) * (1/(2*(k-1))) = 1/2 := by
  have h : k-1 ≠ 0 := by linarith
  field_simp
  rw [mul_comm]

#print axioms smallHit
#print axioms incompatible
#print axioms avoid
#print axioms simplexThreshold
end WinnerVariation
