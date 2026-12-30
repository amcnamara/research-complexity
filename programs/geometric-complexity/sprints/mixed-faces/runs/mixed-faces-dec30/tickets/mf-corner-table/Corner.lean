import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Corner
open Finset

/-- After multiplying by the mismatch sign the dot product with a word
difference contributes exactly one unit per changed coordinate. -/
theorem distance {α : Type*} [DecidableEq α] (s : Finset α)
    (z z' : α → ℝ) (hz : ∀ b ∈ s, z b = 0 ∨ z b = 1)
    (hz' : ∀ b ∈ s, z' b = 0 ∨ z' b = 1) :
    ∑ b ∈ s, (z b - z' b)^2 = ∑ b ∈ s, if z b = z' b then (0:ℝ) else 1 := by
  apply sum_congr rfl
  intro b hb
  rcases hz b hb with h | h <;> rcases hz' b hb with k | k <;> simp [h,k]

/-- Rounding collisions on the entire list. The residual allowance c i is
zero on the list and can charge the full length on discarded factors. -/
theorem diameter {α : Type*} (s : Finset α) (p q v c : α → ℝ)
    (d M ε L : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (hv : ∀ i ∈ s, -(ε + c i) ≤ v i ∧ v i ≤ ε + c i)
    (hpm : ∑ i ∈ s, p i = M) (hqm : ∑ i ∈ s, q i = M)
    (hpc : ∑ i ∈ s, p i * c i ≤ L) (hqc : ∑ i ∈ s, q i * c i ≤ L)
    (hd : d = ∑ i ∈ s, (p i - q i) * v i) :
    d ≤ 2 * M * ε + 2 * L := by
  have hsum : ∑ i ∈ s, (p i - q i) * v i ≤
      ∑ i ∈ s, (p i * ε + q i * ε + p i * c i + q i * c i) := by
    apply sum_le_sum
    intro i hi
    have ha := mul_le_mul_of_nonneg_left (hv i hi).2 (hp i hi)
    have hb := mul_le_mul_of_nonneg_left (hv i hi).1 (hq i hi)
    linarith
  simp only [sum_add_distrib, ← sum_mul, hpm, hqm] at hsum
  linarith

theorem singleChange (m n d : ℝ) (hn : 0 ≤ n) (hm : m ≤ 2*n)
    (hd : d ≤ 2*m*(1/32)+2*(n/32)) : d ≤ n/4 := by linarith

/-- Local expectation at a label, with probabilities for neither hit,
winner only, neighbor only and both. No independence between hits. -/
theorem localMoment (u w v b : ℝ) (ht : u+w+v+b = 1)
    (heq : w+b = v+b) (hb : 0 ≤ b) : u+2*v ≤ 1 := by linarith

/-- A single chosen line may depend on all labels. Its exponential
moment with the no-hit indicator is controlled by the sum over lines. -/
theorem adaptiveLine {α β : Type*} (t : Finset α) (a : Finset β)
    (y : α → ℝ) (x : α → β → ℝ) (M : ℝ)
    (h : ∀ j ∈ t, y j ≤ 1 + ∑ i ∈ a, x j i)
    (bound : ∀ i ∈ a, ∑ j ∈ t, x j i ≤ M) :
    ∑ j ∈ t, y j ≤ (t.card : ℝ) + a.card * M := by
  have h1 := sum_le_sum h
  rw [sum_add_distrib, sum_comm (s := t) (t := a)] at h1
  have h2 := sum_le_sum bound
  simp only [sum_const, nsmul_eq_mul, mul_one] at h1 h2
  linarith

/-- Add the information requirements over all label-change pairs and
switch summations to apply one budget to each physical factor. -/
theorem budget {α β : Type*} (a : Finset α) (b : Finset β)
    (x : α → β → ℝ) (n C : ℝ)
    (lo : ∀ j ∈ a, n/48000 ≤ ∑ i ∈ b, x j i)
    (hi : ∀ i ∈ b, ∑ j ∈ a, x j i ≤ 4*C) :
    (a.card:ℝ) * n ≤ 192000 * b.card * C := by
  have h1 := sum_le_sum lo
  rw [sum_comm] at h1
  have h2 := sum_le_sum hi
  simp only [sum_const, nsmul_eq_mul] at h1 h2
  linarith

#print axioms distance
#print axioms diameter
#print axioms singleChange
#print axioms localMoment
#print axioms adaptiveLine
#print axioms budget
end Corner
