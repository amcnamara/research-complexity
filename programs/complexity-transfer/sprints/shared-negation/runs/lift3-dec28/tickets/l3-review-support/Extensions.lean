import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic

/-! One binary threshold at a time. Fix the other positive wires arbitrarily.
The circuit is monotone when the two input rails are treated as independent.
The live set L shrinks by one per step. The excluded bits are universally pinned. -/
namespace SupportCheck
open Finset
variable {ι : Type*} [DecidableEq ι]

abbrev Rails (ι : Type*) := Finset ι → (ι → Prop) → Prop

def Increasing (C : Rails ι) : Prop :=
  ∀ p q f g, p ⊆ q → (∀ i, f i → g i) → C p f → C q g

def Eval (C : Rails ι) (y : Finset ι) := C y (fun i => i ∉ y)

/-- Only positive live bits occur in the recurrence. Each copy outside the live
set uses constant rails there. Live negative rails come from smaller states. -/
def Cut (C : Rails ι) (x : Finset ι) (w k : ℕ) : ℕ → ℕ → Finset ι → Prop
  | 0, _, L => k ≤ #(x ∩ L) + w
  | r+1, j, L =>
    k ≤ #(x ∩ L) + j ∨
    (k ≤ #(x ∩ L) + w ∧
      ∀ p : Finset ι, Disjoint p L →
        C ((x ∩ L) ∪ p) (fun i =>
          if i ∈ L then Cut C x w k r (j+1) (L.erase i) else i ∉ p))

/-- A cut is high exactly when the cap permits it and every cheaper
extension accepts, with arbitrary values off the live set. -/
theorem exact_cut {C : Rails ι} (mono : Increasing C) (x : Finset ι) (w k r j : ℕ)
    (L : Finset ι) (depth : j + r = w) :
    Cut C x w k r j L ↔ k ≤ #(x ∩ L) + w ∧
      ∀ y : Finset ι, x ∩ L ⊆ y → #(y ∩ L) + j < k → Eval C y := by
  have extend (L y : Finset ι) (sub : x ∩ L ⊆ y) : #(x ∩ L) ≤ #(y ∩ L) :=
    card_le_card (fun _ h => mem_inter.mpr ⟨sub h, (mem_inter.mp h).2⟩)
  induction r generalizing j L with
  | zero =>
    rw [Cut]
    exact ⟨fun cap => ⟨cap, fun y sub _ => by have := extend L y sub; omega⟩, And.left⟩
  | succ r ih =>
    rw [Cut]
    have child (i : ι) := ih (j+1) (L.erase i) (by omega)
    constructor
    · rintro (base | ⟨cap, all⟩)
      · exact ⟨by omega, fun y sub _ => by have := extend L y sub; omega⟩
      refine ⟨cap, ?_⟩
      intro y sub cheap
      by_contra reject
      apply reject
      have pinned := all (y \ L) disjoint_sdiff_self_left
      apply mono _ y _ (fun i => i ∉ y) (union_subset sub sdiff_subset) _ pinned
      intro i rail hy
      by_cases live : i ∈ L
      · rw [if_pos live] at rail
        have hit := ((child i).mp rail).2 y
          ((inter_subset_inter_left (erase_subset i L)).trans sub)
        rw [inter_erase] at hit
        have drop := card_erase_add_one (mem_inter.mpr ⟨hy, live⟩ : i ∈ y ∩ L)
        exact reject (hit (by omega))
      · rw [if_neg live] at rail
        exact rail (mem_sdiff.mpr ⟨hy, live⟩)
    · rintro ⟨cap, good⟩
      by_cases base : k ≤ #(x ∩ L) + j
      · exact Or.inl base
      refine Or.inr ⟨cap, ?_⟩
      intro p free
      have eqn : ((x ∩ L) ∪ p) ∩ L = x ∩ L := by
        ext i
        simp only [mem_inter, mem_union]
        have h : i ∈ p → i ∉ L := fun hp => disjoint_left.mp free hp
        tauto
      have accepts := good ((x ∩ L) ∪ p) subset_union_left (by rw [eqn]; omega)
      apply mono _ _ _ _ (Subset.refl _) _ accepts
      intro i hi
      by_cases live : i ∈ L
      · rw [if_pos live]
        apply (child i).mpr
        have off : i ∉ x ∩ L := fun h => hi (mem_union_left _ h)
        rw [inter_erase, erase_eq_of_not_mem off]
        refine ⟨cap, ?_⟩
        intro y sub cheap
        rw [inter_erase] at cheap
        apply good y sub
        by_cases h : i ∈ y ∩ L
        · have := card_erase_add_one h
          omega
        · rw [erase_eq_of_not_mem h] at cheap
          omega
      · rw [if_neg live]
        exact fun h => hi (mem_union_right _ h)

/-- Taking all signed coordinates live gives the threshold at the root. -/
theorem root [Fintype ι] {C : Rails ι} (mono : Increasing C) (x : Finset ι) (w k : ℕ) :
    Cut C x w k w 0 univ ↔ k ≤ #x + w ∧
      ∀ y : Finset ι, x ⊆ y → #y < k → Eval C y := by
  simpa using exact_cut mono x w k w 0 univ (Nat.zero_add _)

#print axioms exact_cut
#print axioms root
end SupportCheck
