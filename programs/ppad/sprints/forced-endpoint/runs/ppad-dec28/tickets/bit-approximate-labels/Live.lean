import Std

namespace LiveAddresses

-- M is divisible by every product s*(s+1) that occurs.
-- The potential per field of residual size s is M/(s+1).
def potential (M : Nat) : List Nat → Nat
  | [] => 0
  | s :: xs => M/(s+1) + potential M xs

theorem bounded (M : Nat) (xs : List Nat) : potential M xs ≤ xs.length*M := by
  induction xs with
  | nil => simp [potential]
  | cons s xs ih =>
    have := Nat.div_le_self M (s+1)
    rw [List.length_cons, Nat.succ_mul, potential]
    omega

-- Removing the variable decreases some field sizes by one.
-- The total decrease of the variable weights is not assumed.
inductive Erase (M : Nat) : List Nat → List Nat → Nat → Prop
  | nil : Erase M [] [] 0
  | same {xs ys u} (s) (tail : Erase M xs ys u) :
      Erase M (s::xs) (s::ys) u
  | hit {xs ys u} (s d) (weight : M = (s+1)*(s+2)*d) (tail : Erase M xs ys u) :
      Erase M ((s+1)::xs) (s::ys) (d+u)

theorem change {M : Nat} {xs ys : List Nat} {u : Nat} (e : Erase M xs ys u) :
    potential M xs + u = potential M ys := by
  induction e with
  | nil => rfl
  | same s _ ih => simp only [potential]; omega
  | hit s d weight _ ih =>
    have a : M/(s+1) = (s+2)*d := by
      rw [weight, Nat.mul_assoc, Nat.mul_div_cancel_left _ (by omega)]
    have b : M/(s+2) = (s+1)*d := by
      rw [weight, Nat.mul_comm (s+1), Nat.mul_assoc, Nat.mul_div_cancel_left _ (by omega)]
    simp only [potential, a, b]
    rw [show (s+2)*d = (s+1)*d+d by exact Nat.succ_mul _ _]
    omega

inductive Mark (M C : Nat) : List Nat → Nat → Prop
  | stop (xs) : Mark M C xs 0
  | step {xs ys u k} (e : Erase M xs ys u) (eligible : C*M ≤ u)
      (later : Mark M C ys k) : Mark M C xs (k+1)

theorem bill {M C k : Nat} {xs : List Nat} (steps : Mark M C xs k) :
    potential M xs + k*(C*M) ≤ xs.length*M := by
  induction steps with
  | stop xs => simpa using bounded M xs
  | step e eligible _ ih =>
    have equal {xs ys u} (ee : Erase M xs ys u) : xs.length = ys.length := by
      induction ee <;> simp_all only [List.length_cons]
    have := change e
    rw [equal e, Nat.succ_mul]
    omega

theorem affordable {M C k : Nat} {xs : List Nat} (steps : Mark M C xs k) (pos : 0 < M) :
    k*C ≤ xs.length := by
  have h := bill steps
  rw [← Nat.mul_assoc] at h
  exact Nat.le_of_mul_le_mul_right (by omega) pos

#print axioms change
#print axioms affordable
end LiveAddresses
