import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace MixedTransfer

variable {I J K : Type} [Fintype I] [Fintype J] [Fintype K]

/-- Forward scores can be collected with an arbitrary reverse coefficient. -/
theorem route (d : I → ℝ) (a : J → I → ℝ) (w : J → ℝ) :
    (∑ i, d i * ∑ j, w j * a j i) = ∑ j, w j * ∑ i, a j i * d i := by
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- On differences d of node bits, with threshold contribution l and parity
score difference s, the total input price remains after both cancellations.
The forward identity groups contributions by type of node. -/
theorem mixed (d Y : I → ℝ) (a : J → I → ℝ) (l : J → ℝ)
    (b : K → I → ℝ) (p s e : K → ℝ) (input : ℝ)
    (hs : ∀ k, s k = ∑ i, b k i * d i)
    (forward : ∑ i, d i * Y i = input + (∑ j, l j * ∑ i, a j i * d i)
      + ∑ k, p k * e k) :
    (∑ i, d i * (Y i - (∑ j, l j * a j i) - ∑ k, p k * s k * b k i))
      + (∑ k, p k * (s k ^ 2 - e k)) = input := by
  simp only [mul_sub, Finset.sum_sub_distrib]
  rw [forward, route d a l, route d b (fun k => p k * s k)]
  have eq : (∑ k, p k * s k * ∑ i, b k i * d i) = ∑ k, p k * s k ^ 2 := by
    apply Finset.sum_congr rfl
    intro k _
    rw [← hs k]
    ring
  rw [eq]
  ring

theorem pullback (h f t u : ℝ) :
    h - t * f + t * (f - u) = h - t * u := by ring

/-- The two orientations of one centered letter contribute a square after
summing the changes of its component bit over all letters. -/
theorem centered (p : I → ℝ) (u v c : ℝ) (h : ∑ i, p i = u-v) :
    (∑ i, (p i * (u-c) + (-p i) * (v-c))) = (u-v)^2 := by
  calc
    _ = ∑ i, p i * (u-v) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by rw [← Finset.sum_mul, h]; ring

#print axioms route
#print axioms mixed
#print axioms pullback
#print axioms centered
end MixedTransfer
