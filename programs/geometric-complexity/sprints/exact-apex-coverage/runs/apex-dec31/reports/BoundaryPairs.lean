import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card

namespace BoundaryPairs

/-- At a comparison a silent tie forces equal signed height slopes. -/
theorem equalCross {p n q r dp dn dq dr : ℝ}
    (eq : p - n = q - r) (flat : p + r = q + n → dp + dr = dq + dn) :
    dp - dn = dq - dr := by
  have := flat (by linarith)
  linarith

/-- Each affine exclusion with a nonzero coefficient costs just one
    forbidden scalar. The same integer works for every patch. -/
theorem avoid (s : Finset ℝ) :
    ∃ n : ℕ, n ≤ s.card ∧ (n : ℝ) ∉ s := by
  classical
  by_contra! h
  have sub : (Finset.range (s.card + 1)).image (fun n : ℕ => (n : ℝ)) ⊆ s := by
    intro a ha
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp ha
    exact h i (Nat.le_of_lt_succ (Finset.mem_range.mp hi))
  have hc := Finset.card_le_card sub
  rw [Finset.card_image_of_injective _ (by
        intro a b (hab : (a : ℝ) = (b : ℝ))
        exact_mod_cast hab), Finset.card_range] at hc
  omega

theorem avoidAffine {c a b : ℝ} (ha : a ≠ 0) (hc : c ≠ -b / a) :
    b + c * a ≠ 0 := by
  intro eq
  exact hc ((eq_div_iff ha).2 (by linarith))

/-- A later tie cannot stay flat with a live accumulator. -/
theorem laterTie {u v a c : ℝ} (ha : a ≠ 0)
    (hc : c ≠ -(u-v) / a) : u + c * a ≠ v := by
  have h := avoidAffine ha hc
  intro eq
  exact h (by linarith)

/-- At a slot pair the accumulator keeps every earlier mark and
    records any first nonzero derivative. -/
theorem retain {a d c : ℝ} (hc : d ≠ 0 → c ≠ -a / d) :
    a + c * d = 0 ↔ a = 0 ∧ d = 0 := by
  by_cases hd : d = 0
  · simp [hd]
  · simp [hd, avoidAffine hd (hc hd)]

/-- A patch with a tight nonzero slope either has a jump already,
    or the selected derivative is nonzero. -/
theorem marked {u v du dv d : ℝ}
    (pickL : u = 0 → d = du) (pickR : v = 0 → d = dv)
    (hit : (u = 0 ∧ du ≠ 0) ∨ (v = 0 ∧ dv ≠ 0)) : d ≠ 0 := by
  rcases hit with ⟨e, h⟩ | ⟨e, h⟩
  · exact (pickL e).symm ▸ h
  · exact (pickR e).symm ▸ h

/-- A patch cannot be covered by one last comparison if its other
    coordinates are fixed and its free raw coordinate can vary, yet
    the same coefficient must be nonzero on another wall. -/
theorem freeCoordinate {c x y b : ℝ} (diff : x ≠ y)
    (hx : c*x + b = 0) (hy : c*y + b = 0) : c = 0 := by
  have h : c*(x-y) = 0 := by rw [mul_sub]; linarith
  exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr diff)

/-- Two different integral changes in a singleton or a pair position
    cannot turn a Boolean label into a different one after doubling. -/
theorem parity {x y z : ℤ} (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (eq : x + 2*z = y) : x = y ∧ z = 0 := by omega

/-- Saving by replacement after removing j pairs. -/
theorem necessary {r t j a : ℕ} (hjt : j ≤ t)
    (minimal : r + t ≤ r + (t-j) + a + 1) : j ≤ a + 1 := by omega

/-- Count the capacity of the tree used in (6). The allowance on a path
    doubles at an identically vanishing gap. With no pairs it stays zero. -/
inductive Tree : ℕ → ℕ → ℕ → Prop where
  | leaf {b n} : n ≤ b → Tree b 0 n
  | split {b d i j} : Tree b d i → Tree b d j → Tree b (d+1) (i+j)
  | stop {b d i} : Tree b d i → Tree b (d+1) (i+1)
  | flat {b d i} : Tree (b+b) d i → Tree b (d+1) i

theorem capacity {b d n : ℕ} (tree : Tree b d n) :
    (0 < b → n ≤ b * 2^d) ∧ (b = 0 → 2*n ≤ 2^d) := by
  induction tree with
  | leaf h => simp only [pow_zero, mul_one]; omega
  | split _ _ hi hj =>
    rw [pow_succ, ← mul_assoc]
    exact ⟨fun hb => by have := hi.1 hb; have := hj.1 hb; omega,
      fun hb => by have := hi.2 hb; have := hj.2 hb; omega⟩
  | @stop b d n _ ih =>
    rw [pow_succ, ← mul_assoc]
    constructor
    · intro hb
      have hp : 0 < b * 2^d := Nat.mul_pos hb (by exact Nat.pow_pos (by decide))
      have := ih.1 hb
      omega
    · intro hb
      have hp : 0 < (2:ℕ)^d := Nat.pow_pos (by decide)
      have := ih.2 hb
      omega
  | flat _ ih =>
    rw [pow_succ, ← mul_assoc]
    constructor
    · intro hb
      have ub := ih.1 (by omega)
      rw [add_mul] at ub
      omega
    · intro hb
      have := ih.2 (by omega)
      omega

#print axioms capacity

#print axioms equalCross
#print axioms avoid
#print axioms avoidAffine
#print axioms laterTie
#print axioms retain
#print axioms marked
#print axioms freeCoordinate
#print axioms parity
#print axioms necessary
end BoundaryPairs
