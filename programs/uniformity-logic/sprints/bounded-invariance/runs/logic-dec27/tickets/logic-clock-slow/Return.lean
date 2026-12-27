import Std

namespace BinaryReturn

def height (m : Nat) := (m+1).log2 + 1

def clock (d m : Nat) :=
  2*height m + 3 + (2*height m + 2) * (2^(d*height m) + (m+1))

theorem height_mono {m n : Nat} (h : m ≤ n) : height m ≤ height n := by
  apply Nat.succ_le_succ
  apply (Nat.le_log2 (by omega : n+1 ≠ 0)).2
  exact Nat.le_trans (Nat.log2_self_le (by omega)) (by omega)

theorem strict (d : Nat) {m n : Nat} (h : m < n) : clock d m < clock d n := by
  have a := height_mono (Nat.le_of_lt h)
  have b := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.mul_le_mul_left d a)
  have c : 2^(d*height m) + (m+1) < 2^(d*height n) + (n+1) := by omega
  have e := Nat.mul_lt_mul_of_pos_left c (by omega : 0 < 2*height m+2)
  have f := Nat.mul_le_mul_right (2^(d*height n) + (n+1))
    (by omega : 2*height m+2 ≤ 2*height n+2)
  unfold clock
  omega

theorem reserve (d m : Nat) : d*height m ≤ height (clock d m) := by
  have a : 2^(d*height m) ≤ clock d m := by
    have h := Nat.le_mul_of_pos_left (2^(d*height m) + (m+1))
      (by omega : 0 < 2*height m+2)
    unfold clock
    omega
  have u := (Nat.le_log2 (by omega : clock d m + 1 ≠ 0)).2
    (Nat.le_trans a (by omega))
  exact Nat.le_trans u (Nat.le_succ _)

/-- W(j)=j*f(j), for any positive nondecreasing factor f.
    The data tapes and timer fit under the same unit coefficient.
    h+2 counts the h digits as well as both markers. -/
theorem fits (f : Nat → Nat) (mono : ∀ x y, x ≤ y → f x ≤ f y)
    (pos : ∀ j, 0 < j → 1 ≤ f j) {K d : Nat} (m : Nat)
    (hd : 3 ≤ d) (hk : K ≤ d) :
    max (K*(height m * f (height m))) (height m + 2) ≤
    height (clock d m) * f (height (clock d m)) := by
  have r := reserve d m
  have ht := Nat.succ_pos ((m+1).log2)
  change 0 < height m at ht
  have h := Nat.mul_le_mul_right (height m) hd
  have a : height m ≤ height (clock d m) := by omega
  apply Nat.max_le.mpr
  constructor
  · rw [← Nat.mul_assoc]
    exact Nat.mul_le_mul (Nat.le_trans (Nat.mul_le_mul_right _ hk) r) (mono _ _ a)
  · have e := Nat.le_mul_of_pos_right (height (clock d m))
      (pos _ (by omega : 0 < height (clock d m)))
    omega

def imageAt (g : Nat → Nat) (S : Nat → Prop) (n : Nat) :=
  ∃ t, S t ∧ n = g t

theorem answers {g : Nat → Nat} (inc : ∀ ⦃i j⦄, i < j → g i < g j)
    (S : Nat → Prop) (n : Nat) :
    (imageAt g S (g n) ↔ S n) ∧
    ((∃ m, m ≤ g n ∧ imageAt g S m) ↔ ∃ t, t ≤ n ∧ S t) := by
  constructor
  · constructor
    · rintro ⟨t, h, e⟩
      rcases Nat.lt_trichotomy t n with a|a|a
      · have := inc a
        omega
      · exact a ▸ h
      · have := inc a
        omega
    · exact fun h => ⟨n, h, rfl⟩
  · constructor
    · rintro ⟨_, le, t, h, rfl⟩
      by_cases a : n < t
      · have := inc a
        omega
      exact ⟨t, by omega, h⟩
    · rintro ⟨t, le, h⟩
      refine ⟨g t, ?_, t, h, rfl⟩
      rcases Nat.eq_or_lt_of_le le with a|a
      · exact Nat.le_of_eq (congrArg g a)
      exact Nat.le_of_lt (inc a)

#print axioms strict
#print axioms fits
#print axioms answers
end BinaryReturn
