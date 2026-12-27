import Pin

/-! Reduce FullRange to the ordinary binary full-range theorem at
each nonempty projected arity (CCC 2025, Lemma 16). -/
namespace Localize
open Finset

variable {I M : Type} [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]

def face {W : Type} (K : Finset I) (v : I → W) : ↥K → W := fun i => v i

lemma faceMass (K : Finset I) (B : Finset (Table I M)) :
    mass B ≤ mass (B.image (face K)) := by
  let enc : ↥B → ↥(B.image (face K)) × Table ↥(Kᶜ) M :=
    fun y => (⟨_,mem_image_of_mem (face K) y.property⟩,face Kᶜ y.val)
  have inj : Function.Injective enc := by
    intro y z eq
    apply Subtype.ext
    funext i
    by_cases h : i ∈ K
    · exact congrFun (congrArg Subtype.val (congrArg Prod.fst eq)) ⟨i,h⟩
    · exact congrFun (congrArg Prod.snd eq) ⟨i,mem_compl.mpr h⟩
  have card := Fintype.card_le_of_injective enc inj
  rw [Fintype.card_prod,Fintype.card_coe,Fintype.card_coe] at card
  have full : Fintype.card (Table I M) =
      Fintype.card (Table ↥(Kᶜ) M) * Fintype.card (Table ↥K M) := by
    simp only [Table,Fintype.card_fun,Fintype.card_coe,← pow_add,card_compl_add_card]
  unfold mass
  rw [← div_eq_mul_inv,← div_eq_mul_inv,div_le_div_iff₀
    (by exact_mod_cast Fintype.card_pos) (by exact_mod_cast Fintype.card_pos),
    full,Nat.cast_mul,← mul_assoc]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast card) (Nat.cast_nonneg _)

lemma cardSpread {Ω : Type} [Fintype Ω] [Nonempty Ω] (A B : Finset Ω) (k : ℚ) :
    mass A * k ≤ mass B ↔ (A.card : ℚ) * k ≤ B.card := by
  unfold mass
  rw [mul_right_comm]
  have pos : 0 < (Fintype.card Ω : ℚ)⁻¹ := inv_pos.mpr (by exact_mod_cast Fintype.card_pos)
  exact ⟨fun h => le_of_mul_le_mul_right h pos,fun h => mul_le_mul_of_nonneg_right h pos.le⟩

variable [Nonempty M] {r h : ℚ}

lemma faceSpread {A : Finset (Row I M)} {J : Finset I} (fixed : Fixed A J)
    (sp : Spread A J r) (hr : 0 ≤ r) : Spread (A.image (face Jᶜ)) ∅ r := by
  classical
  have eq : (A.image (face Jᶜ)).card = A.card := by
    apply card_image_iff.mpr
    intro x hx y hy same
    funext i
    by_cases hi : i ∈ J
    · exact fixed x hx y hy i hi
    · exact congrFun same ⟨i,mem_compl.mpr hi⟩
  intro K _ b
  let U := K.image Subtype.val
  have dis : Disjoint J U := by
    apply disjoint_left.mpr
    intro i ij iu
    obtain ⟨j,_,rfl⟩ := mem_image.mp iu
    exact mem_compl.mp j.property ij
  let a : Row I M := fun i => if e : i ∈ Jᶜ then b ⟨i,e⟩ else Classical.arbitrary M
  have sub : fiber (A.image (face Jᶜ)) K b ⊆ (fiber A U a).image (face Jᶜ) := by
    intro v hv
    obtain ⟨vA,vK⟩ := mem_filter.mp hv
    obtain ⟨x,hx,rfl⟩ := mem_image.mp vA
    apply mem_image_of_mem
    refine mem_filter.mpr ⟨hx,?_⟩
    intro i hi
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
    simpa [a,mem_compl.mp j.property,face] using vK j hj
  have card : U.card = K.card := card_image_of_injective _ Subtype.val_injective
  have old := (cardSpread _ _ _).mp (sp U dis a)
  rw [card] at old
  rw [cardSpread,eq]
  apply le_trans _ old
  exact mul_le_mul_of_nonneg_right
    (by exact_mod_cast (card_le_card sub).trans card_image_le) (pow_nonneg hr _)

/-- No prescribed coordinates or distributions. The tolerance here
is h³/4, with strict inequality for the column density. -/
def Ordinary (I M : Type) [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]
    (r h : ℚ) : Prop :=
  ∀ K : Finset I, K.Nonempty →
    ∀ (A : Finset (Row ↥K M)) (B : Finset (Table ↥K M)),
    A.Nonempty → Spread A ∅ (r/2) → h^3/4 < mass B →
    ∃ x ∈ A, ∀ z : Word ↥K, ∃ y ∈ B, read x y = z

theorem project (range : Ordinary I M r h) (hr : 0 ≤ r) (hh : 0 < h) :
    FullRange I M r h := by
  intro A B J an fixed sp thick
  have positiveCube : 0 < h^3 := pow_pos hh _
  by_cases empty : Jᶜ = ∅
  · obtain ⟨x,hx⟩ := an
    obtain ⟨y,hy⟩ := has_point (show 0 < mass B by linarith)
    refine ⟨x,hx,fun _ => ⟨y,hy,?_⟩⟩
    intro i hi
    have hm : i ∈ Jᶜ := mem_compl.mpr hi
    simp [empty] at hm
  have large : h^3 / 4 < mass (B.image (face Jᶜ)) :=
    lt_of_lt_of_le (by linarith) (faceMass _ _)
  obtain ⟨u,hu,all⟩ := range Jᶜ (nonempty_iff_ne_empty.mpr empty) _ _
    (an.image _) (faceSpread fixed sp (by linarith)) large
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hu
  refine ⟨x,hx,?_⟩
  intro z
  obtain ⟨v,hv,eq⟩ := all (face Jᶜ z)
  obtain ⟨y,hy,rfl⟩ := mem_image.mp hv
  exact ⟨y,hy,fun i hi => congrFun eq ⟨i,mem_compl.mpr hi⟩⟩

theorem lower {O : Type} {S : Word I → O → Prop} {t D d : ℕ} (G : Graph M S D)
    (hard : ¬ Fits S t ∅ (fun _ => false)) (pos : 0 < t)
    (hr : 0 ≤ r) (room : 2*r ≤ Fintype.card M)
    (price : 4 * 2^d * r^t ≤ (Fintype.card M : ℚ)^t)
    (range : Ordinary I M r (cutoff d t)) : 2^d < D :=
  rectangle G hard pos hr room price
    (project range hr (div_pos (div_pos (by norm_num) (by positivity)) (by positivity)))

#print axioms lower
end Localize
