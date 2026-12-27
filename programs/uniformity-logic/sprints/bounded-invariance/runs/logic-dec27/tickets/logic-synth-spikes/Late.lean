import Std

namespace Late

/- If any short accepting path can be transplanted into a world
   with an earlier failure, either the selected path is wrong there
   or the whole final true interval is slow on the base. -/
theorem alternative {World : Type} (fast : World → Nat → Prop)
    (first : World → Nat) (base : World) (lo : Nat)
    (plant : ∀ n, lo ≤ n → n < first base → fast base n →
      ∃ v, first v ≤ lo ∧ fast v n) :
    (∃ v n, first v ≤ n ∧ fast v n) ∨
      (∀ n, lo ≤ n → n < first base → ¬fast base n) := by
  by_cases ex : ∃ v n, first v ≤ n ∧ fast v n
  · exact .inl ex
  · refine .inr ?_
    intro n hn hb h
    obtain ⟨v, hv, h'⟩ := plant n hn hb h
    exact ex ⟨v, n, Nat.le_trans hv hn, h'⟩

theorem span (base width left right p : Nat) (positive : 1 ≤ width)
    (size : 2^(p+1) ≤ right + 1 - left) :
    2^p ≤ (base + right * width) - (base + left * width) := by
  rw [Nat.pow_succ] at size
  have nz : 0 < 2^p := by exact Nat.pow_pos (by decide)
  have h : 2^p ≤ right - left := by omega
  have h' := Nat.mul_le_mul h positive
  rw [Nat.mul_one, Nat.sub_mul] at h'
  omega

theorem exponent {M gap a overhead spent p : Nat}
    (size : M ≤ 2^(a + overhead))
    (slots : 2^(a - spent - 1) ≤ gap)
    (budget : (a + overhead) * p ≤ (a - spent - 1) * (p + 1)) :
    M^p ≤ gap^(p+1) := by
  calc
    M^p ≤ (2^(a + overhead))^p := Nat.pow_le_pow_left size p
    _ = 2^((a + overhead) * p) := (Nat.pow_mul ..).symm
    _ ≤ 2^((a - spent - 1) * (p+1)) := Nat.pow_le_pow_right (by decide) budget
    _ = (2^(a - spent - 1))^(p+1) := Nat.pow_mul ..
    _ ≤ gap^(p+1) := Nat.pow_le_pow_left slots (p+1)

#print axioms alternative
#print axioms span
#print axioms exponent
end Late
