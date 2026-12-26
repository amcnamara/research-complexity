import Std

/-! A single jump suffices to recover every output. -/
namespace Round

def total (H p : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => total H p k + (p+k)/H

private theorem total_prefix (H p : Nat) (pos : 0 < H) (k : Nat) (le : k ≤ H) :
    total H p k = k*(p/H) + (p%H+k-H) := by
  have rem := Nat.mod_lt p pos
  induction k with
  | zero => simp [total, Nat.sub_eq_zero_of_le (Nat.le_of_lt rem)]
  | succ k ih =>
    have shift : p+k = (p%H+k) + H*(p/H) := by
      have e := Nat.mod_add_div p H
      omega
    rw [total, ih (by omega), shift, Nat.add_mul_div_left _ _ pos, Nat.succ_mul k]
    by_cases lt : p%H+k < H
    · rw [Nat.div_eq_of_lt lt]
      omega
    · have val : (p%H+k)/H = 1 := by
        rw [Nat.div_eq_of_lt_le (by omega : 1*H ≤ p%H+k)
          (by omega : p%H+k < (1+1)*H)]
      rw [val]
      omega

theorem total_all (H p : Nat) (pos : 0 < H) : total H p H = p := by
  rw [total_prefix H p pos H (Nat.le_refl _)]
  have := Nat.mod_add_div p H
  omega

def jumps (H p L : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => jumps H p L k + (if (p+k)/H < (p+L+k)/H then 1 else 0)

private theorem divide {x y H : Nat} (le : x ≤ y) : x/H ≤ y/H := by
  by_cases h : H = 0
  · simp [h]
  apply (Nat.le_div_iff_mul_le (by omega : 0 < H)).mpr
  exact Nat.le_trans (Nat.div_mul_le_self _ _) le

private theorem diff (H p L : Nat) (pos : 0 < H) (small : L ≤ H) (k : Nat) :
    jumps H p L k + total H p k = total H (p+L) k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have lo := divide (H := H) (by omega : p+k ≤ p+L+k)
    have hi : (p+L+k)/H ≤ (p+k)/H+1 := by
      rw [← Nat.add_div_right _ pos]
      exact divide (by omega)
    rw [jumps, total, total]
    split <;> omega

/-- At a fixed input v, a uniform Z produces exactly L good words. -/
theorem votes (H L v : Nat) (pos : 0 < H) (small : L ≤ H) :
    jumps H (v*L) L H = L := by
  have h := diff H (v*L) L pos small H
  rw [total_all _ _ pos, total_all _ _ pos] at h
  omega

theorem budget (H L b v Z : Nat) (room : 3*(3*b+1) ≤ H)
    (rounded : 3*L ≤ 2*H+2) (score : v ≤ 3*b) (tape : Z < H) :
    ((v+1)*L+Z)/H ≤ 2*b+1 := by
  have pos : 0 < H := by omega
  have bound := Nat.mul_le_mul (by omega : v+1 ≤ 3*b+1) rounded
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul pos]
  rw [Nat.mul_left_comm (v+1) 3 L, Nat.mul_add (3*b+1),
    Nat.mul_left_comm (3*b+1) 2 H, Nat.add_mul (3*b) 1 H, Nat.one_mul, Nat.mul_assoc 3 b H] at bound
  rw [Nat.succ_mul (2*b+1) H, Nat.add_mul (2*b) 1 H, Nat.mul_assoc 2 b H, Nat.one_mul]
  omega

/-- The predicate D encodes all odd cuts for an arbitrary output.
The jump and selection rank are independent of that output. -/
theorem recover (H L v Z W : Nat) (score : v ≤ W)
    (jump : (v*L+Z)/H < ((v+1)*L+Z)/H)
    (D : Nat → Prop) (target : Prop)
    (spec : ∀ i ≤ W, D i ↔ i < v ∨ (i = v ∧ target)) :
    let l := ((v+1)*L+Z)/H
    0 < l ∧ ((∃ i ≤ W, D i ∧ l ≤ ((i+1)*L+Z)/H) ↔ target) := by
  dsimp
  refine ⟨Nat.lt_of_le_of_lt (Nat.zero_le _) jump, ?_, ?_⟩
  · rintro ⟨i,h,cut,ge⟩
    rcases (spec i h).mp cut with lt|⟨_,ok⟩
    · have bad : ((i+1)*L+Z)/H ≤ (v*L+Z)/H :=
        divide (Nat.add_le_add_right (Nat.mul_le_mul_right L lt) Z)
      omega
    · exact ok
  · intro yes
    exact ⟨v, score, (spec v score).mpr (Or.inr ⟨rfl,yes⟩), Nat.le_refl _⟩

#print axioms votes
#print axioms budget
#print axioms recover
end Round
