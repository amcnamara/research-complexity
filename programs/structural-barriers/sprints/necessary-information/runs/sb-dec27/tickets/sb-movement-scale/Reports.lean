import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators

/- Finite steps of the movement lower bound. -/
namespace SignedReports
open Finset

/-- At a complete slot, a report in the selected first-partition windows occurs
exactly for the actual sign when that route was selected. Routes are common
to the two preparations, including a possible absent route. -/
theorem signedAnswer {left right : Bool} (selected : Bool → Prop)
    (available : ∃ b, selected b)
    (agree : ∀ b, (b = left ∧ selected b) ↔ (b = right ∧ selected b)) :
    left = right := by
  obtain ⟨b, hb⟩ := available
  have same : b = left ↔ b = right :=
    ⟨fun h => ((agree b).mp ⟨h, hb⟩).1, fun h => ((agree b).mpr ⟨h, hb⟩).1⟩
  cases b <;> cases left <;> cases right <;> simp_all

theorem referenceEdge {x y s r : Bool} (selected : Bool → Prop)
    (available : ∃ b, selected b)
    (agree : ∀ b, (b = (x ^^ s) ∧ selected b) ↔ (b = (y ^^ r) ∧ selected b)) :
    (x ^^ y) = (s ^^ r) := by
  have eq := signedAnswer selected available agree
  clear agree available selected
  revert eq
  decide +revert

/-- The observed signed pair reveals its mask even with an unknown sign. -/
theorem readMask (bit sign mask : Bool) :
    ((bit ^^ sign) ^^ ((bit ^^ mask) ^^ sign)) = mask := by
  decide +revert

/-- Exterior zero vectors cannot outnumber completions with a common prefix
when a fixed interior can be spliced with each of them. -/
theorem splicedVectors (interior : Fin 5 → ℕ)
    (ext words : Finset (Fin 5 → ℕ)) (c : ℕ)
    (valid : ∀ x ∈ ext, (fun i => interior i + x i) ∈ words)
    (few : words.card ≤ 2 * c) : ext.card ≤ 2 * c := by
  apply le_trans _ few
  apply card_le_card_of_injOn (fun x i => interior i + x i) valid
  intro x _ y _ h
  exact funext fun i => Nat.add_left_cancel (congrFun h i)

variable {V Ω : Type*} [Fintype V] [Fintype Ω]

/-- For a set of columns, if each touched column has an identical partner
then the number of distinct columns drops by at least half the touched count. -/
theorem columnCount {U : Type*} [DecidableEq U] (col : V → U)
    (A : Finset V) (pair : ∀ v ∈ A, ∃ u, v ≠ u ∧ col u = col v) :
    2 * (univ.image col).card + A.card ≤ 2 * Fintype.card V := by
  classical
  let I := univ.image col
  have mapped : A.toSet.MapsTo col I :=
    fun v _ => mem_image_of_mem col (mem_univ v)
  have point (b : U) (hb : b ∈ I) :
      2 + (A.filter fun v => col v = b).card ≤
        2 * (univ.filter fun v => col v = b).card := by
    obtain ⟨v, _, hv⟩ := mem_image.mp hb
    have pos : 0 < (univ.filter fun u => col u = b).card :=
      card_pos.mpr ⟨v, mem_filter.mpr ⟨mem_univ _, hv⟩⟩
    have sub : A.filter (fun u => col u = b) ⊆ univ.filter (fun u => col u = b) :=
      filter_subset_filter _ (subset_univ _)
    have le := card_le_card sub
    by_cases h : (A.filter fun u => col u = b).Nonempty
    · obtain ⟨w, hw⟩ := h
      obtain ⟨hwA, hwc⟩ := mem_filter.mp hw
      obtain ⟨u, hne, hu⟩ := pair w hwA
      have two : 1 < (univ.filter fun i => col i = b).card :=
        one_lt_card.mpr ⟨w, sub hw, u, mem_filter.mpr ⟨mem_univ _, hu.trans hwc⟩, hne⟩
      omega
    · rw [not_nonempty_iff_eq_empty.mp h, card_empty]
      omega
  have hs := sum_le_sum point
  rw [sum_add_distrib, ← mul_sum, ← card_eq_sum_card_fiberwise mapped,
      ← card_eq_sum_card_image col univ, card_univ, sum_const, Nat.nsmul_eq_mul] at hs
  simpa only [I, mul_comm (univ.image col).card 2] using hs

/-- With fixed edge differences, injective arrays have at most one
free bit per distinct column of the table of differences from a fixed array. -/
theorem arrayBound (P : Ω → V → Bool) (inj : Function.Injective P)
    (base : Ω) (A : Finset V)
    (constraints : ∀ v ∈ A, ∃ u, v ≠ u ∧ ∃ c, ∀ s, (P s v ^^ P s u) = c) :
    ∃ k : ℕ, Fintype.card Ω ≤ 2 ^ k ∧ 2*k + A.card ≤ 2 * Fintype.card V := by
  classical
  let col : V → Ω → Bool := fun v s => P s v ^^ P base v
  have pair : ∀ v ∈ A, ∃ u, v ≠ u ∧ col u = col v := by
    intro v hv
    obtain ⟨u, hne, c, eq⟩ := constraints v hv
    refine ⟨u, hne, funext fun s => ?_⟩
    have swap : ∀ x y z t : Bool, (x ^^ y) = (z ^^ t) → (y ^^ t) = (x ^^ z) := by
      decide
    exact swap _ _ _ _ ((eq s).trans (eq base).symm)
  let I := univ.image col
  let encode : Ω → ↥I → Bool := fun s b => b.val s
  have enc : Function.Injective encode := by
    intro s t he
    apply inj
    funext v
    have e : (P s v ^^ P base v) = (P t v ^^ P base v) :=
      congrFun he ⟨col v, mem_image_of_mem _ (mem_univ _)⟩
    have cancel : ∀ x y z : Bool, (x ^^ z) = (y ^^ z) → x = y := by decide
    exact cancel _ _ _ e
  refine ⟨I.card, ?_, columnCount col A pair⟩
  simpa using Fintype.card_le_of_injective encode enc

#print axioms signedAnswer
#print axioms referenceEdge
#print axioms readMask
#print axioms splicedVectors
#print axioms columnCount
#print axioms arrayBound
end SignedReports
