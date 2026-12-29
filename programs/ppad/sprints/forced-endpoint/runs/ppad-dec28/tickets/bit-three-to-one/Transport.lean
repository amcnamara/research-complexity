import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite accounting for moving transcript cylinders in bits.md. -/
namespace EndpointTransport
open Finset
open scoped Classical
noncomputable section

variable {T W : Type}

/-- A set of accepting transcripts in a control stays disjoint in the deletion
if a joint realization there always extends back to a joint realization here. -/
theorem transport (ts : Finset T) (src dst : T → Finset W)
    (unique : ∀ i ∈ ts, ∀ j ∈ ts, ∀ w ∈ src i, w ∈ src j → i = j)
    (back : ∀ i ∈ ts, ∀ j ∈ ts, ∀ w ∈ dst i, w ∈ dst j → ∃ z ∈ src i, z ∈ src j)
    (mass : ∀ i ∈ ts, (src i).card = (dst i).card) :
    (ts.biUnion src).card = (ts.biUnion dst).card := by
  have a : ts.toSet.PairwiseDisjoint src := by
    intro i hi j hj hij
    exact disjoint_left.mpr fun {z} hz hz' => hij (unique i hi j hj z hz hz')
  have b : ts.toSet.PairwiseDisjoint dst := by
    intro i hi j hj hij
    apply disjoint_left.mpr
    intro w hw hw'
    obtain ⟨z, hz, hz'⟩ := back i hi j hj w hw hw'
    exact hij (unique i hi j hj z hz hz')
  rw [card_biUnion a, card_biUnion b]
  exact sum_congr rfl mass

/-- Two unions of transported misses fit inside one joint fibre. -/
theorem pairedHits (joint left right : Finset W) (hitL hitR : ℕ)
    (sizeL : left.card + hitL = joint.card)
    (sizeR : right.card + hitR = joint.card)
    (within : left ∪ right ⊆ joint)
    (noReplay : ∀ w ∈ left, w ∉ right) :
    joint.card ≤ hitL + hitR := by
  have h := card_le_card within
  rw [card_union_of_disjoint (disjoint_left.mpr fun {w} hw => noReplay w hw)] at h
  omega

/-- Sum over directed choices under the exchange, including encoding multiplicity.
The budget below counts total hits, with D the maximum number of heavy rows. -/
theorem aggregate {I : Type} [Fintype I] (flip : I ≃ I) (hit : I → ℕ)
    (controls n M D : ℕ) (hc : 0 < controls) (hm : 0 < M) (hd : 0 < D)
    (options : Fintype.card I = controls * (n - 1))
    (pair : ∀ i, M ≤ hit i + hit (flip i))
    (budget : ∑ i, hit i ≤ controls * M * (2 * D - 1)) :
    n + 1 ≤ 4 * D := by
  have total : ∑ _i : I, M ≤ ∑ i, (hit i + hit (flip i)) :=
    sum_le_sum fun i _ => pair i
  rw [sum_const, card_univ, Nat.nsmul_eq_mul, options, sum_add_distrib,
    Equiv.sum_comp flip hit] at total
  have cap : controls * M * (n - 1) ≤ controls * M * ((2 * D - 1) + (2 * D - 1)) := by
    rw [Nat.mul_right_comm controls M (n - 1), Nat.mul_add]
    exact total.trans (Nat.add_le_add budget budget)
  have := Nat.le_of_mul_le_mul_left cap (Nat.mul_pos hc hm)
  omega

/-- In the weighted argument, charge any common index to the left allowance.
No assumption about disjointness of its realizations is needed. -/
theorem weightedPair [Fintype T] (a b joint allowance : T → ℝ)
    (hitA hitB budget slack : ℝ)
    (acap : ∀ t, a t ≤ joint t) (bcap : ∀ t, b t ≤ joint t)
    (either : ∀ t, b t = 0 ∨ a t ≤ allowance t)
    (ha : ∀ t, 0 ≤ allowance t)
    (left : (∑ t, a t) + hitA = 1) (right : (∑ t, b t) + hitB = 1)
    (common : ∑ t, joint t ≤ budget) (light : ∑ t, allowance t ≤ slack) :
    2 - budget - slack ≤ hitA + hitB := by
  have bound : ∑ t, (a t + b t) ≤ ∑ t, (joint t + allowance t) := by
    refine sum_le_sum fun t _ => ?_
    rcases either t with h | h
    · rw [h]
      exact add_le_add (acap t) (ha t)
    · rw [add_comm (a t)]
      exact add_le_add (bcap t) h
  rw [sum_add_distrib, sum_add_distrib] at bound
  linarith

/-- Average a lower bound on the pair charge over directed choices. -/
theorem weightedAggregate {I : Type} [Fintype I] (flip : I ≃ I) (hit : I → ℝ)
    (controls options D gap : ℝ) (hc : 0 < controls)
    (count : (Fintype.card I : ℝ) = controls * options)
    (pair : ∀ i, gap ≤ hit i + hit (flip i))
    (budget : ∑ i, hit i ≤ controls * (2 * D)) :
    options * gap ≤ 4 * D := by
  have total : ∑ _i : I, gap ≤ ∑ i, (hit i + hit (flip i)) :=
    sum_le_sum fun i _ => pair i
  rw [sum_const, card_univ, nsmul_eq_mul, count, sum_add_distrib,
    Equiv.sum_comp flip hit] at total
  apply le_of_mul_le_mul_left _ hc
  linarith

#print axioms transport
#print axioms pairedHits
#print axioms aggregate
#print axioms weightedPair
#print axioms weightedAggregate
end
end EndpointTransport
