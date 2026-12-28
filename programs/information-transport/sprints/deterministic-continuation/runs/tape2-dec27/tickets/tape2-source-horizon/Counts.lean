import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Deterministic steps after obtaining the probability bounds. -/
namespace Horizon
open Finset

/-- In one zero-offset copy, the image of the offsets translates injectively
    into the copies used in a second assignment. Only those copies count. -/
theorem rotation {E I : Type} [AddLeftCancelSemigroup I] [DecidableEq I]
    (s t : Finset E) (first offset : E → I) (i : I) (w : E → ℕ)
    (m b : ℕ) (sub : t ⊆ s) (fixed : ∀ e ∈ t, first e = i)
    (spread : m ≤ (t.image offset).card)
    (mass : ∀ j ∈ s.image (fun e => first e + offset e),
      b ≤ 2 * ∑ e ∈ s with first e + offset e = j, w e) :
    m * b ≤ 2 * ∑ e ∈ s, w e := by
  let used := s.image (fun e => first e + offset e)
  have incl : (t.image offset).image (fun x => i + x) ⊆ used := by
    intro j hj
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hj
    obtain ⟨e, he, rfl⟩ := mem_image.mp hx
    exact mem_image.mpr ⟨e, sub he, by rw [fixed e he]⟩
  have count := card_le_card incl
  rw [card_image_of_injective _ (fun _ _ h => add_left_cancel h)] at count
  have aux := sum_le_sum mass
  rw [sum_const, ← mul_sum, sum_fiberwise_of_maps_to
      (fun e he => mem_image_of_mem (fun z => first z + offset z) he)] at aux
  exact (Nat.mul_le_mul_right b (spread.trans count)).trans aux

/-- Cost of a run with initial rank r, including the case of skipped
    steps. The last rank is discarded when beginning a new run. -/
theorem runBound (h r : ℕ) (rank cost drop pay : ℕ → ℕ)
    (initial : rank 0 = r)
    (step : ∀ j < h, rank (j+1) + drop j ≤ rank j + 1 + cost j + pay j) :
    (∑ j ∈ range h, drop j) ≤ r + h + (∑ j ∈ range h, cost j) +
      ∑ j ∈ range h, pay j := by
  have aux : ∀ k ≤ h, rank k + (∑ j ∈ range k, drop j) ≤
      r + k + (∑ j ∈ range k, cost j) + ∑ j ∈ range k, pay j := by
    intro k
    induction k with
    | zero => simp [initial]
    | succ k ih =>
      intro hk
      have last := step k hk
      have before := ih (by omega)
      rw [sum_range_succ, sum_range_succ, sum_range_succ]
      omega
  have bound := aux h le_rfl
  omega

/-- Sum over runs and then over selected edges. The hypothesis on hits
    is per run. A hit is a step with the updated rank at the floor. -/
theorem aggregate {E T : Type} (s : Finset E) (runs : Finset T)
    (h drop : T → ℕ) (cost hits : E → T → ℕ) (r f l F : ℕ)
    (perRun : ∀ e ∈ s, ∀ a ∈ runs, drop a ≤ r + h a + cost e a + f * hits e a)
    (budgets : ∀ e ∈ s, ∑ a ∈ runs, cost e a ≤ 2 * (l + ∑ a ∈ runs, h a))
    (caps : ∀ a ∈ runs, ∑ e ∈ s, hits e a ≤ h a * F) :
    s.card * (∑ a ∈ runs, drop a) ≤
      s.card * (runs.card * r + 3 * (∑ a ∈ runs, h a) + 2 * l) +
      f * (∑ a ∈ runs, h a) * F := by
  have single (e) (he : e ∈ s) :
      (∑ a ∈ runs, drop a) ≤
        runs.card * r + 3 * (∑ a ∈ runs, h a) + 2 * l +
          f * (∑ a ∈ runs, hits e a) := by
    have aux := sum_le_sum (perRun e he)
    rw [sum_add_distrib, sum_add_distrib, sum_add_distrib,
        sum_const, ← mul_sum] at aux
    change (∑ a ∈ runs, drop a) ≤ runs.card * r + (∑ a ∈ runs, h a) +
      (∑ a ∈ runs, cost e a) + f * (∑ a ∈ runs, hits e a) at aux
    have b := budgets e he
    omega
  have all := sum_le_sum single
  rw [sum_add_distrib, sum_const, sum_const, ← mul_sum,
    sum_comm (s := s) (t := runs)] at all
  have total := sum_le_sum caps
  rw [← sum_mul] at total
  rw [mul_assoc f]
  exact all.trans (Nat.add_le_add_left (Nat.mul_le_mul_left _ total) _)

/-- Numerical separation in (8), using a positive number v of sites. -/
theorem separated (q v P W baseline progress price : ℕ)
    (positive : 0 < q) (sites : 0 < v)
    (margin : 12 * baseline + q ≤ 12 * progress) (unit : 5 * price ≤ 7 * q)
    (budget : W * progress ≤ W * baseline + price * (P * v))
    (degree : (64 * P + 1) * v ≤ 2 * W) : False := by
  have h1 := Nat.mul_le_mul_left W margin
  have h2 := Nat.mul_le_mul_right (P*v) unit
  have h3 := Nat.mul_le_mul_left q degree
  have h4 := Nat.mul_pos positive sites
  have h5 : 0 ≤ (q * P * v : ℕ) := Nat.zero_le _
  linarith

#print axioms rotation
#print axioms runBound
#print axioms aggregate
#print axioms separated
end Horizon
