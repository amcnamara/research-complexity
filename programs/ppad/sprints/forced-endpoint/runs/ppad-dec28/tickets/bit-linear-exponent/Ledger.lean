import Mathlib.Data.Nat.Basic

namespace LinearLedger

/-- Track restrictions of the retained span to hidden records.
The arguments count splits, current dimension, heavy records and sparse records.
The last sparse set may overshoot the stopping threshold. -/
inductive Prefix (w R K : ℕ) : ℕ → ℕ → ℕ → ℕ → Prop where
  | start : Prefix w R K 0 0 0 0
  | split {l s a b t : ℕ} : Prefix w R K l s a b → t ≤ s + w →
      Prefix w R K (l+1) t a b
  | heavy {l s a b i t : ℕ} : Prefix w R K l s a b → 0 < i →
      t + (R*i+1) ≤ s + w → Prefix w R K l t (a+i) b
  | sparse {l s a b i t : ℕ} : Prefix w R K l s a b → b < K → i < K →
      t ≤ s → Prefix w R K l t a (b+i)

variable {w R K l s a b : ℕ}

/-- Each supported space has dimension strictly larger than R per record.
The +1 from integrality holds per heavy event, not per record. -/
theorem paid (hw : 1 ≤ w) (hr : w ≤ R)
    (p : Prefix w R K l s a b) :
    s + (R-w+1)*a ≤ w*l ∧ b ≤ 2*K := by
  induction p with
  | start => simp
  | split _ ht ih =>
    rw [Nat.mul_add, Nat.mul_one]
    omega
  | @heavy l s a b i t _ hi ht ih =>
    have hx : (R-w+1)*i + (w-1)*i = R*i := by
      have e : R-w+1+(w-1)=R := by omega
      rw [← Nat.add_mul, e]
    have hy : w-1 ≤ (w-1)*i := Nat.le_mul_of_pos_right (w-1) hi
    rw [Nat.mul_add]
    omega
  | sparse _ _ _ _ ih => omega

theorem total (hw : 1 ≤ w) (hr : w < R)
    (p : Prefix w R K l s a b) {L extra : ℕ} (hl : l ≤ L)
    (h : b + extra ≤ 2*K) :
    a + b + extra ≤ w*L / (R-w+1) + 2*K := by
  have ha : a ≤ w*L / (R-w+1) := by
    rw [Nat.le_div_iff_mul_le (by omega : 0 < R-w+1), Nat.mul_comm a]
    exact le_trans (le_trans (Nat.le_add_left _ _) (paid hw (Nat.le_of_lt hr) p).1)
      (Nat.mul_le_mul_left w hl)
  omega

end LinearLedger

#print axioms LinearLedger.paid
#print axioms LinearLedger.total
