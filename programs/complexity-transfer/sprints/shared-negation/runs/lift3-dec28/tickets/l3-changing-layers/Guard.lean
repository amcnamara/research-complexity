import Mathlib.Data.Nat.Basic

/-! One pair of integer measurements and one polarity per obligation.
No logical claim about the cost of producing the measurements is assumed. -/
namespace Changing

/-- A flag for a lower corner at the true level can only give the true row. -/
theorem row {r a s b : ℕ} {level : ℕ → ℕ → ℕ}
    (inc : ∀ r a s b, r < s → a ≤ b → level r a < level s b)
    (hit : level r a = level s b) (hr : r ≤ s) (ha : a ≤ b) : r = s := by
  by_contra ne
  exact (Nat.ne_of_lt (inc r a s b (by omega) ha)) hit

/-- The positive corner for the same variable cannot fire where a
negative proof needs zero. Only its two one-sided guarantees are used. -/
theorem blocked {r a s b out : ℕ} {level : ℕ → ℕ → ℕ}
    (inc : ∀ r a s b, r < s → a ≤ b → level r a < level s b)
    (gap : r = s → a < b → level r a < level s b)
    (smaller : out < b) (hr : r ≤ s) (test : a ≤ out)
    (flag : level r a = level s b) : False := by
  have lt : a < b := Nat.lt_of_le_of_lt test smaller
  have eq := row inc flag hr (Nat.le_of_lt lt)
  exact (Nat.ne_of_lt (gap eq lt)) flag

/-- Obligations can be any sufficient proof sets, even semantic ones. -/
theorem complete {I : Type} (pred : (I → Bool) → Bool)
    (answer : Bool) (supply : I → Bool) (need : I → Prop)
    (cert : ∀ z, (∀ i, need i → z i = answer) → pred z = answer)
    (guard : ∀ i, need i → supply i = answer) : pred supply = answer :=
  cert supply guard

/-- A local decisive reply absorbs the whole residual computation. -/
theorem glue (lo hi g sign : Bool)
    (l : sign = false → lo = false) (u : sign = true → hi = true)
    (res : lo = false → hi = true → g = sign) :
    (lo || (hi && g)) = sign := by
  cases lo <;> cases hi <;> cases sign <;> simp_all

#print axioms row
#print axioms blocked
#print axioms complete
#print axioms glue
end Changing
