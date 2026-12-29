import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MixedClock
open Finset

/-- Any step inside the rectangle increases the same potential. -/
def levelStep (x y : ℤ × ℤ) : Prop :=
  y = (x.1-1,x.2) ∨ y = (x.1+1,x.2+1)

def height (x : ℤ × ℤ) := 2*x.2-x.1

theorem fresh (z : ℕ → ℤ × ℤ) (R : ℕ)
    (walk : ∀ t < R, levelStep (z t) (z (t+1))) :
    ∀ i j : ℕ, i < j → j ≤ R → z i ≠ z j := by
  have form : ∀ t ≤ R, height (z t) = height (z 0)+t := by
    intro t ht
    induction t with
    | zero => simp
    | succ t ih =>
      have prev := ih (by omega)
      have now : height (z (t+1)) = height (z t) + 1 := by
        rcases walk t ht with e | e <;> rw [e] <;> unfold height <;> simp <;> omega
      omega
  intro i j lt le eq
  have fst := form i (by omega)
  rw [eq,form j le] at fst
  omega

variable {X Y : Type} [DecidableEq X] [DecidableEq Y]

/-- Packing of mutually disjoint boxes with a bounded number of
    overlapping starts per box. -/
theorem packing (U : Finset X) (box : X → Finset Y)
    (nonempty : ∀ i ∈ U, (box i).Nonempty)
    (D : ℕ)
    (degree : ∀ i ∈ U, (U.filter fun j => ¬ Disjoint (box j) (box i)).card ≤ D) :
    ∃ T ⊆ U, (∀ i ∈ T, ∀ j ∈ T, i ≠ j → Disjoint (box i) (box j)) ∧
      U.card ≤ T.card*D := by
  let good := U.powerset.filter
    (fun T => ∀ i ∈ T, ∀ j ∈ T, i ≠ j → Disjoint (box i) (box j))
  have start : ∅ ∈ good := by simp [good]
  obtain ⟨T,hT,largest⟩ := exists_max_image good card ⟨∅,start⟩
  obtain ⟨sub,ok⟩ := mem_filter.mp hT
  have inc := mem_powerset.mp sub
  refine ⟨T,inc,ok,?_⟩
  let bad := fun i => U.filter fun j => ¬ Disjoint (box j) (box i)
  have covered : U ⊆ T.biUnion bad := by
    intro j hj
    by_cases out : j ∈ T
    · apply mem_biUnion.mpr
      refine ⟨j,out,mem_filter.mpr ⟨hj,?_⟩⟩
      obtain ⟨y,hy⟩ := nonempty j hj
      exact fun e => disjoint_left.mp e hy hy
    by_contra h
    have sep : ∀ i ∈ T, Disjoint (box j) (box i) := by
      intro i hi
      by_contra fail
      exact h (mem_biUnion.mpr ⟨i,hi,mem_filter.mpr ⟨hj,fail⟩⟩)
    have more : insert j T ∈ good := by
      refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hj inc),?_⟩
      intro a ha b hb ne
      rcases mem_insert.mp ha with rfl | haT
      · rcases mem_insert.mp hb with rfl | hb
        · exact (ne rfl).elim
        exact sep _ hb
      rcases mem_insert.mp hb with rfl | hb
      · exact (sep _ haT).symm
      exact ok _ haT _ hb ne
    have lt := largest _ more
    rw [card_insert_of_not_mem out] at lt
    omega
  exact (card_le_card covered).trans
    (card_biUnion_le_card_mul T bad D (fun i hi => degree _ (inc hi)))

#print axioms fresh
#print axioms packing
end MixedClock
