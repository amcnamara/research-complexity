import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Error at an adaptive simulation step, for joint subprobability masses.
i includes the whole history and all contest bits. j is the next observation. -/
namespace ControlOnline
open Finset
noncomputable section
variable {I J : Type} [Fintype I] [Fintype J]

def gap (a b : I → ℝ) := ∑ i, |a i - b i|

lemma tri (a b c : I → ℝ) : gap a c ≤ gap a b + gap b c := by
  unfold gap
  rw [← sum_add_distrib]
  exact sum_le_sum fun i _ => abs_sub_le _ _ _

def spread (a : I → ℝ) (k : I → J → ℝ) : I × J → ℝ :=
  fun ij => a ij.1 * k ij.1 ij.2

theorem preserve (a b : I → ℝ) (k : I → J → ℝ)
    (nonneg : ∀ i j, 0 ≤ k i j) (norm : ∀ i, ∑ j, k i j = 1) :
    gap (spread a k) (spread b k) = gap a b := by
  unfold gap spread
  rw [Fintype.sum_prod_type]
  refine sum_congr rfl fun i _ => ?_
  simp only [← sub_mul, abs_mul, abs_of_nonneg (nonneg i _), ← mul_sum, norm, mul_one]

/-- Let p be the real current law, q the simulated one, r the real child
law and u the uniformized current law. The uniformized child law uses exactly
the simulator kernel. Two errors compare with the real current and next laws. -/
theorem online (p q u : I → ℝ) (r : I × J → ℝ) (k : I → J → ℝ)
    (nonneg : ∀ i j, 0 ≤ k i j) (norm : ∀ i, ∑ j, k i j = 1)
    (δ : ℝ) (now : gap u p ≤ δ) (next : gap r (spread u k) ≤ δ) :
    gap r (spread q k) ≤ gap p q + 2*δ := by
  have h := tri r (spread u k) (spread q k)
  rw [preserve u q k nonneg norm] at h
  linarith [tri u p q]

/-- Averaging a bit flip moves a law by half the distance to the flipped law. -/
theorem mix (a b : I → ℝ) :
    2*gap a (fun i => (a i + b i)/2) = gap a b := by
  unfold gap
  rw [mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [show a i - (a i + b i)/2 = (a i - b i)/2 by linarith, abs_div]
  rw [abs_of_nonneg (show (0:ℝ) ≤ 2 by norm_num)]
  linarith

/-- At least half the random choices of the monitoring block suffice after
the union bound on first times. -/
theorem monitor (bad exhausted : ℝ) (a : bad ≤ 7/16) (b : exhausted ≤ 1/16) :
    1/2 ≤ 1 - bad - exhausted := by linarith

theorem bound (success exception tracked sim rounds delta opt : ℝ)
    (survive : (success-exception)/2 ≤ tracked)
    (tv : tracked ≤ sim + (2*rounds+1)*delta)
    (cuts : sim ≤ opt) :
    success ≤ exception + 2*opt + 2*(2*rounds+1)*delta := by
  linarith

#print axioms preserve
#print axioms online
#print axioms mix
#print axioms monitor
#print axioms bound
end
end ControlOnline
