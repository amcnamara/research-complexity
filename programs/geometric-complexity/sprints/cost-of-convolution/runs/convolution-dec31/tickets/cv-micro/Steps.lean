import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Fintype.Powerset

/-!
Row compression and composition for the facet-step argument.
The finite row type can contain indices from both lifts.
-/
namespace MicroSteps

open Module Finset

variable {𝕜 ρ ι : Type*} [Field 𝕜] [Fintype ρ] [DecidableEq ρ]

/-- On a subspace of slack vectors, it suffices to check a number of entries
    at most the dimension. The indices come from the original row list. -/
theorem compressZeros (E : Submodule 𝕜 (ρ → 𝕜)) :
    ∃ S : Finset ρ, S.card ≤ finrank 𝕜 E ∧
      ∀ x ∈ E, (∀ i ∈ S, x i = 0) → x = 0 := by
  suffices h : ∀ n : ℕ, ∀ F : Submodule 𝕜 (ρ → 𝕜), finrank 𝕜 F ≤ n →
      ∃ S : Finset ρ, S.card ≤ n ∧ ∀ x ∈ F, (∀ i ∈ S, x i = 0) → x = 0 from
    h _ E le_rfl
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro F hdim
    by_cases hb : F = ⊥
    · subst F
      exact ⟨∅, by simp, fun _ hx _ => by simpa using hx⟩
    obtain ⟨y, hy, hne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hb
    have hw : ∃ i, y i ≠ 0 := by
      exact Function.ne_iff.mp hne
    obtain ⟨i, hi⟩ := hw
    let p : (ρ → 𝕜) →ₗ[𝕜] 𝕜 := LinearMap.proj i
    let G := F ⊓ LinearMap.ker p
    have hlt : G < F := by
      refine lt_of_le_of_ne inf_le_left ?_
      intro heq
      have hyG : y ∈ G := heq.symm ▸ hy
      exact hi (LinearMap.mem_ker.mp hyG.2)
    have hsmall := (Submodule.finrank_lt_finrank_of_lt hlt).trans_le hdim
    obtain ⟨S, hS, hzero⟩ := ih _ hsmall G le_rfl
    refine ⟨insert i S, (card_insert_le i S).trans (by omega), ?_⟩
    intro x hx hxzero
    have hxi : p x = 0 := hxzero i (mem_insert_self i S)
    apply hzero x ⟨hx, LinearMap.mem_ker.mpr hxi⟩
    exact fun j hj => hxzero j (mem_insert_of_mem hj)

/-- A common zero puts every observed slack vector in the span of the differences. -/
theorem traceBasis (T : Set ι) (slack : ι → ρ → 𝕜) (E : Submodule 𝕜 (ρ → 𝕜))
    (h : ∀ x ∈ T, ∀ y ∈ T, slack x - slack y ∈ E)
    (z : ι) (hz : z ∈ T) (hz0 : slack z = 0) :
    ∃ S : Finset ρ, S.card ≤ finrank 𝕜 E ∧
      ∀ x ∈ T, (∀ i ∈ S, slack x i = 0) ↔ slack x = 0 := by
  obtain ⟨S, hs, htest⟩ := compressZeros E
  refine ⟨S, hs, ?_⟩
  intro x hx
  have hm := h x hx z hz
  rw [hz0, sub_zero] at hm
  exact ⟨htest _ hm, fun hzero i _ => by rw [hzero]; rfl⟩

omit [Fintype ρ] in
/-- The terminal trace only needs the unordered union of the local labels.
    No restriction is imposed on how labels are chosen at different steps. -/
theorem flagUnion (tight : ρ → ι → Prop) (T : ℕ → Set ι)
    (S : ℕ → Finset ρ) (n : ℕ)
    (step : ∀ j < n, ∀ x, x ∈ T (j+1) ↔ x ∈ T j ∧ ∀ i ∈ S j, tight i x) :
    ∀ x, x ∈ T n ↔ x ∈ T 0 ∧ ∀ i ∈ (range n).biUnion S, tight i x := by
  induction n with
  | zero => simp
  | succ n ih =>
    intro x
    rw [step n (Nat.lt_succ_self _) x,
        ih (fun j hj => step j (Nat.lt_succ_of_lt hj)) x, range_succ, biUnion_insert]
    simp only [mem_union]
    constructor
    · rintro ⟨⟨hx, old⟩, last⟩
      exact ⟨hx, fun i hi => hi.elim (last i) (old i)⟩
    · rintro ⟨hx, both⟩
      exact ⟨⟨hx, fun i hi => both i (Or.inr hi)⟩, fun i hi => both i (Or.inl hi)⟩

omit [Fintype ρ] in
/-- Visible dimensions telescope even when several steps have the same trace. -/
theorem flagBudget (d h : ℕ → ℕ) (S : ℕ → Finset ρ) (n : ℕ)
    (step : ∀ j < n, (S j).card + d (j+1) ≤ d j + h j) :
    ((range n).biUnion S).card + d n ≤ d 0 + ∑ j ∈ range n, h j := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 := ih (fun j hj => step j (Nat.lt_succ_of_lt hj))
    have h2 := step n (Nat.lt_succ_self _)
    have h3 := card_union_le (S n) ((range n).biUnion S)
    rw [sum_range_succ, range_succ, biUnion_insert]
    omega

end MicroSteps

#print axioms MicroSteps.compressZeros
#print axioms MicroSteps.traceBasis
#print axioms MicroSteps.flagUnion
#print axioms MicroSteps.flagBudget
