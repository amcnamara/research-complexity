import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

namespace PairedChains

/-- One raw input direction. D is the change in the directional slopes of
the hinges, s the original gap slopes, t and u the old and new slot bits.
The adjoint a uses the new execution, with the affine output weights o. -/
theorem switches {ι : Type*} (I : Finset ι) (C : ι → ι → ℝ)
    (D s t u a o : ι → ℝ)
    (forward : ∀ i ∈ I, D i = (u i - t i) * s i + u i * ∑ j ∈ I, C i j * D j)
    (adjoint : ∀ i ∈ I, o i = a i - ∑ j ∈ I, C j i * (u j * a j)) :
    ∑ i ∈ I, o i * D i = ∑ i ∈ I, a i * (u i - t i) * s i := by
  have internal :
      ∑ i ∈ I, (∑ j ∈ I, C j i * (u j * a j)) * D i =
      ∑ i ∈ I, a i * u i * ∑ j ∈ I, C i j * D j := by
    simp only [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
  calc
    _ = ∑ i ∈ I, (a i * D i - (∑ j ∈ I, C j i * (u j * a j)) * D i) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [adjoint i hi, sub_mul]
    _ = _ := by
      rw [Finset.sum_sub_distrib, internal, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i hi
      rw [forward i hi]
      ring

/-- On three equally spaced row samples the linear part of the
nonnegative loss disappears. The hinge has unit second difference. -/
theorem bend (s x y z a b : ℝ) (h : x - 2*y + z = 1) :
    (x*a - (s-1)*b) - 2*(y*a - s*b) + (z*a - (s+1)*b) = a := by
  calc
    _ = (x - 2*y + z) * a := by ring
    _ = a := by rw [h, one_mul]

/-- At an internal leaf its coefficient in the next scan is +1 and
that in the current scan is -1. The two slots share a fixed offset. -/
theorem leaf (beta before after before' after' : ℝ) :
    (beta + after' - before') - (beta + after - before) =
    (after' - after) - (before' - before) := by ring

/-- The raw mixed price is the inverse of two summations. -/
theorem inverse (nw n w se : ℝ) : (se - n - w + nw) + n + w - nw = se := by ring

#print axioms switches
#print axioms bend
#print axioms leaf
#print axioms inverse
end PairedChains
