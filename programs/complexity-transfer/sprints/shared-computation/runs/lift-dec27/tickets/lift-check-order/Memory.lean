import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union

/- The cost here is strict width. The inductive witness can duplicate
   continuations. It puts no cost on the number of subcube nodes. -/
namespace OrderCheck
open Finset
variable {I L : Type}
abbrev Word (I : Type) := I → Bool

def fits (J : Finset I) (u z : Word I) : Prop := ∀ i ∈ J, z i = u i

inductive Narrow (R : L → Word I → Prop) (bound : ℕ) : Finset I → Word I → Prop where
  | sink {J u} (small : J.card < bound) (label : L)
      (valid : ∀ z, fits J u z → R label z) : Narrow R bound J u
  | split {J u A a B b} (small : J.card < bound)
      (left : Narrow R bound A a) (right : Narrow R bound B b)
      (cover : ∀ z, fits J u z → fits A a z ∨ fits B b z) : Narrow R bound J u

variable {R : L → Word I → Prop} {n : ℕ}

/-- Bypass a step that would only forget bits, even at the full root. -/
theorem reroot {J A : Finset I} {u a : Word I}
    (small : J.card < n) (run : Narrow R n A a)
    (sub : ∀ z, fits J u z → fits A a z) : Narrow R n J u := by
  cases run with
  | sink _ label valid => exact .sink small label (fun z hz => valid z (sub z hz))
  | split _ lhs rhs cover => exact .split small lhs rhs (fun z hz => cover z (sub z hz))

variable [DecidableEq I]

/-- Ask the remaining positions, then use a possibly larger child cube. -/
theorem ask (K J : Finset I) (u : Word I) (cost : (K ∪ J).card < n)
    (branches : ∀ v, fits J u v → ∃ A a,
        Narrow R n A a ∧ ∀ z, fits (K ∪ J) v z → fits A a z) :
    Narrow R n J u := by
  induction K using Finset.induction_on generalizing J u with
  | empty =>
    simp only [empty_union] at cost branches
    obtain ⟨_, _, run, sub⟩ := branches u (fun _ _ => rfl)
    exact reroot cost run sub
  | @insert i K _ ih =>
    have small := lt_of_le_of_lt (card_le_card (show J ⊆ insert i K ∪ J from subset_union_right)) cost
    have eq : K ∪ insert i J = insert i K ∪ J := by ext; simp
    by_cases old : i ∈ J
    · rw [insert_eq_of_mem old] at eq
      rw [← eq] at cost branches
      exact ih J u cost branches
    have side (b : Bool) : Narrow R n (insert i J) (Function.update u i b) := by
      refine ih _ _ (eq.symm ▸ cost) ?_
      rw [eq]
      intro v hv
      apply branches v
      intro j hj
      have ne : j ≠ i := by rintro rfl; contradiction
      exact (hv j (mem_insert_of_mem hj)).trans (Function.update_of_ne ne _ _)
    refine .split small (side false) (side true) ?_
    intro z hz
    have extend : fits (insert i J) (Function.update u i (z i)) z := by
      intro j hj
      rcases mem_insert.mp hj with rfl | hj
      · simp
      · have ne : j ≠ i := by rintro rfl; contradiction
        rw [Function.update_of_ne ne]
        exact hz j hj
    cases h : z i
    · left; rwa [h] at extend
    · right; rwa [h] at extend

/-- Hold one row fixed. The column witnessing a queried branch can depend
    on it. The choice of the child may depend on that column. -/
theorem simultaneous {Y : Type} (k : ℕ) (J : Finset I) (u : Word I)
    (A : Bool → Finset I) (read : Y → Word I) (contains : Bool → Y → Prop)
    (old : J.card < k) (next : ∀ c, (A c).card < k)
    (memory : ∀ y, fits J u (read y))
    (range : ∀ v, ∃ y, fits ((A false ∪ A true) \ J) v (read y))
    (cover : ∀ y, ∃ c, contains c y)
    (stored : ∀ c y, contains c y → Narrow R (3*k) (A c) (read y)) :
    Narrow R (3*k) J u := by
  apply ask (A false ∪ A true)
  · have p := card_union_le (A false) (A true)
    have q := card_union_le (A false ∪ A true) J
    have := next false
    have := next true
    omega
  intro v matchJ
  obtain ⟨y, hy⟩ := range v
  obtain ⟨c, hc⟩ := cover y
  refine ⟨A c, read y, stored c y hc, ?_⟩
  intro z hz i hi
  have hiA : i ∈ A false ∪ A true := by
    cases c
    · exact mem_union_left _ hi
    · exact mem_union_right _ hi
  rw [hz i (mem_union_left _ hiA)]
  by_cases h : i ∈ J
  · exact (matchJ i h).trans (memory y i h).symm
  · exact (hy i (mem_sdiff.mpr ⟨hiA, h⟩)).symm

#print axioms OrderCheck.simultaneous
end OrderCheck
