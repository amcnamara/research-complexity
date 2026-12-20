import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace AdaptivePacking
open Finset

/-- If two accepted supports overlap, view their union as A,B,C
with B the intersection. The BC marginal must be near the product
of its two marginals by the AB split, contradicting its own witness.
All distances here are unhalved L1. -/
theorem noOverlap {A B C : Type} [Fintype A] [Fintype B] [Fintype C]
    (joint : A → B → C → ℝ) (left : A → B → ℝ) (right : B → C → ℝ)
    (middle : B → ℝ) (last : C → ℝ) (ref : B → C → ℝ) (d : ℝ)
    (marg : ∀ b c, ∑ a, joint a b c = right b c)
    (mid : ∀ b, ∑ a, left a b = middle b)
    (split : ∑ b, ∑ c, ∑ a, |joint a b c - left a b * last c| ≤ 2*d)
    (near : ∑ b, ∑ c, |ref b c - right b c| ≤ d)
    (far : 3*d < ∑ b, ∑ c, |ref b c - middle b * last c|) : False := by
  have one (b : B) (c : C) :
      |ref b c - middle b * last c| ≤ |ref b c - right b c| +
      ∑ a, |joint a b c - left a b * last c| := by
    have eq : right b c - middle b * last c =
        ∑ a, (joint a b c - left a b * last c) := by
      rw [sum_sub_distrib, ← sum_mul, mid, marg]
    calc
      _ ≤ |ref b c - right b c| + |right b c - middle b * last c| :=
        abs_sub_le _ _ _
      _ ≤ _ := by rw [eq]; exact add_le_add le_rfl (abs_sum_le_sum_abs _ _)
  have all := sum_le_sum (s:=univ) fun b _ => sum_le_sum (s:=univ) fun c _ => one b c
  simp_rw [sum_add_distrib] at all
  linarith

#print axioms noOverlap
end AdaptivePacking
