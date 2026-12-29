import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open Finset
namespace MovingSlots

variable {M S I : Type} [Finite I] [DecidableEq S]

/-- A slot gives a marked site at most one demand. -/
def allows (d : M → Option Bool) (p : M × M) (v : Bool) : Prop :=
  (d p.1 = none ∨ d p.1 = some v) ∧ (d p.2 = none ∨ d p.2 = some v)

def clash (d : M → Option Bool) (p : M × M) : Prop :=
  ∃ a : Bool, d p.1 = some a ∧ d p.2 = some (!a)

def side (d : M → Option Bool) (p : M × M) : Bool :=
  (d p.1).getD ((d p.2).getD false)

theorem eligible {d : M → Option Bool} {p : M × M} (h : ¬ clash d p) :
    allows d p (side d p) := by
  unfold clash at h
  push_neg at h
  have c := h true
  have e := h false
  unfold allows side
  cases h₁ : d p.1 with
  | none => cases d p.2 <;> simp
  | some a =>
    cases h₂ : d p.2 with
    | none => simp
    | some b =>
      cases a <;> cases b <;> simp_all

/-- Blocked slot tests imply a simultaneous assignment before labels are inspected. -/
theorem allocate (t : I → Finset S)
    (h : ∀ A : Finset I, ∀ B : Finset S, B.card < A.card →
        ∃ i ∈ A, ∃ s ∈ t i, s ∉ B) :
    ∃ f : I → S, Function.Injective f ∧ ∀ i, f i ∈ t i := by
  apply (Finset.all_card_le_biUnion_card_iff_existsInjective' t).mp
  intro A
  by_contra! hc
  obtain ⟨i, hi, s, hs, he⟩ := h A _ hc
  exact he (mem_biUnion.mpr ⟨i, hi, hs⟩)

/-- Both rails of any partial in a group avoid its common hole. -/
theorem avoids {d : M → Option Bool} {p : M × M} {v : Bool} (H : Set M)
    (hole : ∀ z ∈ H, d z = some (!v)) (ok : ¬ clash d p) (hv : side d p = v) :
    p.1 ∉ H ∧ p.2 ∉ H := by
  have good := eligible ok
  rw [hv] at good
  obtain ⟨ha,hb⟩ := good
  constructor
  · intro h
    rw [hole _ h] at ha
    cases v <;> simp_all
  · intro h
    rw [hole _ h] at hb
    cases v <;> simp_all

theorem splitAll (d : M → Option Bool) (occ : M × M → Prop)
    (trueRail : M × M → Prop) :
    (∀ p, occ p → trueRail p) ↔
      ((∀ p, occ p → side d p = false → trueRail p) ∧
       (∀ p, occ p → side d p = true → trueRail p)) := by
  constructor
  · intro h
    exact ⟨fun p hp _ => h p hp, fun p hp _ => h p hp⟩
  · rintro ⟨h₀,h₁⟩ p hp
    cases e : side d p with
    | false => exact h₀ p hp e
    | true => exact h₁ p hp e

omit [Finite I] in
theorem paddedSum (A : Finset I) (B : Finset S) (f : I → S)
    (inj : Function.Injective f) (cover : ∀ i ∈ A, f i ∈ B)
    (prod : I → ℕ) (slot : S → ℕ) (agree : ∀ i ∈ A, slot (f i) = prod i)
    (pad : ∀ s ∈ B, s ∉ A.image f → slot s = 0) :
    ∑ s ∈ B, slot s = ∑ i ∈ A, prod i := by
  have sub : A.image f ⊆ B := by
    intro s hs
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hs
    exact cover i hi
  rw [← sum_subset sub pad, sum_image inj.injOn]
  exact sum_congr rfl agree

#print axioms eligible
#print axioms allocate
#print axioms avoids
#print axioms splitAll
#print axioms paddedSum
end MovingSlots
