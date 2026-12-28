import Mathlib.Algebra.Module.Pi
import Mathlib.Tactic.NormNum
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace Switches

abbrev Bit := ZMod 2

/-- After exposing everything except the fair switches, the remaining
    columns are independent. The affine equations have at most one solution. -/
theorem atMostOne {I W : Type} [Fintype I] [AddCommGroup W] [Module Bit W]
    (columns : (I → Bit) →ₗ[Bit] W) (inj : Function.Injective columns)
    (base target : W) (s : Finset (I → Bit))
    (good : ∀ x ∈ s, base + columns x = target) : s.card ≤ 1 := by
  apply Finset.card_le_one.mpr
  intro x hx y hy
  exact inj (add_left_cancel ((good x hx).trans (good y hy).symm))

/-- One stage either supplies a fair switch or leaves the previous
    conditional bound unchanged. -/
theorem oneStep {A : Type} [Fintype A] (mass loss : A → ℚ)
    (ok : A → Prop) [DecidablePred ok]
    (bound δ : ℚ) (hb : 0 ≤ bound)
    (total : ∑ i, mass i = 1) (pos : ∀ i, 0 ≤ mass i)
    (chance : δ ≤ ∑ i, if ok i then mass i else 0)
    (remaining : ∀ i, loss i ≤ if ok i then bound / 2 else bound) :
    ∑ i, mass i * loss i ≤ (1 - δ / 2) * bound := by
  calc
    ∑ i, mass i * loss i ≤
        ∑ i, (mass i * bound - (if ok i then mass i else 0) * (bound / 2)) := by
      apply Finset.sum_le_sum
      intro i _
      have h := mul_le_mul_of_nonneg_left (remaining i) (pos i)
      split at h <;> rename_i hi
      · rw [if_pos hi]
        exact h.trans_eq (by ring)
      · simpa [hi] using h
    _ = bound - (∑ i, if ok i then mass i else 0) * (bound / 2) := by
      rw [Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.sum_mul, total, one_mul]
    _ ≤ bound - δ * (bound / 2) :=
        sub_le_sub_left (mul_le_mul_of_nonneg_right chance (div_nonneg hb (by norm_num))) _
    _ = _ := by ring

#print axioms atMostOne
#print axioms oneStep
end Switches
