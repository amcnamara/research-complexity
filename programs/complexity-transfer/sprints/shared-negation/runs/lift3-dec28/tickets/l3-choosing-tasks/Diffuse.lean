import Mathlib.Data.Nat.Basic

namespace Diffuse

/-- A root detects an ambiguous site in exactly its connected set. -/
theorem root {α : Type} (i : α) (inside multiple : α → Prop)
    (reach : α → α → Prop)
    (same : ∀ j, reach i j ↔ inside j) :
    (∃ j, reach i j ∧ multiple j) ↔ ∃ j, inside j ∧ multiple j := by
  simp only [same]

theorem broadcast {α : Type} (root v : α) (inside marker : α → Prop)
    (reach : α → α → Prop)
    (same : ∀ i, reach v i ↔ inside i)
    (unique : ∀ i, inside i → marker i → i = root)
    (member : inside root) :
    (∃ i, reach v i ∧ marker i) ↔ marker root := by
  constructor
  · rintro ⟨i,r,m⟩
    rwa [← unique i ((same i).mp r) m]
  · exact fun h => ⟨root,(same root).mpr member,h⟩

theorem monotone (u v a b : ℕ) (lt : u < v) (x : a ≤ 1) (y : b ≤ 1) :
    u+a ≤ v+b ∧ u-a ≤ v-b := by omega

theorem nearby (R L d f a : ℕ) (band : R < L+d)
    (plus : L+f ≤ R+a) (minus : L+a ≤ R+f) :
    f < a+d ∧ a < f+d := by omega

theorem capacity (x n g k : ℕ) (owners : 16*n ≤ x)
    (cap : 1+x/g ≤ 64*k) (pos : 0 < g) :
    1+(x+2*n)/(96*g) ≤ k := by
  have r := Nat.lt_mul_div_succ x pos
  have z := Nat.mul_le_mul_left g cap
  rw [Nat.add_comm 1] at z
  have t : x < g*(64*k) := by omega
  rw [← Nat.mul_assoc, Nat.mul_comm g 64] at t
  rw [Nat.add_comm 1]
  apply Nat.succ_le_of_lt
  rw [Nat.div_lt_iff_lt_mul (by omega : 0 < 96*g)]
  rw [Nat.mul_comm k, Nat.mul_assoc 96]
  rw [Nat.mul_assoc 64] at t
  omega

theorem missing (a b c d : ℕ) (start : a ≤ 1) (finish : 1 ≤ b)
    (left : a=1 → c=1) (right : b=1 → d=1)
    (notBoth : ¬(c=1 ∧ d=1)) : a < b := by omega

theorem correct (R v a s N : ℕ) (small : s ≤ 6) (low : a ≤ R)
    (high : R < a+v) (room : R ≤ N) :
    R+s+(N-a+(6-s)) = N+6+(R-a) ∧
    R+s+(N-a+(6-s)) < N+6+v := by omega

#print axioms root
#print axioms broadcast
#print axioms monotone
#print axioms nearby
#print axioms capacity
#print axioms missing
#print axioms correct
end Diffuse
