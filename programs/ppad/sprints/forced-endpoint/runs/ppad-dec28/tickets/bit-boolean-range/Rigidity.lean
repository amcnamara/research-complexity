import Mathlib.Algebra.Ring.Basic
import Mathlib.Data.Real.Basic

/-! A filtered function space with central-layer division and no
low-degree function supported on just that layer. The argument reuses
the original Boolean function at every step, keeping the degree cost
additive. The two elementary cube facts are proved separately in prose. -/

namespace EndpointRange

variable {X : Type} (low : ℕ → (X → ℝ) → Prop) (L : X → ℝ)
variable (d : ℕ)
variable (divide : ∀ {j : ℕ} {g : X → ℝ}, j < d → low (j+1) g →
    (∀ x, L x = 0 → g x = 0) →
    ∃ h, low j h ∧ ∀ x, g x = L x * h x)
variable (constant : ∀ {g : X → ℝ}, low 0 g →
    (∀ x, L x = 0 → g x = 0) → ∀ x, g x = 0)
variable (supported : ∀ {h : X → ℝ}, low (d+d) h →
    (∀ x, L x ≠ 0 → h x = 0) → ∀ x, h x = 0)
variable (product : ∀ {j : ℕ} {h f : X → ℝ}, j ≤ d → low j h → low d f →
    low (d+d) (fun x => h x * (1 - f x)))

include divide constant supported product in
theorem rigid (f : X → ℝ) (hf : low d f)
    (bit : ∀ x, f x = 0 ∨ f x = 1)
    (vanish : ∀ x, L x = 0 → f x = 0) : ∀ x, f x = 0 := by
  have aux : ∀ j, j ≤ d → ∀ g, low j g →
      (∀ x, f x = 0 → g x = 0) → ∀ x, g x = 0 := by
    intro j
    induction j with
    | zero =>
      intro _ g hg hgf
      exact constant hg (fun x hx => hgf x (vanish x hx))
    | succ j ih =>
      intro hj g hg hgf
      have hle : j ≤ d := Nat.le_of_succ_le hj
      obtain ⟨h, hh, eq⟩ := divide hj hg (fun x hx => hgf x (vanish x hx))
      have supp := supported (product hle hh hf) (by
        intro x hx
        rcases bit x with h0 | h1
        · have hzero := eq x
          rw [hgf x h0] at hzero
          have hz := (mul_eq_zero.mp hzero.symm).resolve_left hx
          simp [hz]
        · simp [h1])
      have hvan : ∀ x, f x = 0 → h x = 0 := by
        intro x hx
        simpa [hx] using supp x
      intro x
      rw [eq x, ih hle h hh hvan x, mul_zero]
  exact aux d (Nat.le_refl d) f hf (fun _ h => h)

#print axioms rigid
end EndpointRange
