import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Module.LinearMap.Basic

namespace EquivalentCheck
variable {V I : Type*} [AddCommGroup V] [Module ℝ V]

/-- The columns of a single reserved family are composed using A.
    The coefficient bound must hold simultaneously on every row. -/
def represents (A : (I → ℝ) →ₗ[ℝ] V) (c : ℝ) (v : V) : Prop :=
  ∃ x, A x = v ∧ ∀ i, |x i| ≤ c

theorem halfStep (A : (I → ℝ) →ₗ[ℝ] V) (x y z : V)
    (hx : represents A 1 x) (hy : represents A 1 y) (hz : represents A 2 z) :
    represents A 2 ((1/2:ℝ) • (x - y + z)) ∧
    represents A 2 ((1/2:ℝ) • (x + y - z)) := by
  obtain ⟨u, rfl, hu⟩ := hx
  obtain ⟨v, rfl, hv⟩ := hy
  obtain ⟨w, rfl, hw⟩ := hz
  constructor
  · refine ⟨(1/2:ℝ) • (u - v + w), by simp, fun i => ?_⟩
    simp only [Pi.smul_apply, Pi.add_apply, Pi.sub_apply, smul_eq_mul, abs_le]
    constructor <;> linarith [abs_le.mp (hu i), abs_le.mp (hv i), abs_le.mp (hw i)]
  · refine ⟨(1/2:ℝ) • (u + v - w), by simp, fun i => ?_⟩
    simp only [Pi.smul_apply, Pi.add_apply, Pi.sub_apply, smul_eq_mul, abs_le]
    constructor <;> linarith [abs_le.mp (hu i), abs_le.mp (hv i), abs_le.mp (hw i)]

/-- Local levels are numbered starting at the lowest payload bit.
    Either sign of every single-bit error has a bounded expansion. -/
theorem digitBounds (A : (I → ℝ) →ₗ[ℝ] V) (p q : ℕ → V) (t : ℕ)
    (e : ∀ h, h < t → represents A 1 (p h + q h))
    (d : ∀ h, h < t → represents A 1 (p (h+1) + q h - p h))
    (h : ℕ) (ht : h ≤ t) :
    represents A 2 (p h - ((1/2:ℝ)^(t-h)) • p t) ∧
    (h < t → represents A 2 (q h + ((1/2:ℝ)^(t-h)) • p t)) := by
  induction ht using Nat.decreasingInduction with
  | self =>
    constructor
    · refine ⟨0, by simp, ?_⟩
      intro i
      simp
    · simp
  | of_succ h ht ih =>
    have step := halfStep A _ _ _ (e h ht) (d h ht) ih.1
    rw [show t-h = t-(h+1)+1 by omega, pow_succ]
    constructor
    · convert step.1 using 1
      module
    · intro _
      convert step.2 using 1
      module

#print axioms halfStep
#print axioms digitBounds
end EquivalentCheck
