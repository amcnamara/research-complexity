import Std

namespace CubicFaces

-- Exterior degree equation with all cut edges incident to the second part.
theorem triples {a b ends : Nat} (h : 3*a + ends = 3*b) :
    ∃ t, ends = 3*t := by
  exact ⟨b-a, by omega⟩

theorem cap_size {points B t : Nat} (inside : points ≤ B)
    (stubs : 3*t ≤ 3*points) :
    points+7*t ≤ 8*B := by omega

theorem pad {n : Nat} (even : n % 2 = 0) (large : 12 ≤ n) :
    (∃ t, 4 ≤ t ∧ t%2 = 0 ∧ n = 2*t) ∨
    (∃ t, 4 ≤ t ∧ t%2 = 0 ∧ n = 8 + 2*t - 2) := by
  by_cases h : n%4 = 0
  · exact Or.inl ⟨n/2, by omega⟩
  · exact Or.inr ⟨(n-6)/2, by omega⟩

theorem pack {yes no B k n : Nat} (ny : yes ≤ 8*B) (nn : no ≤ 8*B)
    (ey : yes%2 = 0) (en : no%2 = 0) (even : n%2 = 0)
    (large : 16*B*k+12 ≤ n) :
    ∃ extra, extra%2 = 0 ∧ 12 ≤ extra ∧ (yes+no)*k+extra = n := by
  have a := Nat.mul_le_mul_right k (show yes+no ≤ 16*B by omega)
  have b : ((yes+no)*k)%2 = 0 := by
    rw [Nat.mul_mod, show (yes+no)%2 = 0 by omega]
    simp
  exact ⟨n-(yes+no)*k, by omega⟩

-- Partial injection represented by a relation. Every path starts at a
-- point with no incoming arrow. No assumptions on unused components.
section Paths
variable {α β : Type} (E : β → β → Prop) (path : α → Nat → β) (k : Nat)
variable (inj : ∀ {u v z}, E u z → E v z → u = v)
variable (step : ∀ x i, i+1 < k → E (path x i) (path x (i+1)))
variable (start : ∀ x z, ¬ E z (path x 0))
variable (unique : ∀ x y, path x 0 = path y 0 → x = y)

include inj step start unique in
theorem disjoint (x y : α) (i j : Nat) (hi : i < k) (hj : j < k)
    (meet : path x i = path y j) : x = y ∧ i = j := by
  induction i generalizing j with
  | zero =>
    cases j with
    | zero => exact ⟨unique x y meet, rfl⟩
    | succ j =>
      have last := step y j hj
      rw [← meet] at last
      exact False.elim (start x _ last)
  | succ i ih =>
    cases j with
    | zero =>
      have last := step x i hi
      rw [meet] at last
      exact False.elim (start y _ last)
    | succ j =>
      have last := step x i hi
      rw [meet] at last
      have p := inj last (step y j hj)
      obtain ⟨r,s⟩ := ih j (by omega) (by omega) p
      exact ⟨r, congrArg Nat.succ s⟩
end Paths

theorem modulus {a n f b : Nat} (pn : 0 < n) (success : f ≤ b)
    (sparse : 4*(a+1)*b ≤ 3*n) : a*f < n := by
  have ab := Nat.mul_le_mul_left a success
  rw [Nat.mul_assoc, Nat.succ_mul a b] at sparse
  omega

theorem onset {B n f : Nat} (large : 24 ≤ n)
    (rate : 32*B*f < n) : 16*B*f+12 ≤ n := by
  rw [Nat.mul_assoc] at rate ⊢
  omega

#print axioms triples
#print axioms cap_size
#print axioms pad
#print axioms pack
#print axioms disjoint
#print axioms modulus
#print axioms onset
end CubicFaces
