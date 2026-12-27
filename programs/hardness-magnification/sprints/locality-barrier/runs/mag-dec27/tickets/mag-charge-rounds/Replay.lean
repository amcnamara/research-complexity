import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Basic

/-! Finite deterministic and counting steps in the round bounds. -/
namespace RoundCost
open Finset

/-- S is the set of high steps of one coordinate in one phase.
U consists of some of its appearances while unmarked. Only the start
of the last relevant batch matters, even for intermittent high steps. -/
theorem residence (S U : Finset ℕ) (start : ℕ → ℕ) (m : ℕ)
    (sub : U ⊆ S) (width : ∀ i ∈ U, i < start i + m)
    (frozen : ∀ i ∈ U, (S.filter (· < start i)).card < m) :
    U.card ≤ 2 * m := by
  rcases U.eq_empty_or_nonempty with h | h
  · simp [h]
  let i := U.max' h
  have hi : i ∈ U := U.max'_mem h
  have covered : U ⊆ S.filter (· < start i) ∪ Ico (start i) (start i + m) := by
    intro j hj
    have lt : j < start i + m :=
      lt_of_le_of_lt (U.le_max' j hj) (width i hi)
    rcases lt_or_ge j (start i) with left | right
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨sub hj, left⟩))
    exact mem_union.mpr (.inr (mem_Ico.mpr ⟨right, lt⟩))
  apply (card_le_card covered).trans
  apply (card_union_le _ _).trans
  rw [Nat.card_Ico]
  have fewer := frozen i hi
  omega

#print axioms residence

/-- Summing the unmarked high counts observed across the steps of one phase. -/
theorem totalResidence {A : Type} (active : Finset A) (steps : Finset ℕ)
    (high : A → Finset ℕ) (openAt : ℕ → A → Prop) [∀ i, DecidablePred (openAt i)]
    (start : ℕ → ℕ) (m : ℕ)
    (width : ∀ i ∈ steps, i < start i + m)
    (ok : ∀ a ∈ active, ∀ i ∈ steps, openAt i a →
      i ∈ high a ∧ ((high a).filter (· < start i)).card < m) :
    ∑ i ∈ steps, (active.filter (openAt i)).card ≤ active.card * (2*m) := by
  simp_rw [card_filter]
  have count : active.card * (2*m) = ∑ _ ∈ active, 2*m := by simp
  rw [sum_comm, count]
  refine sum_le_sum ?_
  intro a ha
  rw [← card_filter]
  apply residence (high a) _ start
  · intro i hi
    obtain ⟨si, ea⟩ := mem_filter.mp hi
    exact (ok a ha i si ea).1
  · intro i hi
    exact width i (mem_filter.mp hi).1
  · intro i hi
    obtain ⟨si, ea⟩ := mem_filter.mp hi
    exact (ok a ha i si ea).2

/-- At one hypothetical answer, use a pointwise bound on reciprocal fiber
size. The exponent in that bound can depend on the particular filling. -/
theorem reciprocal {X O : Type} [DecidableEq O] (cube consistent : Finset X)
    (obs : X → O) (weight : X → ℚ)
    (sub : consistent ⊆ cube) (recover : Set.InjOn obs ↑consistent)
    (large : ∀ x ∈ cube, 1 ≤ ((cube.filter (fun y => obs y = obs x)).card : ℚ) * weight x) :
    (consistent.card : ℚ) ≤ ∑ x ∈ cube, weight x := by
  have hi : (consistent.image obs).card ≤ (cube.image obs).card :=
    card_le_card (image_mono obs sub)
  rw [card_image_of_injOn recover] at hi
  apply (Nat.cast_le.mpr hi).trans
  have maps : ∀ x ∈ cube, obs x ∈ cube.image obs := fun _ => mem_image_of_mem obs
  rw [← sum_fiberwise_of_maps_to maps weight]
  have ones : ((cube.image obs).card : ℚ) = ∑ _o ∈ cube.image obs, (1 : ℚ) := by simp
  rw [ones]
  apply sum_le_sum
  intro o ho
  obtain ⟨a, ha, rfl⟩ := mem_image.mp ho
  let s := cube.filter (fun y => obs y = obs a)
  have hs : s.Nonempty := ⟨a, mem_filter.mpr ⟨ha, rfl⟩⟩
  obtain ⟨x, hx, least⟩ := exists_min_image s weight hs
  obtain ⟨hc, he⟩ := mem_filter.mp hx
  have base := large x hc
  rw [he] at base
  apply base.trans
  rw [← nsmul_eq_mul, ← sum_const]
  exact sum_le_sum least

#print axioms totalResidence
#print axioms reciprocal
end RoundCost
