import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Algebra of the pivot payment and margins for signed price readings. -/
namespace DisjointCover
open Finset
noncomputable section

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The repeated contribution within the hit set counts all other hits. -/
private theorem pairs (y p : ι → ℝ) (hy : ∀ i, y i * y i = y i) :
    (∑ i, ∑ j ∈ univ.erase i, y i * (1-p i) * y j) =
      ((∑ i, y i) - (∑ i, y i * p i)) * ((∑ i, y i) - 1) := by
  rw [← sum_sub_distrib, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [← mul_sum, sum_erase_eq_sub (mem_univ i)]
  linear_combination (p i - 1) * hy i

/-- Terms with the same index on both sides vanish. -/
private theorem oriented (x b z p : ι → ℝ) (hx : ∀ i, x i * x i = x i) :
    (∑ i, ∑ j ∈ univ.erase i, x i * (1-x j) * (z j - p j * b i)) =
      (∑ i, x i) * (∑ j, (1-x j) * z j) -
        (∑ i, x i * b i) * (∑ j, (1-x j) * p j) := by
  rw [sum_mul, sum_mul, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  rw [sum_erase_eq_sub (mem_univ i)]
  have hd : x i * (1-x i) = 0 := by linarith only [hx i]
  rw [hd, zero_mul, sub_zero, mul_sum, mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intros
  ring

/-- Equation (13), before collecting the two directions of each hit pair.
    The chosen pivot is supported on word hits. -/
theorem pivot (x b z p : ι → ℝ) (p₀ : ℝ)
    (hx : ∀ i, x i * x i = x i) (hb : ∀ i, b i * b i = b i)
    (hp : ∀ i, b i * p i = p i) (ht : p₀ + ∑ i, p i = 1) :
    (1 - ∑ i, x i * b i)^2 + (∑ i, x i * (1-z i)) +
        (∑ i, x i) * (∑ j, (1-x j) * z j) =
      p₀ + (∑ j, (1-x j) * p j) + (∑ i, x i * (1-z i-p₀*b i)) +
        (∑ i, ∑ j ∈ univ.erase i, x i * b i * (1-p i) * (x j * b j)) +
        (∑ i, ∑ j ∈ univ.erase i, x i * (1-x j) * (z j - p j * b i)) := by
  have hy (i : ι) : x i * b i * (x i * b i) = x i * b i := by
    rw [mul_mul_mul_comm, hx, hb]
  have hi : (∑ i, x i * b i * p i) = ∑ i, x i * p i := by
    simp only [mul_assoc, hp]
  have hm : (∑ i, x i * (1-z i-p₀*b i)) =
      (∑ i, x i * (1-z i)) - p₀ * (∑ i, x i * b i) := by
    rw [mul_sum, ← sum_sub_distrib]
    apply sum_congr rfl
    intros
    ring
  have hf : (∑ i, (1-x i) * p i) = 1 - p₀ - ∑ i, x i * p i := by
    simp only [sub_mul, one_mul, sum_sub_distrib]
    linarith only [ht]
  rw [oriented x b z p hx, pairs (fun i => x i * b i) p hy, hi, hm, hf]
  ring

/-- The no-pivot condition is necessary for the third coefficient.
    All numbers are single coordinates, with the second pivot index separate. -/
theorem pivot_coefficients {bi zi zj pi pj p₀ : ℝ}
    (hb : bi ≤ 1) (hi : pi ≤ 1) (hn : 0 ≤ pj) (hj : pj ≤ 1)
    (hz : zi ≤ 1) (hp : pj ≤ zj)
    (hnone : p₀ = 0 ∨ (p₀ = 1 ∧ (zi = 0 ∨ bi = 0))) :
    0 ≤ 1-zi-p₀*bi ∧ 0 ≤ 2-pi-pj ∧ 0 ≤ zj-pj*bi := by
  refine ⟨?_, by linarith, ?_⟩
  · rcases hnone with e | ⟨e, f | f⟩ <;> simp only [e, *] <;> linarith
  · linarith only [hp, mul_le_mul_of_nonneg_left hb hn]



/-- A true selected literal passes the dominance test on every other
    coordinate and the extra OR test on an internal edge when present. -/
theorem selected_margins {r x y : ℝ}
    (hx : r-2 ≤ x) (hx' : x ≤ r-1.5) (hy : y ≤ r-1.5) :
    (r = 3 → 0.01 ≤ 1.55*x-y ∧ 0.01 ≤ 1-0.64*x) ∧
    (r = 4 → 0.01 ≤ 1.30*x-y ∧ 0.01 ≤ 1-0.36*x) ∧
    (5 ≤ r → 0.01 ≤ 1.18*x-y) := by
  refine ⟨fun h => ⟨?_, ?_⟩, fun h => ⟨?_, ?_⟩, fun h => ?_⟩ <;> linarith

/-- Here y is a lower bound attained by some competing magnitude and
    q bounds all incident pair magnitudes from above. -/
theorem outside_margins {r x y q : ℝ} (hx : x ≤ r/2) (hy : r-2 ≤ y)
    (h3 : r = 3 → 1+x/3 ≤ y) (hq : q ≤ 1/2) :
    (r = 3 → 1.55*x-y ≤ -0.01 ∨ q-0.64*x ≤ -0.01) ∧
    (r = 4 → 1.30*x-y ≤ -0.01 ∨ q-0.36*x ≤ -0.01) ∧
    (5 ≤ r → 1.18*x-y ≤ -0.01) := by
  refine ⟨fun h => ?_, fun h => ?_, fun h => ?_⟩
  · rcases le_total x 0.8 with e | e
    · left
      linarith only [h3 h, e]
    · right
      linarith
  · rcases le_total x 1.5 with e | e
    · left
      linarith
    · right
      linarith
  · linarith

/-- Mark the row by s and the column by t. The column multiplier v
    equals one on marked columns. The reserved amount uses three
    residual products and costs d exactly on their marked rectangle. -/
theorem reserve {s t u v d : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1) (ht : 0 ≤ t)
    (ht' : t ≤ 1) (hu : 0 ≤ u) (hv : 0 ≤ v) (hm : t*v = t)
    (hd : s = 0 ∨ d ≤ u) :
    0 ≤ u*(1-s)*v ∧ 0 ≤ u*s*(v*(1-t)) ∧ 0 ≤ (u-d)*s*(v*t) ∧
      u*(1-s)*v + u*s*(v*(1-t)) + (u-d)*s*(v*t) = u*v-d*s*t := by
  refine ⟨mul_nonneg (mul_nonneg hu (sub_nonneg.mpr hs')) hv,
    mul_nonneg (mul_nonneg hu hs) (mul_nonneg hv (sub_nonneg.mpr ht')), ?_, ?_⟩
  · rcases hd with h | h
    · simp [h]
    · exact mul_nonneg (mul_nonneg (sub_nonneg.mpr h) hs) (mul_nonneg hv ht)
  · linear_combination -d * s * hm

#print axioms pivot
#print axioms pivot_coefficients
#print axioms selected_margins
#print axioms outside_margins
#print axioms reserve
end
end DisjointCover
