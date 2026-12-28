import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Fix one active set U. The function f V is the mass on U of a
single event measured by the law on U ∪ V. Its alternating sum
is the signed mass of that event with D erased. -/
namespace BalanceNoise
open Finset

variable {α β : Type} [DecidableEq α]
noncomputable def sector (f : Finset α → ℝ) (D : Finset α) : ℝ :=
  ∑ V ∈ D.powerset, (-1 : ℝ)^V.card * f V

theorem deletion (f : Finset α → ℝ) {D : Finset α} {x : α} (hx : x ∉ D) :
    sector f (insert x D) + sector (fun V => f (insert x V)) D = sector f D := by
  unfold sector
  rw [sum_powerset_insert hx, add_assoc]
  suffices (∑ V ∈ D.powerset, (-1 : ℝ)^(insert x V).card * f (insert x V)) +
      (∑ V ∈ D.powerset, (-1 : ℝ)^V.card * f (insert x V)) = 0 by
    rw [this, add_zero]
  rw [← sum_add_distrib]
  refine sum_eq_zero fun V hV => ?_
  have hn : x ∉ V := fun h => hx (mem_powerset.mp hV h)
  rw [card_insert_of_not_mem hn, pow_succ]
  ring

theorem sector_bound (f : Finset α → ℝ) {D : Finset α} {x : α} (hx : x ∉ D)
    (ε : ℝ) (tv : ∀ V ⊆ D, |f V - f (insert x V)| ≤ ε) :
    |sector f (insert x D)| ≤ 2^D.card * ε := by
  rw [eq_sub_of_add_eq (deletion f hx)]
  unfold sector
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _V ∈ D.powerset, ε := by
      refine sum_le_sum fun V hV => ?_
      rw [← mul_sub, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
      exact tv V (mem_powerset.mp hV)
    _ = _ := by simp [card_powerset]

/-- Use the entire negative support as the TV event. -/
theorem bill (q : Finset α → β → ℝ) (answers : Finset β)
    {D : Finset α} {x : α} (hx : x ∉ D) (ε : ℝ)
    (tv : ∀ E ⊆ answers, ∀ V ⊆ D,
      |(∑ y ∈ E, q V y) - (∑ y ∈ E, q (insert x V) y)| ≤ ε)
    (E : Finset β) (sub : E ⊆ answers) :
    (∑ y ∈ E, -sector (fun V => q V y) (insert x D)) ≤ 2^D.card * ε := by
  rw [sum_neg_distrib]
  have swap : (∑ y ∈ E, sector (fun V => q V y) (insert x D)) =
      sector (fun V => ∑ y ∈ E, q V y) (insert x D) := by
    unfold sector
    rw [sum_comm]
    exact sum_congr rfl (fun V _ => (mul_sum _ _ _).symm)
  rw [swap]
  exact (neg_le_abs _).trans (sector_bound _ hx ε (tv E sub))

theorem restored (v extra : ℝ) (h : max 0 (-v) ≤ extra) : 0 ≤ v + extra := by
  linarith [le_trans (le_max_right 0 (-v)) h]

/-- After repair the live sector is the input plus the correction.
Compare any event, including erased outcomes. -/
theorem event_cost (p r R : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hr : 0 ≤ r) (hr' : r ≤ R) :
    |(p+r)/(1+R) - p| ≤ R/(1+R) := by
  have hR := hr.trans hr'
  have h : 0 < 1+R := by linarith
  rw [div_sub' h.ne', abs_div, abs_of_pos h]
  apply div_le_div_of_nonneg_right _ h.le
  rw [abs_le]
  constructor <;> nlinarith

#print axioms deletion
#print axioms sector_bound
#print axioms bill
#print axioms restored
#print axioms event_cost
end BalanceNoise
