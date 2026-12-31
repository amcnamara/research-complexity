import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Equality of projections after adjoining a sampled nonnegative dictionary,
and simultaneous removal of exceptional block labels. -/
namespace JointTransfer
open Finset

theorem augment {Y V W J : Type*} [Fintype J] (feasible : Y → Prop) (output : Y → V)
    (gap : V → W → ℝ) (u : W → J → ℝ)
    (covered : ∀ v, (∃ y, feasible y ∧ output y = v) →
      ∃ z : J → ℝ, (∀ j, 0 ≤ z j) ∧ ∀ w, gap v w = ∑ j, u w j * z j)
    (v : V) :
    (∃ yz : Y × (J → ℝ), feasible yz.1 ∧ output yz.1 = v ∧
      (∀ j, 0 ≤ yz.2 j) ∧ ∀ w, gap (output yz.1) w = ∑ j, u w j * yz.2 j) ↔
      ∃ y, feasible y ∧ output y = v := by
  constructor
  · rintro ⟨⟨y,z⟩, hy, hv, _⟩
    exact ⟨y, hy, hv⟩
  · rintro ⟨y,hy,rfl⟩
    obtain ⟨z,hz,hu⟩ := covered (output y) ⟨y,hy,rfl⟩
    exact ⟨(y,z), hy, rfl, hz, hu⟩

/-- A fixed subset of u later sources can each use all charged blocks,
even though the alternative witnessing positivity can vary by block.
The exceptional union is over stage/recipient pairs, not switches. -/
theorem removeBlocks {P K : Type*} [DecidableEq K] (pairs : Finset P) (blocks : Finset K)
    (hits : P → Finset K) (degree : P → ℕ) (T u : ℕ)
    (amplified : ∀ p ∈ pairs, T ≤ (hits p).card → u ≤ degree p) :
    ∃ good : Finset K, good ⊆ blocks ∧ blocks.card ≤ good.card + pairs.card*T ∧
      ∀ p ∈ pairs, ∀ k ∈ good, k ∈ hits p → u ≤ degree p := by
  classical
  let bad (p : P) := if u ≤ degree p then (∅ : Finset K) else hits p
  let drop := pairs.biUnion bad
  have cost (p : P) (hp : p ∈ pairs) : (bad p).card ≤ T := by
    unfold bad
    by_cases h : u ≤ degree p
    · simp [h]
    · rw [if_neg h]
      exact le_of_lt (lt_of_not_ge (fun e => h (amplified p hp e)))
  have bd : drop.card ≤ pairs.card*T := by
    calc
      drop.card ≤ ∑ p ∈ pairs, (bad p).card := card_biUnion_le
      _ ≤ ∑ _p ∈ pairs, T := sum_le_sum cost
      _ = pairs.card*T := by simp
  refine ⟨blocks \ drop, sdiff_subset, ?_, ?_⟩
  · have h : blocks.card ≤ (blocks \ drop).card + drop.card := card_le_card_sdiff_add_card
    exact le_trans h (Nat.add_le_add_left bd _)
  · intro p hp k hk hit
    by_cases hu : u ≤ degree p
    · exact hu
    · have hkbad : k ∈ bad p := by simpa [bad, hu] using hit
      exact False.elim ((mem_sdiff.mp hk).2 (mem_biUnion.mpr ⟨p,hp,hkbad⟩))

#print axioms augment
#print axioms removeBlocks
end JointTransfer
