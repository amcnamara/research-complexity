import Edges

/-!
For arbitrarily fixed schedules, compare many replacements at once.
A reference signature and an additive record per replaceable block
suffice. We count the replacements matching that specific reference.
-/

namespace RepeatDonor
open Finset
open scoped Classical
noncomputable section

variable {D U W : Type} [AddCommGroup D] [AddCommGroup U]
  [Fintype D] [Fintype U]

theorem matching (f : D →+ U) (x : D) :
    Fintype.card D ≤ #{v | f v = f x} * Fintype.card U := by
  let rep (u : U) : D := if h : ∃ v, f v = u then h.choose else 0
  have hrep (v : D) : f (rep (f v)) = f v := by
    have h : ∃ z, f z = f v := ⟨v,rfl⟩
    simpa only [rep,dif_pos h] using h.choose_spec
  let enc (v : D) : {z : D // f z = f x} × U :=
    (⟨v - rep (f v) + x, by rw [map_add,map_sub,hrep,sub_self,zero_add]⟩, f v)
  have inj : Function.Injective enc := by
    intro u v e
    have l : u - rep (f u) + x = v - rep (f v) + x :=
      congrArg (fun z => z.1.val) e
    have r : f u = f v := congrArg Prod.snd e
    rw [r] at l
    exact sub_left_inj.mp (add_right_cancel l)
  simpa only [Fintype.card_prod,Fintype.card_subtype] using Fintype.card_le_of_injective enc inj

theorem allBlocks {s : ℕ} (f : Fin s → D →+ U) (x : D)
    (word : (Fin s → D) → W) (inj : Function.Injective word)
    (acc : Finset W) (go : ∀ v, (∀ i, f i (v i) = f i x) → word v ∈ acc) :
    Fintype.card D ^ s ≤ acc.card * Fintype.card U ^ s := by
  let z : (Fin s → D) →+ (Fin s → U) :=
    { toFun := fun v i => f i (v i)
      map_zero' := by funext i; exact map_zero (f i)
      map_add' := by intro v w; funext i; exact map_add (f i) _ _ }
  let p : Fin s → D := fun _ => x
  let V := univ.filter fun v => z v = z p
  have sub : V.image word ⊆ acc := by
    intro w hw
    obtain ⟨v, hv, rfl⟩ := mem_image.mp hw
    exact go v fun i => congrFun (mem_filter.mp hv).2 i
  have small := card_le_card sub
  rw [card_image_of_injective _ inj] at small
  have bound := matching z p
  rw [Fintype.card_fun, Fintype.card_fun,Fintype.card_fin] at bound
  refine bound.trans (Nat.mul_le_mul_right _ ?_)
  convert small using 1
  congr 1
  ext v
  simp [V]

variable {F E : Type} [Field F] [Field E] [Fintype F] [Fintype E] {K N s h : ℕ}

abbrev Record (F E : Type) (h : ℕ) := (Fin h → E) × (Fin h → E) × F × F

theorem box (base : Fintype.card F = N) (ext : Fintype.card E = N^2)
    (p : Fin K → F) (f : Fin s → (Fin K → F) →+ Record F E h)
    (word : (Fin s → Fin K → F) → W) (inj : Function.Injective word)
    (acc : Finset W) (go : ∀ v, (∀ i, f i (v i) = f i p) → word v ∈ acc)
    (pos : 0 < N) (fit : 4*h+2 ≤ K) :
    N^((K-(4*h+2))*s) ≤ acc.card := by
  have bound := allBlocks f p word inj acc go
  have c : Fintype.card (Record F E h) = N^(4*h+2) := by
    simp only [Record,Fintype.card_prod,Fintype.card_fun,Fintype.card_fin,
      base,ext,← pow_mul]
    rw [show 4*h+2 = 2*h+(2*h+(1+1)) by ring, pow_add N (2*h),
      pow_add N (2*h),pow_add N 1, pow_one]
  rw [c,Fintype.card_fun,Fintype.card_fin,base,← pow_mul,← pow_mul] at bound
  apply Nat.le_of_mul_le_mul_right _ (show 0 < N^((4*h+2)*s) by positivity)
  rw [← pow_add,← add_mul, Nat.sub_add_cancel fit]
  exact bound

theorem manyFalse (acc yes : Finset W) {a t : ℕ}
    (small : yes.card ≤ t) (big : a + t ≤ acc.card) :
    a ≤ (acc \ yes).card := by
  have h := card_sdiff_add_card_inter acc yes
  have le : (acc ∩ yes).card ≤ yes.card := card_le_card inter_subset_right
  omega

end
end RepeatDonor

#print axioms RepeatDonor.matching
#print axioms RepeatDonor.allBlocks
#print axioms RepeatDonor.box
#print axioms RepeatDonor.manyFalse
