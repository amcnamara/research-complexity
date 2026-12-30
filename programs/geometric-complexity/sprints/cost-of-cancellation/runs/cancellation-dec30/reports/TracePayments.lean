import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TracePayments
open Finset

/-- Removing factors is safe on retained columns when payments by the
removed factors are zero there. Arbitrary omitted positive loss is unsafe. -/
theorem remove {ι : Type*} (s : Finset ι) (u v : ι → ℝ) (hu : ∀ i ∈ s, 0 ≤ u i)
    (hv : ∀ i ∈ s, 0 ≤ v i) :
    (∑ i ∈ s, u i * v i) = 0 ↔ ∀ i ∈ s, u i ≠ 0 → v i = 0 := by
  rw [sum_eq_zero_iff_of_nonneg (fun i hi => mul_nonneg (hu i hi) (hv i hi))]
  constructor
  · intro h i hi hi'
    exact (mul_eq_zero.mp (h i hi)).resolve_left hi'
  · intro h i hi
    by_cases h' : u i = 0
    · rw [h', zero_mul]
    · rw [h i hi h', mul_zero]

/-- Missing columns outside the retained set cannot merge two rows. -/
theorem restore {V : Type*} (E A B : Set V) (ha : A ⊆ E) (hb : B ⊆ E)
    (eq : ∀ v ∈ E, v ∈ A ↔ v ∈ B) : A = B := by
  ext v
  exact ⟨fun h => (eq v (ha h)).mp h, fun h => (eq v (hb h)).mpr h⟩

/-- The contribution lost by taking a mixture of slots, with two loads. -/
theorem localLoss (x y a t : ℝ) :
    a * (max x y - (t*x+(1-t)*y)) =
      (a*t)*(max x y - x) + (a-a*t)*(max x y - y) := by ring

theorem nonnegative (x y a t : ℝ) (ha : 0 ≤ a) (ht : 0 ≤ t) (ht1 : t ≤ 1) :
    0 ≤ (a*t)*(max x y - x) + (a-a*t)*(max x y - y) := by
  have h : a*t ≤ a := by nlinarith
  exact add_nonneg (mul_nonneg (mul_nonneg ha ht) (sub_nonneg.mpr (le_max_left _ _)))
    (mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (le_max_right _ _)))

theorem freeGuard (v x : ℝ) (h : x ≤ v) : max x v = v := max_eq_right h

/-- Convex mixtures of two nonnegative rows with identical zeros preserve
the stated zero witnesses. -/
theorem projectedFace {V : Type*} (s : Set V) (f g : V → ℝ)
    (hf : ∀ v ∈ s, 0 ≤ f v) (hg : ∀ v ∈ s, 0 ≤ g v)
    (x y : V) (hx : x ∈ s) (hy : y ∈ s) (fx : f x = 0) (gy : g y = 0)
    (eq : ∀ v ∈ s, f v = 0 ↔ g v = 0) (c : ℝ) (hc : 0 ≤ c) (hc' : c ≤ 1) :
    c * f y + (1-c) * g x = 0 ∧
    (∀ v ∈ s, 0 ≤ c * f v + (1-c) * g v) := by
  constructor
  · simp [(eq x hx).mp fx, (eq y hy).mpr gy]
  · exact fun v hv => add_nonneg (mul_nonneg hc (hf v hv))
      (mul_nonneg (sub_nonneg.mpr hc') (hg v hv))

#print axioms remove
#print axioms restore
#print axioms localLoss
#print axioms nonnegative
#print axioms freeGuard
#print axioms projectedFace
end TracePayments
