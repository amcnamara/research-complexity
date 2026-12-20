import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace UniformCheck
open Finset

/-- Whole affinity over disjoint canonical copies using just their two
mass budgets and a uniform per-copy bound. -/
theorem disjoint {ι : Type*} (s : Finset ι) (p q a : ι → ℝ)
    (b : ℝ) (hb : 0 ≤ b) (hp : ∀ i ∈ s, 0 ≤ p i)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hs : ∑ i ∈ s, p i ≤ 1) (ht : ∑ i ∈ s, q i ≤ 1)
    (h : ∀ i ∈ s, a i ≤ b * (Real.sqrt (p i) * Real.sqrt (q i))) :
    ∑ i ∈ s, a i ≤ b := by
  have hh := sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (p i))
    (fun i => Real.sqrt (q i))
  have pp : ∑ i ∈ s, Real.sqrt (p i) ^ 2 = ∑ i ∈ s, p i :=
    sum_congr rfl fun i hi => Real.sq_sqrt (hp i hi)
  have qq : ∑ i ∈ s, Real.sqrt (q i) ^ 2 = ∑ i ∈ s, q i :=
    sum_congr rfl fun i hi => Real.sq_sqrt (hq i hi)
  rw [pp, qq] at hh
  have hu : (∑ i ∈ s, p i) * (∑ i ∈ s, q i) ≤ 1 :=
    (mul_le_of_le_one_right (sum_nonneg hp) ht).trans hs
  have hx : ∑ i ∈ s, Real.sqrt (p i) * Real.sqrt (q i) ≤ 1 := by
    nlinarith
  exact (sum_le_sum h).trans (by rw [← mul_sum]; exact mul_le_of_le_one_right hb hx)

/-- If decoding recovers the letter and each local relabeling is a
bijection, no two labels or canonical words share an observed string. -/
theorem classes {X Y : Type*} (f : X → Y ≃ Y) (decode : Y → X)
    (x x' : X) (y y' : Y) (h : decode (f x y) = x)
    (h' : decode (f x' y') = x') (eq : f x y = f x' y') : x = x' ∧ y = y' := by
  have e : x = x' := h.symm.trans ((congrArg decode eq).trans h')
  subst x'
  exact ⟨rfl, (f x).injective eq⟩

#print axioms disjoint
#print axioms classes
end UniformCheck
