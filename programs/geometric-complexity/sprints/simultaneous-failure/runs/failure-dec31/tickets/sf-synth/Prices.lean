import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Physical and signed redistributions on one set of prices.
The geometric realization of the slack data and the rank argument are external.
-/

namespace SimultaneousPrices

variable {W I B : Type} [Fintype W] [Fintype I] [Fintype B]

private theorem zero_parts (x : B → ℝ) (hx : ∀ b, 0 ≤ x b) (hz : ∑ b, x b = 0) :
    ∀ b, x b = 0 := by
  intro b
  have h := Finset.single_le_sum (f := x) (fun i _ => hx i) (Finset.mem_univ b)
  exact le_antisymm (h.trans_eq hz) (hx b)

/-- At each source row u, the slack vector s of the inner body at the origin
is annihilated. A new allocation v preserves every physical total.
Read the price at another inner point by replacing s with its slack t. -/
theorem physical (π : W → ℝ) (u : W → I → ℝ) (v : B → I → ℝ)
    (s t : I → ℝ) (hs : ∀ i, 0 ≤ s i) (ht : ∀ i, 0 ≤ t i)
    (hv : ∀ b i, 0 ≤ v b i)
    (tight : ∀ w, ∑ i, u w i * s i = 0)
    (balance : ∀ i, ∑ b, v b i = ∑ w, π w * u w i) :
    ∀ b, ∑ i, v b i * (s i - t i) ≤ 0 := by
  have hz : ∑ b, ∑ i, v b i * s i = 0 := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, balance, Finset.sum_mul, mul_assoc]
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum, tight, mul_zero, Finset.sum_const_zero]
  have hz' := zero_parts _ (fun b => Finset.sum_nonneg
    (fun i _ => mul_nonneg (hv b i) (hs i))) hz
  intro b
  simp_rw [mul_sub, Finset.sum_sub_distrib, hz' b, zero_sub]
  exact neg_nonpos.mpr (Finset.sum_nonneg (fun i _ => mul_nonneg (hv b i) (ht i)))

/-- Proportional splitting on three copies of a row. The caller supplies a
common scale small enough for each row. The zero-total case is allowed. -/
theorem splitRow (u : I → ℝ) (hu : ∀ i, 0 ≤ u i) (a d : ℝ)
    (ha : 0 ≤ a) (hd : 0 ≤ d) (budget : a + d ≤ ∑ i, u i) :
    ∃ l r z : I → ℝ, (∀ i, 0 ≤ l i ∧ 0 ≤ r i ∧ 0 ≤ z i ∧
      l i + r i + z i = u i) ∧ (∑ i, l i) = a ∧ (∑ i, r i) = d := by
  let m := ∑ i, u i
  change a + d ≤ m at budget
  by_cases hm : 0 < m
  · refine ⟨fun i => a / m * u i, fun i => d / m * u i,
        fun i => u i - (a / m * u i + d / m * u i), ?_, ?_, ?_⟩
    · intro i
      refine ⟨mul_nonneg (div_nonneg ha hm.le) (hu i),
        mul_nonneg (div_nonneg hd hm.le) (hu i), sub_nonneg.mpr ?_, by ring⟩
      rw [← add_mul, ← add_div]
      exact mul_le_of_le_one_left (hu i) ((div_le_one hm).mpr budget)
    · rw [← Finset.mul_sum]
      exact div_mul_cancel₀ a hm.ne'
    · rw [← Finset.mul_sum]
      exact div_mul_cancel₀ d hm.ne'
  · refine ⟨fun _ => 0, fun _ => 0, u, fun i => ⟨le_rfl, le_rfl, hu i, by simp⟩,
        ?_, ?_⟩ <;> rw [Finset.sum_const_zero] <;> linarith

private theorem pair_nonneg (l : W → I → ℝ) (f : W → ℝ)
    (h : ∀ i, 0 ≤ ∑ w, f w * l w i) : 0 ≤ ∑ w, f w * (∑ i, l w i) := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_nonneg (fun i _ => h i)

/-- The sums of the first two multiplier blocks differ by a positive
multiple of the score. The first sum vanishes on the support of π.
A signed split is tested against every physical row of both blocks. -/
theorem signed (π score : W → ℝ) (f : B → W → ℝ) (l r : W → I → ℝ)
    (ε : ℝ) (hε : 0 < ε)
    (hs : ∀ w, ε * score w = (∑ i, l w i) - ∑ i, r w i)
    (hπ : ∀ w, π w * (∑ i, l w i) = 0)
    (hbal : ∀ w, ∑ b, f b w = π w)
    (hl : ∀ b i, 0 ≤ ∑ w, f b w * l w i)
    (hr : ∀ b i, 0 ≤ ∑ w, f b w * r w i) :
    ∀ b, ∑ w, f b w * score w ≤ 0 := by
  have hz : ∑ b, ∑ w, f b w * (∑ i, l w i) = 0 := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, hbal, hπ, Finset.sum_const_zero]
  have hz' := zero_parts _ (fun b => pair_nonneg l (f b) (hl b)) hz
  intro b
  apply le_of_mul_le_mul_left _ hε
  rw [mul_zero, Finset.mul_sum]
  simp_rw [mul_left_comm ε (f b _), hs, mul_sub, Finset.sum_sub_distrib,
    hz' b, zero_sub]
  exact neg_nonpos.mpr (pair_nonneg r (f b) (hr b))

#print axioms physical
#print axioms splitRow
#print axioms signed

end SimultaneousPrices
