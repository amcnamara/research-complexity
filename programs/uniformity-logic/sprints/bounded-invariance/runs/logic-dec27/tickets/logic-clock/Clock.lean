import Std

/- Integer arithmetic for the interleaved clock.  Here p = d - 1.
   The tape language, head schedule and source machine are hypotheses. -/
namespace InterleavedClock

def mass (p : Nat) : Nat → Nat
  | 0 => 0
  | i + 1 => mass p i + (2 * (i+1)) ^ p

def cycles (b p : Nat) := (16 * b) ^ (p+1)

def paid (b p i : Nat) := cycles b p + cycles b p * b * mass p i

def clock (b p t : Nat) := paid b p (t+1)

private theorem step (x p : Nat) :
    (x+1)^(p+1) ≤ x^(p+1) + (2*(x+1))^p := by
  induction p with
  | zero => simp
  | succ p ih =>
    have h : (x+1)^(p+1) ≤ (2*(x+1))^p * (x+1) := by
      rw [Nat.pow_succ]
      exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by omega) _)
    calc
      (x+1)^(p+1+1) = (x+1)^(p+1)*x + (x+1)^(p+1) := by
        rw [Nat.pow_succ _ (p+1), Nat.mul_succ]
      _ ≤ (x^(p+1) + (2*(x+1))^p)*x + (2*(x+1))^p * (x+1) :=
        Nat.add_le_add (Nat.mul_le_mul_right x ih) h
      _ = x^(p+1)*x + (2*(x+1))^p * (x + (x+1)) := by
        rw [Nat.add_mul, Nat.mul_add _ x (x+1), Nat.add_assoc]
      _ ≤ x^(p+1+1) + (2*(x+1))^(p+1) := by
        rw [Nat.pow_succ x (p+1), Nat.pow_succ (2*(x+1)) p]
        exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (by omega)) _

theorem lower (p i : Nat) : i^(p+1) ≤ mass p i := by
  induction i with
  | zero => simp [mass]
  | succ i ih =>
    exact Nat.le_trans (step i p) (Nat.add_le_add_right ih _)

theorem upper (p i : Nat) : mass p i ≤ i * (2*i)^p := by
  induction i with
  | zero => simp [mass]
  | succ i ih =>
    rw [mass, Nat.succ_mul i]
    exact Nat.add_le_add_right (Nat.le_trans ih
      (Nat.mul_le_mul_left i (Nat.pow_le_pow_left (show 2*i ≤ 2*(i+1) by omega) p))) _

/-- For each word the schedule supplies an old row index i and these
    two bounds, including a short attempted comparison with the next row. -/
theorem paid_lag {b p i lag len : Nat} (hb : 0 < b)
    (prefixPaid : paid b p i ≤ len) (localGap : lag ≤ 8*b*(i+1)) :
    lag^(p+1) ≤ len := by
  apply Nat.le_trans _ prefixPaid
  cases i with
  | zero =>
    have h : lag ≤ 16*b := by omega
    exact Nat.le_trans (Nat.pow_le_pow_left h _) (Nat.le_add_right _ _)
  | succ j =>
    have h : lag ≤ 16*b*(j+1) := by
      apply Nat.le_trans localGap
      rw [Nat.mul_assoc, Nat.mul_assoc, Nat.mul_left_comm 8, Nat.mul_left_comm 16]
      exact Nat.mul_le_mul_left _ (by omega)
    calc
      lag^(p+1) ≤ (16*b*(j+1))^(p+1) := Nat.pow_le_pow_left h _
      _ = cycles b p * (j+1)^(p+1) := Nat.mul_pow _ _ _
      _ ≤ cycles b p * b * mass p (j+1) :=
        Nat.mul_le_mul (Nat.le_mul_of_pos_right _ hb) (lower p _)
      _ ≤ paid b p (j+1) := Nat.le_add_left _ _

theorem polynomial (b p t : Nat) :
    clock b p t ≤ (cycles b p + cycles b p*b*2^p) * (t+1)^(p+1) := by
  unfold clock paid
  rw [Nat.add_mul]
  apply Nat.add_le_add (Nat.le_mul_of_pos_right _ (Nat.pow_pos (by omega)))
  refine Nat.le_trans (Nat.mul_le_mul_left _ (upper p (t+1))) ?_
  rw [Nat.mul_pow, Nat.pow_succ (t+1), Nat.mul_assoc (cycles b p*b),
      Nat.mul_comm (t+1), Nat.mul_assoc (2^p)]
  exact Nat.le_refl _

theorem first_longer (b p n : Nat) :
    clock b p (n+1) = clock b p n + cycles b p * b * (2*(n+2))^p := by
  unfold clock paid
  rw [mass, Nat.mul_add, ← Nat.add_assoc]

theorem strict {b p n m : Nat} (hb : 0 < b) (hn : n < m) :
    clock b p n < clock b p m := by
  induction m with
  | zero => omega
  | succ m ih =>
    have hc : 0 < cycles b p := Nat.pow_pos (by omega)
    have h : clock b p m < clock b p (m+1) := by
      rw [first_longer]
      exact Nat.lt_add_of_pos_right (Nat.mul_pos (Nat.mul_pos hc hb) (Nat.pow_pos (by omega)))
    by_cases he : n = m
    · exact he.symm ▸ h
    · exact Nat.lt_trans (ih (by omega)) h

theorem reflects {b p n m : Nat} (hb : 0 < b) :
    clock b p n ≤ clock b p m ↔ n ≤ m := by
  constructor
  · intro h
    exact Nat.le_of_not_gt fun he => Nat.not_le_of_lt (strict hb he) h
  · intro h
    rcases Nat.eq_or_lt_of_le h with he | hl
    · exact Nat.le_of_eq (congrArg (clock b p) he)
    · exact Nat.le_of_lt (strict hb hl)

section
variable {b p : Nat} {accepts occurs : Nat → Prop}
variable (hb : 0 < b)
variable (spectrum : ∀ l, occurs l ↔ ∃ t, accepts t ∧ l = clock b p t)
include hb spectrum

/-- The same description and length spectrum work for every cutoff. -/
theorem inclusive (n : Nat) :
    (∃ l, occurs l ∧ l ≤ clock b p n) ↔ ∃ t, accepts t ∧ t ≤ n := by
  constructor
  · rintro ⟨l, hl, le⟩
    obtain ⟨t, ht, rfl⟩ := (spectrum l).mp hl
    exact ⟨t, ht, (reflects hb).mp le⟩
  · rintro ⟨t, ht, le⟩
    exact ⟨_, (spectrum _).mpr ⟨t, ht, rfl⟩, (reflects hb).mpr le⟩

theorem absence (n : Nat) :
    (¬ ∃ l, occurs l ∧ l ≤ clock b p n) ↔ ∀ t, accepts t → n < t := by
  rw [inclusive hb spectrum]
  simp [Nat.not_le]

/-- This uses an equality query, a different hypothesis from a bounded query. -/
theorem exact_length (n : Nat) :
    occurs (clock b p n) ↔ accepts n := by
  rw [spectrum]
  constructor
  · rintro ⟨t, ht, he⟩
    have eq := Nat.le_antisymm ((reflects hb).mp (Nat.le_of_eq he)) ((reflects hb).mp (Nat.le_of_eq he.symm))
    exact eq.symm ▸ ht
  · intro h
    exact ⟨n, h, rfl⟩

end

#print axioms paid_lag
#print axioms polynomial
#print axioms first_longer
#print axioms reflects
#print axioms inclusive
#print axioms absence
#print axioms exact_length
end InterleavedClock
