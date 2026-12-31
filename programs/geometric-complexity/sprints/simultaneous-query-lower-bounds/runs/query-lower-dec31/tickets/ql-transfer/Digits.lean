import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Tactic

/-! Turning a dense part of a finite digit cube into exact integer answers.
The modular difference can wrap, so the correction is explicitly paid. -/

namespace QueryDigits
open Finset

theorem difference {G : Type*} [AddGroup G] [Fintype G] [DecidableEq G]
    (A : Finset G) (ha : Fintype.card G < 2 * A.card) (z : G) :
    ∃ x ∈ A, ∃ y ∈ A, x = z + y := by
  let f := Equiv.addLeft z
  have h : ¬Disjoint A (A.image f) := by
    intro hd
    have hc := card_le_univ (A ∪ A.image f)
    rw [card_union_of_disjoint hd, card_image_of_injective _ f.injective] at hc
    omega
  obtain ⟨x, hx, hx'⟩ := not_disjoint_iff.mp h
  obtain ⟨y, hy, e⟩ := mem_image.mp hx'
  exact ⟨x, hx, y, hy, e.symm⟩

def center (K x : ℕ) : ℤ := 2 * (x : ℤ) - (K - 1 : ℤ)

variable {I : Type*} [DecidableEq I]
def low (a : I → ℕ) (p : Finset I) (i : I) : ℕ :=
  2 * a i + if i ∈ p then 1 else 0

/-- Difference of the two words toggling the low bit. -/
def pair [Fintype I] (K : ℕ) (a : I → ℕ) (p : Finset I) (i : I) : ℤ :=
  center K (low a p i) - center K (low a pᶜ i)

variable [Fintype I] {K : ℕ} [NeZero K]

theorem pairValue (K : ℕ) (a : I → ℕ) (p : Finset I) (i : I) :
    pair K a p i = if i ∈ p then 2 else -2 := by
  by_cases h : i ∈ p <;> simp [h, pair, low, center] <;> ring

/-- A dense set A and a shattered family B of cheap low-bit pairs suffice.
The six words work simultaneously on every retained row. -/
theorem sixWords (A : Finset (I → Fin K))
    (ha : Fintype.card (I → Fin K) < 2 * A.card)
    (B : Finset (Finset I)) (s : Finset I) (hb : B.Shatters s)
    (a : I → ℕ) (z : I → Fin K) :
    ∃ x ∈ A, ∃ y ∈ A, ∃ p ∈ B, ∃ q ∈ B, ∀ i ∈ s,
      4 * ((z i).val : ℤ) =
        2 * (center K (x i).val - center K (y i).val) +
        (K : ℤ) * (pair K a p i + pair K a q i) := by
  obtain ⟨x, hx, y, hy, rfl⟩ := difference A ha z
  obtain ⟨q, hq, eq⟩ := hb (Subset.refl s)
  let wrap := fun i => K ≤ (z i).val + (y i).val
  obtain ⟨p, hp, ep⟩ := hb (filter_subset wrap s)
  refine ⟨_, hx, _, hy, p, hp, q, hq, ?_⟩
  intro i hi
  have hiq : i ∈ q := (mem_inter.mp (show i ∈ s ∩ q by rw [eq]; exact hi)).2
  have hip : i ∈ p ↔ K ≤ (z i).val + (y i).val := by
    change i ∈ p ↔ wrap i
    have he : i ∈ s ∩ p ↔ i ∈ s.filter wrap := by rw [ep]
    simpa only [mem_inter, mem_filter, hi, true_and] using he
  rw [pairValue, pairValue, if_pos hiq, Pi.add_apply, Fin.val_add_eq_ite]
  by_cases hw : K ≤ (z i).val + (y i).val
  · rw [if_pos hw, if_pos (hip.mpr hw)]
    unfold center
    omega
  · rw [if_neg hw, if_neg (mt hip.mp hw)]
    unfold center
    omega

#print axioms difference
#print axioms sixWords
end QueryDigits
