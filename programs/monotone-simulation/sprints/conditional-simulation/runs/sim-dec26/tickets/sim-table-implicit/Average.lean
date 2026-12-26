import Std.Tactic

/- A list includes one exposure word per pairing, with multiplicities.
   A true bit means a crossing. Pay one for a crossing and two otherwise.
   The final bound divides by the number of words and by 2^d. -/
namespace Exposure

abbrev Outcomes := List (List Bool)

def tails (b : Bool) : Outcomes → Outcomes
  | [] => []
  | [] :: xs => tails b xs
  | (a :: as) :: xs => if a = b then as :: tails b xs else tails b xs

def pay : Nat → List Bool → Nat
  | 0, _ => 1
  | _+1, [] => 0
  | d+1, b :: bs => pay d bs * (if b then 1 else 2)

def mass (d : Nat) (xs : Outcomes) := (xs.map (pay d)).sum

def frequent : Nat → Outcomes → Prop
  | 0, _ => True
  | d+1, xs =>
    (tails true xs).length + (tails false xs).length = xs.length ∧
    xs.length ≤ 6 * (tails true xs).length ∧
    frequent d (tails true xs) ∧ frequent d (tails false xs)

theorem splitMass (xs : Outcomes) (d : Nat) :
    mass (d+1) xs = mass d (tails true xs) + 2 * mass d (tails false xs) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases x with
    | nil => simpa [mass, tails, pay] using ih
    | cons b bs =>
      cases b <;> simp [mass, tails, pay] at ih ⊢ <;> omega

theorem average (xs : Outcomes) (d : Nat) (h : frequent d xs) :
    6^d * mass d xs ≤ 11^d * xs.length := by
  induction d generalizing xs with
  | zero =>
    simp only [Nat.pow_zero, Nat.one_mul]
    clear h
    induction xs with
    | nil => exact Nat.le_refl _
    | cons _ _ ih => simp [mass, pay] at ih ⊢; omega
  | succ d ih =>
    obtain ⟨all, many, yes, no⟩ := h
    have small := ih _ yes
    have large := ih _ no
    have step : 6 * (mass d (tails true xs) + 2 * mass d (tails false xs)) * 6^d ≤
        6 * (11^d * (tails true xs).length + 2 * (11^d * (tails false xs).length)) := by
      rw [Nat.mul_comm _ (6^d), Nat.mul_left_comm (6^d), Nat.mul_add,
          Nat.mul_left_comm (6^d) 2]
      omega
    have budget : 6 * ((tails true xs).length + 2 * (tails false xs).length)
        ≤ 11 * xs.length := by omega
    have scaled := Nat.mul_le_mul_left (11^d) budget
    rw [Nat.mul_left_comm (11^d), Nat.mul_add, Nat.mul_left_comm (11^d) 2,
        ← Nat.mul_assoc (11^d) 11] at scaled
    rw [Nat.pow_succ, Nat.pow_succ, splitMass, Nat.mul_comm (6^d) 6, Nat.mul_assoc,
        Nat.mul_comm (6^d), ← Nat.mul_assoc 6]
    exact Nat.le_trans step scaled

#print axioms average
end Exposure
