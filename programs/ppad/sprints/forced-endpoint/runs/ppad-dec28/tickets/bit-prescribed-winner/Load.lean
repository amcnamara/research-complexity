import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Quantitative part of the two-level simulation. b is maximum load.
d counts words of final load at least floor (b/2) when b is large. -/
namespace LastChoice

theorem heavy (b d l : ℕ) (two : 2 ≤ b)
    (total : b / 2 * d ≤ l) : b * d ≤ 3 * l := by
  have h : b ≤ 3 * (b / 2) := by omega
  calc
    _ ≤ (3 * (b / 2)) * d := Nat.mul_le_mul_right _ h
    _ ≤ 3 * l := by rw [mul_assoc]; exact Nat.mul_le_mul_left _ total

theorem congestion {h b d l : ℕ} (pos : 1 ≤ h)
    (calls : l ≤ 3*h^3 + 2*h^2*b)
    (load : 2 ≤ b → b*d ≤ 3*l)
    (late : 2 ≤ b → b ≤ 2*(2*h+d)^2) :
    b ≤ 578*h^4 := by
  have hh : h ≤ h^2 := by nlinarith
  have h4 : h^2 ≤ h^4 := by nlinarith
  by_cases small : b ≤ h
  · omega
  have two : 2 ≤ b := by omega
  have cost : l ≤ 5*h^2*b := by
    nlinarith [Nat.mul_le_mul_left (3*h^2) (le_of_not_ge small)]
  have dh : d ≤ 15*h^2 := by
    by_contra! bad
    nlinarith [load two, Nat.mul_lt_mul_of_pos_left bad (show 0 < b by omega)]
  have bound : 2*h+d ≤ 17*h^2 := by omega
  calc
    _ ≤ 2*(2*h+d)^2 := late two
    _ ≤ 2*(17*h^2)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left bound _)
    _ = _ := by ring

theorem room {h b l u : ℕ} (pos : 1 ≤ h)
    (load : b ≤ 578*h^4) (calls : l ≤ 3*h^3 + 2*h^2*b)
    (names : u ≤ 2*h + 4*l) :
    l ≤ 1159*h^6 ∧ u ≤ 4638*h^6 ∧
    3*h^3 + 2*h^2*b + h*l*(u+1) + u + 2 ≤ 6000000*h^13 := by
  have h6 : h^3 ≤ h^6 := Nat.pow_le_pow_right pos (by decide)
  have h1 : h ≤ h^6 := by simpa using Nat.pow_le_pow_right pos (show 1 ≤ 6 by decide)
  have e : 3*h^3 + 2*h^2*b ≤ 1159*h^6 := by
    nlinarith [Nat.mul_le_mul_left (2*h^2) load]
  have f : l ≤ 1159*h^6 := by omega
  have g : u ≤ 4638*h^6 := by omega
  have gu : u+1 ≤ 4639*h^6 := by omega
  have a : h*l*(u+1) ≤ 1159*4639*h^13 := by
    calc
      _ ≤ h*(1159*h^6)*(4639*h^6) :=
        Nat.mul_le_mul (Nat.mul_le_mul_left _ f) gu
      _ = _ := by ring
  have h13 : h^6 ≤ h^13 := Nat.pow_le_pow_right pos (by decide)
  exact ⟨f,g,by omega⟩

#print axioms heavy
#print axioms congestion
#print axioms room
end LastChoice
