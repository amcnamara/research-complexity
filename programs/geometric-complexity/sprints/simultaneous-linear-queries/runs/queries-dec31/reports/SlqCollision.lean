import SlqPatch
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- A finite counting proof for the support test. Mark repeated positions
   in a block and store one pointer per marked position. Outside the block
   every value may vary freely. Repeated labels are permitted. -/
namespace SlqCollision
open Finset
noncomputable section
open scoped Classical

variable {I C : Type} [DecidableEq I] [DecidableEq C] [Fintype I] [Fintype C]

def Copies (U T : Finset I) (f : I → C) : Prop :=
  ∀ i ∈ T, ∃ j ∈ U \ T, f i = f j

def repeatSet (C : Type) [Fintype C] (U T : Finset I) : Finset (I → C) :=
  univ.filter (Copies U T)

omit [DecidableEq C] in
theorem pointers [Nonempty C] (U T : Finset I) :
    (repeatSet C U T).card ≤
      Fintype.card C ^ (Fintype.card I - T.card) * U.card ^ T.card := by
  let W := (Tᶜ : Finset I)
  let read (g : ↥W → C) (i : I) :=
    if h : i ∈ W then g ⟨i,h⟩ else Classical.choice (inferInstance : Nonempty C)
  let decode (x : (↥W → C) × (↥T → ↥U)) (i : I) :=
    if h : i ∈ T then read x.1 (x.2 ⟨i,h⟩) else read x.1 i
  have cover : Set.SurjOn decode ↑(univ : Finset ((↥W → C) × (↥T → ↥U))) ↑(repeatSet C U T) := by
    intro f hf
    have chooseOne (i : ↥T) : ∃ j : ↥U, j.val ∈ W ∧ f i.val = f j.val := by
      obtain ⟨j,hj,eq⟩ := (mem_filter.mp hf).2 _ i.property
      obtain ⟨ju,jt⟩ := mem_sdiff.mp hj
      exact ⟨⟨j,ju⟩,mem_compl.mpr jt,eq⟩
    choose pick avail same using chooseOne
    refine ⟨(fun i => f i.val, pick),mem_univ _,?_⟩
    funext i
    by_cases hi : i ∈ T
    · simp only [decode,hi,dif_pos,read,avail]
      exact (same ⟨i,hi⟩).symm
    · have hw : i ∈ W := mem_compl.mpr hi
      simp [decode,hi,read,hw]
  have count := card_le_card_of_surjOn decode cover
  rw [card_univ,Fintype.card_prod,Fintype.card_fun,Fintype.card_fun,
    Fintype.card_coe,Fintype.card_coe,Fintype.card_coe] at count
  rwa [show W.card = Fintype.card I - T.card from card_compl T] at count

omit [Fintype I] [Fintype C] in
theorem mark (U : Finset I) (f : I → C) {m : ℕ} (low : (U.image f).card + m ≤ U.card) :
    ∃ T ∈ U.powersetCard m, ∀ i ∈ T, ∃ j ∈ U \ T, f i = f j := by
  let Y := U.image f
  have one (y : ↥Y) : ∃ i ∈ U, f i = y.val := mem_image.mp y.property
  choose pick inp eq using one
  let A := Y.attach.image pick
  have sub : A ⊆ U := by
    intro i hi
    obtain ⟨y,_,rfl⟩ := mem_image.mp hi
    exact inp y
  have small : A.card ≤ (U.image f).card := card_image_le.trans_eq card_attach
  obtain ⟨B,hb,bu,bc⟩ := exists_subsuperset_card_eq sub
    (show A.card ≤ U.card - m by omega) (Nat.sub_le _ _)
  refine ⟨U \ B,mem_powersetCard.mpr ⟨sdiff_subset,?_⟩,?_⟩
  · have e := card_sdiff_add_card_inter U B
    rw [inter_eq_right.mpr bu] at e
    omega
  · intro i hi
    let y : ↥Y := ⟨f i,mem_image_of_mem _ (mem_sdiff.mp hi).1⟩
    have good : pick y ∈ B := hb (mem_image_of_mem _ (mem_attach _ _))
    exact ⟨pick y,mem_sdiff.mpr ⟨inp y,fun h => (mem_sdiff.mp h).2 good⟩,(eq y).symm⟩

def few (C : Type) [Fintype C] [DecidableEq C] (U : Finset I) (m : ℕ) :
    Finset (I → C) := univ.filter fun f => (U.image f).card + m ≤ U.card

theorem compress [Nonempty C] (U : Finset I) (m : ℕ) :
    (few C U m).card ≤
      2^U.card * (Fintype.card C ^ (Fintype.card I - m) * U.card^m) := by
  have all : few C U m ⊆ (U.powersetCard m).biUnion (repeatSet C U) := by
    intro f hf
    obtain ⟨T,ht,h⟩ := mark U f (mem_filter.mp hf).2
    refine mem_biUnion.mpr ⟨T,ht,?_⟩
    exact mem_filter.mpr ⟨mem_univ _,show Copies U T f from h⟩
  have sub : U.powersetCard m ⊆ U.powerset :=
    fun _ ht => mem_powerset.mpr (mem_powersetCard.mp ht).1
  refine (card_le_card all).trans ((card_biUnion_le_card_mul _ _ _ ?_).trans
    (Nat.mul_le_mul_right _ ((card_le_card sub).trans_eq (card_powerset U))))
  intro T ht
  have le := pointers (C := C) U T
  rwa [(mem_powersetCard.mp ht).2] at le

#print axioms pointers
#print axioms mark
#print axioms compress
end
end SlqCollision
