import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing

/-! Successive basis removals in one sign class of (8). -/
namespace AssignedAggregate

open Finset Module Submodule

variable {ι : Type*} [DecidableEq ι] (K : Type*) [Field K]
  {V : Type*} [AddCommGroup V] [Module K V] (u : ι → V)


noncomputable def rows (s : Finset ι) : Submodule K V := span K (u '' (s : Set ι))

omit [DecidableEq ι] in
lemma sizeBound (s : Finset ι) : finrank K (rows K u s) ≤ s.card := by
  rw [rows, ← Set.range_restrict, ← Fintype.card_coe s]
  exact finrank_range_le_card _

lemma basisPart (s : Finset ι) :
    ∃ b ⊆ s, LinearIndepOn K u (b : Set ι) ∧
      rows K u b = rows K u s ∧ b.card = finrank K (rows K u s) := by
  classical
  obtain ⟨κ, a, ha, hs, hi⟩ := exists_linearIndependent' K ((s : Set ι).restrict u)
  letI : Fintype κ := Fintype.ofInjective a ha
  let j : κ → ι := fun i => (a i).val
  let b := univ.image j
  have hj : Function.Injective j := Subtype.val_injective.comp ha
  have sub : b ⊆ s := by
    intro v hv
    obtain ⟨i, _, rfl⟩ := mem_image.mp hv
    exact (a i).property
  have hc : b.card = Fintype.card κ := by
    rw [show b = univ.image j from rfl, card_image_of_injective _ hj, card_univ]
  have eq : u '' (b : Set ι) = Set.range (((s : Set ι).restrict u) ∘ a) := by
    change u '' (↑(univ.image j) : Set ι) = Set.range (u ∘ j)
    rw [coe_image, coe_univ, Set.image_univ, Set.range_comp]
  rw [Set.range_restrict] at hs
  have spanEq : rows K u b = rows K u s := by
    rw [rows, rows, eq, hs]
  have bc : b.card = finrank K (rows K u s) := by
    rw [hc, rows, ← hs, finrank_span_eq_card hi]
  refine ⟨b, sub, ?_, spanEq, bc⟩
  change LinearIndependent K ((b : Set ι).restrict u)
  rw [linearIndependent_iff_card_le_finrank_span, Set.range_restrict]
  change Fintype.card {x // x ∈ b} ≤ finrank K (rows K u b)
  rw [Fintype.card_coe, spanEq, bc]

/-- Each removed basis is indexed by distinct physical labels, which
are then unavailable to all later lists in this sign class. -/
def Remaining : ℕ → Finset ι → Finset ι → Prop
  | 0, s, t => t = s
  | k+1, s, t => ∃ b ⊆ s, LinearIndepOn K u (b : Set ι) ∧
      rows K u b = rows K u s ∧ Remaining k (s \ b) t

/-- The rank of the omitted rows after k successive lists. -/
theorem packing (k : ℕ) (s : Finset ι) :
    ∃ t ⊆ s, Remaining K u k s t ∧
      (k+1) * finrank K (rows K u t) ≤ s.card := by
  induction k generalizing s with
  | zero =>
    exact ⟨s, Subset.refl _, rfl, by simpa using sizeBound K u s⟩
  | succ k ih =>
    obtain ⟨b, hb, hi, heq, hcard⟩ := basisPart K u s
    obtain ⟨t, ht, hd, hn⟩ := ih (s \ b)
    have hs : t ⊆ s := Subset.trans ht sdiff_subset
    refine ⟨t, hs, ⟨b, hb, hi, heq, hd⟩, ?_⟩
    have hmono : rows K u t ≤ rows K u s :=
      Submodule.span_mono (Set.image_mono (coe_subset.mpr hs))
    haveI : FiniteDimensional K (rows K u s) := by
      unfold rows
      exact FiniteDimensional.span_of_finite K (s.finite_toSet.image u)
    have ht' : finrank K (rows K u t) ≤ b.card := by
      rw [hcard]
      exact Submodule.finrank_mono hmono
    rw [Nat.succ_mul]
    exact (Nat.add_le_add hn ht').trans_eq (card_sdiff_add_card_eq_card hb)

/-- Add the two class bounds without double-counting row intersections. -/
theorem twoClasses (k : ℕ) (p n : Finset ι) :
    ∃ p' n', Remaining K u k p p' ∧ Remaining K u k n n' ∧
      (k+1) * finrank K (rows K u p' ⊔ rows K u n' : Submodule K V) ≤
        p.card + n.card := by
  obtain ⟨p', _, hp, hpb⟩ := packing K u k p
  obtain ⟨n', _, hn, hnb⟩ := packing K u k n
  haveI : FiniteDimensional K (rows K u p') :=
    FiniteDimensional.span_of_finite K (p'.finite_toSet.image u)
  haveI : FiniteDimensional K (rows K u n') :=
    FiniteDimensional.span_of_finite K (n'.finite_toSet.image u)
  refine ⟨p', n', hp, hn, ?_⟩
  apply le_trans (Nat.mul_le_mul_left (k+1)
    (Submodule.finrank_add_le_finrank_add_finrank (rows K u p') (rows K u n')))
  rw [Nat.mul_add]
  exact Nat.add_le_add hpb hnb

#print axioms twoClasses

end AssignedAggregate
