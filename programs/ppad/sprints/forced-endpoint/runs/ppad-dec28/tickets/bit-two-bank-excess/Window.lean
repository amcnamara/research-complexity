import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TwoBanks
open Finset

variable {Ω H E T : Type} [Fintype Ω] [Fintype H] [Fintype E] [Fintype T]
  [DecidableEq H] [DecidableEq E]

-- Compare two scores on each history class of a finite sample space.
theorem byHistory (h : Ω → H) (f g : Ω → ℚ)
    (le : ∀ a, ∑ w ∈ univ.filter (fun w => h w = a), f w ≤
               ∑ w ∈ univ.filter (fun w => h w = a), g w) :
    ∑ w, f w ≤ ∑ w, g w := by
  rw [← sum_fiberwise univ h f, ← sum_fiberwise univ h g]
  exact sum_le_sum fun a _ => le a

/-- Slots T, equiprobable worlds Ω, pre-answer histories H and end histories E.
The scores good, fail and both stand for the indicators of a large prefix,
a chosen helper failing to support the baseline, and both helpers supporting
its opposite. The three fiber hypotheses are one-sided to show what suffices. -/
theorem window (before : T → Ω → H) (boundary : Ω → E)
    (good : Ω → ℚ) (fail both b c : T → Ω → ℚ)
    (ρ : ℚ) (hr : 0 ≤ ρ)
    (hb : ∀ j w, 0 ≤ b j w) (hc : ∀ j w, 0 ≤ c j w)
    (large : 3 * (Fintype.card Ω : ℚ) / 4 ≤ ∑ w, good w)
    (obstruction : ∀ e,
      ∑ w ∈ univ.filter (fun w => boundary w = e), ρ * good w ≤
      ∑ w ∈ univ.filter (fun w => boundary w = e), ∑ j, fail j w)
    (choice : ∀ j h,
      ∑ w ∈ univ.filter (fun w => before j w = h), fail j w ≤
      ∑ w ∈ univ.filter (fun w => before j w = h), min (b j w) (c j w))
    (product : ∀ j h,
      ∑ w ∈ univ.filter (fun w => before j w = h), b j w * c j w ≤
      ∑ w ∈ univ.filter (fun w => before j w = h), both j w) :
    (ρ * (3 * (Fintype.card Ω : ℚ) / 4)) ^ 2 ≤
      (Fintype.card T : ℚ) * Fintype.card Ω * ∑ j, ∑ w, both j w := by
  let m : T × Ω → ℚ := fun z => min (b z.1 z.2) (c z.1 z.2)
  have first : ρ * (3 * (Fintype.card Ω : ℚ) / 4) ≤ ∑ z, m z := by
    calc
      _ ≤ ρ * ∑ w, good w := mul_le_mul_of_nonneg_left large hr
      _ = ∑ w, ρ * good w := mul_sum ..
      _ ≤ ∑ w, ∑ j, fail j w :=
        byHistory boundary (fun w => ρ * good w) (fun w => ∑ j, fail j w) obstruction
      _ = ∑ j, ∑ w, fail j w := sum_comm
      _ ≤ ∑ j, ∑ w, min (b j w) (c j w) :=
        sum_le_sum fun j _ =>
          byHistory (before j) (fail j) (fun w => min (b j w) (c j w)) (choice j)
      _ = ∑ z, m z := (Fintype.sum_prod_type m).symm
  have second : ∑ z, m z ^ 2 ≤ ∑ j, ∑ w, both j w := by
    rw [Fintype.sum_prod_type]
    refine sum_le_sum fun j _ => ?_
    refine le_trans ?_ (byHistory (before j) (fun w => b j w * c j w) (both j) (product j))
    refine sum_le_sum fun w _ => ?_
    rw [sq]
    exact mul_le_mul (min_le_left ..) (min_le_right ..) (le_min (hb j w) (hc j w)) (hb j w)
  have cs := sq_sum_le_card_mul_sum_sq (s := univ) (f := m)
  rw [card_univ, Fintype.card_prod, Nat.cast_mul] at cs
  have nonneg : 0 ≤ ρ * (3 * (Fintype.card Ω : ℚ) / 4) :=
    mul_nonneg hr (div_nonneg (mul_nonneg (by decide) (Nat.cast_nonneg _)) (by decide))
  exact (pow_le_pow_left₀ nonneg first 2).trans
    (cs.trans (mul_le_mul_of_nonneg_left second (by positivity)))

#print axioms byHistory
#print axioms window

end TwoBanks
