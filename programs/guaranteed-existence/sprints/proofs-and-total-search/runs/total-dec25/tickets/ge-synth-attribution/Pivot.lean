import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic of the cube decomposition. The analytic estimate for the
    sharper nonintegral exponent is in rounding.md. -/
namespace SignedCubes

/-- At one assignment of the other variables both children in a difference
    split are integral whenever the parent takes integer values. -/
theorem difference (u v w : ℚ) (h₀ : ∃ i : ℤ, u + v = i)
    (h₁ : ∃ j : ℤ, u + w = j) :
    (∃ i : ℤ, w - v = i) ∧ (∃ j : ℤ, v - w = j) := by
  obtain ⟨i, hi⟩ := h₀
  obtain ⟨j, hj⟩ := h₁
  constructor
  · refine ⟨j - i, ?_⟩
    rw [Int.cast_sub, ← hi, ← hj]
    ring
  · refine ⟨i - j, ?_⟩
    rw [Int.cast_sub, ← hi, ← hj]
    ring

/-- Number of incoming terms, extra cost of duplicating the smaller part.
    Indices can count repeated terms without a merging step. -/
inductive Budget : ℕ → ℕ → Prop where
  | stop (k : ℕ) : Budget k 0
  | split {a b c l r : ℕ} (ab : a ≤ b) (ac : a ≤ c)
      (left : Budget (a+b) l) (right : Budget (a+c) r) :
      Budget (a+b+c) (a+l+r)

/-- Every potential dominating the sum of the two child potentials in
    this normalization pays the total extra cost on a finite tree. -/
theorem account (p : ℕ → ℕ) (leaf : ∀ k, k ≤ p k)
    (pay : ∀ a b c, a ≤ b → a ≤ c → p (a+b) + p (a+c) ≤ p (a+b+c))
    {k e : ℕ} (h : Budget k e) : k + e ≤ p k := by
  induction h with
  | stop k => simpa using leaf k
  | @split a b c _ _ ab ac _ _ il ir =>
    have hp := pay a b c ab ac
    omega

theorem square {k e : ℕ} (h : Budget k e) : k + e ≤ k^2 := by
  refine account (fun i => i^2) (fun i => ?_) (fun a b c ab ac => ?_) h
  · nlinarith
  · have hbc : a*a ≤ b*c := Nat.mul_le_mul ab ac
    nlinarith

end SignedCubes

#print axioms SignedCubes.difference
#print axioms SignedCubes.account
#print axioms SignedCubes.square
