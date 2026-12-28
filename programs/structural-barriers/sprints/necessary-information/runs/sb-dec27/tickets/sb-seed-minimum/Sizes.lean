import Widths
import Mathlib.Data.Nat.Log

/-! All rounding is over the natural numbers. The ceiling M is specified by
(M - 1) * t^2 < n^2 ≤ M * t^2. -/
namespace Minimum

structure Sizes (t r q p g n G P Q M : ℕ) : Prop where
  scan : Critical.Params t r q p g
  n_eq : n = 2^(4*t)
  rows : g ≤ G
  row_labels : G ≤ P
  lines : p ≤ P
  slots : G * P ≤ Q
  lead : P ≤ Q
  positions : G * P * Q = n
  supply : M ≤ P * (Q * Q)
  below : (M-1)*t^2 < n^2
  covers : n^2 ≤ M*t^2

theorem assigned (t : ℕ) (large : 12 ≤ t.log2) :
    let r := t.log2
    let q := r/6
    let p := (t-1)/q + 1
    let g := q*(q*2^q)
    let n := 2^(4*t)
    Sizes t r q p g n (2^(r/2)) (2^r) (2^(4*t-r-r/2)) ((n^2-1)/t^2+1) := by
  intro r q p g n
  let G := 2^(r/2)
  let P := 2^r
  let Q := 2^(4*t-r-r/2)
  have hr : 12 ≤ r := large
  have rt : r ≤ t := by unfold r; rw [Nat.log2_eq_log_two]; exact Nat.log_le_self 2 _
  have ht : 0 < t := by omega
  have lo : P ≤ t := Nat.log2_self_le ht.ne'
  have hi : t < P*2 := by unfold P; rw [← pow_succ]; exact Nat.lt_log2_self
  have q2 : 2 ≤ q := by unfold q; omega
  have scan : Critical.Params t r q p g := ⟨⟨by omega,rt⟩,rfl,rfl,rfl⟩
  have lines : p ≤ P := by
    apply (Nat.div_lt_iff_lt_mul (show 0 < q by omega)).mpr
    exact lt_of_lt_of_le (by omega : t-1 < P*2) (Nat.mul_le_mul_left P q2)
  have rows : g ≤ G := by
    have hq : q ≤ 2^q := Nat.lt_two_pow_self.le
    calc
      g ≤ 2^q*(2^q*2^q) := Nat.mul_le_mul hq (Nat.mul_le_mul_right _ hq)
      _ = 2^(q+(q+q)) := by rw [pow_add,pow_add]
      _ ≤ G := Nat.pow_le_pow_right (by decide) (by unfold q; omega)
  have gp : G ≤ P := Nat.pow_le_pow_right (by decide) (by omega)
  have square : G^2 ≤ P := by
    unfold G P
    rw [← pow_mul]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have slots : G * P ≤ Q := by
    unfold G P Q
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have lead : P ≤ Q := (Nat.le_mul_of_pos_left _ (Nat.two_pow_pos (r/2))).trans slots
  have grid : G * P * Q = n := by
    unfold G P Q n
    rw [← pow_add,← pow_add,show r/2+r+(4*t-r-r/2) = 4*t by omega]
  have nt : n^2 ≤ P*(Q*Q)*t^2 := by
    calc
      n^2 = P*(Q*Q)*(P*G^2) := by rw [← grid]; ring
      _ ≤ _ := Nat.mul_le_mul_left _ (by
        rw [sq t]
        exact Nat.mul_le_mul lo (square.trans lo))
  have pos : 0 < n^2 := by unfold n; positivity
  have t2 : 0 < t^2 := by positivity
  have enough : (n^2-1)/t^2+1 ≤ P*(Q*Q) :=
    (Nat.div_lt_iff_lt_mul t2).mpr (by omega)
  refine ⟨scan,rfl,rows,gp,lines,slots,lead,grid,enough,?_,?_⟩
  · rw [Nat.add_sub_cancel]
    exact (Nat.div_mul_le_self (n^2-1) _).trans_lt (by omega)
  have a : (n^2-1)/t^2 < (n^2-1)/t^2+1 := Nat.lt_succ_self _
  have b := (Nat.div_lt_iff_lt_mul t2).mp a
  omega

namespace Sizes
variable {t r q p g n G P Q M : ℕ} (h : Sizes t r q p g n G P Q M)
include h

theorem row_pos : 0 < g := by
  have qp := h.scan.levels.1
  rw [h.scan.width]
  positivity

theorem charge (ℓ : ℕ) (bound : ℓ ≤ 2^(p*g)) :
    2*(p*g) ≤ n ∧
    Critical.Params.inventory n (p*g) g p ℓ * (1+r) ≤ 200*2^n*t :=
  ⟨h.scan.room.1.trans_eq h.n_eq.symm,h.scan.gates n ℓ h.n_eq bound⟩
end Sizes

#print axioms assigned
#print axioms Sizes.charge
end Minimum
