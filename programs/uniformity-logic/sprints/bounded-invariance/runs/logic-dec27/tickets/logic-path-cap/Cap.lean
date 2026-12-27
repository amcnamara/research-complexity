import Std

namespace Capped

def width (t : Nat) := 2^t - 1

theorem succSquare (w : Nat) : (w+1)^2 = w^2 + 2*w + 1 := by
  simp only [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

theorem endpoint (t : Nat) : (width t + 1)^2 = 2^(2*t) := by
  have h : 0 < 2^t := Nat.pow_pos (by decide)
  rw [width, Nat.sub_add_cancel h, Nat.mul_comm 2 t, Nat.pow_mul]

theorem grow (t : Nat) (ht : 3 ≤ t) : 2*t < width t := by
  unfold width
  induction t with
  | zero => omega
  | succ t ih =>
    by_cases eq : t = 2
    · subst t; decide
    have prev := ih (by omega)
    rw [Nat.pow_succ]
    omega

/-- The lower square already needs the full doubled number of starts. -/
theorem lowerBit (t : Nat) (ht : 3 ≤ t) :
    2^(2*t-1) ≤ (width t)^2 := by
  have h := grow t ht
  have prod := Nat.mul_le_mul_right (width t) (show 2 ≤ width t by omega)
  have id := succSquare (width t)
  rw [endpoint] at id
  rw [← Nat.pow_two] at prod
  have dbl : 2^(2*t-1) * 2 = 2^(2*t) := by
    rw [← Nat.pow_succ, show (2*t-1).succ = 2*t by omega]
  omega

/-- A bound on the number of true starts and the active population floor
    leave no space for a failed selector, even at an intermediate size. -/
theorem squeeze (t w e n b : Nat) (ht : 3 ≤ t)
    (cost : width t + e ≤ w) (cap : w^2 ≤ n) (votes : b ≤ 2*t)
    (threshold : n+1 ≤ 2^b) :
    w = width t ∧ e = 0 ∧ b = 2*t ∧ (width t)^2 ≤ n ∧ n < (width t+1)^2 := by
  have top := Nat.pow_le_pow_right (n := 2) (by decide) votes
  rw [← endpoint] at top
  have le : w ≤ width t := by
    by_cases h : width t + 1 ≤ w
    · have step := Nat.pow_le_pow_left h 2
      omega
    · omega
  have eq : w = width t := by omega
  subst w
  have tight : b = 2*t := by
    by_cases h : b = 2*t
    · exact h
    have bound := Nat.pow_le_pow_right (n := 2) (by decide)
      (show b ≤ 2*t-1 by omega)
    have lower := lowerBit t ht
    omega
  exact ⟨rfl, by omega, tight, cap, by omega⟩

/-- The hub fits and both signs pass everywhere in the closed-open band. -/
theorem fill (t n : Nat) (ht : 3 ≤ t)
    (lo : (width t)^2 ≤ n) (hi : n < (width t+1)^2) :
    width t + 1 + (n-(width t+1)) = n ∧
    n+1 ≤ 2^(2*t) ∧ n+1 ≤ 2^(n-2*t) := by
  have h := grow t ht
  have prod := Nat.mul_le_mul_right (width t) (show 2 ≤ width t by omega)
  rw [← Nat.pow_two] at prod
  rw [endpoint] at hi
  have step := Nat.pow_le_pow_right (n := 2) (by decide) (show 2*t ≤ n-2*t by omega)
  omega

/-- With the same degree cap these votes never reach ceil(sqrt n). -/
theorem failsRoot (t w n b : Nat) (ht : 3 ≤ t) (cost : width t ≤ w)
    (cap : w^2 ≤ n) (votes : b ≤ 2*t) : b^2 < n := by
  have small := grow t ht
  exact Nat.lt_of_lt_of_le (Nat.pow_lt_pow_left (by omega) (by decide)) cap

theorem gap (s t : Nat) (hs : 1 ≤ s) :
    ¬ ((width t)^2 ≤ 2^(2*s) ∧ 2^(2*s) < (width t + 1)^2) := by
  rw [← endpoint]
  intro band
  by_cases h : t ≤ s
  · have le : width t + 1 ≤ width s + 1 := by
      have step := Nat.pow_le_pow_right (n := 2) (by decide) h
      unfold width
      omega
    have b := Nat.pow_le_pow_left le 2
    omega
  · have lt : width s + 1 < width t := by
      have step := Nat.pow_le_pow_right (n := 2) (by decide) (show s+1 ≤ t by omega)
      rw [Nat.pow_succ] at step
      have pos := Nat.pow_le_pow_right (n := 2) (by decide) hs
      rw [Nat.pow_one] at pos
      unfold width
      omega
    have b := Nat.pow_lt_pow_left lt (show 2 ≠ 0 by decide)
    omega

/-- Instantiating the fixed-degree comparison at each size never reaches
    its large-size branch when the rank and threshold are positive. -/
theorem tooLarge (D B k n : Nat) (root : n < (D+1)^2)
    (radius : 1+D+D^2 ≤ B) (marked : 0 < k) : n < 2*B*k+5 := by
  have big := Nat.mul_le_mul_left (2*B) (show 1 ≤ k by omega)
  rw [Nat.mul_one] at big
  rw [succSquare] at root
  omega

theorem costSquare (w d p : Nat) (inner : w < 2^(d+2)*(p+1)^2) :
    w^2 < 2^(2*d+4)*(p+1)^4 := by
  have lifted := Nat.pow_lt_pow_left inner (show 2 ≠ 0 by decide)
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul,
      show (d+2)*2 = 2*d+4 by omega] at lifted
  exact lifted

#print axioms squeeze
#print axioms fill
#print axioms failsRoot
#print axioms gap
#print axioms tooLarge
#print axioms costSquare

end Capped
