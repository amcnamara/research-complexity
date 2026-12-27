import Std

namespace CutCount

def squares (xs : List Nat) : Nat := (xs.map (fun x => x*x)).sum

theorem twice_product (a b : Nat) : 2*a*b ≤ a*a + b*b := by
  have h (u v : Nat) (le : u ≤ v) : 2*u*v ≤ u*u + v*v := by
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le le
    simp only [Nat.mul_add, Nat.add_mul]
    rw [Nat.mul_comm d u, Nat.mul_assoc, Nat.mul_assoc]
    omega
  rcases Nat.le_total a b with le|le
  · exact h a b le
  · rw [Nat.mul_assoc, Nat.mul_comm a b, ← Nat.mul_assoc, Nat.add_comm]
    exact h b a le

theorem quadratic (xs : List Nat) (a b : Nat) :
    2*a*b*xs.sum ≤ xs.length*(a*a) + (b*b)*squares xs := by
  induction xs with
  | nil => simp [squares]
  | cons x xs ih =>
    have h := twice_product a (b*x)
    have m : (b*x)*(b*x) = b*b*(x*x) := by ac_rfl
    rw [m, ← Nat.mul_assoc (2*a)] at h
    change 2*a*b*(x + xs.sum) ≤ (xs.length+1)*(a*a) + (b*b)*(x*x + squares xs)
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_add]
    omega

theorem cauchy (xs : List Nat) : xs.sum * xs.sum ≤ xs.length * squares xs := by
  by_cases h : xs.length = 0
  · simp [List.length_eq_zero_iff.mp h]
  have ih := quadratic xs xs.sum xs.length
  have m : 2*xs.sum*xs.length*xs.sum = 2*(xs.length*(xs.sum*xs.sum)) := by ac_rfl
  rw [m, Nat.mul_assoc xs.length xs.length] at ih
  exact Nat.le_of_mul_le_mul_left (show xs.length*(xs.sum*xs.sum) ≤
    xs.length*(xs.length*squares xs) by omega) (Nat.pos_of_ne_zero h)

/-- Counts of selected centers over consecutive blocks on one cycle.
    The energy premise is bounded using all words, including other cycles. -/
theorem transfer (zs : List Nat) (r hit K M : Nat)
    (counts : zs.sum = r*hit) (energy : squares zs ≤ K*M) :
    (r*hit)*(r*hit) ≤ zs.length*(K*M) := by
  rw [← counts]
  exact Nat.le_trans (cauchy zs) (Nat.mul_le_mul_left _ energy)

#print axioms cauchy
#print axioms transfer
end CutCount
