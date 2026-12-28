import Mathlib.Data.Nat.Log

/- Selector capacities assuming the stated incidence bound. Upper and
   lower ends of the subsequence have different inclusion rules. -/
namespace WindowCeilings

-- Ceiling of (D+1)/w. D=0 still uses one interval.
theorem intervals (D w c H : ℕ) (hw : 0 < w)
    (hc : c ≤ H) (room : 2^c * (D+1) ≤ 2^H * w) :
    Nat.clog 2 ((D+w)/w) + c ≤ H := by
  have e : 2^H = 2^c * 2^(H-c) := by
    rw [← Nat.pow_add, Nat.add_sub_cancel' hc]
  rw [e, Nat.mul_assoc] at room
  have h := Nat.le_of_mul_le_mul_left room (Nat.pow_pos (by decide))
  have div : (D+w)/w ≤ 2^(H-c) := by
    apply Nat.le_of_lt_succ
    apply (Nat.div_lt_iff_lt_mul hw).mpr
    rw [Nat.succ_mul]
    omega
  have le := Nat.clog_mono_right 2 div
  rw [Nat.clog_pow 2 _ (by decide)] at le
  omega


theorem allOrders (D v : ℕ) (big : 16384 ≤ v) (inc : 1200*(D+1) ≤ v) :
    Nat.clog 2 ((D+7)/7) + 17 ≤ Nat.clog 2 (16*v) := by
  have h := Nat.le_pow_clog (b := 2) (by decide) (16*v)
  apply intervals _ _ _ _ (by decide)
  · apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    omega
  · omega

theorem subsequence (D v j : ℕ) (big : 16384 ≤ v) (inc : 1200*(D+1) ≤ v)
    (lo : 2^(j-1) < v) (hi : 128*v ≤ 75*2^j) :
    Nat.clog 2 ((D+8)/8) + 18 ≤ Nat.clog 2 (16*v) := by
  let H := Nat.clog 2 (16*v)
  have h : 16*v ≤ 2^H := Nat.le_pow_clog (by decide) _
  have hj : 0 < j := by
    by_contra hn
    have : j = 0 := by omega
    subst j
    simp at hi
    omega
  have p : 2^j = 2^(j-1)*2 := by rw [← Nat.pow_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hj]
  have less : 2^(j+4) < 2^(H+1) := by rw [Nat.pow_add, Nat.pow_succ 2 H]; omega
  have jp : j+4 ≤ H := by
    exact Nat.le_of_lt_succ ((Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp less)
  have cap := Nat.pow_le_pow_right (by decide : 0 < 2) jp
  rw [Nat.pow_add] at cap
  change Nat.clog 2 _ + 18 ≤ H
  apply intervals _ _ _ _ (by decide)
  · apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    omega
  · omega

#print axioms allOrders
#print axioms subsequence
end WindowCeilings
