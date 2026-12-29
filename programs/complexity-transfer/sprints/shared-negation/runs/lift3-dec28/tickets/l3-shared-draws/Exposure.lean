import Mathlib.Tactic

/-! A draw is one whole path test. The next draw and its history-dependent
continuation may share endpoints. Only a row-wise conditional bound is used. -/
namespace SharedDraws
open Finset

variable {X : Type*}

theorem factor (S : Finset X) (p : X → ℝ) (bad : X → Prop)
    [DecidablePred bad] (norm : ∑ x ∈ S, p x = 1)
    {q c : ℝ} (hc : 1 ≤ c)
    (risk : ∑ x ∈ S, p x * (if bad x then 1 else 0) ≤ q) :
    ∑ x ∈ S, p x * (if bad x then c else 1) ≤ 1 + q*(c-1) := by
  have id : ∀ x, p x * (if bad x then c else 1) =
      p x + p x * (if bad x then 1 else 0) * (c-1) := by
    intro x
    split <;> ring
  simp_rw [id]
  rw [sum_add_distrib, norm, ← sum_mul]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_right risk (by linarith))

/-- Uniform conditional bound on the remaining moment after any new draw.
The continuation need not be independent of that draw. -/
theorem step (S : Finset X) (p : X → ℝ) (bad : X → Prop) [DecidablePred bad]
    (tail : X → ℝ) (hp : ∀ x ∈ S, 0 ≤ p x) (norm : ∑ x ∈ S, p x = 1)
    {q c M : ℝ} (hc : 1 ≤ c) (hM : 0 ≤ M)
    (risk : ∑ x ∈ S, p x * (if bad x then 1 else 0) ≤ q)
    (h : ∀ x ∈ S, tail x ≤ M) :
    ∑ x ∈ S, p x * (if bad x then c else 1) * tail x ≤ (1+q*(c-1))*M := by
  apply le_trans _ (mul_le_mul_of_nonneg_right (factor S p bad norm hc risk) hM)
  rw [sum_mul]
  refine sum_le_sum fun x hx => mul_le_mul_of_nonneg_left (h x hx) ?_
  exact mul_nonneg (hp x hx) (by split <;> linarith)

/-- The fresh early and late cuts have room in both directions.
At the left boundary a zero early length costs no failure probability. -/
theorem margins {r ρ t a b g d : ℕ} (lo : ρ ≤ r+g) (hi : r ≤ ρ+d+1)
    (sm : g+d+2 ≤ t) (left : a = 0 ∨ a+32*t ≤ r)
    (right : r+32*t ≤ b) :
    (a = 0 ∨ a+31*t ≤ ρ) ∧ ρ+2+31*t ≤ b := by omega

/-- A joint step appends at most t changed early rows and a second
core of length at most 65t beyond one full child. -/
theorem ambient {r t R b child used : ℕ} (room : r+32*R ≤ b)
    (last : child ≤ r+33*t) (rows : used ≤ child+t+65*t)
    (scale : 4*t ≤ R) : used+7*R ≤ b := by omega

/-- One of three nonzero combinations has enough zero coordinates. -/
theorem zeros {m l a b c : ℕ} (small : 3*l ≤ m) (cover : m ≤ a+b+c) :
    l ≤ a ∨ l ≤ b ∨ l ≤ c := by omega

#print axioms factor
#print axioms step
#print axioms margins
#print axioms ambient
#print axioms zeros
end SharedDraws
