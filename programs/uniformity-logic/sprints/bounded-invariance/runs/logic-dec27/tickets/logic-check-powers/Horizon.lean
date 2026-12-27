import Std

namespace PowerHorizon

/-- Total signals after a cascade of D dividers. The first receives t pulses. -/
def signals (j t : Nat) : Nat → Nat
  | 0 => t
  | D+1 => signals j t D / (j+2)

theorem count (j t D : Nat) : signals j t D = t / (j+2)^D := by
  induction D with
  | zero => simp [signals]
  | succ D ih => rw [signals, ih, Nat.div_div_eq_div_mul, Nat.pow_succ]

theorem first (j t D : Nat) : 1 ≤ signals j t D ↔ (j+2)^D ≤ t := by
  have h : 0 < (j+2)^D := Nat.pow_pos (by omega)
  rw [count, Nat.le_div_iff_mul_le h, Nat.one_mul]

def time (D j : Nat) := 2*j + 3 + (j+2)^D
def events (t : Nat) := 2*(t+1)*(2*t+1)
def image (M d D j : Nat) := (M + events (time D j))^d

theorem grows (M d D : Nat) (hd : 0 < d) {i j : Nat} (lt : i < j) :
    image M d D i < image M d D j := by
  have t : time D i < time D j := by
    have := Nat.pow_le_pow_left (show i+2 ≤ j+2 by omega) D
    unfold time
    omega
  have steps : events (time D i) < events (time D j) := by
    unfold events
    apply Nat.lt_of_le_of_lt (m := 2*(time D j+1)*(2*time D i+1))
    · exact Nat.mul_le_mul_right _ (by omega)
    · exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  exact Nat.pow_lt_pow_left (Nat.add_lt_add_left steps M) (by omega)

theorem lengthBound (M d D j : Nat) (pos : 1 ≤ D) :
    image M d D j ≤ (M+56)^d * (j+2)^(2*D*d) := by
  let k := (j+2)^D
  have ge : j+2 ≤ k := by
    have h := Nat.pow_le_pow_right (by omega : 0 < j+2) pos
    simpa [k] using h
  have limit : time D j ≤ 3*k := by
    change 2*j+3+k ≤ 3*k
    omega
  have rows : events (time D j) ≤ 56*(k*k) := by
    unfold events
    calc
      _ ≤ (8*k)*(7*k) := Nat.mul_le_mul (by omega) (by omega)
      _ = 56*(k*k) := by rw [Nat.mul_mul_mul_comm]
  have one : 0 < k*k := Nat.mul_pos (by omega) (by omega)
  have total : M + events (time D j) ≤ (M+56)*(k*k) := by
    rw [Nat.add_mul]
    exact Nat.add_le_add (Nat.le_mul_of_pos_right M one) rows
  have final := Nat.pow_le_pow_left total d
  rw [Nat.mul_pow, ← Nat.pow_two] at final
  rw [Nat.mul_comm 2 D, Nat.pow_mul (j+2) (D*2), Nat.pow_mul (j+2) D]
  exact final

def through (W : Nat → Prop) (J : Nat) := ∃ j, 0 < j ∧ j ≤ J ∧ W j

/-- The empty range maps to zero. Positive graph spectra have no
    extra points, and every source witness occurs at its image. -/
theorem transfer (M d D : Nat) (hd : 0 < d) (W G : Nat → Prop)
    (valid : ∀ n, 0 < n → G n → ∃ j, 0 < j ∧ W j ∧ n = image M d D j)
    (realize : ∀ j, 0 < j → W j → G (image M d D j)) (J : Nat) :
    through G (if J = 0 then 0 else image M d D J) ↔ through W J := by
  by_cases e : J = 0
  · subst J
    have empty (P : Nat → Prop) : ¬through P 0 := by
      rintro ⟨j,hj,le,_⟩
      omega
    simp [empty]
  rw [if_neg e]
  constructor
  · rintro ⟨n,pos,le,hit⟩
    obtain ⟨j,hj,ok,rfl⟩ := valid n pos hit
    exact ⟨j,hj,Nat.le_of_not_gt (fun gt => (Nat.not_lt_of_ge le) (grows M d D hd gt)),ok⟩
  · rintro ⟨j,pos,le,hit⟩
    have ip : 0 < image M d D j := by
      unfold image events
      exact Nat.pow_pos (Nat.lt_of_lt_of_le
        (Nat.mul_pos (show 0 < 2*(time D j+1) by omega) (show 0 < 2*time D j+1 by omega))
        (Nat.le_add_left _ _))
    refine ⟨_,ip,?_,realize _ pos hit⟩
    rcases Nat.eq_or_lt_of_le le with eq|lt
    · rw [eq]
      exact Nat.le_refl _
    · exact Nat.le_of_lt (grows M d D hd lt)

#print axioms count
#print axioms first
#print axioms grows
#print axioms lengthBound
#print axioms transfer
end PowerHorizon
