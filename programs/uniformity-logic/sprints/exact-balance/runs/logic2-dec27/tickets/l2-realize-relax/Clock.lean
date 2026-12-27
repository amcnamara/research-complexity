import Mathlib.Data.Nat.ModEq

namespace Schedule

/-- The size polynomial on the positive word index. -/
def size (c d j : ℕ) := 2 * c * (2 * (j + 2) + (j + 2)^d)^2

theorem preserve {p j j' : ℕ} (c d : ℕ) (h : j ≡ j' [MOD p]) :
    size c d j ≡ size c d j' [MOD p] := by
  have ht := h.add_right 2
  exact (((ht.mul_left 2).add (ht.pow d)).pow 2).mul_left (2*c)

/-- A raw payload block can supply any required index residue. -/
theorem hit (base target p m : ℕ) (pos : 0 < p) (wide : p ≤ 2^m) :
    ∃ x : ℕ, x < 2^m ∧ base+x ≡ target [MOD p] := by
  let d := target % p + p - base % p
  have eq : base % p + d = target % p + p := by
    have := Nat.mod_lt base pos
    unfold d
    omega
  refine ⟨d % p, Nat.lt_of_lt_of_le (Nat.mod_lt d pos) wide, ?_⟩
  have left : base ≡ base % p [MOD p] := (Nat.mod_mod _ _).symm
  have right : d % p ≡ d [MOD p] := Nat.mod_mod _ _
  have step := left.add right
  rw [eq] at step
  exact step.trans (by unfold Nat.ModEq; simp)

/-- After reducing the other directions modulo the abundant mass w,
    there is enough of this direction to fill the target exactly. -/
theorem fill {w n N a r z : ℕ} (pos : 0 < w) (abundant : n ≤ z)
    (capacity : a + w*r ≤ n) (same : N ≡ n [MOD w]) (rest : a ≡ N [MOD w]) :
    ∃ y : ℕ, r ≤ y ∧ y ≤ z ∧ a + w*y = n := by
  have eq : a % w = n % w := rest.trans same
  have dn := Nat.mod_add_div n w
  have da := Nat.mod_add_div a w
  have lo : a / w + r ≤ n / w := by
    apply Nat.le_of_not_lt
    intro h
    have := Nat.mul_lt_mul_of_pos_left h pos
    rw [Nat.mul_add] at this
    omega
  refine ⟨n/w - a/w, by omega, ?_, ?_⟩
  · exact (Nat.sub_le _ _).trans ((Nat.div_le_self n w).trans abundant)
  · rw [Nat.mul_sub]
    omega

#print axioms preserve
#print axioms hit
#print axioms fill
end Schedule
