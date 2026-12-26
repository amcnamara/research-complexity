import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NeutralPads

open Finset

/-- A reference pair (r,w) specifies both counts without learning a row.
    The physical setting is i edges above this pair in both coordinates. -/
theorem align {C B F J r w d i : ℕ} (lo : C+d ≤ r) (hi : r ≤ C+J)
    (top : B+r ≤ w) (endpt : w ≤ B+r+F) (di : i ≤ d) :
    let h := r-C
    let j := w-(B+r)
    i ≤ h ∧ h ≤ J ∧ j ≤ F ∧
    C+i+(h-i) = r ∧ B+(C+i+(h-i))+j = w ∧
    C+i+h = r+i ∧ B+(C+i+h)+j = w+i ∧
    ∀ h' j' : ℕ, C+h' = r → B+r+j' = w → h' = h ∧ j' = j := by
  dsimp
  refine ⟨by omega, by omega, by omega, by omega, by omega, by omega, by omega, ?_⟩
  intro h j h₁ h₂
  omega

/-- Distinct sets of optional edges give distinct labelled graphs.
    Restrict to safe choices before bounding an orbit fibre. -/
theorem fibre {A B : Type*} (safe : Finset A) (orbit : Finset B) (f : A → B)
    (hinj : Set.InjOn f (safe : Set A)) (k : ℕ)
    (cap : k * orbit.card ≤ safe.card) [DecidableEq B] :
    k * (safe.filter (fun a => f a ∈ orbit)).card ≤ safe.card := by
  have h := card_le_card_of_injOn f
    (s := safe.filter (fun a => f a ∈ orbit)) (t := orbit)
    (fun a ha => (mem_filter.mp ha).2)
    (fun _ ha _ hb e => hinj (mem_filter.mp ha).1 (mem_filter.mp hb).1 e)
  exact le_trans (Nat.mul_le_mul_left _ h) cap

/-- Dropping an unsafe tail only loses its probability for a [0,1] score. -/
theorem unsafeTail (u a b : ℝ) (hu : 0 ≤ u) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (hb' : b ≤ 1) :
    |(1-u)*a + u*b - a| ≤ u := by
  have h : |b-a| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  rw [show (1-u)*a+u*b-a = u*(b-a) by ring, abs_mul, abs_of_nonneg hu]
  exact mul_le_of_le_one_right hu h

/-- Costs are paid for every fixed outer setting. The rowwise
    lower bound can vary across the reference weights. -/
theorem sumCost {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (physical ref : ι → κ → ℝ) (gain : ι → ℝ) (cost : κ → ℝ)
    (lower : ∀ i ∈ s, gain i ≤ ∑ j ∈ t, ref i j)
    (variation : ∀ j ∈ t, ∑ i ∈ s, |physical i j - ref i j| ≤ cost j) :
    (∑ i ∈ s, gain i) - (∑ j ∈ t, cost j) ≤ ∑ i ∈ s, ∑ j ∈ t, physical i j := by
  have each : ∀ j ∈ t, (∑ i ∈ s, ref i j) - (∑ i ∈ s, physical i j) ≤ cost j := by
    intro j hj
    rw [← sum_sub_distrib]
    apply le_trans _ (variation j hj)
    apply sum_le_sum
    intro i _
    rw [abs_sub_comm]
    exact le_abs_self _
  have h := sum_le_sum each
  rw [sum_sub_distrib, sum_comm (s := t) (t := s) (f := fun j i => ref i j),
      sum_comm (s := t) (t := s) (f := fun j i => physical i j)] at h
  linarith only [h, sum_le_sum lower]

#print axioms align
#print axioms fibre
#print axioms unsafeTail
#print axioms sumCost

end NeutralPads
