import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MatchingPanels

theorem switching (w r good image : ℝ) (many : r/2 ≤ good)
    (nonneg : 0 ≤ w) (injective : w*good ≤ image) :
    r*w ≤ 2*image := by nlinarith

theorem cubic (a b c : ℝ) (pa : 0 ≤ a) (pb : 0 ≤ b) (pc : 0 ≤ c) :
    3*a*b*c ≤ a^3+b^3+c^3 := by
  have q : 0 ≤ (a-b)^2 + (b-c)^2 + (c-a)^2 :=
    add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)
  have h := mul_nonneg (add_nonneg (add_nonneg pa pb) pc) q
  linarith

theorem smallDirections {ι : Type} (s : Finset ι) (a : ι → ℝ) (t : ℝ)
    (bound : ∀ i ∈ s, a i ≤ t) :
    ∑ i ∈ s, (a i)^3 ≤ t * ∑ i ∈ s, (a i)^2 := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => by
    nlinarith [mul_le_mul_of_nonneg_right (bound i hi) (sq_nonneg (a i))]

theorem threeDirections {ι : Type} (s : Finset ι) (a b c : ι → ℝ) (L : ℝ)
    (pa : ∀ i, 0 ≤ a i) (pb : ∀ i, 0 ≤ b i) (pc : ∀ i, 0 ≤ c i)
    (ha : ∑ i ∈ s, (a i)^3 ≤ L) (hb : ∑ i ∈ s, (b i)^3 ≤ L)
    (hc : ∑ i ∈ s, (c i)^3 ≤ L) :
    ∑ i ∈ s, a i*b i*c i ≤ L := by
  have h : ∑ i ∈ s, 3*(a i*b i*c i) ≤ ∑ i ∈ s, ((a i)^3+(b i)^3+(c i)^3) := by
    refine Finset.sum_le_sum fun i _ => ?_
    linarith [cubic _ _ _ (pa i) (pb i) (pc i)]
  rw [← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_add_distrib] at h
  linarith

theorem absorb (S K : ℝ)
    (step : S ≤ K + (1+1/5)*S/2 + K/5) : S ≤ 3*K := by linarith

theorem entropyGap (g : ℝ) (h : g ≤ 1/6) :
    1/48 ≤ 3*(1/2)/8-g := by linarith

#print axioms switching
#print axioms cubic
#print axioms smallDirections
#print axioms threeDirections
#print axioms absorb
#print axioms entropyGap

end MatchingPanels
