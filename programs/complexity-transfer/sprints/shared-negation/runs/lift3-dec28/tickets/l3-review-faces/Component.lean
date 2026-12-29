import Std

/-! Component sizes after deleting sockets. Use only the absence of
middle-third unions, with no expansion assumption on smaller sets. -/
namespace FaceReview

private theorem crossing (n : Nat) (xs : List Nat) (a : Nat)
    (small : 3*a < n) (endSum : n ≤ 3*(a + xs.sum)) :
    ∃ l x r, xs = l ++ x :: r ∧
      3*(a + l.sum) < n ∧ n ≤ 3*(a + l.sum + x) := by
  induction xs generalizing a with
  | nil =>
    simp only [List.sum_nil] at endSum
    omega
  | cons x xs ih =>
    by_cases h : n ≤ 3*(a+x)
    · exact ⟨[], x, xs, rfl, by simpa using small, by simpa using h⟩
    · rw [List.sum_cons] at endSum
      obtain ⟨l, y, r, e, below, above⟩ := ih (a+x) (by omega) (by omega)
      refine ⟨x :: l, y, r, by rw [e]; rfl, ?_, ?_⟩ <;> rw [List.sum_cons] <;> omega

/-- It suffices to rule out middle cuts of single components and of
prefixes of any one ordering of the components. -/
theorem giant (n removed : Nat) (sizes : List Nat)
    (mass : sizes.sum + removed = n) (few : 3*removed < n)
    (single : ∀ x ∈ sizes, n ≤ 3*x → 2*n < 3*x)
    (initial : ∀ l r : List Nat, sizes = l ++ r → n ≤ 3*l.sum → 2*n < 3*l.sum) :
    ∃ x ∈ sizes, 2*n < 3*x := by
  obtain ⟨l, x, r, e, below, above⟩ := crossing n sizes 0 (by omega) (by omega)
  have eq : sizes = (l ++ [x]) ++ r := by rw [e, List.append_assoc]; rfl
  have hx : x ∈ sizes := by rw [e]; simp
  have sum : (l ++ [x]).sum = l.sum + x := by
    suffices ∀ a : List Nat, (a ++ [x]).sum = a.sum + x from this l
    intro a
    induction a with
    | nil => simp
    | cons y t ih => simp [ih, Nat.add_assoc]
  have gt := initial (l ++ [x]) r eq (by omega)
  exact ⟨x, hx, single x hx (by omega)⟩

/-- Put the entire exterior on the smaller side of a middle cut inside
the giant. This gives one middle cut in the original graph. -/
theorem pad (n g s : Nat) (sub : g ≤ n) (big : 2*n < 3*g)
    (middle : g ≤ 3*s) (smaller : 2*s ≤ g) :
    n ≤ 3*(s+(n-g)) ∧ 3*(s+(n-g)) ≤ 2*n := by
  omega

/-- The full boundary can add only edges to removed vertices.
Here b is the lifting cutoff and each removed socket has degree at most three. -/
theorem keepGap (b u inside outside : Nat)
    (loss : outside ≤ 3*u) (gap : b + 3*u < inside + outside) :
    b < inside := by
  omega

#print axioms giant
#print axioms pad
#print axioms keepGap
end FaceReview
