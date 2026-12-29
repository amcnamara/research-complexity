import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Integer budget and vote estimates for the unsupplied grid. -/
namespace GridBudget
open Finset

def bare (header i g w : ℕ) := header+i+2+g*(5+2*w)+2*w

theorem price (k L c g w : ℕ) :
    let ρ := k*L+2+c
    let H := 2*ρ+21
    let i := 2*ρ+15
    bare H i g w = 4*k*L + 46 + 4*c + g*(5+2*w) + 2*w ∧
    bare H i g w + (i+1) = H + 2*i + 3 + g*(5+2*w) + 2*w := by
  dsimp [bare]
  constructor <;> ring

/-- a is floor(log W), B the paid step, u the overhead. -/
theorem fallback (N a g w D j k B u : ℕ)
    (rate : 4*k = 6*j)
    (cost : 4*a + g*(5+2*w) ≤ N)
    (step : N ≤ D + 6*j*(B+u+1))
    (fail : k*B ≤ a+3) :
    g*(5+2*w) ≤ D + 6*j*(u+1) + 12 := by
  have eq : 6*j*B = 4*(k*B) := by rw [← rate, mul_assoc]
  nlinarith only [cost,step,fail,eq]

/-- band i counts both colours at level i. -/
def votes (base : ℕ) (band : ℕ → ℕ) (n : ℕ) :=
  base + ∑ i ∈ range n, band (i+1)

theorem below (base H B : ℕ) (band : ℕ → ℕ)
    (init : base ≤ H) (big : 8 ≤ H) (two : 2 ≤ B)
    (cost : ∀ i, band (i+1) ≤ 4 * B^(i+1)) (n : ℕ) :
    votes base band n ≤ H*B^n := by
  induction n with
  | zero => simpa [votes] using init
  | succ n ih =>
    have h1 := Nat.mul_le_mul_left (H*B^n) two
    have h2 := Nat.mul_le_mul_right (B^n*B) big
    have last := cost n
    rw [pow_succ] at last
    unfold votes at ih ⊢
    rw [sum_range_succ, pow_succ]
    nlinarith only [h1,h2,ih,last]

/-- One accepted word at level n+1 contributes at least this many votes. -/
theorem copies (n L ν : ℕ) (space : 2*ν ≤ L) :
    2 * 2^((n+1)*L-ν) = 2 * 2^(L-2*ν) * (2^ν * (2^L)^n : ℕ) := by
  have ex : (n+1)*L-ν = L-2*ν + (ν + L*n) := by rw [add_mul, one_mul, mul_comm n L]; omega
  rw [ex, pow_add, pow_add, pow_mul]
  ring

/-- All earlier votes may be wrong. A gap above one ensures both
halves have nonzero charge when their two charges total one. -/
theorem dilute (lo hi e Q H B n : ℕ)
    (pref : lo ≤ H*B^n) (base : 1 ≤ lo) (wrong : e ≤ lo)
    (large : 2 ≤ Q) (last : 2*Q*(H*B^n) ≤ hi) :
    2*Q*e ≤ lo+hi ∧ lo+1 < hi := by
  have h1 := Nat.mul_le_mul_left (2*Q) (le_trans wrong pref)
  have h2 := Nat.mul_le_mul_left (2*Q) pref
  have h3 := Nat.mul_le_mul_right lo large
  constructor <;> nlinarith only [h1,h2,h3,last,base]

#print axioms price
#print axioms fallback
#print axioms below
#print axioms copies
#print axioms dilute
end GridBudget
