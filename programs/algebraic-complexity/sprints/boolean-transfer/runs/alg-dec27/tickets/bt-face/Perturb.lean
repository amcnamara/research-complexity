import Std

/-!
Integer obstruction to simultaneous tightness at a Boolean projected point.
Digits are signed and stored from the smallest RHS perturbation to the largest.
-/

namespace FacePerturb

def encode (base : Int) : List Int → Int
  | [] => 0
  | a :: rest => a + base * encode base rest

theorem small_multiple {a b : Int} (hb : 1 < b) (lo : -b < a) (hi : a < b)
    (divides : b ∣ a) : a = 0 := by
  obtain ⟨q, h⟩ := divides
  by_cases pos : 1 ≤ q
  · have t := Int.mul_le_mul_of_nonneg_left pos (show 0 ≤ b by omega)
    rw [Int.mul_one] at t
    omega
  by_cases neg : q ≤ -1
  · have t := Int.mul_le_mul_of_nonneg_left neg (show 0 ≤ b by omega)
    rw [Int.mul_neg_one] at t
    omega
  have z : q = 0 := by omega
  rw [z, Int.mul_zero] at h
  exact h

theorem no_integer_cancellation (b : Int) (hb : 1 < b) (m : Int) (digits : List Int)
    (small : ∀ a ∈ digits, -b < a ∧ a < b)
    (eq : encode b digits = b ^ digits.length * m) :
    ∀ a ∈ digits, a = 0 := by
  induction digits with
  | nil => simp
  | cons a tail ih =>
    rw [encode, List.length_cons, Int.pow_succ, Int.mul_comm (b ^ tail.length),
        Int.mul_assoc] at eq
    have ha := small a (by simp)
    have divides : b ∣ a := by
      refine ⟨b ^ tail.length * m - encode b tail, ?_⟩
      rw [Int.mul_sub]
      omega
    have z := small_multiple hb ha.1 ha.2 divides
    rw [z, Int.zero_add] at eq
    have reduced : encode b tail = b ^ tail.length * m :=
      Int.eq_of_mul_eq_mul_left (show b ≠ 0 by omega) eq
    have rest := ih (fun i hi => small i (List.mem_cons_of_mem _ hi)) reduced
    intro i hi
    rcases List.mem_cons.mp hi with h | h
    · exact h.trans z
    · exact rest i h

#print axioms small_multiple
#print axioms no_integer_cancellation

end FacePerturb
