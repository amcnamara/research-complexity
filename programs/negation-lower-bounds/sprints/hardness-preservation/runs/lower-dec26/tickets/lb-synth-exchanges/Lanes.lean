import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/- The root has two physical vertices a and b. In the two given
witnesses all other edges preserve the lane bit, even when the first
word changes its selected label from one layer to the next. -/
namespace TwoLanes
open Finset

inductive Route {V : Type} (E : V → V → Prop) : V → V → List V → Prop
  | trivial (x : V) : Route E x x [x]
  | extend {x y z : V} {p : List V} : E x y → Route E y z p → Route E x z (x :: p)

theorem constantOff {V : Type} (E : V → V → Prop) (a b : V) (tag : V → Bool)
    (localEdge : ∀ x y, E x y → x ≠ a → x ≠ b → y ≠ a → y ≠ b → tag x = tag y)
    {x y : V} {p : List V} (h : Route E x y p) :
    x ∈ p ∧ (a ∉ p → b ∉ p → tag x = tag y) := by
  induction h with
  | trivial => exact ⟨List.mem_cons_self, fun _ _ => rfl⟩
  | @extend x y z p xy _ ih =>
    refine ⟨List.mem_cons_self, fun ha hb => ?_⟩
    have na : a ∉ p := fun e => ha (List.mem_cons_of_mem _ e)
    have nb : b ∉ p := fun e => hb (List.mem_cons_of_mem _ e)
    exact (localEdge x y xy (fun e => ha (e ▸ List.mem_cons_self))
      (fun e => hb (e ▸ List.mem_cons_self))
      (fun e => na (e ▸ ih.1)) (fun e => nb (e ▸ ih.1))).trans (ih.2 na nb)

theorem congestion {V I : Type} [DecidableEq V] [Fintype I]
    (E : V → V → Prop) (a b : V) (tag : V → Bool)
    (localEdge : ∀ x y, E x y → x ≠ a → x ≠ b → y ≠ a → y ≠ b → tag x = tag y)
    (s t : I → V) (p : I → List V) (J : ℕ)
    (path : ∀ i, Route E (s i) (t i) (p i))
    (different : ∀ i, tag (s i) ≠ tag (t i))
    (limit : ∀ v, (univ.filter (fun i => v ∈ p i)).card ≤ J) :
    Fintype.card I ≤ 2*J := by
  classical
  let A (v : V) := univ.filter (fun i => v ∈ p i)
  have sub : univ ⊆ A a ∪ A b := by
    intro i _
    by_cases ha : a ∈ p i
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _,ha⟩)
    have hb : b ∈ p i := by
      by_contra hn
      exact different i ((constantOff E a b tag localEdge (path i)).2 ha hn)
    exact mem_union_right _ (mem_filter.mpr ⟨mem_univ _,hb⟩)
  have bd := (card_le_card sub).trans (card_union_le _ _)
  rw [card_univ] at bd
  exact bd.trans ((Nat.add_le_add (limit a) (limit b)).trans (by omega))

#print axioms constantOff
#print axioms congestion
end TwoLanes
