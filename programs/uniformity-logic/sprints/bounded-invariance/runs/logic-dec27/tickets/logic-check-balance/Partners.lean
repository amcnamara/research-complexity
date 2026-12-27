import Mathlib.Data.Fintype.EquivFin

/- P and R pool the primary roles and their three partner roles respectively.
   E is restricted to primary-partner edges. J can depend on the entire graph. -/
namespace BalanceCheck
open scoped Classical

variable {P R : Type} (E : P → R → Prop) (J : P → Prop)

def Private (p : P) (r : R) : Prop :=
  E p r ∧ (∀ y, E p y → y = r) ∧ (∀ x, E x r → x = p)

def Good (p : P) : Prop := J p ∧ ∃ r, Private E p r

noncomputable def mate (p : {p // Good E J p}) : R := Classical.choose p.property.2

theorem spec (p : {p // Good E J p}) : Private E p.val (mate E J p) :=
  Classical.choose_spec p.property.2

theorem unique : Function.Injective (mate E J) := by
  intro a b eq
  apply Subtype.ext
  apply (spec E J b).2.2
  rw [← eq]
  exact (spec E J a).1

variable [Fintype P] [Fintype R]

theorem upper (h : ℕ) :
    2 * (h + Fintype.card {p // Good E J p}) ≤
      2 * h + Fintype.card P + Fintype.card R := by
  have hp := Fintype.card_le_of_injective
    (Subtype.val : {p // Good E J p} → P) Subtype.val_injective
  have hr := Fintype.card_le_of_injective _ (unique E J)
  omega

theorem sharp (h : ℕ) :
    2 * (h + Fintype.card {p // Good E J p}) =
      2 * h + Fintype.card P + Fintype.card R ↔
    (∀ p, J p) ∧ ∃ f : P ≃ R, ∀ p r, E p r ↔ f p = r := by
  let v : {p // Good E J p} → P := Subtype.val
  have vi : Function.Injective v := Subtype.val_injective
  constructor
  · intro eq
    have hp := Fintype.card_le_of_injective _ vi
    have hr := Fintype.card_le_of_injective _ (unique E J)
    have vs := (Fintype.bijective_iff_injective_and_card v).mpr ⟨vi, by omega⟩
    have ms := (Fintype.bijective_iff_injective_and_card (mate E J)).mpr
      ⟨unique E J, by omega⟩
    let a := Equiv.ofBijective v vs
    let b := Equiv.ofBijective (mate E J) ms
    have av (p : P) : (a.symm p).val = p := a.apply_symm_apply p
    constructor
    · intro p
      exact av p ▸ (a.symm p).property.1
    · refine ⟨a.symm.trans b, ?_⟩
      intro p r
      have pr := spec E J (a.symm p)
      rw [av p] at pr
      change E p r ↔ mate E J (a.symm p) = r
      exact ⟨fun e => (pr.2.1 r e).symm, fun e => e ▸ pr.1⟩
  · rintro ⟨passes, f, exactEdges⟩
    have allGood (p : P) : Good E J p := by
      refine ⟨passes p, f p, (exactEdges p _).mpr rfl, ?_, ?_⟩
      · exact fun y e => ((exactEdges p y).mp e).symm
      · exact fun x e => f.injective ((exactEdges x _).mp e)
    have hp := Fintype.card_congr (Equiv.subtypeUnivEquiv allGood)
    have hr := Fintype.card_congr f
    rw [hp, hr]
    omega

#print axioms upper
#print axioms sharp
end BalanceCheck
