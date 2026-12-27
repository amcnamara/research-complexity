/- Good selectors are numbered consecutively, skipping all failures.
   At j a word is encoded little-endian in [0, r^j). -/
import Std

namespace RadixPath

theorem covers (r levels : Nat) (hr : 2 ≤ r) (A B : Nat → Nat → Prop)
    (first : 1 ≤ levels → ∀ digit, digit < r → B 1 digit)
    (extend : ∀ j, 1 ≤ j → j < levels → ∀ w, w < r^j → A j w →
      ∀ digit, digit < r → B (j+1) (w + r^j * digit))
    (back : ∀ j, 1 ≤ j → j ≤ levels → ∀ w, B j w → A j w) :
    ∀ j, 1 ≤ j → j ≤ levels → ∀ w, w < r^j → A j w ∧ B j w := by
  intro j
  induction j with
  | zero => omega
  | succ j ih =>
    intro low high w hw
    suffices b : B (j+1) w from ⟨back (j+1) low high w b, b⟩
    by_cases h : j = 0
    · subst j
      exact first high w (by simpa using hw)
    have rem : w % (r^j) < r^j := Nat.mod_lt _ (Nat.pow_pos (by omega))
    have digit : w / (r^j) < r := Nat.div_lt_of_lt_mul (by rwa [Nat.pow_succ] at hw)
    have old := (ih (by omega) (by omega) _ rem).1
    have next := extend j (by omega) high _ rem old _ digit
    rwa [Nat.mod_add_div] at next

/-- D is the number of bonus starts minus one. -/
def roles (r D : Nat) := (r-1) * r^D

def words (r D h : Nat) : Nat → Nat
  | 0 => 0
  | j+1 => words r D h j + (roles r D * r^(j+1) - h)

/-- h reserved points per level are offset by h omitted all-zero words. -/
theorem population (r D h m : Nat) (hr : 2 ≤ r) (room : h ≤ roles r D) :
    (r^(D+1)-1) + h*m + words r D h m + 1 = r^(D+1+m) := by
  have pos : 0 < r^(D+1) := Nat.pow_pos (by omega)
  induction m with
  | zero => simp only [words, Nat.add_zero, Nat.mul_zero]; omega
  | succ m ih =>
    have small : h ≤ roles r D * r^(m+1) := by
      have step := Nat.mul_le_mul_left (roles r D)
        (show 1 ≤ r^(m+1) from Nat.pow_pos (by omega))
      rw [Nat.mul_one] at step
      exact Nat.le_trans room step
    have blocks : roles r D * r^(m+1) + r^(D+1+m) = r^(D+1+(m+1)) := by
      rw [roles, Nat.mul_assoc, ← Nat.pow_add, show D+(m+1) = D+1+m by omega]
      rw [show D+1+(m+1) = D+1+m+1 by omega, Nat.pow_succ r (D+1+m)]
      rw [Nat.mul_comm (r^(D+1+m)) r, Nat.sub_mul, Nat.one_mul]
      have step := Nat.mul_le_mul_right (r^(D+1+m)) (show 1 ≤ r by omega)
      rw [Nat.one_mul] at step
      omega
    rw [words, Nat.mul_succ h m]
    omega

theorem saturation (r D h m surplus n : Nat) (hr : 2 ≤ r) (room : h ≤ roles r D)
    (floor : (r^(D+1)-1) + h*m + words r D h m + surplus ≤ n)
    (passes : n+1 ≤ r^(D+1+m)) :
    surplus = 0 ∧ n+1 = r^(D+1+m) := by
  have pop := population r D h m hr room
  omega

theorem bothSigns (r b : Nat) (hr : 2 ≤ r) (hb : 3 ≤ b) :
    b ≤ (r^b-1)-b := by
  have lower : 2*b+1 ≤ r^b := by
    induction b with
    | zero => omega
    | succ b ih =>
      by_cases h : b = 2
      · subst b
        exact Nat.le_trans (by decide : 2*3+1 ≤ 2^3) (Nat.pow_le_pow_left hr 3)
      have prev := ih (by omega)
      have step := Nat.mul_le_mul_left (r^b) hr
      rw [Nat.pow_succ]
      omega
  omega

#print axioms covers
#print axioms population
#print axioms saturation
#print axioms bothSigns
end RadixPath
