import Std.Tactic

namespace BandPacking

/-- Independent fixed-width fields. Positions are ordered from the left. -/
def accepts (n : Nat) (ok : Nat → Nat → Prop) (w : Nat → Nat) : Prop :=
  ∀ i, i < n → ok i (w i)

theorem productMinimum (n : Nat) (ok : Nat → Nat → Prop) (w : Nat → Nat)
    (yes : accepts n ok w)
    (least : ∀ x, accepts n ok x → ∀ i, i < n →
       (∀ j, j < i → x j = w j) → w i ≤ x i)
    (i : Nat) (hi : i < n) (u : Nat) (allowed : ok i u) : w i ≤ u := by
  let x := fun j => if j = i then u else w j
  have feasible : accepts n ok x := by
    intro j hj
    by_cases eq : j = i
    · subst j
      simpa [x] using allowed
    · simpa [x, eq] using yes j hj
  have earlier : ∀ j, j < i → x j = w j := by
    intro j hj
    simp [x, Nat.ne_of_lt hj]
  simpa [x] using least x feasible i hi earlier

def used (load : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => used load k + load (k+1)

theorem adjacent (load : Nat → Nat) (n : Nat)
    (busy : ∀ i, 0 < i → i ≤ n → i ≤ load i + load (i+1)) :
    n*(n+1) + 2*load 1 + 2*load (n+1) ≤ 4*used load (n+1) := by
  induction n with
  | zero => simp [used]; omega
  | succ n ih =>
    have prev := ih (fun i hp hi => busy i hp (by omega))
    have step := busy (n+1) (by omega) (by omega)
    rw [used, Nat.mul_succ (n+1) (n+1), Nat.succ_mul n (n+1)]
    omega

theorem packing (load : Nat → Nat) (n F : Nat)
    (busy : ∀ i, 0 < i → i ≤ n → i ≤ load i + load (i+1))
    (total : used load (n+1) = 6 * F) :
    (n+1)*n ≤ 24 * F := by
  have h := adjacent load n busy
  rw [Nat.mul_comm (n+1) n]
  omega

#print axioms productMinimum
#print axioms adjacent
#print axioms packing

end BandPacking
