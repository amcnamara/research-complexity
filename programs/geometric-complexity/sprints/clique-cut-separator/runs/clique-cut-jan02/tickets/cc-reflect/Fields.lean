import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Numerical certificates used for duplicate encodings. -/
namespace ReflectFields

/-- A unit input discrepancy, or one unit of incoming state discrepancy,
covers both possible output discrepancies with these weights. -/
theorem localStep (w i d c u n : ℕ) (hi : i < w)
    (hu : u ≤ 1) (hn : n ≤ 1) (heq : d = 0 → c = 0 → u = 0 ∧ n = 0) :
    u + (w-i-1)*n ≤ w*d + (w-i)*c ∧ n ≤ d+c := by
  have a : (w-i-1)*n ≤ (w-i-1)*1 := Nat.mul_le_mul_left _ hn
  by_cases hd : d = 0
  · by_cases hc : c = 0
    · obtain ⟨rfl,rfl⟩ := heq hd hc
      simp
    · have b := Nat.mul_le_mul_left (w-i) (show 1 ≤ c by omega)
      omega
  · have b := Nat.mul_le_mul_left w (show 1 ≤ d by omega)
    omega

/-- On a fixed output parity the indicator of any one transition
is affine in the three input bits. -/
theorem indicator (a b c u v w : Bool)
    (ha : (a ^^ b ^^ c) = (u ^^ v ^^ w)) :
    2 * (if a = u ∧ b = v ∧ c = w then 1 else 0 : ℤ) =
      2 - ((if a = u then 0 else 1) + (if b = v then 0 else 1) +
        (if c = w then 0 else 1)) := by
  cases a <;> cases b <;> cases c <;> cases u <;> cases v <;> cases w <;>
    first | contradiction | decide

/-- Compare a high increment with the immediately preceding even digit. -/
theorem oddStep (f g : ℕ → ℝ) (a b : ℕ) (v : ℝ)
    (common : f a + g b = f (a-1) + g (b-1))
    (oddIncr : g b - g (b-1) = v) : f a - f (a-1) = -v := by
  linarith

/-- Equal high increments give a common affine restriction to the odd points. -/
theorem oddLine (f : ℕ → ℝ) (b v : ℝ) (m : ℕ)
    (lo : ∀ i < m, f (2*i+3) - f (2*i+2) = b)
    (hi : ∀ i < m, f (2*i+2) - f (2*i+1) = -v) :
    f (2*m+1) = f 1 + (m:ℝ)*(b-v) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have prev := ih (fun i h => lo i (by omega)) (fun i h => hi i (by omega))
    rw [show 2*(m+1)+1 = 2*m+3 by omega, Nat.cast_succ]
    linarith [lo m (by omega), hi m (by omega)]

#print axioms localStep
#print axioms indicator
#print axioms oddStep
#print axioms oddLine
end ReflectFields
