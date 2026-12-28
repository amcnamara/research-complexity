import Std

namespace PairVotes
variable {V : Type} (E : V → V → Prop)

/-- Every pair in layer three has parents in layer two. A point covering
the second layer would close a length-five walk through any lateral edge. -/
theorem lateral_cannot_cover
    (reverse : ∀ x y, E x y → E y x)
    (odd : ∀ a b x y d, E a b → E b x → E x y → E y d → E d a → False)
    (B C : V → Prop)
    (parent : ∀ x, C x → ∃ b, B b ∧ E b x)
    (lateral : ∃ x y, C x ∧ C y ∧ E x y) :
    ¬ ∃ z, ∀ b, B b → E z b := by
  rintro ⟨z, all⟩
  obtain ⟨x, y, hx, hy, xy⟩ := lateral
  obtain ⟨b, hb, bx⟩ := parent x hx
  obtain ⟨d, hd, dy⟩ := parent y hy
  exact odd z b x y d (all b hb) bx xy (reverse _ _ dy) (reverse _ _ (all d hd))

/-- Each main piece supplies b votes on m vertices. The correction has
v votes on c vertices. The i isolates contribute j votes. -/
theorem fill (n i j b m c v q : Nat)
    (large : 4100 ≤ n) (iso : i ≤ 3) (js : j ≤ i)
    (rate : 3*m ≤ 5*b) (cost : c ≤ 667) (size : v ≤ c)
    (even : 2*(n/2) = n) (division : q*b = n/2-j-v) :
    ∃ tail, 9 ≤ tail ∧ i+c+q*m+tail = n ∧ 2*(j+v+q*b) = n := by
  have h := Nat.mul_le_mul_left q rate
  rw [Nat.mul_left_comm q 3, Nat.mul_left_comm q 5] at h
  exact ⟨n-i-c-q*m, by omega, by omega, by omega⟩

/-- A disagreement in the interaction count changes exact half even though
both separate column totals in this family agree. -/
theorem separation (k : Nat) (range : 21 ≤ k) :
    2*(6*k) = 12*k ∧ 2*(6*k-24) ≠ 12*k := by omega

#print axioms lateral_cannot_cover
#print axioms fill
#print axioms separation
end PairVotes
