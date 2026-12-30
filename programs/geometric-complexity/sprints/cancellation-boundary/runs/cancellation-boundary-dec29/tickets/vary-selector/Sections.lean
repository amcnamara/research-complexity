import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

namespace VarySections
open Finset
variable {A B X : Type*} [Fintype A] [Fintype X]

/-- Choose a translated set of rows. Each offset acts by a permutation
    on the center. In the cube, offsets are distinct low-weight masks. -/
theorem translate (S : Finset (A × B)) (g : X → A ≃ A) (d : ℕ)
    (many : Fintype.card A * d < S.card * Fintype.card X) :
    ∃ c : A, ∃ W : Finset (X × B), d < W.card ∧ ∀ z ∈ W, (g z.1 c,z.2) ∈ S := by
  classical
  let center (z : ↥S × X) := (g z.2).symm z.1.val.1
  obtain ⟨c,hc⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card center
    (n := d) (by simpa only [Fintype.card_prod,Fintype.card_coe] using many)
  let U := univ.filter (fun z => center z = c)
  let out (z : ↥S × X) := (z.2,z.1.val.2)
  have back (z : ↥S × X) (hz : z ∈ U) : g z.2 c = z.1.val.1 := by
    rw [← (mem_filter.mp hz).2]
    exact Equiv.apply_symm_apply _ _
  refine ⟨c,U.image out,?_,?_⟩
  · rw [card_image_of_injOn]
    · exact hc
    intro x hx y hy eq
    obtain ⟨h1,h2⟩ := Prod.mk.inj eq
    refine Prod.ext (Subtype.ext (Prod.ext ?_ h2)) h1
    rw [← back x hx, ← back y hy,h1]
  · intro z hz
    obtain ⟨w,hw,rfl⟩ := mem_image.mp hz
    change (g w.2 c,w.1.val.2) ∈ S
    rw [back w hw]
    exact w.1.property

variable [Fintype B]

/-- The common column set must be large enough to average again,
    even when the positions permitted in the next ball depend on the row pair. -/
theorem common (S : Finset (A × B)) (d : ℕ)
    (many : Fintype.card B + Fintype.card A ^ 2 * d < S.card) :
    ∃ i j : A, i ≠ j ∧ ∃ W : Finset B, d < W.card ∧
      ∀ y ∈ W, (i,y) ∈ S ∧ (j,y) ∈ S := by
  classical
  let repeated (v : A × B) := ∃ j, v.1 ≠ j ∧ (j,v.2) ∈ S
  let hits := S.filter repeated
  let miss := S.filter (fun v => ¬repeated v)
  have few : miss.card ≤ Fintype.card B := by
    refine card_le_card_of_injOn Prod.snd (fun _ _ => mem_univ _) ?_
    rintro ⟨i,x⟩ hi ⟨j,y⟩ hj eq
    change x = y at eq
    subst y
    have h : i = j := by
      by_contra hne
      exact (mem_filter.mp hi).2 ⟨j,hne,(mem_filter.mp hj).1⟩
    rw [h]
  have enough : Fintype.card (A × A) * d < hits.card := by
    have tot : hits.card + miss.card = S.card := filter_card_add_filter_neg_card_eq_card repeated
    rw [Fintype.card_prod]
    nlinarith only [tot, few, many]
  have chooseMate (v : ↥hits) : ∃ j, v.val.1 ≠ j ∧ (j,v.val.2) ∈ S :=
    (mem_filter.mp v.property).2
  choose mate hm using chooseMate
  let key (v : ↥hits) := (v.val.1, mate v)
  obtain ⟨⟨i,j⟩,hs⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card key
    (n := d) (by simpa only [Fintype.card_coe] using enough)
  let U := univ.filter (fun z => key z = (i,j))
  let col (v : ↥hits) := v.val.2
  have data (v : ↥hits) (hv : v ∈ U) :
      v.val.1 = i ∧ i ≠ j ∧ (i,col v) ∈ S ∧ (j,col v) ∈ S := by
    obtain ⟨hi,hj⟩ := Prod.mk.inj (mem_filter.mp hv).2
    subst i j
    exact ⟨rfl, (hm v).1, (mem_filter.mp v.property).1, (hm v).2⟩
  obtain ⟨z,hz⟩ := card_pos.mp (show 0 < U.card from lt_of_le_of_lt (Nat.zero_le _) hs)
  refine ⟨i,j,(data z hz).2.1,U.image col,?_,?_⟩
  · rw [card_image_of_injOn]
    · exact hs
    intro x hx y hy eq
    exact Subtype.ext (Prod.ext ((data x hx).1.trans (data y hy).1.symm) eq)
  · intro y hy
    obtain ⟨w,hw,rfl⟩ := mem_image.mp hy
    exact (data w hw).2.2

#print axioms translate
#print axioms common
end VarySections
