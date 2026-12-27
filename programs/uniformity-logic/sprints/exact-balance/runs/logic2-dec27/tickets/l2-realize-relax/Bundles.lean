import Std

/-!
Thin the multiplicities of equal-mass bundles simultaneously.
All inequalities use natural numbers, without truncated subtraction.
-/
namespace Inventory

/-- Each selected count is at most the available count. Its distance
    from the requested proportion k / m is strictly less than one. -/
inductive Selection (k m : Nat) : List Nat → List Nat → Prop where
  | nil : Selection k m [] []
  | cons {x y : Nat} {xs ys : List Nat}
      (sub : y ≤ x) (lower : k * x < m * y + m) (upper : m * y < k * x + m)
      (rest : Selection k m xs ys) : Selection k m (x :: xs) (y :: ys)

private theorem carry {k m : Nat} (le : k ≤ m) (xs : List Nat)
    (r : Nat) (small : r < m) :
    ∃ (ys : List Nat) (s : Nat), Selection k m xs ys ∧ s < m ∧
      m * ys.sum + s = k * xs.sum + r := by
  induction xs generalizing r with
  | nil => exact ⟨[], r, .nil, small, by simp⟩
  | cons x xs ih =>
    let y := (k * x + r) / m
    let t := (k * x + r) % m
    have div : m * y + t = k * x + r := Nat.div_add_mod _ _
    have lt : t < m := Nat.mod_lt _ (by omega)
    have sub : y ≤ x := by
      apply Nat.le_of_not_lt
      intro h
      have a := Nat.mul_le_mul_left m (show x + 1 ≤ y by omega)
      rw [Nat.mul_succ] at a
      have b := Nat.mul_le_mul_right x le
      omega
    obtain ⟨ys, s, sel, sm, total⟩ := ih t lt
    refine ⟨y :: ys, s, .cons sub (by omega) (by omega) sel, sm, ?_⟩
    simp only [List.sum_cons, Nat.mul_add]
    omega

theorem thin {k m : Nat} (pos : 0 < m) (le : k ≤ m)
    (xs : List Nat) (mass : xs.sum = m) :
    ∃ ys : List Nat, Selection k m xs ys ∧ ys.sum = k := by
  obtain ⟨ys, s, sel, sm, total⟩ := carry le xs 0 pos
  rw [mass, Nat.mul_comm k m, Nat.add_zero] at total
  refine ⟨ys, sel, ?_⟩
  rcases Nat.lt_trichotomy ys.sum k with h | h | h
  · have tooSmall := Nat.mul_le_mul_left m (show ys.sum + 1 ≤ k from h)
    rw [Nat.mul_succ] at tooSmall
    omega
  · exact h
  · have tooBig := Nat.mul_le_mul_left m (show k + 1 ≤ ys.sum from h)
    rw [Nat.mul_succ] at tooBig
    omega

#print axioms thin
end Inventory
