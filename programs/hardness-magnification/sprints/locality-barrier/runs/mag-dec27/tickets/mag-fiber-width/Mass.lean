import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace MinorityMass

/-- The first-hit side costs at most one copy. All the mismatches on
the other side are charged by the single-hit inequality. -/
theorem branchCost {miss hits cap : ℝ}
    (hmiss : 0 ≤ miss) (hc : hits * miss ≤ cap) :
    1 - miss + hits * miss ≤ 1 + cap := by
  linarith

/-- A present majority uses the residual inequality only on passing
cells. When the majority is absent every accepted point survives. -/
theorem retain {first pass err children : ℝ}
    (hf : 0 ≤ first) (hp : 0 ≤ pass) (he : 0 ≤ err)
    (cases : first + pass / 8 ≤ children ∨ first + pass - err ≤ children) :
    (first + pass) / 8 - err ≤ children := by
  rcases cases with h | h <;> linarith

/-- Induct backward from the last stage. Slack of two in the coefficient
pays the additive loss in each preceding stage. -/
theorem propagate {D E : ℕ → ℝ} {L : ℝ} (n : ℕ)
    (hl : 1 ≤ L) (he : ∀ i, 0 ≤ E i)
    (stepD : ∀ i < n, D i / 8 - E i ≤ D (i+1))
    (stepE : ∀ i < n, E (i+1) ≤ L * E i)
    (last : D n ≤ 8 * L * E n) :
    D 0 ≤ (10 * 8^n * L^(n+1) - 2) * E 0 := by
  induction n generalizing D E with
  | zero =>
    norm_num
    nlinarith [mul_le_mul_of_nonneg_right hl (he 0)]
  | succ n ih =>
    have bound := ih (D := fun i => D (i+1)) (E := fun i => E (i+1))
      (fun i => he (i+1)) (fun i h => stepD (i+1) (Nat.succ_lt_succ h))
      (fun i h => stepE (i+1) (Nat.succ_lt_succ h)) last
    change D 1 ≤ (10 * 8^n * L^(n+1) - 2) * E 1 at bound
    have ht := stepD 0 (Nat.succ_pos n)
    have hu := stepE 0 (Nat.succ_pos n)
    have pos : 0 ≤ 10 * (8:ℝ)^n * L^(n+1) - 2 := by
      have h0 : 1 ≤ (8:ℝ)^n := one_le_pow₀ (by norm_num)
      have h1 : 1 ≤ L^(n+1) := one_le_pow₀ hl
      nlinarith [one_le_mul_of_one_le_of_one_le h0 h1]
    have lift := bound.trans (mul_le_mul_of_nonneg_left hu pos)
    rw [pow_succ (8:ℝ) n, pow_succ L (n+1)]
    linarith [he 0, mul_le_mul_of_nonneg_right hl (he 0)]

/-- Normalization by the prior mass of distinct lists. -/
theorem normalize {p a C : ℝ} (hp : 0 < p) (ha : 0 ≤ a)
    (h : p ≤ (C-2) * (p*a)) : 1 ≤ C*a := by
  apply le_of_mul_le_mul_left _ hp
  linarith [mul_nonneg hp.le ha]

#print axioms branchCost
#print axioms retain
#print axioms propagate
#print axioms normalize
end MinorityMass
