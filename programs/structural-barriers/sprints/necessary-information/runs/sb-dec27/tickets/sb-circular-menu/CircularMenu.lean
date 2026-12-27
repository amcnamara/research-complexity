import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The two alternatives compatible with each revealed complement parity. -/
namespace CircularMenu
noncomputable section
open Finset

def risk (p : ℝ) := min p (1-p)
def same (p q : ℝ) := min ((1-p)*(1-q)) (p*q)
def diff (p q : ℝ) := min ((1-p)*q) (p*(1-q))

/-- Error mass after learning the combined parity, summed over its two values. -/
theorem twoCells (p q : ℝ) :
    same p q + diff p q = min (risk p) (risk q) := by
  unfold same diff risk
  rcases le_total (p+q) 1 with a|a <;> rcases le_total p q with b|b
  · rw [min_eq_right (show p*q ≤ (1-p)*(1-q) by nlinarith),
        min_eq_right (show p*(1-q) ≤ (1-p)*q by nlinarith),
        min_eq_left (show p ≤ 1-p by linarith),
        min_eq_left (show p ≤ min q (1-q) from le_min b (by linarith))]
    ring
  · rw [min_eq_right (show p*q ≤ (1-p)*(1-q) by nlinarith),
        min_eq_left (show (1-p)*q ≤ p*(1-q) by nlinarith),
        min_eq_left (show q ≤ 1-q by linarith),
        min_eq_right (show q ≤ min p (1-p) from le_min b (by linarith))]
    ring
  · rw [min_eq_left (show (1-p)*(1-q) ≤ p*q by nlinarith),
        min_eq_right (show p*(1-q) ≤ (1-p)*q by nlinarith),
        min_eq_right (show 1-q ≤ q by linarith),
        min_eq_right (show 1-q ≤ min p (1-p) from le_min (by linarith) (by linarith))]
    ring
  · rw [min_eq_left (show (1-p)*(1-q) ≤ p*q by nlinarith),
        min_eq_left (show (1-p)*q ≤ p*(1-q) by nlinarith),
        min_eq_right (show 1-p ≤ p by linarith),
        min_eq_left (show 1-p ≤ min q (1-q) from le_min (by linarith) (by linarith))]
    ring

def mass (w p q : ℝ) := w * same p q + (1-w) * diff p q

theorem weighted (w p q : ℝ) (hp : p ∈ Set.Icc (0:ℝ) 1)
    (hq : q ∈ Set.Icc (0:ℝ) 1) :
    risk w * min (risk p) (risk q) ≤ mass w p q := by
  have lp := hp.1
  have lq := hq.1
  have up : 0 ≤ 1-p := sub_nonneg.mpr hp.2
  have uq : 0 ≤ 1-q := sub_nonneg.mpr hq.2
  have hs : 0 ≤ same p q := le_min (mul_nonneg up uq) (mul_nonneg lp lq)
  have hd : 0 ≤ diff p q := le_min (mul_nonneg up lq) (mul_nonneg lp uq)
  rw [← twoCells, mul_add]
  exact add_le_add (mul_le_mul_of_nonneg_right (min_le_left _ _) hs)
    (mul_le_mul_of_nonneg_right (min_le_right _ _) hd)

/-- Integrate over the two fixed second batches, then divide by the probability
of the constraint. w is the first probability for even complement parity. -/
theorem integrated {ι : Type*} (s : Finset ι) (a p q : ι → ℝ)
    (w z : ℝ) (hw : w ∈ Set.Icc (0:ℝ) 1) (hz : 0 < z) (h1 : z ≤ 1)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hp : ∀ i ∈ s, p i ∈ Set.Icc (0:ℝ) 1)
    (hq : ∀ i ∈ s, q i ∈ Set.Icc (0:ℝ) 1) :
    risk w * (∑ i ∈ s, a i * min (risk (p i)) (risk (q i))) ≤
      (∑ i ∈ s, a i * mass w (p i) (q i)) / z := by
  have pos : ∀ u ∈ Set.Icc (0:ℝ) 1, 0 ≤ risk u :=
    fun _ h => le_min h.1 (sub_nonneg.mpr h.2)
  have hn : 0 ≤ ∑ i ∈ s, a i * min (risk (p i)) (risk (q i)) :=
    sum_nonneg fun i hi => mul_nonneg (ha i hi)
      (le_min (pos _ (hp i hi)) (pos _ (hq i hi)))
  apply (le_div_iff₀ hz).mpr
  refine le_trans (mul_le_of_le_one_right (mul_nonneg (pos _ hw) hn) h1) ?_
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (weighted w _ _ (hp i hi) (hq i hi)) (ha i hi)

/-- Both geometric sums in the path test have the same saving. -/
theorem slope (lx ly d : ℝ) :
    lx*d - ly*d = -(ly-lx)*d ∧
    -(1-lx)*d + (1-ly)*d = -(ly-lx)*d := by
  constructor <;> ring

end
#print axioms twoCells
#print axioms weighted
#print axioms integrated
#print axioms slope
end CircularMenu
