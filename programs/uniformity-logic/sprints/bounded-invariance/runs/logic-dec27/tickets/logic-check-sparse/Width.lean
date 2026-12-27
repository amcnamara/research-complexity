import Std

/- Width h is complete at length finish r h. Width zero represents just
   the header. In the automaton the zero case is never an accepting stop. -/
namespace Width

def finish (r : Nat) : Nat → Nat
  | 0 => 2^r
  | h+1 => finish r h + (r+1)*(h+1)*(2^r)^(h+2)

theorem paid (r h : Nat) : 2^(r*(h+1)) ≤ finish r h := by
  rw [Nat.pow_mul]
  cases h with
  | zero => simp [finish]
  | succ h =>
    rw [finish]
    have pos : 0 < (r+1)*(h+1) := Nat.mul_pos (by omega) (by omega)
    exact Nat.le_trans (Nat.le_mul_of_pos_left _ pos) (Nat.le_add_left _ _)

def L (m : Nat) := (m+1).log2 + 1

/-- A completed prefix pays for even the last move of the next attempt.
    The machine analysis must supply the two inequalities on length and gap. -/
theorem cap {r h m g a b : Nat}
    (rate : b*(r+1) ≤ a*r)
    (size : finish r h ≤ m) (gap : g ≤ (r+1)*(h+1)) :
    b*g ≤ a*L m := by
  have lg : r*(h+1) ≤ (m+1).log2 :=
    (Nat.le_log2 (by omega : m+1 ≠ 0)).mpr
      (Nat.le_trans (paid r h) (by omega))
  have enough : r*(h+1) ≤ L m := Nat.le.step lg
  have scale := Nat.mul_le_mul_right (h+1) rate
  rw [Nat.mul_assoc, Nat.mul_assoc] at scale
  exact Nat.le_trans (Nat.mul_le_mul_left b gap)
    (Nat.le_trans scale (Nat.mul_le_mul_left a enough))

theorem jump (r h : Nat) : finish r h + h < finish r (h+1) := by
  have base : 0 < 2^r := Nat.pow_pos (by decide)
  have pow : 0 < (2^r)^(h+2) := Nat.pow_pos base
  have a : h+1 ≤ (r+1)*(h+1) := Nat.le_mul_of_pos_left _ (by omega)
  have b := Nat.le_mul_of_pos_right ((r+1)*(h+1)) pow
  rw [finish]
  omega

theorem mono (r : Nat) {i j : Nat} (h : i ≤ j) : finish r i ≤ finish r j := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step j _ ih =>
    have s := jump r j
    change finish r i ≤ finish r (j+1)
    omega

theorem reflects (r : Nat) {i j : Nat} (h : finish r i ≤ finish r j) : i ≤ j := by
  apply Nat.le_of_not_lt
  intro hi
  have s := mono r (show j+1 ≤ i by omega)
  have t := jump r j
  omega

/-- Even the superset that includes the header contains no progression. -/
theorem noProgression (r a p : Nat) (hp : 0 < p) :
    ¬ ∀ n : Nat, ∃ h, finish r h = a + n*p := by
  intro covers
  let n := finish r p
  obtain ⟨i, hi⟩ := covers n
  obtain ⟨j, hj⟩ := covers (n+1)
  rw [Nat.add_mul, Nat.one_mul] at hj
  have cost : finish r p ≤ n*p := Nat.le_mul_of_pos_right n hp
  have lo : p ≤ i := reflects r (by omega)
  have step : i+1 ≤ j := by
    apply Nat.le_of_not_lt
    intro h
    have bad := mono r (show j ≤ i by omega)
    omega
  have lower := mono r step
  have skip := jump r i
  omega

#print axioms paid
#print axioms cap
#print axioms jump
#print axioms noProgression

end Width
