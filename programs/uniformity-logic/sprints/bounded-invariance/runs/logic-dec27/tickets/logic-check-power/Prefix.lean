import Std

namespace PowerCheck

/- A track is read once, only through the delimiter at column r - 1.
   Column numbers belong to the proof. The verifier needs the first-column
   flag and the previous bit, and uses the data code to see the delimiter. -/
def One (r i : Nat) (x : Nat → Bool) : Prop :=
  i < r ∧ ∀ p, p < r → (x p = true ↔ p = i)

def Shift (r : Nat) (x y : Nat → Bool) : Prop :=
  y 0 = false ∧ ∀ p, p+1 < r → y (p+1) = x p

theorem last_bit {r i : Nat} {x : Nat → Bool} (old : One r i x) :
    x (r-1) = true ↔ i + 1 = r := by
  obtain ⟨hi, hx⟩ := old
  rw [hx (r-1) (by omega)]
  omega

-- A comparison succeeds in both directions, even on a shift onto
-- the delimiter. Testing the old last bit is essential.
theorem shift_iff {r i : Nat} {x y : Nat → Bool} (old : One r i x) :
    (x (r-1) = false ∧ Shift r x y) ↔ One r (i+1) y := by
  have hi := old.1
  have hl := last_bit old
  constructor
  · rintro ⟨hf, hz, hs⟩
    have ne : i+1 ≠ r := fun h => by simp [hf] at hl; exact hl h
    refine ⟨by omega, ?_⟩
    intro p hp
    cases p with
    | zero => simp [hz]
    | succ t =>
      rw [hs t hp, old.2 t (by omega)]
      omega
  · rintro ⟨hj, hy⟩
    refine ⟨?_, ?_, ?_⟩
    · have h : x (r-1) ≠ true := fun e => by have := hl.mp e; omega
      simpa using h
    · have h : y 0 ≠ true := fun e => by have := (hy 0 (by omega)).mp e; omega
      simpa using h
    · intro p hp
      have e : y (p+1) = true ↔ x p = true := by
        rw [hy (p+1) hp, old.2 p (by omega)]
        omega
      cases hx : x p <;> cases hy' : y (p+1) <;> simp_all

/- With s complete groups, use a tail of ceil(s / 2) terms. No need
   to know how much of the next attempted group the leader has read. -/
def blocks (p : Nat) : Nat → Nat
  | 0 => 0
  | i+1 => blocks p i + (2*(i+1))^p

theorem tail_bound (p a k n : Nat) (hk : k ≤ 2*(a+1)) :
    n * k^p ≤ blocks p (a+n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul, ← Nat.add_assoc, blocks]
    exact Nat.add_le_add ih (Nat.pow_le_pow_left (by omega) _)

theorem completed_groups {b p s g len : Nat} (hb : 0 < b)
    (budget : (16*b)^(p+1) + (16*b)^(p+1)*b*blocks p s ≤ len)
    (motion : g ≤ 2*b*(s+1)) : g^(p+1) ≤ len := by
  apply Nat.le_trans _ budget
  by_cases hz : s = 0
  · subst s
    rw [Nat.mul_one] at motion
    exact Nat.le_trans (Nat.pow_le_pow_left (by omega : g ≤ 16*b) _) (Nat.le_add_right _ _)
  let k := (s+1)/2
  have mass : k^(p+1) ≤ blocks p s := by
    have h := tail_bound p (s/2) k k (by unfold k; omega)
    rw [show s/2+k = s by unfold k; omega] at h
    rw [Nat.pow_succ, Nat.mul_comm]
    exact h
  have small : g ≤ 16*b*k := by
    apply Nat.le_trans motion
    rw [Nat.mul_assoc, Nat.mul_assoc, Nat.mul_left_comm 2, Nat.mul_left_comm 16]
    exact Nat.mul_le_mul_left b (by unfold k; omega)
  calc
    g^(p+1) ≤ (16*b*k)^(p+1) := Nat.pow_le_pow_left small _
    _ = (16*b)^(p+1)*k^(p+1) := Nat.mul_pow _ _ _
    _ ≤ (16*b)^(p+1)*b*blocks p s :=
      Nat.mul_le_mul (Nat.le_mul_of_pos_right _ hb) mass
    _ ≤ _ := Nat.le_add_left _ _

#print axioms last_bit
#print axioms shift_iff
#print axioms completed_groups

end PowerCheck
