import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NoisyLearning

/-- F k t records the weighted sum on the right of (8) for row k. -/
theorem triangular (N : ℕ) (D H : ℝ) (hd : 0 ≤ D)
    (hH : 4 ≤ H) (eq : H = 4*D*N)
    (R F : ℕ → ℕ → ℝ)
    (base : ∀ t, R 0 t ≤ 1) (start : ∀ k, R (k+1) 0 = 0)
    (nil : ∀ t, F 0 t = 0)
    (weight : ∀ k t, F (k+1) t = 2*R k t + 2*F k t)
    (step : ∀ k t, R (k+1) (t+1) ≤ R (k+1) t + D * F (k+1) t)
    (k t : ℕ) (ht : t ≤ N) : R k t ≤ H^k := by
  have hp : 0 ≤ H := by linarith
  have main : ∀ j l : ℕ, l ≤ N → R j l ≤ H^j ∧ 2*F j l ≤ 2*H^j := by
    intro j
    induction j with
    | zero =>
      intro l _
      rw [nil, pow_zero]
      exact ⟨base l, by norm_num⟩
    | succ j ih =>
      have aux : ∀ l, l ≤ N → F (j+1) l ≤ 4*H^j := by
        intro l hl
        rw [weight]
        linarith only [(ih l hl).1, (ih l hl).2]
      have acc : ∀ l : ℕ, l ≤ N → R (j+1) l ≤ (l:ℝ)*D*(4*H^j) := by
        intro l
        induction l with
        | zero => intro _; rw [start]; simp
        | succ l prev =>
          intro hl
          have hl' := Nat.le_of_succ_le hl
          rw [Nat.cast_succ]
          linarith only [step j l, prev hl', mul_le_mul_of_nonneg_left (aux l hl') hd]
      intro l hl
      have hpow := pow_nonneg hp j
      have hcoef := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hl : (l:ℝ) ≤ N) hd)
        (show 0 ≤ 4*H^j by linarith)
      rw [pow_succ]
      constructor
      · linarith only [acc l hl, hcoef, congrArg (fun x : ℝ => H^j*x) eq]
      · linarith only [aux l hl, mul_le_mul_of_nonneg_left hH hpow]
  exact (main k t ht).1

/-- Greedy expansion cost for the next pivot. U bounds the old
    maximum, V the geometric sum of the previous costs. -/
theorem pivot (U V : ℝ) (hu : 0 ≤ U) (hv : 3*V ≤ 10*U) :
    U+V ≤ 5*U ∧ 3*(2*(5*U)+2*V) ≤ 10*(5*U) := by
  constructor <;> linarith

/-- The true norm cost of the propagated residual has coefficient
    one. A nearest point doubles only the lower-level distances. -/
theorem nearest (a b c : ℝ) (best : a ≤ b) (triangle : c ≤ a+b) :
    c ≤ 2*b := by linarith

/-- The derivative integral gives (11) after positive factors have
    been removed. -/
theorem integrand (n x : ℝ) (h : n*x ≤ 1/2)
    (v : ℝ) (hb : 1-n*x ≤ v) : 1/2 ≤ v := by linarith

#print axioms triangular
#print axioms pivot
#print axioms nearest
#print axioms integrand
end NoisyLearning
