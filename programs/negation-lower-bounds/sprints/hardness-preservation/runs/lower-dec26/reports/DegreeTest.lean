import Std

namespace DegreeTest

/-- Exactness of the two positive lower guards on a specified level. -/
theorem sumGuards (a b u v t : Nat)
    (level : a + b = t) (target : u + v = t) (ha : u ≤ a) (hb : v ≤ b) :
    a = u ∧ b = v := by omega

/-- At the selected row, count the qualifying vertices when the active
    selector is either absent (e = 0) or present (e = 1). -/
theorem rowCount (f i h p e : Nat) (he : e ≤ 1) :
    (f+i+h+1 ≤ f+i+h+e*(p+1) ↔ e = 1) ∧
    f+i+h+1 ≤ f+i+(h+1)+e*(p+1) := by
  rcases (show e = 0 ∨ e = 1 by omega) with h0 | h1
  · simp only [h0, Nat.zero_mul]
    omega
  · subst e
    simp only [Nat.one_mul]
    exact ⟨⟨fun _ => True.intro, fun _ => by omega⟩, by omega⟩

/-- Strictly exceed the bonus on all sites and the range budget
    using just the rectangular sets of rows and offsets. -/
theorem margins (h : Nat) (hh : 4 ≤ h) :
    (2*h)*(2*h+1) < 5*((h-1)*(h+1)) ∧
    3*((2*h)*(2*h+1)) < 4*(5*((h-1)*h)) := by
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le hh
  rw [show 4+a-1 = 3+a by omega]
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, Nat.mul_assoc]
  rw [Nat.mul_left_comm a 2 a]
  omega

#print axioms sumGuards
#print axioms rowCount
#print axioms margins
end DegreeTest
