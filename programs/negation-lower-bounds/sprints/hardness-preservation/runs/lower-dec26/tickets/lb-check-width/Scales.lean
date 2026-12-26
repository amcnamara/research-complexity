import Std

namespace WidthCheck

/-- A signed lower threshold can lie below the weight already fixed at
the core. Count the other positions with multiplicities. -/
theorem baseline {a f yes no d : Int} (hy : 0 ≤ yes)
    (accept : a ≤ f + yes) (reject : f + no ≤ a + d) :
    max 0 (a-f) ≤ yes ∧ no ≤ max 0 (a-f) + d := by omega

def limit (B H w d : Nat) := min w (B*B / (256*H*(d+1)))

/-- One choice of shortened term length works through the change of scale.
The two resulting inequalities are the witness budget and the width cap. -/
theorem scales {B H w d : Nat} (hH : 0 < H) (large : 8*H*w ≤ B)
    (positive : 0 < limit B H w d) :
    let v := limit B H w d
    let u := B / (4*H*v)
    0 < u ∧ 2*u*v ≤ B/H ∧ 32*(d+1) ≤ u*B := by
  let v := limit B H w d
  let z := 4*H*v
  let u := B/z
  have hv : 0 < v := positive
  have hw : v ≤ w := Nat.min_le_left _ _
  have hz : 0 < z := Nat.mul_pos (Nat.mul_pos (by decide) hH) hv
  have twice : 2*z ≤ B := by
    have h := Nat.le_trans (Nat.mul_le_mul_left (8*H) hw) large
    unfold z
    rw [← Nat.mul_assoc, ← Nat.mul_assoc]
    exact h
  have hu : 0 < u := (Nat.le_div_iff_mul_le hz).mpr (by omega)
  have fit : u*z ≤ B := Nat.div_mul_le_self _ _
  have cover : B ≤ 2*u*z := by
    have h := (Nat.div_lt_iff_lt_mul hz).mp (show B/z < u+1 by exact Nat.lt_succ_self _)
    exact Nat.le_trans (Nat.le_of_lt h) (Nat.mul_le_mul_right z (by omega))
  have hd : 0 < 256*H*(d+1) := Nat.mul_pos (Nat.mul_pos (by decide) hH) (by omega)
  have block := (Nat.le_div_iff_mul_le hd).mp
    (show v ≤ B*B/(256*H*(d+1)) from Nat.min_le_right _ _)
  refine ⟨hu, (Nat.le_div_iff_mul_le hH).mpr ?_, ?_⟩
  · change 2*u*v*H ≤ B
    calc
      2*u*v*H ≤ 4*u*v*H :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide)))
      _ = u*z := by unfold z; ac_rfl
      _ ≤ B := fit
  · apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos (show 0 < 2 by decide) hz)
    change 2*z*(32*(d+1)) ≤ 2*z*(u*B)
    calc
      2*z*(32*(d+1)) = v*(256*H*(d+1)) := by
        unfold z
        rw [show 256 = 2*4*32 by decide]
        ac_rfl
      _ ≤ B*B := block
      _ ≤ 2*u*z*B := Nat.mul_le_mul_right _ cover
      _ = 2*z*(u*B) := by ac_rfl

/-- The scale is fixed at the gate before the rejecting pattern is known. -/
def radius (B u t : Nat) := if 32*t ≤ u*B then u else (t+1)/2

theorem price {B u t d : Nat} (hB : 16 ≤ B) (hu : 0 < u)
    (budget : 32*(d+1) ≤ u*B) :
    0 < radius B u t ∧ t+d ≤ B/4 * radius B u t ∧ 4 * 4^(B/4) ≤ 2^B := by
  have h : 4 * 4^(B/4) ≤ 2^B := by
    rw [show 4 = 2^2 by decide, ← Nat.pow_mul, ← Nat.pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  refine ⟨?_, ?_, h⟩
  · unfold radius
    split <;> omega
  · unfold radius
    split
    · have a := Nat.mul_le_mul_left u (show B ≤ 16*(B/4) by omega)
      rw [Nat.mul_left_comm, Nat.mul_comm u (B/4)] at a
      omega
    · have a := Nat.mul_le_mul_right ((t+1)/2) (show 4 ≤ B/4 by omega)
      omega

/-- A uniform deterministic gap of at most 1/8 is incompatible with
two-thirds pointwise success when both test laws have contamination ≤ 1/16.
All five masses use the same denominator T. -/
theorem incompatible {T pos neg py pn : Nat} (nonempty : 0 < T)
    (sparse : 15*T ≤ 16*pos) (dense : 16*neg ≤ T)
    (yes : 2*pos ≤ 3*py) (no : 3*pn ≤ T+2*neg)
    (small : 8*py ≤ 8*pn + T) : False := by omega

#print axioms baseline
#print axioms scales
#print axioms price
#print axioms incompatible
end WidthCheck
