import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exponents after union and majority bounds. Also check the
two padded dimension guesses used to transfer the circuit. -/
namespace CoveredPrice

theorem trials (R u : ℕ) (large : 8 ≤ R) (budget : 20*u ≤ R^2) :
    2*R^2 + 2*(4*R+1) ≤ (4*R+1)*R ∧
    2*(2*u + R) ≤ R^2 ∧ 4*R + 6 ≤ 2^R := by
  have sq : 8*R ≤ R^2 := by nlinarith
  refine ⟨by nlinarith, by omega, ?_⟩
  clear budget sq
  induction R, large using Nat.le_induction with
  | base => decide
  | succ i hi ih =>
    rw [pow_succ]
    omega

/-- The count takes base-2 logs, then multiplies by 4 to clear
the two factors of one half from the failure and the majority. -/
theorem all_masks (M N R : ℕ) (hp : 0 < M) (large : 8 ≤ R)
    (count : 16*M ≤ N * R^2) :
    4*N + 4*(2*M) < N * R^2 := by
  have sq : 64 ≤ R^2 := by nlinarith
  have := Nat.mul_le_mul_left N sq
  omega

theorem routed_price (g R : ℕ) :
    let b := 7*g + R
    let e := b + R
    let q := g + b + e + R
    e + 2*q = 37*g + 10*R := by
  dsimp
  omega

/-- z can be negative even when the actual nullity is nonnegative. -/
theorem positive_guess (z a ρ d q g : ℤ)
    (hg : 0 < g) (hρ : 0 ≤ ρ ∧ ρ < g) (hd : d = z + ρ) (h : 0 ≤ d)
    (hq : q ≤ max 0 z ∧ max 0 z < q + g) (nonneg : 0 ≤ q) :
    a + z ≤ a + q + 2*g - g ∧ q ≤ d ∧ d < q + 2*g ∧
    (max 0 (q-g) = 0 ∨ max 0 (q-g) + g ≤ d) ∧ d - max 0 (q-g) < 3*g := by
  omega

theorem negative_guess (z a ρ d q g : ℤ)
    (hρ : 0 ≤ ρ ∧ ρ < g) (hd : d = z + ρ)
    (pass_possible : a + z < a + q + 2*g + g) :
    d < q + 4*g ∧ d - max 0 (q-g) < 5*g := by
  omega

#print axioms trials
#print axioms all_masks
#print axioms routed_price
#print axioms positive_guess
#print axioms negative_guess
end CoveredPrice
