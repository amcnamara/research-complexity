import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! One coordinate of the mixed readout. The slacks are unscaled and
the physical coefficient on the newest payload reading is one. -/
open Finset
namespace MixedCheck

variable {R : Type*} [Fintype R]

theorem component_bound {a b c d N z : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (total : a+b+c+d ≤ N*z) :
    |a-b-c+d| ≤ N*z := abs_le.mpr ⟨by linarith, by linarith⟩

/-- The value common to the four gaps can be arbitrarily large.
The two singleton values differ by exactly minus scale times x. -/
theorem signed (β a b c d : R → ℝ) (old scale same x : ℝ)
    (ha : ∑ l, β l * a l = old + scale * (same - x))
    (hb : ∑ l, β l * b l = old + scale * same)
    (hc : ∑ l, β l * c l = old)
    (hd : ∑ l, β l * d l = old) :
    ∑ l, β l * (a l - b l - c l + d l) = -scale*x := by
  simp_rw [mul_add, mul_sub, sum_add_distrib, sum_sub_distrib, ha, hb, hc, hd]
  ring

/-- Omit small entries only from this representation. The test
does not divide by a component slack or by its average. -/
theorem unit_readout (β z D : R → ℝ) (N scale x : ℝ) (hn : 0 ≤ N)
    (hs : 0 < scale) (pos : ∀ l, 0 ≤ β l)
    (bound : ∀ l, |D l| ≤ N * z l) (full : ∑ l, β l * D l = -scale*x) :
    |x - ∑ l ∈ univ.filter (fun l => 1 ≤ β l * z l), (-β l / scale) * D l|
      ≤ (Fintype.card R : ℝ)*N / scale := by
  let f (l : R) := (-β l / scale) * D l
  have exactSum : (∑ l, f l) = x := by
    calc
      _ = (-1 / scale) * ∑ l, β l * D l := by
        rw [mul_sum]
        exact sum_congr rfl fun l _ => by unfold f; ring
      _ = _ := by rw [full]; field_simp
  have one (l : R) : |f l - (if 1 ≤ β l * z l then f l else 0)| ≤ N / scale := by
    split
    · simpa using div_nonneg hn hs.le
    · rename_i small
      rw [sub_zero]
      unfold f
      rw [abs_mul, abs_div, abs_neg, abs_of_nonneg (pos l), abs_of_pos hs,
        div_mul_eq_mul_div]
      refine div_le_div_of_nonneg_right ?_ hs.le
      calc
        _ ≤ β l * (N * z l) := mul_le_mul_of_nonneg_left (bound l) (pos l)
        _ = N * (β l * z l) := by ring
        _ ≤ _ := mul_le_of_le_one_right hn (le_of_not_ge small)
  change |x - ∑ l ∈ univ.filter (fun l => 1 ≤ β l * z l), f l| ≤ _
  rw [← exactSum, sum_filter, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  simpa [mul_div_assoc] using sum_le_sum (s := univ) (fun l _ => one l)

#print axioms component_bound
#print axioms signed
#print axioms unit_readout
end MixedCheck
