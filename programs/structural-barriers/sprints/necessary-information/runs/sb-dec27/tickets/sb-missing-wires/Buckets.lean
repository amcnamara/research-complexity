import Mask

/-! Arithmetic of the first successful chunk construction. -/

namespace PartialRead

def stages (m q : ℕ) := (m+q-1)/q

theorem public_layout {n m b : ℕ} (hm : 1 ≤ m) (hb : 8 ≤ b)
    (least : ∀ j, n ≤ 2^j * m → b ≤ j) :
    let q := b/4
    let p := stages m q
    let c := p*q*(q*2^q)
    2 ≤ q ∧ m ≤ p*q ∧ (1+b)*p ≤ (1+b)+9*m ∧ 2*c < n := by
  intro q p c
  have hq : 2 ≤ q := by unfold q; omega
  have up : p*q ≤ m+q-1 := Nat.div_mul_le_self _ _
  have enough : m+q-1 < (p+1)*q := (Nat.div_lt_iff_lt_mul (by omega : 0 < q)).mp
    (show (m+q-1)/q < p+1 from Nat.lt_succ_self p)
  rw [add_mul,one_mul] at enough
  have pos : 0 < p := Nat.pos_of_ne_zero (by intro zero; rw [zero,zero_mul] at enough; omega)
  have pm : p ≤ m := by
    have le := Nat.mul_le_mul_left (p-1) (show 1 ≤ q by omega)
    rw [mul_one,Nat.sub_mul,one_mul] at le
    omega
  have gap : 2^(b-1)*m < n := lt_of_not_ge fun h =>
    (not_le_of_gt (show b-1 < b by omega)) (least _ h)
  refine ⟨hq,by omega,?_,?_⟩
  · have factor : 1+b ≤ 9*q := by unfold q; omega
    have le := Nat.mul_le_mul_right (p-1) factor
    rw [Nat.mul_sub,Nat.mul_sub,mul_one,mul_one,mul_assoc,Nat.mul_comm q p] at le
    omega
  have scale : 2 * (q*(q*2^q)) ≤ 2^(b-1) := by
    have le := (Nat.lt_two_pow_self (n := q)).le
    calc
      _ ≤ 2 * (2^q*(2^q*2^q)) := by gcongr
      _ = 2^(q+(q+q)+1) := by rw [pow_succ,pow_add,pow_add]; exact mul_comm _ _
      _ ≤ 2^(b-1) := Nat.pow_le_pow_right (by decide) (by unfold q; omega)
  apply lt_of_le_of_lt _ gap
  have fee := Nat.mul_le_mul scale pm
  unfold c
  convert fee using 1
  ring

/-- A run of R failures has fraction at most 1/2.
Thus even the last child has fraction at most 1 / 2^q. -/
theorem last_bucket (R q : ℕ) (pos : 0 < R) :
    (1 - 1/(R:ℝ))^(q*R) ≤ 1/(2:ℝ)^q := by
  let x : ℝ := 1/(R:ℝ)
  have hx : 0 < x := by unfold x; positivity
  have lo : 0 ≤ 1-x := sub_nonneg.mpr
    ((div_le_iff₀ (by positivity : (0:ℝ) < R)).mpr (by simpa using
      (show (1:ℝ) ≤ R by exact_mod_cast pos)))
  have extra : (2:ℝ) ≤ (1+x)^R := by
    have e := one_add_mul_le_pow (by linarith : -2 ≤ x) R
    have h : (R:ℝ)*x = 1 := by unfold x; field_simp
    linarith
  have one : (1-x)^R * (1+x)^R ≤ 1 := by
    rw [← mul_pow]
    exact pow_le_one₀ (mul_nonneg lo (by linarith)) (by nlinarith)
  have half : (1-x)^R ≤ 1/2 := by
    linarith only [one,mul_le_mul_of_nonneg_left extra (pow_nonneg lo R)]
  rw [Nat.mul_comm q R,pow_mul,show (1:ℝ)/2^q = (1/2:ℝ)^q by rw [div_pow, one_pow]]
  exact pow_le_pow_left₀ (pow_nonneg lo R) half q

theorem leaf_bound {p q m n : ℕ} (size : ℕ → ℕ) (root : size 0 = 2^n)
    (shrink : ∀ j < p, size (j+1)*2^q ≤ size j)
    (cover : m ≤ p*q) (small : m ≤ n) : size p ≤ 2^(n-m) := by
  have path (j : ℕ) (le : j ≤ p) : size j * 2^(j*q) ≤ 2^n := by
    induction j with
    | zero => simp [root]
    | succ j ih =>
      rw [Nat.succ_mul,Nat.add_comm (j*q),pow_add,← mul_assoc]
      exact (Nat.mul_le_mul_right _ (shrink j le)).trans (ih (by omega))
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos m)
  rw [Nat.pow_sub_mul_pow 2 small]
  exact (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) cover)).trans (path p le_rfl)

#print axioms public_layout
#print axioms last_bucket
#print axioms leaf_bound
end PartialRead
