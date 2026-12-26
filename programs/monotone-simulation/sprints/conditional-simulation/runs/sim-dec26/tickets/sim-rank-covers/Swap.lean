import Std

/-! The two alternatives after a swap, a stable state and the congestion bound. -/
namespace CoverSwap

variable {X T : Type}

theorem stable (r cost : X → Nat) (step : X → X → Prop) (K : Nat)
    (bound : ∀ x, r x < K) (charge : ∀ x z, step x z → cost z ≤ cost x + 2)
    (x : X) :
    ∃ y, cost y + 2 * r x ≤ cost x + 2 * (K - 1) ∧
      ∀ z, step y z → r z ≤ r y := by
  suffices ∀ d, ∀ a, r a + d = K - 1 →
      ∃ y, cost y ≤ cost a + 2 * d ∧ ∀ z, step y z → r z ≤ r y by
    have bx := bound x
    obtain ⟨y, cy, st⟩ := this (K - 1 - r x) x (by omega)
    exact ⟨y, by omega, st⟩
  intro d
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro a ha
    by_cases h : ∃ z, step a z ∧ r a < r z
    · obtain ⟨z, az, lt⟩ := h
      have := bound z
      obtain ⟨y, cy, st⟩ := ih (K - 1 - r z) (by omega) z (by omega)
      have := charge a z az
      exact ⟨y, by omega, st⟩
    · refine ⟨a, by omega, fun z az => ?_⟩
      exact Nat.le_of_not_lt fun lt => h ⟨z, az, lt⟩

theorem alternatives (r w : X → Nat) (F : X → Prop)
    (guard : Nat → T → X → Prop) (label : Nat → T → Nat)
    (no : ∀ a, ¬F a → ∀ t, guard (r a) t a → w a ≤ label (r a) t)
    (x y z : X) (t : T) (ok : label (r x) t ≤ w x)
    (heavier : w x < w y) (neg : ¬ F y) (kept : guard (r x) t y)
    (upper : r y ≤ r z) :
    (r z ≤ r x → r y < r x) ∧ (r x ≤ r y → r x < r z) := by
  have ne : r x ≠ r y := by
    intro eq
    rw [eq] at kept ok
    have := no y neg t kept
    omega
  omega

/-- Assign eligible ordinal k, starting at zero, to fresh ordinal k / 32.
pos is its 1-based position and count the number of fresh edges through it. -/
theorem fits (k pos count outside used : Nat)
    (seen : k < pos) (density : pos ≤ 16 * outside) (unused : 32 * used < pos)
    (left : outside ≤ count + used) : k / 32 < count := by
  omega

/-- Each assignment fiber injects into the 32 possible offsets. -/
theorem capacity (k f : Nat) (slot : k / 32 = f) :
    k % 32 < 32 ∧ k = 32 * f + k % 32 := by
  omega

#print axioms stable
#print axioms alternatives
#print axioms fits
#print axioms capacity
end CoverSwap
