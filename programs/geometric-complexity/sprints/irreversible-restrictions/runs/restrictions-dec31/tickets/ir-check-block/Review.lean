import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlockReview

variable {I J K : Type*}

/-- On a patch, the nonlinear part factors through the remaining raw gap map.
The same increment in its kernel must give identical output increments at two
prices. If a node swaps winners there with a nonzero coefficient, its two
leaves have equal increments. All linear bypasses are allowed. -/
theorem isolate (B : (I → ℝ) →ₗ[ℝ] (J → ℝ)) (read : (I → ℝ) → ℝ)
    (side : (I → ℝ) →ₗ[ℝ] ℝ) (aux : (J → ℝ) → ℝ) (patch : Set (I → ℝ))
    (factor : ∀ w ∈ patch, read w = side w + aux (B w))
    (a b z : I → ℝ) (hz : B z = 0) (i j : I) (t c r : ℝ)
    (ht : t ≠ 0) (hc : c ≠ 0)
    (ha : a ∈ patch) (hb : b ∈ patch)
    (ha' : a + t • z ∈ patch) (hb' : b + t • z ∈ patch)
    (winnerA : read (a + t • z) - read a = r + c*t*z i)
    (winnerB : read (b + t • z) - read b = r + c*t*z j) :
    z i = z j := by
  have same : read (a + t • z) - read a = read (b + t • z) - read b := by
    rw [factor _ ha', factor _ ha, factor _ hb', factor _ hb]
    simp only [map_add, map_smul, hz, smul_zero, add_zero]
    ring
  rw [winnerA, winnerB] at same
  exact mul_left_cancel₀ (mul_ne_zero hc ht) (add_left_cancel same)

/-- One extra reading per component of leaves suffices to make the raw gap
map injective. The components include untouched singletons. -/
theorem charge [Fintype I] [Fintype J] [Fintype K]
    (B : (I → ℝ) →ₗ[ℝ] (J → ℝ)) (repr : K → I)
    (equal : ∀ z, B z = 0 → ∀ i, ∃ k, z i = z (repr k))
    (nodes : ℕ) (forest : Fintype.card I = 2*nodes + Fintype.card K) :
    2*nodes ≤ Fintype.card J := by
  let read := B.prod (LinearMap.funLeft ℝ ℝ repr)
  have inj : Function.Injective read := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro z hz
    have bz : B z = 0 := congrArg Prod.fst hz
    have rz : (fun k => z (repr k)) = (0 : K → ℝ) := congrArg Prod.snd hz
    funext i
    obtain ⟨k, h⟩ := equal z bz i
    exact h.trans (congrFun rz k)
  have h := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_prod, Module.finrank_pi, Module.finrank_pi, Module.finrank_pi,
      forest] at h
  exact Nat.le_of_add_le_add_right h

/-- If the old space meets the outside bound with equality, k additional
independent proposals cost at least k outside dimensions and 2k comparisons.
An implementation using two per proposal is sharp in both counts. -/
theorem joint (d e di de k paid : ℕ) (saturated : d = e)
    (extend : d + di ≤ e + de) (new : k ≤ di) (cost : di + de ≤ paid) :
    k ≤ de ∧ 2*k ≤ paid ∧ (paid ≤ 2*k → di = k ∧ de = k ∧ paid = 2*k) := by
  omega

/-- At the raw input the compensating pair replaces the old extra penalty.
The high-bit count is zero in both designated completions. -/
theorem rawPenalty (x z high : ℝ) (hx : x = 0 ∨ x = 1)
    (hz : 0 ≤ z) (hh : 0 ≤ high) :
    -high - z + x*z ≤ 0 ∧
    (high = 0 → (z = 0 ∨ z = x) → -high - z + x*z = 0) := by
  rcases hx with rfl | rfl
  · simp only [zero_mul, add_zero]
    constructor
    · linarith
    · rintro rfl (rfl | rfl) <;> ring
  · simp only [one_mul]
    constructor
    · linarith
    · intro h _
      linarith

#print axioms isolate
#print axioms charge
#print axioms joint
#print axioms rawPenalty

end BlockReview
