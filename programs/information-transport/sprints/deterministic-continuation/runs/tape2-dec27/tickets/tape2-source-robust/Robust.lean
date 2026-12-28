import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Deterministic counts in (1)-(4). The rank event, circuit slack and tape
   implementation are hypotheses supplied by the mathematical argument. -/
namespace Robust
open Finset

/-- Choose one failed observation per failed site. Its disjointness, not the
    number of failed bits in the list, determines the bound. -/
theorem charge {Site Obs : Type} [DecidableEq Obs]
    (bad : Finset Site) (errors : Finset Obs) (atSite : Site → Obs)
    (observed : ∀ x ∈ bad, atSite x ∈ errors)
    (disjoint : Set.InjOn atSite bad) :
    bad.card ≤ errors.card := by
  have sub : bad.image atSite ⊆ errors := image_subset_iff.mpr observed
  exact (card_image_of_injOn disjoint).symm.le.trans (card_le_card sub)

/-- All selected edges can enter the aggregate rank inequality. -/
theorem density (e v P q baseline progress price : ℕ) (pos : 0 < q)
    (gap : 12 * baseline + q ≤ 12 * progress)
    (unit : 5 * price ≤ 7 * q)
    (rank : e * progress ≤ e * baseline + price * (P * v)) :
    5 * e ≤ 84 * P * v := by
  have h := Nat.mul_le_mul_left e gap
  have u := Nat.mul_le_mul_right (P * v) unit
  apply Nat.le_of_mul_le_mul_right _ pos
  linarith

/-- Row incidence at sites without errors forces many errors in a
    small copy. Sum over every small copy in every assignment. -/
theorem smallCopies {I : Type} (small : Finset I)
    (edges sites bad : I → ℕ) (P b : ℕ)
    (sparse : ∀ i ∈ small, 5 * edges i ≤ 84 * P * sites i)
    (rows : ∀ i ∈ small, 64 * P * sites i ≤ 2 * edges i + 64 * P * bad i)
    (once : ∑ i ∈ small, bad i ≤ b) :
    (∑ i ∈ small, edges i) ≤ 37 * P * b := by
  have per : ∀ i ∈ small, edges i ≤ 37 * P * bad i := by
    intro i hi
    have first := sparse i hi
    have second := rows i hi
    have nonneg : 0 ≤ P * bad i := Nat.zero_le _
    linarith
  have total := sum_le_sum per
  rw [← mul_sum] at total
  exact total.trans (Nat.mul_le_mul_left _ once)

/-- A spread set of offsets stays spread after translation by the
    fixed zero-assignment index, even when used on a subset of rows. -/
theorem avoid {E I J : Type} [AddLeftCancelSemigroup I] [DecidableEq I]
    (s : Finset E) (d : J → E → I) (i : I) (large : J → Finset I)
    (V Y : ℕ)
    (spread : V ≤ s.card → ∃ j, Y < (s.image (d j)).card)
    (few : ∀ j, (large j).card ≤ Y)
    (onlyLarge : ∀ j, ∀ e ∈ s, i + d j e ∈ large j) :
    s.card < V := by
  by_contra! h
  obtain ⟨j, hj⟩ := spread h
  have sub : (s.image (d j)).image (fun x => i + x) ⊆ large j := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
    obtain ⟨e, he, rfl⟩ := mem_image.mp hx
    exact onlyLarge j e he
  have bound := card_le_card sub
  rw [card_image_of_injective _ (fun _ _ eq => add_left_cancel eq)] at bound
  exact (not_lt_of_ge (bound.trans (few j))) hj

/-- The escapees are partitioned by their zero-copy labels. The remaining
    rows can be covered more than once by small-copy sets. -/
theorem cover {E I J : Type} [DecidableEq E] [DecidableEq J]
    (rows rest : Finset E) (small : Finset I) (sRows : I → Finset E)
    (large : Finset J) (origin : E → J) (V : ℕ)
    (covered : rows ⊆ (small.biUnion sRows) ∪ rest)
    (initial : ∀ e ∈ rest, origin e ∈ large)
    (few : ∀ j ∈ large, 2 * (rest.filter (fun e => origin e = j)).card ≤ V) :
    2 * rows.card ≤ 2 * (∑ i ∈ small, (sRows i).card) + V * large.card := by
  have upper := (card_le_card covered).trans (card_union_le _ _)
  have count : rows.card ≤ (∑ i ∈ small, (sRows i).card) + rest.card :=
    upper.trans (Nat.add_le_add_right card_biUnion_le _)
  have mass := sum_le_sum few
  have fibers : (∑ j ∈ large, (rest.filter (fun e => origin e = j)).card) = rest.card := by
    simpa using sum_fiberwise_of_maps_to initial (fun _ => (1 : ℕ))
  rw [← mul_sum, fibers, sum_const] at mass
  change 2 * rest.card ≤ large.card * V at mass
  rw [mul_comm] at mass
  linarith

/-- Absorb the term for rows that avoid all small copies. -/
theorem absorb (W P b V L : ℕ) (pos : 1 ≤ P)
    (split : 2 * W ≤ 2 * (37 * P * b) + V * L)
    (degree : 64 * P * (V * L) ≤ 2 * W + 64 * P * b) :
    W ≤ 40 * P * b := by
  have pay := Nat.mul_le_mul_right (V * L) pos
  have nonneg : 0 ≤ P * b := Nat.zero_le _
  linarith

/-- The gate bound and the two possible error regimes give (2).
    top is the largest error count of a single reader. -/
theorem report (X H W b m top P : ℕ)
    (p : 1 ≤ P) (size : X ≤ H) (gate : X < W)
    (list : m ≤ 132 * top)
    (routed : m < H → b ≤ m ∧ W ≤ 40 * P * b) :
    X ≤ 5280 * P * top := by
  by_cases hm : m < H
  · obtain ⟨bad, cap⟩ := routed hm
    have bound := Nat.mul_le_mul_left (40 * P) (bad.trans list)
    linarith
  · have scale := Nat.mul_le_mul_right top p
    linarith

#print axioms charge
#print axioms density
#print axioms smallCopies
#print axioms avoid
#print axioms cover
#print axioms absorb
#print axioms report
end Robust
