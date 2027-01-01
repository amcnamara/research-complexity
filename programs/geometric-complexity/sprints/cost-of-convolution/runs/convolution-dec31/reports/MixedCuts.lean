import Crossing
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Common mask readings.  Existence of the masks and the second
   restriction on the numerical residual are hand arguments. -/
namespace MixedCuts
open Finset Module PairCharge

variable {ι Γ : Type*} [Fintype ι]

/-- No regularity in the row coefficients is used. The coordinates
    allowed to move occur positively in some tight column. -/
theorem vanish (I : Set ι) (a v : ι → ℝ) (ha : ∀ i, 0 ≤ a i)
    (hv : ∀ i, i ∉ I → v i = 0)
    (contact : ∀ i ∈ I, ∃ x : ι → ℝ, (∀ j, 0 ≤ x j) ∧ 0 < x i ∧
      ∑ j, a j * x j = 0) :
    ∑ i, a i * v i = 0 := by
  apply sum_eq_zero
  intro i _
  by_cases hi : i ∈ I
  · obtain ⟨x, hx, pos, eq⟩ := contact i hi
    have le : a i*x i ≤ ∑ j, a j*x j :=
      single_le_sum (f := fun j => a j*x j)
        (fun j _ => mul_nonneg (ha j) (hx j)) (mem_univ i)
    rw [eq] at le
    have h : a i = 0 := le_antisymm
      (le_of_not_gt fun gt => not_lt_of_ge le (mul_pos gt pos)) (ha i)
    rw [h, zero_mul]
  · rw [hv i hi, mul_zero]

/-- The evaluation on a difference is affine even though individual
    multipliers need not be. The old pure price can lose. -/
theorem deviation (I : Set ι) (a c v : ι → ℝ) (pure eps : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hc : ∀ i, 0 ≤ c i)
    (hv : ∀ i, i ∉ I → v i = 0)
    (base : ∀ i ∈ I, ∃ x : ι → ℝ, (∀ j, 0 ≤ x j) ∧ 0 < x i ∧
      ∑ j, a j * x j = 0)
    (near : ∀ i ∈ I, ∃ x : ι → ℝ, (∀ j, 0 ≤ x j) ∧ 0 < x i ∧
      ∑ j, c j * x j = 0)
    (he : 0 < eps)
    (aff : (∑ j, c j*v j) = (1-eps)*(∑ j, a j*v j) + eps*pure) :
    pure = 0 := by
  rw [vanish I a v ha hv base, vanish I c v hc hv near,
    mul_zero, zero_add] at aff
  exact (mul_eq_zero.mp aff.symm).resolve_left he.ne'

variable [Fintype Γ]
variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- The new readout can have a large kernel on the whole lift.
    Only one-part moves supported on the contact need to die. -/
theorem masked_charge (g : ι → Γ) (L : Submodule ℝ (ι → ℝ)) (I : Set ι)
    (P : (ι → ℝ) →ₗ[ℝ] E)
    (kill : ∀ j, ∀ z ∈ part g (keep L I) j, P z = 0) :
    finrank ℝ ((keep L I).map P) ≤ cost g (keep L I) ∧
      cost g (keep L I) ≤ cost g L := by
  have insideI : keep (keep L I) Set.univ = keep L I := by
    ext x
    constructor
    · exact fun hx => hx.1
    · exact fun hx => ⟨hx, fun i hi => (hi (Set.mem_univ i)).elim⟩
  have h := (charge g (keep L I) Set.univ P ⊤
    (fun _ _ => Submodule.mem_top)
    (fun j z hz _ => kill j z hz)).1
  rw [insideI] at h
  exact ⟨h, monotone g L I⟩

noncomputable def loss (z : ℝ) := (z - 1) * (z - 2) / 2

theorem single (e x : ℝ) (hx : x*x = x) :
    e * (loss x - loss 0) = -(e*x) := by
  unfold loss
  linear_combination (e/2) * hx

theorem pair (e x y : ℝ) :
    e * (loss (x+y) - loss x - loss y + loss 0) = e*x*y := by
  unfold loss
  ring

theorem lost_coordinates (t u p retained localized rank missing : ℕ)
    (size : p ≤ retained + 3*t)
    (projected : localized ≤ rank)
    (second : retained ≤ localized + 4*u*missing)
    (shorter : u ≤ t) :
    p ≤ rank + t*(3 + 4*missing) := by
  nlinarith [Nat.mul_le_mul_right missing shorter]

#print axioms vanish
#print axioms deviation
#print axioms masked_charge
#print axioms single
#print axioms pair
#print axioms lost_coordinates
end MixedCuts
