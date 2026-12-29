import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Fields

-- Inputs w = binary length of m, a = ceiling of log base two of w.
-- Use integer certificates so powers of two need no rounding convention.
structure Format (m w a : ℕ) : Prop where
  large : 16 ≤ w
  lower : 2^w ≤ 2*m
  upper : m < 2^w
  short : w ≤ 2^a
  least : 2^(a-1) < w

private theorem space (a : ℕ) (ha : 6 ≤ a) : 2*a+4 ≤ 2^(a-1) := by
  obtain ⟨k,rfl⟩ := Nat.le.dest ha
  induction k with
  | zero => decide
  | succ k ih =>
    rw [show 6+k.succ-1 = (6+k-1)+1 by omega, Nat.pow_succ]
    omega

variable {m w a : ℕ}

theorem fits (t : Format m w a) :
    let r := w-2*a
    let D := 2^r
    5 ≤ r ∧ r+2*a = w ∧ 32 ≤ D ∧ w*w*D ≤ 2*m ∧ 12*D ≤ m ∧ 8*(r*D) ≤ m := by
  intro r D
  have large := t.large
  have least := t.least
  have le : 2*a+5 ≤ w := by
    by_cases ha : 6 ≤ a
    · have := space a ha
      omega
    · omega
  have r5 : 5 ≤ r := by unfold r; omega
  have rwid : r+2*a = w := by unfold r; omega
  have d32 : 32 ≤ D := Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) r5
  have wd : w*w*D ≤ 2*m := by
    have h := Nat.mul_le_mul_right D (Nat.mul_le_mul t.short t.short)
    rw [← Nat.pow_add, ← Nat.pow_add, show a+a+r = w by omega] at h
    exact Nat.le_trans h t.lower
  have twice : 16*(w*D) ≤ 2*m := by
    rw [← Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_right D (Nat.mul_le_mul_right w large)) wd
  have wd' : 8*(w*D) ≤ m := by omega
  have d12 := Nat.mul_le_mul_right D large
  have rd := Nat.mul_le_mul_right D (show r ≤ w by omega)
  exact ⟨r5, rwid, d32, wd, by omega, by omega⟩

/-- Every choice of the low bits stays in its own interval of legal
one-based names. Distinct block indices give strict order. -/
theorem names (D m j k u v : ℕ) (fit : 12*D ≤ m) (lo : 1 ≤ j)
    (order : j < k) (hi : k ≤ 11) (a : u < D) (b : v < D) :
    1 ≤ j*D+u ∧ j*D+u < k*D+v ∧ k*D+v ≤ m ∧
    (j*D+u)%D = u ∧ (k*D+v)%D = v := by
  have first := Nat.mul_le_mul_right D lo
  have second := Nat.mul_le_mul_right D order
  have third := Nat.mul_le_mul_right D hi
  rw [Nat.succ_mul] at second
  refine ⟨by omega, by omega, by omega, ?_, ?_⟩
  · rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt a]
  · rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt b]

def length (m w : ℕ) := 2*m*(6+2*w)
def perMap (m r : ℕ) := 2*r*(m-30-11*2^r)

/-- The loss measured against all N bits tends to zero as a/w does.
This uses the weaker two-row allowance of the pinned inequality. -/
theorem loss (t : Format m w a) (g : ℕ)
    (paid : 5*perMap m (w-2*a) ≤ g + 4*(w-2*a) + 2) :
    5*length m w ≤ 2*g + m*(92+40*a) := by
  let r := w-2*a
  let D := 2^r
  obtain ⟨r5,rw',d32,_,fits',rd⟩ := fits t
  change 32 ≤ D at d32
  change 12*D ≤ m at fits'
  change 8*(r*D) ≤ m at rd
  change r+2*a = w at rw'
  have rem : m-30-11*D+30+11*D = m := by omega
  have eqn : length m w = 2*perMap m r + 4*m*(3+2*a)+4*r*(30+11*D) := by
    have h := congrArg (fun x => 4*r*x) rem
    change 2*m*(6+2*w) = 2*(2*r*(m-30-11*D)) + _ + _
    rw [← rw']
    dsimp at h
    linarith
  have reserve : 20*r*(30+11*D) ≤ 30*m := by
    have h := Nat.mul_le_mul_left r d32
    nlinarith
  have small : 8*r+4 ≤ 2*m := by
    have h := Nat.mul_le_mul_left r d32
    nlinarith
  change 5*perMap m r ≤ g+4*r+2 at paid
  linarith

#print axioms fits
#print axioms names
#print axioms loss

end Fields
