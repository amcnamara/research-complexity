import Std

namespace HistoryPrice

def area : Nat → Nat
  | 0 => 1
  | i+1 => area i + 4^(i+1)

def price (B v j : Nat) := B + area j + (v+1)*2^j

theorem area_mono {i j : Nat} (ij : i ≤ j) : area i ≤ area j := by
  induction j with
  | zero => have : i = 0 := by omega
            subst i
            exact Nat.le_refl _
  | succ j ih =>
    by_cases h : i = j+1
    · subst i
      exact Nat.le_refl _
    have prev := ih (by omega)
    rw [area]
    exact Nat.le_trans prev (Nat.le_add_right _ _)

theorem strict_price {B v v' i j : Nat} (late : v < v')
    (fit : v'+1 ≤ 2^j) (minHeight : ∀ k, v+1 ≤ 2^k → i ≤ k) :
    price B v i + 1 ≤ price B v' j := by
  have ij := minHeight j (by omega)
  have a := area_mono ij
  have h := Nat.pow_le_pow_right (by decide : 0 < 2) ij
  have x := Nat.mul_le_mul_left (v+1) h
  have y := Nat.mul_lt_mul_of_pos_right (show v+1 < v'+1 by omega)
    (Nat.pow_pos (by decide : 0 < 2) : 0 < 2^j)
  unfold price
  omega

/-- No equality of adjacent floor counts once the cheaper price
is itself at most the number of histories that fit. -/
theorem fewer {M S T : Nat} (sp : 0 < S) (cost : S < T)
    (wide : S*S ≤ M) : M/T < M/S := by
  have many : S ≤ M/S := (Nat.le_div_iff_mul_le sp).mpr wide
  have upper : M < (M/S+1)*S := (Nat.div_lt_iff_lt_mul sp).mp (by omega)
  have larger := Nat.mul_le_mul_left (M/S) cost
  rw [Nat.succ_mul] at upper
  rw [Nat.mul_succ] at larger
  exact (Nat.div_lt_iff_lt_mul (by omega : 0 < T)).mpr (by omega)

/-- The honest graph has denominator H and exactly A-Y lost votes.
A represents C*r/R. The two power bounds are supplied by the scale. -/
theorem exact_loss {H N A Y : Nat} (hp : 0 < H) (cut : N + H*Y = H*A)
    (below : N < 2^H) (above : 2^(H-1) ≤ N) :
    N.log2+1 = H ∧ N/(N.log2+1) = A-Y := by
  have nz : N ≠ 0 := by
    have : 0 < 2^(H-1) := Nat.pow_pos (by decide)
    omega
  have hi := (Nat.log2_lt nz (k := H)).mpr below
  have lo : ¬N.log2 < H-1 := by
    rw [Nat.log2_lt nz]
    omega
  have h : N.log2+1 = H := by omega
  refine ⟨h, ?_⟩
  rw [h, ← Nat.add_sub_cancel N (H*Y), cut, ← Nat.mul_sub]
  exact Nat.mul_div_cancel_left _ hp

#print axioms strict_price
#print axioms fewer
#print axioms exact_loss
end HistoryPrice
