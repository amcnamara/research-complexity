import Std

namespace EndRegions

/-- Six times the order loss d/(d+1) is at most d+2 for d positive. -/
theorem charge (d : Nat) : 6*d ≤ (d+1)*(d+2) := by
  match d with
  | 0 => decide
  | 1 => decide
  | k+2 =>
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    omega

/-- If 3*expected loss ≤ x+m < 3*t, at least 1/(3*t)
    of the orders must have loss below t. -/
theorem goodCount (n w t loss x m : Nat) (slack : x+m+1 ≤ 3*t)
    (tooLarge : (n-w)*t ≤ loss) (averaged : 3*loss ≤ n*(x+m)) :
    n ≤ 3*(w*t) := by
  have fill : n*t ≤ (n-w)*t+w*t := by
    rw [← Nat.add_mul]
    exact Nat.mul_le_mul_right _ (by omega)
  have h := Nat.mul_le_mul_left n slack
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm n 3 t] at h
  omega

theorem fewExceptional (x m t p excess high bad : Nat)
    (dense : 3*t ≤ x+m) (cap : m ≤ t+p) (degrees : 2*m = x+excess)
    (highDeg : high ≤ excess) (near : bad ≤ high+(high+excess)) :
    bad ≤ 9*p := by omega

theorem denseCore (core total others bot h threshold : Nat)
    (word : total = core + others) (lower : bot ≤ total)
    (mask : others + threshold ≤ bot+h) :
    threshold ≤ core+h := by omega

theorem sparseCore (core total others top h threshold : Nat)
    (word : total = core + others) (upper : total ≤ top)
    (mask : top ≤ others + h + threshold) :
    core ≤ threshold+h := by omega

def code (x y : Bool) (c m : Nat) : Nat :=
  if x then (if y then m else min m c) else 0

theorem codeCut (x y : Bool) (c m t : Nat) (pos : 0 < t) (le : t ≤ m) :
    (t ≤ code x y c m ↔ x = true ∧ (y = true ∨ t ≤ c)) := by
  cases x <;> cases y <;> simp [code] <;> omega

theorem activate (u v m : Nat) (h : v ≤ m) :
    min u (code false true v m) = 0 ∧
    max (min m u) (code true true v m) = m ∧
    code true false v m = v := by simp [code]; omega

#print axioms charge
#print axioms goodCount
#print axioms fewExceptional
#print axioms denseCore
#print axioms sparseCore
#print axioms codeCut
#print axioms activate
end EndRegions
