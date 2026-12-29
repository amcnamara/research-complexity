import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Tags 0,...,2*k are active, the odd tags reversed. Tag zero
keeps the distinguished source. Only the zero vertices are joined. -/

namespace BoxCopies

def partner (j : ℕ) := if j%2 = 1 then j+1 else j-1

theorem joins (k j : ℕ) (low : 1 ≤ j) (high : j ≤ 2*k) :
    1 ≤ partner j ∧ partner j ≤ 2*k ∧
    partner j % 2 ≠ j % 2 ∧ partner (partner j) = j := by
  unfold partner
  split_ifs <;> omega

/-- The p sinks and n nonzero sources are counted in each forward
copy, with the two roles exchanged for a reversed copy. -/
theorem population (p n k : ℕ) (surplus : p = n+1) (pk : 1 ≤ k) :
    let sinks := (k+1)*p + k*n
    let sources := (k+1)*n + k*p
    sinks = sources + 1 ∧ 0 < sources ∧
    sinks + sources = (2*k+1)*(p+n) := by
  dsimp
  rw [surplus]
  refine ⟨by ring, ?_, by ring⟩
  nlinarith

/-- Right charge after copying, including at the two nearest thresholds. -/
theorem right (d k : ℤ) (positive : 1 ≤ k) :
    let r := (k+1)*d-k*(1-d)
    r = (2*k+1)*d-k ∧ r ≠ 0 ∧ 1-r ≠ 0 ∧ (0 < r ↔ 0 < d) := by
  dsimp
  constructor
  · ring
  by_cases h : 0 < d
  · have h₁ : 1 ≤ d := by omega
    have h₂ := mul_nonneg (show 0 ≤ k by omega) (show 0 ≤ d-1 by omega)
    have g : 2 ≤ (k+1)*d-k*(1-d) := by nlinarith
    omega
  · have h₁ : d ≤ 0 := by omega
    have h₂ := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ k by omega) h₁
    have g : (k+1)*d-k*(1-d) ≤ -1 := by nlinarith
    omega

/-- After J copies of every live answer and a neutral pair, the
absolute difference is J*E, the total J*E+2. -/
theorem target (J E a b : ℕ) (live : 1 ≤ E) (gap : a < b)
    (budget : 2*a ≤ (b-a)*J) : a*(J*E+2) ≤ b*(J*E) := by
  have h := Nat.mul_le_mul_left ((b-a)*J) live
  have e : b = a+(b-a) := by omega
  calc
    _ = a*(J*E)+2*a := by ring
    _ ≤ a*(J*E)+(b-a)*J*E := by omega
    _ = (a+(b-a))*(J*E) := by ring
    _ = _ := by rw [← e]

/-- A charged box in the first two tags on the right is close to
the fixed pair regardless of the total number of copies. -/
theorem reach (V v lane : ℕ) (lt : v < 2*V) (side : lane ≤ 1) :
    2*v+lane < 4*V := by omega

#print axioms joins
#print axioms population
#print axioms right
#print axioms target
#print axioms reach
end BoxCopies
