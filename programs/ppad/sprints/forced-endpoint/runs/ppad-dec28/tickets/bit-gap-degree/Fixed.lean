import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.IntervalCases

/- The six-order expression on the rounded counts.  Scaling its orders
   by h costs at most 6*h. The polynomial lift is given in profiles.md. -/
namespace GapFixed

abbrev F := ZMod 2

def C (x i : ℕ) : F := (x.choose i : F)

lemma halve (x i : ℕ) : C x (i*2) = C (x/2) i := by
  have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := x) (k := i*2) (p := 2)
  unfold C
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr h,
    Nat.mul_mod_left, Nat.mul_div_cancel _ (by decide : 0 < 2)]
  simp

theorem scale (b x i : ℕ) : C x (i*2^b) = C (x/2^b) i := by
  induction b generalizing x with
  | zero => simp
  | succ b ih =>
    rw [pow_succ, ← Nat.mul_assoc, halve, ih, Nat.div_div_eq_div_mul, Nat.mul_comm 2]

def ans (h a b : ℕ) : F :=
  C a (3*h) + C a (4*h) + (C a (1*h) + C a (2*h)) * (C b (2*h) + C b (4*h))

lemma small (x y : ℕ) (hx : x ≤ 4) (hy : y ≤ 4) :
    ans 1 x y = if 3 ≤ x ∨ (1 ≤ x ∧ 2 ≤ y) then 1 else 0 := by
  interval_cases x <;> interval_cases y <;> decide

def forced (q a b : ℕ) (z : F) : Prop :=
  (3*(a+b) ≤ 4*q+1 → z = 0) ∧ (8*q+2 ≤ 3*(a+b) → z = 1)

theorem large (i a b : ℕ) (h : 2 ≤ 2^i)
    (ha : a ≤ 4*2^i+1) (hb : b ≤ 4*2^i) :
    forced (2*2^i) a b (ans (2^i) a b) := by
  have he : ans (2^i) a b = ans 1 (a/2^i) (b/2^i) := by
    simp only [ans, scale, Nat.mul_one]
  have hpos : 0 < 2^i := by omega
  have ha' : a/2^i ≤ 4 := Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega : a < 5*2^i))
  have hb' : b/2^i ≤ 4 := Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega : b < 5*2^i))
  rw [he, small _ _ ha' hb']
  simp only [Nat.le_div_iff_mul_le hpos]
  unfold forced
  split
  · exact ⟨by omega, fun _ => rfl⟩
  · exact ⟨fun _ => rfl, by omega⟩

theorem two (a b : ℕ) (ha : a ≤ 5) (hb : b ≤ 4) :
    forced 2 a b (C a 4 + C a 2 * (C b 2 + C b 4)) := by
  interval_cases a <;> interval_cases b <;> unfold forced <;> decide

#print axioms scale
#print axioms large
#print axioms two
end GapFixed
