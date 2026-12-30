import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace VaryRectangles
open Finset
variable {A B : Type*} [Fintype A] [Fintype B]

/-- If a table has more than one marked cell per column on average,
    every cell beyond that allowance can witness a repeated column pair. -/
theorem rectangle (S : Finset (A × B))
    (many : Fintype.card B + 2 * Fintype.card A ^ 2 < S.card) :
    ∃ i j : A, i ≠ j ∧ ∃ x y z : B, x ≠ y ∧ x ≠ z ∧ y ≠ z ∧
      (i,x) ∈ S ∧ (j,x) ∈ S ∧ (i,y) ∈ S ∧ (j,y) ∈ S ∧ (i,z) ∈ S ∧ (j,z) ∈ S := by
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
  have enough : Fintype.card (A × A) * 2 < hits.card := by
    have tot : hits.card + miss.card = S.card := filter_card_add_filter_neg_card_eq_card repeated
    rw [Fintype.card_prod]
    nlinarith only [tot, few, many]
  have chooseMate (v : ↥hits) : ∃ j, v.val.1 ≠ j ∧ (j,v.val.2) ∈ S :=
    (mem_filter.mp v.property).2
  choose mate hm using chooseMate
  let key (v : ↥hits) := (v.val.1, mate v)
  obtain ⟨⟨i,j⟩,hs⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card key
    (n := 2) (by simpa only [Fintype.card_coe] using enough)
  obtain ⟨x,y,z,hx,hy,hz,xy,xz,yz⟩ := two_lt_card_iff.mp hs
  let col (v : ↥hits) := v.val.2
  have data (v : ↥hits) (hv : key v = (i,j)) :
      v.val.1 = i ∧ i ≠ j ∧ (i,col v) ∈ S ∧ (j,col v) ∈ S := by
    obtain ⟨hi,hj⟩ := Prod.mk.inj hv
    subst i j
    exact ⟨rfl, (hm v).1, (mem_filter.mp v.property).1, (hm v).2⟩
  obtain ⟨ix,ne,fx,gx⟩ := data x (mem_filter.mp hx).2
  obtain ⟨iy,_,fy,gy⟩ := data y (mem_filter.mp hy).2
  obtain ⟨iz,_,fz,gz⟩ := data z (mem_filter.mp hz).2
  have diff {v w : ↥hits} (h : v ≠ w) (e : v.val.1 = w.val.1) : col v ≠ col w :=
    fun eq => h (Subtype.ext (Prod.ext e eq))
  exact ⟨i,j,ne,col x,col y,col z,diff xy (ix.trans iy.symm),diff xz (ix.trans iz.symm),
    diff yz (iy.trans iz.symm),fx,gx,fy,gy,fz,gz⟩

#print axioms rectangle
end VaryRectangles
