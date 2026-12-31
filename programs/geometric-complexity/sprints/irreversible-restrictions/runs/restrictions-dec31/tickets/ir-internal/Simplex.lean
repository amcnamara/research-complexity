import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith

namespace InternalSimplex

/-- Two disjoint controls turn one hinge into two. -/
theorem doubled (v a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (split : a = 0 ∨ b = 0) :
    max (max (v+a) 0 - a + b) 0 - b = max v 0 := by
  rcases split with h | h
  · rw [h, add_zero, sub_zero, max_eq_left (add_nonneg (le_max_right v 0) hb)]
    exact add_sub_cancel_right _ _
  · rw [h, add_zero, sub_zero]
    rcases le_total 0 (v+a) with hp | hn
    · rw [max_eq_left hp, add_sub_cancel_right]
    · rw [max_eq_right hn, max_eq_right (by linarith : 0-a ≤ 0),
        max_eq_right (by linarith : v ≤ 0)]

/-- Scalar coordinate of the retraction onto the completion price. -/
def retract (v c : ℝ) := v - max v 0 + max (v-c) 0

theorem outside (v : ℝ) : retract v 0 = v := by
  unfold retract
  rw [sub_zero, sub_add_cancel]

theorem inside (v c : ℝ) (hv : 0 ≤ v) : 0 ≤ retract v c := by
  unfold retract
  rw [max_eq_left hv, sub_self, zero_add]
  exact le_max_right _ _

theorem center (v c : ℝ) (hv : 0 ≤ v) (small : v ≤ c) : retract v c = 0 := by
  unfold retract
  rw [max_eq_left hv, sub_self, max_eq_right (sub_nonpos.mpr small), add_zero]

/-- The price supplied to the fallback changes by at most a on this coordinate. -/
theorem trim (w a : ℝ) (ha : 0 ≤ a) :
    |(max (w-a) 0 - max (-w-a) 0) - w| ≤ a := by
  rcases le_total a w with p | p
  · rw [max_eq_left (sub_nonneg.mpr p), max_eq_right (by linarith : -w-a ≤ 0)]
    exact abs_le.mpr (by constructor <;> linarith)
  rw [max_eq_right (sub_nonpos.mpr p)]
  rcases le_total a (-w) with q | q
  · rw [max_eq_left (sub_nonneg.mpr q)]
    exact abs_le.mpr (by constructor <;> linarith)
  rw [max_eq_right (sub_nonpos.mpr q)]
  exact abs_le.mpr (by constructor <;> linarith)

open Module
/-- On the kernel of the raw hinge rows, the directional output is linear.
If it dominates the independent simplex coordinates and zero there,
even allowing a raw bypass, there must be at least as many rows. -/
theorem localRank {I K : Type*} [Fintype I] [Fintype K]
    (B : (I → ℝ) →ₗ[ℝ] (K → ℝ)) (b : (I → ℝ) →ₗ[ℝ] ℝ)
    (dominates : ∀ x, B x = 0 → 0 ≤ b x ∧ ∀ i, x i ≤ b x) :
    Fintype.card I ≤ Fintype.card K := by
  have inj : Function.Injective B := by
    apply (injective_iff_map_eq_zero B).mpr
    intro x hx
    obtain ⟨p, hp⟩ := dominates x hx
    obtain ⟨q, hq⟩ := dominates (-x) (by rw [map_neg, hx, neg_zero])
    rw [map_neg] at q hq
    ext i
    have hi := hq i
    rw [Pi.neg_apply] at hi
    change x i = 0
    linarith [hp i]
  simpa only [finrank_pi] using LinearMap.finrank_le_finrank_of_injective inj

#print axioms doubled
#print axioms outside
#print axioms inside
#print axioms center
#print axioms trim
#print axioms localRank
end InternalSimplex
