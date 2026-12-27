import Std

/- The obstruction at unit logarithm. The sparse source guesses h ≥ 1,
   uses h+2 cells, and waits for one full h-bit overflow. -/
namespace Endpoint

def time (h : Nat) := 2*h+3 + (2*h+2)*2^h

def level (t : Nat) := (t+1).log2 + 1

theorem eligible (h : Nat) (hh : 1 ≤ h) : h+2 ≤ level (time h) := by
  have e : 2^(h+2) ≤ time h := by
    rw [Nat.pow_add, Nat.mul_comm (2^h)]
    exact Nat.le_trans (Nat.mul_le_mul_right (2^h) (by omega : 2^2 ≤ 2*h+2))
      (Nat.le_add_left _ _)
  have := (Nat.le_log2 (by omega : time h + 1 ≠ 0)).2
    (Nat.le_trans e (by omega))
  unfold level
  omega

theorem gap (h : Nat) : time h + h < time (h+1) := by
  have q := Nat.lt_two_pow_self (n := h)
  have w : 2^h ≤ (2*h+2)*2^h := Nat.le_mul_of_pos_left _ (by omega)
  have u := Nat.mul_le_mul_right (2^h) (by omega : 2*h+2 ≤ 2*(h+1)+2)
  unfold time
  rw [Nat.pow_succ, ← Nat.mul_assoc]
  omega

def Increasing (g : Nat → Nat) := ∀ ⦃x y⦄, x < y → g x < g y

theorem no_compression {g : Nat → Nat} (inc : Increasing g) (x n : Nat) :
    g x + n ≤ g (x+n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := inc (by omega : x+n < x+(n+1))
    omega

def spectrum (g : Nat → Nat) (m : Nat) := ∃ h, 1 ≤ h ∧ g (time h) = m

/-- Even the forward implication of eventual periodicity must fail. -/
theorem missed_period {g : Nat → Nat} (inc : Increasing g) (threshold period : Nat)
    (hp : 0 < period) :
    ∃ m, threshold ≤ m ∧ spectrum g m ∧ ¬ spectrum g (m+period) := by
  let h := threshold + period
  have ht : h ≤ time h := by unfold time; omega
  have hg := no_compression inc 0 (time h)
  rw [Nat.zero_add] at hg
  refine ⟨g (time h), by omega, ⟨h, by omega, rfl⟩, ?_⟩
  rintro ⟨k, _, hk⟩
  have sorted : ∀ n m, n ≤ m → time n ≤ time m := by
    intro n m le
    induction le with
    | refl => exact Nat.le_refl _
    | @step x _ ih =>
      change time n ≤ time (x+1)
      have := gap x
      omega
  by_cases hl : k ≤ h
  · have u := sorted k h hl
    have v := inc (x := time k) (y := time h)
    rcases Nat.eq_or_lt_of_le u with e|e
    · rw [e] at hk
      omega
    · have := v e
      omega
  · have u := sorted (h+1) k (by omega)
    have v := gap h
    have z := no_compression inc (time h) period
    have a := inc (by omega : time h + period < time k)
    omega

#print axioms eligible
#print axioms gap
#print axioms missed_period
end Endpoint
