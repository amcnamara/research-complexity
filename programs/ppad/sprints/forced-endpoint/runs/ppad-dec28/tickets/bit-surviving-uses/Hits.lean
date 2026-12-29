import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Survivor
open Finset
variable {I A : Type} [Fintype I] [DecidableEq I] [Fintype A] [DecidableEq A]

/-- Sampling masks by independently drawing a symbol at each position.
    The same mask may serve every start. -/
theorem missCount (U : Finset I) (miss : Finset A) :
    (univ.filter (fun f : I → A => ∀ i ∈ U, f i ∈ miss)).card =
      miss.card^U.card * (Fintype.card A)^(Fintype.card I-U.card) := by
  let values : I → Finset A := fun i => if i ∈ U then miss else univ
  have eq : (univ.filter (fun f : I → A => ∀ i ∈ U, f i ∈ miss)) =
      Fintype.piFinset values := by
    ext f
    simp only [mem_filter,mem_univ,true_and,Fintype.mem_piFinset]
    constructor
    · intro s i
      by_cases h : i ∈ U
      · simpa [values,h] using s i h
      · simp [values,h]
    · intro s i h
      simpa [values,h] using s i
  rw [eq,Fintype.card_piFinset,← prod_mul_prod_compl U]
  have first : (∏ i ∈ U, (values i).card) = ∏ _i ∈ U, miss.card :=
    prod_congr rfl (fun i hi => by simp [values,hi])
  have second : (∏ i ∈ Uᶜ, (values i).card) = ∏ _i ∈ Uᶜ, Fintype.card A :=
    prod_congr rfl (fun i hi => by simp [values,mem_compl.mp hi])
  rw [first,second,prod_const,prod_const,card_compl]

omit [Fintype I] [Fintype A] [DecidableEq A] in
/-- If the second array sees neither a sampled entry nor a difference
    of delays with equal labels, there are B squared distinct misses. -/
theorem noChoice {B : Nat} (e : Fin B → Fin B → I) (tag : I → A)
    (picked : Finset I)
    (each : ∀ d, Function.Injective (e d))
    (empty : ∀ d j, e d j ∉ picked)
    (labels : ∀ d a r b, d ≠ r → tag (e d a) ≠ tag (e r b)) :
    ∃ t : Finset I, t.card = B^2 ∧ ∀ i ∈ t, i ∉ picked := by
  let index : Fin B × Fin B → I := fun p => e p.1 p.2
  have inj : Function.Injective index := by
    rintro ⟨d,j⟩ ⟨r,k⟩ eq
    change e d j = e r k at eq
    by_cases same : d = r
    · subst r
      rw [each d eq]
    · exact (labels d j r k same (congrArg tag eq)).elim
  refine ⟨univ.image index,?_,?_⟩
  · rw [card_image_of_injective _ inj,card_univ]
    simp [sq]
  intro i hi
  obtain ⟨⟨d,j⟩,_,rfl⟩ := mem_image.mp hi
  exact empty d j

/-- Reading the map of a fibre together with the value at one of
    two different positions identifies an unrestricted labelling. -/
theorem sameLabel (i j : I) (ne : i ≠ j) :
    (univ.filter (fun f : I → A => f i = f j)).card * Fintype.card A =
      Fintype.card (I → A) := by
  let same := {f : I → A // f i = f j}
  let encode : (I → A) → same × A := fun f =>
    (⟨Function.update f i (f j), by simp [Ne.symm ne]⟩,f i)
  let decode : same × A → I → A := fun p => Function.update p.1.val i p.2
  have bij : (I → A) ≃ (same × A) := {
    toFun := encode
    invFun := decode
    left_inv := by intro f; simp [decode,encode]
    right_inv := by
      rintro ⟨⟨f,h⟩,a⟩
      apply Prod.ext
      · apply Subtype.ext
        change f i = f j at h
        simp [decode,encode,Ne.symm ne,← h]
      · simp [decode,encode] }
  rw [Fintype.card_congr bij,Fintype.card_prod]
  unfold same
  rw [Fintype.card_subtype]

#print axioms missCount
#print axioms noChoice
#print axioms sameLabel
end Survivor
