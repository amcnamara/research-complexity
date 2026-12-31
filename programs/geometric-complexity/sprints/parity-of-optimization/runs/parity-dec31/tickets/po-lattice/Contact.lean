import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Arithmetic at the explicit translated tie in the losing-edge example.
H and S are the published scales. u is the scaled address margin.
a is the initial tied score. The variable r is the contact score. -/
namespace LosingContact

def side (J : ℚ) : ℚ := if J = 0 then -1 else 1

theorem contact {M H S u a J : ℚ} (hm : 1 ≤ M) (hh : 0 < H) (hs : H < S)
    (hu : 6*S ≤ u) (upper : u ≤ M*H) (scale : 8*S ≤ M*H)
    (hj : J = 0 ∨ J = S) (ha : -2*S < a) (gap : a ≤ J-2*H) :
    let r := (8*M*J-2*u)/(8*M+side J)
    0 < r-a ∧ r-a < 3*S ∧ 0 < |r| ∧ |r| ≤ S ∧
      2*(4*M*(J-r)-u) = |r| ∧ |r|/2 < u := by
  have sp : 0 < S := hh.trans hs
  have up : 0 < u := by linarith
  have mp : 0 < M := by linarith
  have lower : -1 ≤ side J := by unfold side; split <;> norm_num
  have pos : 0 < 8*M+side J := by linarith
  let r := (8*M*J-2*u)/(8*M+side J)
  have exactr : r*(8*M+side J) = 8*M*J-2*u := div_mul_cancel₀ _ pos.ne'
  have sign : 0 < |r| ∧ |r| = side J*r := by
    rcases hj with h | h
    · have neg : r < 0 := (div_lt_iff₀ pos).mpr (by rw [h]; linarith)
      rw [abs_of_neg neg, show side J = -1 by simp [side, h]]
      constructor <;> linarith
    · have positive : 0 < r := by
        apply div_pos _ pos
        rw [h]
        nlinarith [mul_lt_mul_of_pos_left hs mp]
      rw [abs_of_pos positive, show side J = 1 by simp [side, h, sp.ne']]
      constructor <;> linarith
  have cap : 2*(4*M*(J-r)-u) = |r| := by nlinarith [sign.2]
  have dist : J-H < r := by
    apply (lt_div_iff₀ pos).mpr
    rcases hj with h | h
    · rw [show side J = -1 by simp [side, h], h]
      nlinarith
    · rw [show side J = 1 by simp [side, h, sp.ne'], h]
      nlinarith
  have below : r < J := by
    by_contra hh1
    have hle : 0 ≤ r-J := sub_nonneg.mpr (le_of_not_gt hh1)
    nlinarith [sign.1, mul_nonneg mp.le hle]
  have bounds : |r| ≤ S := abs_le.mpr (by rcases hj with h | h <;> constructor <;> linarith)
  have move : r-a < 3*S := by rcases hj with h | h <;> linarith
  exact ⟨by change 0 < r-a; linarith, move, sign.1, bounds, cap, by change |r|/2 < u; linarith⟩

#print axioms contact
end LosingContact
