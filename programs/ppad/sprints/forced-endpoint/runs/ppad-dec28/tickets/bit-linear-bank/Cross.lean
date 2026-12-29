import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/- The symmetric product of two projected code symbols has a row and a
   column at each simultaneous pivot. The overlap costs one ternary symbol. -/
namespace Bank
open Finset
open scoped Classical

abbrev F := ZMod 3
abbrev Vec (h : ℕ) := Fin h → F
abbrev Pair (h : ℕ) := Vec h × Vec h
abbrev Grid (h : ℕ) := Fin h × Fin h
variable {h s : ℕ}

def cross (i : Fin h) (w : Pair h) (p : Grid h) : F :=
  (if p.1 = i then w.2 p.2 else 0) + (if p.2 = i then w.1 p.1 else 0)

def touch (i : Fin h) (p : Grid h) : Prop := p.1 = i ∨ p.2 = i

theorem crossBound (I : Finset (Fin h)) (P : Finset (Grid h))
    (W : Set (Grid h → F))
    (detect : ∀ x ∈ W, ∀ y ∈ W, (∀ p ∈ P, x p = y p) → x = y)
    (many : ∀ i ∈ I, 3^s < (univ.filter (fun w : Pair h => cross i w ∈ W)).card) :
    I.card * s ≤ P.card * 2 := by
  have lower (i : Fin h) (hi : i ∈ I) : s ≤ (P.bipartiteAbove touch i).card := by
    let U := univ.filter (fun w : Pair h => cross i w ∈ W)
    let J := P.bipartiteAbove touch i
    let f : U → (J → F) × F := fun w => (fun p => cross i w.val p.val, w.val.1 i)
    have inj : Function.Injective f := by
      intro u v eq
      obtain ⟨same, last⟩ := Prod.mk.inj eq
      have all : cross i u.val = cross i v.val := by
        apply detect _ (mem_filter.mp u.property).2 _ (mem_filter.mp v.property).2
        intro p hp
        by_cases use : touch i p
        · exact congrFun same ⟨p,(mem_bipartiteAbove touch).mpr ⟨hp,use⟩⟩
        · simp only [touch,not_or] at use
          simp [cross,use.1,use.2]
      apply Subtype.ext
      apply Prod.ext
      · funext j
        by_cases hji : j = i
        · exact hji.symm ▸ last
        · simpa [cross,hji] using congrFun all (j,i)
      · funext j
        by_cases hji : j = i
        · subst j
          change u.val.1 i = v.val.1 i at last
          simpa [cross,last] using congrFun all (i,i)
        · simpa [cross,hji] using congrFun all (i,j)
    have count : U.card ≤ 3^(J.card+1) := by
      simpa only [Fintype.card_coe,Fintype.card_prod,Fintype.card_fun,F,ZMod.card,pow_succ]
        using Fintype.card_le_of_injective f inj
    have lt : 3^s < 3^(J.card+1) := (many i hi).trans_le count
    exact Nat.le_of_lt_succ (Nat.lt_of_not_ge fun ge =>
      (Nat.not_le_of_gt lt) (Nat.pow_le_pow_right (by decide) ge))
  apply card_mul_le_card_mul touch lower
  intro p _
  have sub : I.bipartiteBelow touch p ⊆ {p.1,p.2} := by
    intro i hi
    have e := ((mem_bipartiteBelow touch).mp hi).2
    simpa [touch,eq_comm] using e
  exact (card_le_card sub).trans (card_le_two)

#print axioms crossBound
end Bank
