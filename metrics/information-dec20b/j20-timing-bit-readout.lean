import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BitReadout

open Finset

/-- The conditional bit, centered on the uniform slice, has variance ≤ 1/4. -/
theorem bitVariance (p : ℝ) : p * (1-p) ≤ 1/4 := by
  nlinarith [sq_nonneg (p - 1/2)]

/-- Pointwise square cost of contrasting two densities, both bounded by K. -/
theorem contrast (a b K : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ac : a ≤ K) (bc : b ≤ K) : (a-b)^2 ≤ K*(a+b) := by
  nlinarith [mul_nonneg ha hb, mul_le_mul_of_nonneg_left ac ha,
    mul_le_mul_of_nonneg_left bc hb]

/-- On active Johnson levels, eigenvalue times multiplicity contributes to
trace. Bound the orbit second moment for any centered bit by this trace. -/
theorem traceBound {ι : Type*} (s : Finset ι) (eig mult energy : ι → ℝ) (B K : ℝ)
    (hB : 0 ≤ B) (he : ∀ i ∈ s, 0 ≤ eig i) (hm : ∀ i ∈ s, B ≤ 2*mult i)
    (hv : ∀ i ∈ s, 0 ≤ energy i) (hvsum : ∑ i ∈ s, energy i ≤ 1/4)
    (htr : ∑ i ∈ s, mult i * eig i ≤ 2*K) :
    B * (∑ i ∈ s, eig i * energy i) ≤ K := by
  have ht : 0 ≤ ∑ i ∈ s, mult i * eig i := by
    exact sum_nonneg fun i hi => mul_nonneg (by linarith [hm i hi]) (he i hi)
  have hk : 0 ≤ K := by linarith
  rw [mul_sum]
  calc
    _ ≤ ∑ i ∈ s, (4*K)*energy i := by
      apply sum_le_sum
      intro i hi
      have hi' : mult i * eig i ≤ 2*K :=
        (single_le_sum (f := fun j => mult j * eig j)
          (fun j hj => mul_nonneg (by linarith [hm j hj]) (he j hj)) hi).trans htr
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (by
        linarith [mul_le_mul_of_nonneg_right (hm i hi) (he i hi)]) (hv i hi)
    _ ≤ K := by
      rw [← mul_sum]
      linarith [mul_le_mul_of_nonneg_left hvsum hk]

/-- Combine slice gaps using their common weights, prior to averaging
over the layout. -/
theorem sliceMix {ι : Type*} (s : Finset ι) (p g : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1) :
    (∑ i ∈ s, p i * g i)^2 ≤ ∑ i ∈ s, p i * (g i)^2 := by
  let m := ∑ i ∈ s, p i * g i
  have h : 0 ≤ ∑ i ∈ s, (p i * (g i)^2 - (p i * g i) * (2*m) + p i * m^2) := by
    apply sum_nonneg
    intro i hi
    nlinarith only [mul_nonneg (hp i hi) (sq_nonneg (g i - m))]
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hs] at h
  change m^2 ≤ _
  dsimp [m] at *
  nlinarith only [h]

/-- Invariance of the density and antisymmetry of a single Young-basis
summand under a background transposition kill their pairing on a slice. -/
theorem swapCancel {ι : Type*} [Fintype ι] (σ : Equiv.Perm ι) (D f : ι → ℝ)
    (fixed : ∀ x, D (σ x) = D x) (odd : ∀ x, f (σ x) = -f x) :
    ∑ x, D x * f x = 0 := by
  have h := Equiv.sum_comp σ (fun x => D x * f x)
  simp only [fixed, odd, mul_neg, sum_neg_distrib] at h
  linarith

/-- Averaging over layout and any independent menu draw. Pointwise TV
of a policy is bounded by M times the largest available single-shot TV.
The maximum squared has already been bounded by the sum over the list. -/
theorem listCost {ι : Type*} (s : Finset ι) (p gap : ι → ℝ) (B K L M : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1)
    (hB : 0 ≤ B) (htest : 1/3 ≤ ∑ i ∈ s, p i * gap i)
    (hcost : B * (∑ i ∈ s, p i * (gap i)^2) ≤ M^2 * L * K) :
    B ≤ 9 * M^2 * L * K := by
  have h : 1/9 ≤ ∑ i ∈ s, p i * (gap i)^2 := by
    nlinarith [sliceMix s p gap hp hs]
  linarith [mul_le_mul_of_nonneg_left h hB]

#print axioms swapCancel
#print axioms listCost
#print axioms bitVariance
#print axioms contrast
#print axioms traceBound
#print axioms sliceMix

end BitReadout
