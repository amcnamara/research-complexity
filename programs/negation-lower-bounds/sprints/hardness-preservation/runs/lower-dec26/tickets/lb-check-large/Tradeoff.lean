import Std

/-! Discrete form of the conditional size inequality.
Keep n/2^q exact by clearing 2^q on both sides.
-/
namespace SelectorCheck

variable {s n q M c m₀ : Nat}

/-- The premise about a usable packing is conditional on reaching the
seed threshold. B can vary with the chosen block length. -/
theorem tradeoff (hc : 0 < c) (h₀ : 0 < m₀) (hn : 0 < n)
    (cone : n ≤ s+1)
    (pack : ∀ m, m₀ ≤ m → m ≤ M →
      ∃ B : Nat, n ≤ 256*m*B ∧ (2^q ≤ B → 2^(m/c) < s)) :
    max ((n.log2+1)*2^q) (min (M*2^q) n) ≤
      256 * max m₀ (2*c) * (s+2).log2 * 2^q := by
  let L := (s+2).log2
  let C := max m₀ (2*c)
  let d := 256*2^q
  let m := min M (n/d)
  have hd : 0 < d := Nat.mul_pos (by decide) (Nat.pow_pos (by decide))
  have hL : 1 ≤ L := (Nat.le_log2 (by omega : s+2 ≠ 0)).mpr (by simp)
  have hC : 1 ≤ C := Nat.le_trans h₀ (Nat.le_max_left _ _)
  have unit : L ≤ C*L := Nat.le_mul_of_pos_left _ hC
  have bound : m+1 ≤ C*L := by
    by_cases h : m₀ ≤ m
    · obtain ⟨B, cap, extract⟩ := pack m h (Nat.min_le_left _ _)
      have enough : 2^q ≤ B := by
        apply Nat.le_of_mul_le_mul_left _ (show 0 < 256*m by omega)
        calc
          256*m*2^q = m*d := by unfold d; ac_rfl
          _ ≤ n/d*d := Nat.mul_le_mul_right _ (Nat.min_le_right _ _)
          _ ≤ n := Nat.div_mul_le_self _ _
          _ ≤ 256*m*B := cap
      have forced := extract enough
      have expo : m/c ≤ L := (Nat.le_log2 (by omega : s+2 ≠ 0)).mpr (by omega)
      have cut := (Nat.div_lt_iff_lt_mul hc).mp (show m/c < L+1 by omega)
      calc
        m+1 ≤ (L+1)*c := cut
        _ ≤ (2*L)*c := Nat.mul_le_mul_right _ (by omega)
        _ = (2*c)*L := by ac_rfl
        _ ≤ C*L := Nat.mul_le_mul_right _ (Nat.le_max_right _ _)
    · exact Nat.le_trans (show m+1 ≤ C from Nat.le_trans (by omega : m+1 ≤ m₀)
        (Nat.le_max_left _ _)) (Nat.le_mul_of_pos_right _ hL)
  change max ((n.log2+1)*2^q) (min (M*2^q) n) ≤ 256*C*L*2^q
  apply Nat.max_le.mpr
  constructor
  · have readout : n.log2 ≤ L :=
      (Nat.le_log2 (by omega : s+2 ≠ 0)).mpr
        (Nat.le_trans (Nat.log2_self_le (Nat.ne_of_gt hn)) (by omega))
    apply Nat.mul_le_mul_right
    rw [Nat.mul_assoc]
    omega
  · calc
      min (M*2^q) n ≤ (m+1)*d := by
        by_cases h : M ≤ n/d
        · have eq : m = M := Nat.min_eq_left h
          refine Nat.le_trans (Nat.min_le_left _ _) (Nat.mul_le_mul (by omega) ?_)
          exact Nat.le_mul_of_pos_left _ (by decide : 0 < 256)
        · have eq : m = n/d := Nat.min_eq_right (by omega)
          have cut := (Nat.div_lt_iff_lt_mul hd).mp (show n/d < m+1 by omega)
          exact Nat.le_trans (Nat.min_le_right _ _) (Nat.le_of_lt cut)
      _ ≤ C*L*d := Nat.mul_le_mul_right d bound
      _ = 256*C*L*2^q := by unfold d; ac_rfl

#print axioms tradeoff

end SelectorCheck
