import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/- The predicate 'cross p q' below is the forbidden cross from the row
   of cell p to the column of cell q.  The valid-set bound is an input. -/
namespace IntegralPieces
open Finset

theorem pinScore (t : ℤ) : -1 + t - t*(t-1) = -(1-t)^2 := by ring

/-- A small set of inequalities open at a row must lose at least one
    member at each forbidden competing row using the same dual index. -/
def cert {C I : Type} (cross : C → C → Prop) (uses free : C → I → Prop)
    (i : I) (J : Finset I) (q : C) : Prop :=
  uses q i ∧ (∀ j ∈ J, free q j) ∧
    ∀ p, uses p i → cross p q → ∃ j ∈ J, ¬free p j

theorem uncross {C I : Type} {cross : C → C → Prop} {uses free : C → I → Prop}
    {i : I} {J : Finset I} {p q : C}
    (hp : cert cross uses free i J p) (hq : cert cross uses free i J q) :
    ¬cross p q := by
  intro bad
  obtain ⟨j,hj,locked⟩ := hq.2.2 p hp.1 bad
  exact locked (hp.2.1 j hj)

/-- A finite menu of labels and a bound on every valid subset imply
    the quantitative bound, also for a partially covered test. -/
theorem countCells {C I : Type} (D : Finset C) (cross : C → C → Prop)
    (uses free : C → I → Prop) (rows : Finset I)
    (menu : I → Finset (Finset I)) (limit : ℕ)
    (valid : ∀ S : Finset C, S ⊆ D → (∀ p ∈ S, ∀ q ∈ S, ¬cross p q) → S.card ≤ limit)
    (cover : ∀ q ∈ D, ∃ i ∈ rows, ∃ J ∈ menu i, cert cross uses free i J q) :
    D.card ≤ ∑ i ∈ rows, (menu i).card * limit := by
  classical
  let cells (i : I) (J : Finset I) := D.filter (cert cross uses free i J)
  have small (i : I) (J : Finset I) : (cells i J).card ≤ limit := by
    apply valid _ (filter_subset _ _)
    intro p hp q hq
    exact uncross (mem_filter.mp hp).2 (mem_filter.mp hq).2
  have inc : D ⊆ rows.biUnion (fun i => (menu i).biUnion (cells i)) := by
    intro q hq
    obtain ⟨i,hi,J,hJ,good⟩ := cover q hq
    exact mem_biUnion.mpr ⟨i,hi,mem_biUnion.mpr ⟨J,hJ,mem_filter.mpr ⟨hq,good⟩⟩⟩
  refine (card_le_card inc).trans (card_biUnion_le.trans ?_)
  refine sum_le_sum ?_
  intro i _
  refine card_biUnion_le.trans ?_
  simpa using (sum_le_sum (s := menu i) (fun J _ => small i J))

theorem menuBound {I : Type} [DecidableEq I] (s : Finset I) (k : ℕ) :
    ((range (min s.card k + 1)).biUnion (fun j => s.powersetCard j)).card ≤
      ∑ j ∈ range (min s.card k + 1), Nat.choose s.card j := by
  classical
  refine card_biUnion_le.trans ?_
  simp only [card_powersetCard, le_refl]

#print axioms pinScore
#print axioms uncross
#print axioms countCells
#print axioms menuBound
end IntegralPieces
