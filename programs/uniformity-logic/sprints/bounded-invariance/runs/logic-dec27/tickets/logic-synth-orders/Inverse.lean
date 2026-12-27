import Std

/- Recovering the true count from the ordered disagreement count.
   No inference about which half is used without the 2*a <= w premise. -/
namespace OrderedPairs

def count (w a : Nat) := 2 * (a * (w - a))

theorem strictly {w a b : Nat} (h : a < b) (hhalf : 2 * b ≤ w) :
    count w a < count w b := by
  let d := b - a
  have hd : 0 < d := by unfold d; omega
  have h₀ : a < w - b := by omega
  have h₁ : a * d < d * (w - b) := by
    rw [Nat.mul_comm a]
    exact Nat.mul_lt_mul_of_pos_left h₀ hd
  unfold count
  apply Nat.mul_lt_mul_of_pos_left _ (by decide)
  calc
    a * (w-a) = a * (w-b) + a * d := by
      rw [← Nat.mul_add]
      congr 1
      unfold d
      omega
    _ < a * (w-b) + d * (w-b) := Nat.add_lt_add_left h₁ _
    _ = b * (w-b) := by
      rw [← Nat.add_mul, show a + d = b by unfold d; omega]

theorem recover {w a b : Nat} (ha : 2*a ≤ w) (hb : 2*b ≤ w)
    (same : count w a = count w b) : a = b := by
  rcases Nat.lt_trichotomy a b with h | h | h
  · exact False.elim ((Nat.ne_of_lt (strictly h hb)) same)
  · exact h
  · exact False.elim ((Nat.ne_of_lt (strictly h ha)) same.symm)

#print axioms strictly
#print axioms recover

end OrderedPairs
