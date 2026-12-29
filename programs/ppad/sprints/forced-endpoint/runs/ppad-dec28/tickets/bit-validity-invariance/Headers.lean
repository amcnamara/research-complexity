import Mathlib.Data.Nat.Log

namespace Headers

def H (v : Nat) := 2 * Nat.log 2 (v+1) + 3

theorem range (v : Nat) :
    2 ^ Nat.log 2 (v+1) ≤ v+1 ∧ v+1 < 2 ^ Nat.log 2 (v+1) * 2 := by
  have h := (Nat.log_eq_iff (b := 2) (m := Nat.log 2 (v+1))
    (n := v+1) (Or.inr ⟨by decide, Nat.succ_ne_zero v⟩)).1 rfl
  rwa [Nat.pow_succ] at h

theorem bin {v l : Nat} (lo : 2^l ≤ v+1) (hi : v+1 < 2^l * 2) :
    H v = 2*l+3 := by
  rw [H, Nat.log_eq_of_pow_le_of_lt_pow lo (by rw [Nat.pow_succ]; exact hi)]

/-- A prefix-maximal split at a fixed total and fixed combined
    header length has suffix plus one equal to a power of two. -/
theorem suffix {g s : Nat}
    (maximal : ∀ i j : Nat, i+j = g+s → H i + H j = H g + H s → i ≤ g) :
    s+1 = 2 ^ Nat.log 2 (s+1) := by
  have le := maximal s g (Nat.add_comm s g) (Nat.add_comm _ _)
  obtain ⟨ga, gb⟩ := range g
  obtain ⟨sa, sb⟩ := range s
  by_contra bad
  by_cases next : g+2 < 2 ^ Nat.log 2 (g+1) * 2
  · have hi := bin (v := g+1) (l := Nat.log 2 (g+1)) (by omega) (by omega)
    have hj := bin (v := s-1) (l := Nat.log 2 (s+1)) (by omega) (by omega)
    have h := maximal (g+1) (s-1) (by omega) (by rw [hi, hj]; rfl)
    omega
  · generalize hh : Nat.log 2 (s+1) = l at sa sb bad
    cases l with
    | zero =>
      rw [Nat.pow_zero] at sa sb bad
      omega
    | succ l =>
      rw [Nat.pow_succ] at sa sb bad
      have hp : 0 < 2 ^ l := Nat.pow_pos (by decide)
      let j := 2^l * 2 - 2
      let i := g+s-j
      have hj := bin (v := j) (l := l) (by unfold j; omega) (by unfold j; omega)
      have hi := bin (v := i) (l := Nat.log 2 (g+1)+1)
        (by rw [Nat.pow_succ]; unfold i j; omega)
        (by rw [Nat.pow_succ]; unfold i j; omega)
      have h := maximal i j (by unfold i j; omega) (by rw [hi, hj, H, H, hh]; omega)
      unfold i j at h
      omega

theorem envelope (g s : Nat) :
    H (g+s) + 1 ≤ H g + H s ∧ H g + H s ≤ 2*H (g+s) := by
  have ga := Nat.log_monotone (b := 2) (show g+1 ≤ g+s+1 by omega)
  have sa := Nat.log_monotone (b := 2) (show s+1 ≤ g+s+1 by omega)
  obtain ⟨_, up⟩ := range (max g s)
  have lt := Nat.log_lt_of_lt_pow (b := 2) (x := Nat.log 2 (max g s+1)+2)
    (y := g+s+1) (by omega) (by rw [Nat.pow_succ, Nat.pow_succ]; omega)
  unfold H
  cases Nat.le_total g s with
  | inl e => rw [max_eq_right e] at lt; omega
  | inr e => rw [max_eq_left e] at lt; omega

/-- The residual cost a includes the fixed name header and all
    references outside gate records. For growing totals it cannot drop. -/
theorem larger {g s i j W V a b : Nat} (fit : g+s+1 < 2^W)
    (more : g+s < i+j) (width : W ≤ V) (rest : a ≤ b) :
    H g + H s + (g+s)*(4+2*W) + a < H i + H j + (i+j)*(4+2*V) + b := by
  have lo := (envelope i j).1
  have hi := (envelope g s).2
  have mono := Nat.log_monotone (b := 2) (show g+s+1 ≤ i+j+1 by omega)
  have h := Nat.log_lt_of_lt_pow (by omega) fit
  have cost := Nat.mul_le_mul (show g+s+1 ≤ i+j from more)
    (show 4+2*W ≤ 4+2*V by omega)
  rw [Nat.add_mul, Nat.one_mul] at cost
  unfold H at *
  omega

#print axioms suffix
#print axioms larger

end Headers
