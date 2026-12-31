import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Local algebra of the contact construction. No boundedness of lifted fibers is used. -/
namespace RegisterContact
open Finset

/-- The two permitted directions on a single flow edge force equality. -/
theorem isolate (D α σ : ℝ) (hs : σ = -1 ∨ σ = 1)
    (hp : 0 ≤ σ*D-α) (hn : 0 ≤ -(σ*D-α)) : D = σ*α := by
  rcases hs with rfl|rfl <;> linarith

/-- Mixed products use only a current mask bit and a reference bit. -/
theorem pair_cost (x y p q c : ℝ) :
    y*((x-p)*c) + p*((y-q)*c) = (x*y-p*q)*c := by ring

/-- Scalar flow conservation suffices when all available row and column
prices agree on their active coordinates. -/
theorem flow_zero {I G : Type*} (J : Finset I) (K : Finset G)
    (v x : I → ℝ) (u y : G → ℝ) (a : ℝ)
    (hv : ∀ i ∈ J, v i = 0 ∨ x i = a)
    (hu : ∀ g ∈ K, u g = 0 ∨ y g = a)
    (hbalance : ∑ i ∈ J, v i = ∑ g ∈ K, u g) :
    (∑ i ∈ J, v i * x i) - (∑ g ∈ K, u g * y g) = 0 := by
  have left : (∑ i ∈ J, v i * x i) = (∑ i ∈ J, v i) * a := by
    rw [sum_mul]
    refine sum_congr rfl (fun i hi => ?_)
    rcases hv i hi with h|h <;> simp [h]
  have right : (∑ g ∈ K, u g * y g) = (∑ g ∈ K, u g) * a := by
    rw [sum_mul]
    refine sum_congr rfl (fun g hg => ?_)
    rcases hu g hg with h|h <;> simp [h]
  rw [left, right, hbalance, sub_self]

/-- Interpolating a strict preimage towards a prescribed output.
The third point is beyond the prescribed output. -/
theorem interpolate (x p β : ℝ) (hb : 0 < β) :
    β/(1+β)*p + 1/(1+β)*(x+β*(x-p)) = x := by
  have h : 1+β ≠ 0 := by linarith
  field_simp
  ring

theorem remains_strict (a b β : ℝ) (ha : 0 < a) (hb : 0 ≤ b) (ht : 0 < β) :
    0 < β/(1+β)*a + 1/(1+β)*b := by
  have h : 0 < 1+β := by linarith
  exact add_pos_of_pos_of_nonneg (mul_pos (div_pos ht h) ha)
    (mul_nonneg (div_pos one_pos h).le hb)

variable {I : Type*}

/-- A single optimizer with strict slack on a block excludes that block from
every optimal dual. No condition is needed on other preimages. -/
theorem exclude (J : Finset I) (m z : I → ℝ)
    (hm : ∀ i ∈ J, 0 ≤ m i) (hz : ∀ i ∈ J, 0 ≤ z i)
    (hgap : ∑ i ∈ J, m i * z i = 0) (k : I) (hk : k ∈ J)
    (hstrict : 0 < z k) : m k = 0 := by
  have h : m k * z k ≤ ∑ i ∈ J, m i * z i :=
    single_le_sum (f := fun i => m i * z i)
        (fun i hi => mul_nonneg (hm i hi) (hz i hi)) hk
  rw [hgap] at h
  exact le_antisymm (le_of_mul_le_mul_right (by simpa using h : m k * z k ≤ 0 * z k)
    hstrict) (hm k hk)

/-- A support equation at an incident facet enforces it even if the other
lift has been enlarged outward there. -/
theorem impose (J : Finset I) (m z : I → ℝ) (value minimum : ℝ)
    (hm : ∀ i ∈ J, 0 ≤ m i) (hz : ∀ i ∈ J, 0 ≤ z i)
    (hgap : value - minimum = ∑ i ∈ J, m i * z i) : minimum ≤ value := by
  apply sub_nonneg.mp
  rw [hgap]
  exact sum_nonneg (fun i hi => mul_nonneg (hm i hi) (hz i hi))

#print axioms isolate
#print axioms pair_cost
#print axioms flow_zero
#print axioms interpolate
#print axioms remains_strict
#print axioms exclude
#print axioms impose
end RegisterContact
