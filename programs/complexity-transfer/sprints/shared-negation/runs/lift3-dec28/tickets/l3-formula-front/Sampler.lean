import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.Order.Ring.Nat

/-! Simultaneous descent from finite resampling. The same sample may be
inspected on many faces. Each face can resample different components. -/
namespace FormulaFront
open Finset
open scoped Classical
variable {Ω : Type*} [Fintype Ω]

/-- On the event S that all previously specified steps failed, resampling
this step preserves S. The transformations are permutations of the
entire seed space. At most 1/q of them give the next failure in T. -/
def Transition (q : ℕ) (S T : Finset Ω) : Prop :=
  ∃ (m : ℕ) (f : Fin m → Equiv.Perm Ω), 0 < m ∧
    (∀ j x, f j x ∈ S ↔ x ∈ S) ∧
    (∀ x ∈ S, q * #{j | f j x ∈ T} ≤ m)

omit [Fintype Ω] in
theorem thin {S T : Finset Ω} {q : ℕ} (h : Transition q S T) :
    q * (S ∩ T).card ≤ S.card := by
  obtain ⟨m, f, pos, stable, rare⟩ := h
  have tally (j : Fin m) : #{x ∈ S | f j x ∈ T} = (S ∩ T).card := by
    apply card_bij (fun x _ => f j x)
    · intro x hx
      obtain ⟨hs, ht⟩ := mem_filter.mp hx
      exact mem_inter.mpr ⟨(stable j x).mpr hs, ht⟩
    · intro x _ y _ hxy
      exact (f j).injective hxy
    · intro y hy
      obtain ⟨hs, ht⟩ := mem_inter.mp hy
      refine ⟨(f j).symm y, mem_filter.mpr ⟨?_, ?_⟩, (f j).apply_symm_apply _⟩
      · apply (stable j _).mp
        simpa using hs
      · simpa using ht
  apply Nat.le_of_mul_le_mul_left _ pos
  calc
    m * (q * (S ∩ T).card)
        = ∑ j : Fin m, q * #{x ∈ S | f j x ∈ T} := by simp [tally]
    _ = ∑ x ∈ S, q * #{j | f j x ∈ T} := by
      simp only [← mul_sum, card_filter]
      rw [sum_comm]
    _ ≤ ∑ _ ∈ S, m := sum_le_sum rare
    _ = m * S.card := by simp [Nat.mul_comm]

/-- A specified ordered list of d failures. Events at earlier steps
can depend arbitrarily on the earlier sampled coordinates. -/
inductive Joint (q : ℕ) : ℕ → Finset Ω → Prop where
  | start : Joint q 0 univ
  | next {n : ℕ} {S T : Finset Ω} :
      Joint q n S → Transition q S T → Joint q (n+1) (S ∩ T)

theorem chain {q d : ℕ} {E : Finset Ω} (h : Joint q d E) :
    q^d * E.card ≤ Fintype.card Ω := by
  induction h with
  | start => simp
  | @next n S T _ step ih =>
    rw [pow_succ, mul_assoc]
    exact (Nat.mul_le_mul_left _ (thin step)).trans ih

/-- Index each event by one face and d specified steps on that face.
Less than q^d such events allow a single sample avoiding all of them. -/
theorem simultaneous [Nonempty Ω] {ι : Type*} (I : Finset ι) (E : ι → Finset Ω)
    {q d : ℕ} (few : I.card < q^d) (steps : ∀ i ∈ I, Joint q d (E i)) :
    ∃ x : Ω, ∀ i ∈ I, x ∉ E i := by
  by_contra! h
  have full : univ ⊆ I.biUnion E := by
    intro x _
    obtain ⟨i, hi, he⟩ := h x
    exact mem_biUnion.mpr ⟨i, hi, he⟩
  have le : Fintype.card Ω ≤ ∑ i ∈ I, (E i).card := by
    rw [← card_univ]
    exact (card_le_card full).trans card_biUnion_le
  have bound : q^d * Fintype.card Ω ≤ I.card * Fintype.card Ω := by
    calc
      _ ≤ q^d * ∑ i ∈ I, (E i).card := Nat.mul_le_mul_left _ le
      _ = ∑ i ∈ I, q^d * (E i).card := mul_sum ..
      _ ≤ ∑ _ ∈ I, Fintype.card Ω := sum_le_sum (fun i hi => chain (steps i hi))
      _ = _ := by simp
  exact (Nat.not_lt_of_ge bound) (Nat.mul_lt_mul_of_pos_right few Fintype.card_pos)

#print axioms thin
#print axioms chain
#print axioms simultaneous
end FormulaFront
