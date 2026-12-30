import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic

namespace ChangingRepair
open Finset

/-- Cut and paste after taking square roots of the product terms.
The appended missing mass is excluded from this identity. -/
theorem affinity {ι : Type} [Fintype ι] (a b c d : ι → ℝ) :
    ∑ i, (a i * d i)*(b i * c i) = ∑ i, (a i * c i)*(b i * d i) := by
  apply sum_congr rfl
  intro i _
  ring

/-- Score lost in the cross terms, including one arbitrary residual
coordinate. Here a and b are roots of the two residual probabilities. -/
theorem missing (s β a b : ℝ) (h : s^2 ≤ 1-β) :
    (β-a^2-b^2)/2 ≤ 1-(s+a*b) := by
  nlinarith [sq_nonneg (1-s), sq_nonneg (a-b)]

/-- Two applications of the squared triangle estimate with the
selector and the bit both fair. -/
theorem information (i j x y z δ a b : ℝ)
    (hi : x ≤ 2*i) (hj : y ≤ 2*j) (ht : z ≤ 2*(x+y))
    (hv : (δ-a-b)/2 ≤ z) :
    (δ-a-b)/16 ≤ (i+j)/2 := by linarith

/-- Recover average motion from a retained inverse slack bound. -/
theorem trade (k t c h d : ℝ) (hk : 0 < k) (ht : 0 < t)
    (he : k*c ≤ 4*k*h/t + k*t*d) (hh : 8*h ≤ c*t) :
    c/(2*t) ≤ d := by
  have he' : c ≤ 4*h/t + t*d := by
    apply le_of_mul_le_mul_left _ hk
    calc
      _ ≤ _ := he
      _ = _ := by ring
  have hq : 4*h/t ≤ c/2 := (div_le_iff₀ ht).mpr (by linarith)
  apply (div_le_iff₀ (by linarith : 0 < 2*t)).mpr
  linarith

/-- One bound per block suffices even if the maximizing assignments
of the different subset scores are mutually incompatible. -/
theorem blocks {ι : Type} [Fintype ι] (g : ι → ℝ) (m : ℝ)
    (h : ∀ i, g i ≤ m) : ∑ i, g i ≤ (Fintype.card ι : ℝ)*m := by
  calc
    _ ≤ ∑ _i : ι, m := sum_le_sum fun i _ => h i
    _ = _ := by simp

#print axioms affinity
#print axioms missing
#print axioms information
#print axioms trade
#print axioms blocks
end ChangingRepair
