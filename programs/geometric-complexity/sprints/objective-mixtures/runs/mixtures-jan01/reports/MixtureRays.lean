import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Local checks for the direct mixture price charts. -/
namespace MixtureRays
open Finset
variable {I J : Type*} [Fintype I] [Fintype J]

/-- A gap at the marked ray survives with exactly its own scale. -/
theorem rayGap (u v t : J → ℝ) (p : J)
    (ord : ∀ j, u j ≤ v j) (ht : ∀ j, 0 ≤ t j) :
    t p * (v p - u p) ≤ ∑ j, t j * v j - ∑ j, t j * u j := by
  rw [← sum_sub_distrib]
  conv_rhs => arg 2; ext j; rw [← mul_sub]
  exact single_le_sum (f := fun j => t j * (v j - u j))
    (fun j _ => mul_nonneg (ht j) (sub_nonneg.mpr (ord j))) (mem_univ _)

/-- One retained threshold at two adjacent levels. -/
theorem threshold {u v x a b : ℝ} (ha : 0 ≤ a) (hb : 0 < b)
    (h : a*b ≤ v-u) (endpoint : x ≤ u ∨ v ≤ x) :
    min a (max 0 ((x-u)/b)) = if x ≤ u then 0 else a := by
  split
  next h0 =>
    have ht : (x-u)/b ≤ 0 := div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h0) hb.le
    rw [max_eq_left ht, min_eq_right ha]
  next h0 =>
    have h1 := endpoint.resolve_left h0
    have ht : a ≤ (x-u)/b := (le_div_iff₀ hb).mpr (by linarith)
    exact min_eq_left (ht.trans (le_max_right _ _))

/-- Distribute a word reading over the rays of one cone. -/
theorem distribute (b : I → ℝ) (y : I → ℝ) (z : I → J → ℝ)
    (t : J → ℝ) (decomp : ∀ i, y i = ∑ j, t j * z i j) :
    ∑ i, b i * y i = ∑ j, t j * ∑ i, b i * z i j := by
  simp_rw [decomp, mul_sum]
  rw [sum_comm]
  exact sum_congr rfl (fun _ _ => sum_congr rfl (fun _ _ => by ring))

/-- A bad reading at a ray persists throughout its normalized slice.
The upper bound allows distinct endpoint choices in different pair slots. -/
theorem propagate (b : I → ℝ) (Y : I → ℝ) (z : I → J → ℝ)
    (t : J → ℝ) (p : J) (level : t p = 1) (ht : ∀ j, 0 ≤ t j)
    (upper : ∀ i, b i * Y i ≤ b i * ∑ j, t j * z i j)
    (signs : ∀ j, ∑ i, b i * z i j ≤ 0)
    (bad : ∑ i, b i * z i p < 0) :
    ∑ i, b i * Y i < 0 := by
  have h0 : ∑ i, b i * Y i ≤ ∑ j, t j * ∑ i, b i * z i j := by
    rw [← distribute b (fun i => ∑ j, t j * z i j) z t (fun _ => rfl)]
    exact sum_le_sum fun i _ => upper i
  have h1 : 0 < ∑ j, -(t j * ∑ i, b i * z i j) := by
    apply lt_of_lt_of_le _ (single_le_sum
      (f := fun j => -(t j * ∑ i, b i * z i j))
      (fun j _ => neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos (ht j) (signs j)))
      (mem_univ p))
    change 0 < -(t p * ∑ i, b i * z i p)
    rw [level, one_mul]
    exact neg_pos.mpr bad
  rw [sum_neg_distrib] at h1
  exact lt_of_le_of_lt h0 (neg_pos.mp h1)

/-- The successful ray signs give the word inequality including zero scales. -/
theorem reassemble (b : I → ℝ) (y : I → ℝ) (z : I → J → ℝ)
    (t : J → ℝ) (ht : ∀ j, 0 ≤ t j)
    (decomp : ∀ i, y i = ∑ j, t j * z i j)
    (good : ∀ j, 0 < t j → 0 ≤ ∑ i, b i * z i j) :
    0 ≤ ∑ i, b i * y i := by
  rw [distribute b y z t decomp]
  refine sum_nonneg fun j _ => ?_
  rcases (ht j).eq_or_lt with h|h
  · rw [← h, zero_mul]
  · exact mul_nonneg h.le (good j h)

#print axioms rayGap
#print axioms threshold
#print axioms distribute
#print axioms propagate
#print axioms reassemble
end MixtureRays
