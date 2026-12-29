import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EvenLayerRepair
open Finset

/-- One base survives all extension tests if the total charge of
the failures is below the mass of admissible bases. -/
theorem commonBase {ι κ : Type} (I : Finset ι) (K : Finset κ)
    (a : ι → ℝ) (bad : ι → κ → ℝ)
    (h : (∑ j ∈ K, ∑ i ∈ I, bad i j) < ∑ i ∈ I, a i) :
    ∃ i ∈ I, (∑ j ∈ K, bad i j) < a i := by
  by_contra! hn
  rw [sum_comm] at h
  exact (not_le.mpr h) (sum_le_sum hn)

/-- The anchor dominates the perturbation for every such extension. -/
theorem preserve {x w z a : ℝ} (ha : 0 ≤ a) (hx : a ≤ x)
    (hw : 3/4 ≤ w) (hz : |z| ≤ a/4) :
    a/2 ≤ w*x+z := by
  have h := mul_le_mul hw hx ha (by linarith)
  linarith [(abs_le.mp hz).1]

/-- Truncating the averaged score keeps its error below half a unit,
assuming the support-count bound on the omitted monomials. -/
theorem truncateMean {ι : Type} (I : Finset ι) (c q r : ι → ℝ)
    {B t : ℝ} (hc : ∑ i ∈ I, |c i| ≤ B)
    (ht : 0 ≤ t) (herr : B*t < 1/2)
    (hm : ∀ i ∈ I, |q i - r i| ≤ t) :
    |(∑ i ∈ I, c i*q i) - (∑ i ∈ I, c i*r i)| < 1/2 := by
  rw [← sum_sub_distrib]
  simp_rw [← mul_sub]
  apply lt_of_le_of_lt _ herr
  apply (abs_sum_le_sum_abs _ I).trans
  apply le_trans _ (mul_le_mul_of_nonneg_right hc ht)
  rw [sum_mul]
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hm i hi) (abs_nonneg _)

theorem keepSigns {x p : ℝ} (h : |x - p| < 1/2) :
    (1 ≤ x → 0 < p) ∧ (x ≤ -1 → p < 0) := by
  rcases abs_lt.mp h with ⟨lo, hi⟩
  constructor <;> intro <;> linarith

/-- For an exact pair apply this to each oriented score and their product.
Only the positive part above the cutoff can supply the missing weight. -/
theorem oddPattern {w h even odd high : ℝ} (hw : 0 ≤ w)
    (he : w/3 ≤ even) (hp : |even-odd| ≤ w/32)
    (ho : odd ≤ w/16 + h^2 * high) :
    w/8 ≤ h^2 * high := by
  linarith [(abs_le.mp hp).2]

/-- With unchanged negative odd signs above the cutoff, there must be
negative even values there. The low region is charged separately. -/
theorem evenLoss {w h even odd high : ℝ} (hw : 0 ≤ w)
    (he : w/3 - w/8 - (h+1)*high ≤ even)
    (hp : |even-odd| ≤ w/64) (ho : odd ≤ w/16) :
    w/8 ≤ (h+1)*high := by
  linarith [(abs_le.mp hp).2]

/-- Turn high-region weight into a lower bound on probability. -/
theorem weightedProbability {ι : Type} (I : Finset ι) (p w : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) {a : ℝ} (ha : 0 ≤ a)
    (hm : a ≤ ∑ i ∈ I, p i*w i) :
    a^2 ≤ (∑ i ∈ I, p i)*(∑ i ∈ I, p i*(w i)^2) := by
  apply le_trans (pow_le_pow_left₀ ha hm 2)
  apply sum_sq_le_sum_mul_sum_of_sq_eq_mul I hp
  · exact fun i hi => mul_nonneg (hp i hi) (sq_nonneg _)
  · intro i _
    ring

#print axioms commonBase
#print axioms preserve
#print axioms truncateMean
#print axioms keepSigns
#print axioms oddPattern
#print axioms evenLoss
#print axioms weightedProbability
end EvenLayerRepair
