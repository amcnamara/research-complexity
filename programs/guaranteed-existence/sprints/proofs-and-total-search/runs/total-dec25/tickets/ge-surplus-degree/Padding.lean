import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Logic.Equiv.Set

/-! Counting square completions of one real-column injection. -/
noncomputable section
namespace Padding
open scoped Classical

variable {I R U : Type} (f : I ↪ R)

def extend (g : U ≃ ↥(Set.range f)ᶜ) :
    {e : (I ⊕ U) ≃ R // ∀ i, e (Sum.inl i) = f i} :=
  ⟨((Equiv.ofInjective f f.injective).sumCongr g).trans
    (Equiv.Set.sumCompl (Set.range f)), by intro i; rfl⟩

theorem bijective : Function.Bijective (extend (U := U) f) := by
  constructor
  · intro g h e
    apply Equiv.ext
    intro u
    apply Subtype.ext
    exact congrArg (fun y => y.val (Sum.inr u)) e
  · intro e
    let g : U → ↥(Set.range f)ᶜ := fun u => ⟨e.val (Sum.inr u), by
      rintro ⟨i, h⟩
      have bad := e.val.injective ((e.property i).trans h)
      cases bad⟩
    have hg : Function.Bijective g := by
      constructor
      · intro i j h
        exact Sum.inr.inj (e.val.injective (congrArg Subtype.val h))
      · intro r
        obtain ⟨i | u, h⟩ := e.val.surjective r.val
        · exact False.elim (r.property ⟨i, (e.property i).symm.trans h⟩)
        · exact ⟨u, Subtype.ext h⟩
    refine ⟨Equiv.ofBijective g hg, ?_⟩
    apply Subtype.ext
    apply Equiv.ext
    rintro (i | u)
    · exact (e.property i).symm
    · rfl

theorem extensions [Fintype I] [Fintype U] [Fintype R]
    (h : Fintype.card U = Fintype.card R - Fintype.card I) :
    Fintype.card {e : (I ⊕ U) ≃ R // ∀ i, e (Sum.inl i) = f i} =
      Nat.factorial (Fintype.card R - Fintype.card I) := by
  have e : U ≃ ↥(Set.range f)ᶜ :=
    Fintype.equivOfCardEq (by rw [Fintype.card_compl_set, Fintype.card_range, h])
  rw [← Fintype.card_congr (Equiv.ofBijective _ (bijective (U := U) f)),
    Fintype.card_equiv e, h]

#print axioms bijective
#print axioms extensions
end Padding
