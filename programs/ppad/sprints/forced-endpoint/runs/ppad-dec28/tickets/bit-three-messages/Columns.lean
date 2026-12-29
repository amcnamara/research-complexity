import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Logic.Equiv.Basic

/- A decoder may depend arbitrarily on its whole private word, represented
   here by a witness for each attainable datum. There is no constraint
   when both tests pass or the competing pair is off promise. -/
namespace Columns
open Finset

variable {I W A B C : Type} [Fintype I] [DecidableEq I]

omit [Fintype I] [DecidableEq I] in
theorem collision (V : Finset (I → Bool)) (pi tau : Equiv.Perm I)
    (word : ↥V → W) (middle : A → W → B) (last : Equiv.Perm I → A → B → C)
    (read : W → A → B → C → Bool) (a : A) (b : B)
    (common : ∀ d, middle a (word d) = b)
    (pass : ∀ d, read (word d) a (middle a (word d))
      (last pi a (middle a (word d))) = true)
    (fail : ∀ d : ↥V, (∃ i, d.val (pi i) ≠ d.val (tau i)) →
      read (word d) a (middle a (word d)) (last tau a (middle a (word d))) = false)
    (same : last pi a b = last tau a b) :
    ∀ d : ↥V, ∀ i, d.val (pi i) = d.val (tau i) := by
  intro d i
  by_contra ne
  have h := pass d
  have g := fail d ⟨i,ne⟩
  rw [common d, same] at h
  rw [common d, h] at g
  contradiction

omit [DecidableEq I] in
theorem representatives (J : Type) (f : I → J) :
    ∃ U : Finset I, (∀ i, ∃ j ∈ U, f i = f j) ∧
      (∀ i ∈ U, ∀ j ∈ U, f i = f j → i = j) := by
  classical
  let T := univ.image f
  have e (t : ↥T) : ∃ i, f i = t.val := by
    obtain ⟨i,_,h⟩ := mem_image.mp t.property
    exact ⟨i,h⟩
  choose r hr using e
  refine ⟨univ.image r, ?_, ?_⟩
  · intro i
    let t : ↥T := ⟨f i,mem_image_of_mem _ (mem_univ i)⟩
    exact ⟨r t, mem_image_of_mem _ (mem_univ t), (hr t).symm⟩
  · intro i hi j hj h
    obtain ⟨x,_,rfl⟩ := mem_image.mp hi
    obtain ⟨y,_,rfl⟩ := mem_image.mp hj
    rw [hr,hr] at h
    exact congrArg r (Subtype.ext h)

/-- Entropy loss on the letter bounds the size of the transcript fibre.
    Keep the inverse permutations only outside one representative per
    observed column, with no cost on the other coordinates. -/
theorem multiplicity (V : Finset (I → Bool)) (F : Finset (Equiv.Perm I))
    (same : ∀ a ∈ F, ∀ b ∈ F, ∀ d : ↥V, ∀ i, d.val (a i) = d.val (b i)) :
    ∃ u : ℕ, V.card ≤ 2^u ∧ F.card ≤ Fintype.card I ^ (Fintype.card I - u) := by
  classical
  let col : I → (↥V → Bool) := fun i d => d.val i
  obtain ⟨U,cover,unique⟩ := representatives _ col
  let codes : ↥V → (↥U → Bool) := fun d i => d.val i.val
  have exactCode : Function.Injective codes := by
    intro d f h
    apply Subtype.ext
    funext i
    obtain ⟨j,hj,e⟩ := cover i
    exact (congrFun e d).trans ((congrFun h ⟨j,hj⟩).trans (congrFun e f).symm)
  refine ⟨U.card,?_,?_⟩
  · simpa [Fintype.card_fun] using Fintype.card_le_of_injective codes exactCode
  let record : ↥F → (↥(Uᶜ : Finset I) → I) := fun a j => a.val.symm j.val
  have recover : Function.Injective record := by
    intro a b h
    apply Subtype.ext
    apply Equiv.ext
    intro i
    by_cases x : a.val i ∈ U
    · by_cases y : b.val i ∈ U
      · apply unique _ x _ y
        exact funext fun d => same _ a.property _ b.property d i
      · have e : a.val.symm (b.val i) = b.val.symm (b.val i) :=
          congrFun h ⟨_,mem_compl.mpr y⟩
        simpa using congrArg a.val e.symm
    · have e : a.val.symm (a.val i) = b.val.symm (a.val i) :=
        congrFun h ⟨_,mem_compl.mpr x⟩
      simpa using congrArg b.val e.symm
  simpa only [Fintype.card_fun,Fintype.card_coe,card_compl] using Fintype.card_le_of_injective record recover

#print axioms collision
#print axioms representatives
#print axioms multiplicity
end Columns
