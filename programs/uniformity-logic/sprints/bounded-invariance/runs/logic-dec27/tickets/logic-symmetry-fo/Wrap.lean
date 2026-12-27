import Std

namespace RowLinks

/-- Once the vertical edges enumerate the two borders in row order,
    commutation with a wrap forces a +1 increment even if the horizontal
    chains are singletons. No assumption of connectivity is made here. -/
theorem next_row {t : Nat} (f : Nat → Nat)
    (range : ∀ i, i < t → 1 ≤ f i ∧ f i ≤ t)
    (commute : ∀ i, i + 1 < t → f (i + 1) = f i + 1) :
    ∀ i, i < t → f i = i + 1 := by
  have add (j : Nat) : j < t → f j = f 0 + j := by
    induction j with
    | zero => intro; rfl
    | succ j ih =>
      intro h
      rw [commute j h, ih (by omega), Nat.add_assoc]
  intro i hi
  have := (range 0 (by omega)).1
  have := (range (t-1) (by omega)).2
  have := add (t-1) (by omega)
  have := add i hi
  omega

/-- The two marks at the bottom have walked t steps from the origin. -/
theorem width {p q t : Nat} (l r : Nat → Nat)
    (initial : l 0 = p ∧ r 0 = p)
    (step : ∀ i, i < t → l (i + 1) + 1 = l i ∧ r (i + 1) = r i + 1)
    (last : l t = 0 ∧ r t = q) : p = t ∧ q + 1 = 2 * t + 1 := by
  have pos (i : Nat) : i ≤ t → l i + i = p ∧ r i = p + i := by
    induction i with
    | zero => intro; exact initial
    | succ i ih =>
      intro h
      have := ih (by omega)
      have := step i h
      omega
  have := pos t (by omega)
  omega

def size (k t : Nat) := k * ((t + 1) * (2 * t + 1))

theorem cutoff {k : Nat} (hk : 0 < k) (t n : Nat) :
    size k t ≤ size k n ↔ t ≤ n := by
  have mono (i j : Nat) (h : i < j) : size k i < size k j := by
    apply Nat.mul_lt_mul_of_pos_left _ hk
    exact Nat.lt_of_lt_of_le
      (Nat.mul_lt_mul_of_pos_right (Nat.succ_lt_succ h) (by omega : 0 < 2*i+1))
      (Nat.mul_le_mul_left _ (by omega))
  constructor
  · intro h
    by_cases h' : n < t
    · exact False.elim ((Nat.not_lt_of_ge h) (mono n t h'))
    · omega
  · intro h
    rcases Nat.eq_or_lt_of_le h with rfl | h'
    · exact Nat.le_refl _
    · exact Nat.le_of_lt (mono _ _ h')

#print axioms next_row
#print axioms width
#print axioms cutoff
end RowLinks
