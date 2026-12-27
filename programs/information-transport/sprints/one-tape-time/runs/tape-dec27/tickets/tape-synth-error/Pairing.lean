import Std

/-! The binary record argument at a single frozen seed.
    Split the donor into other free bits p and interval bits u.
    Affinity, the record length, and acceptance of splices are separate
    machine-specific premises. There is no fixed-seed soundness premise. -/

namespace TapeError

private theorem size_of_injection {n m : Nat} (f : Fin n → Fin m)
    (inj : ∀ i j, f i = f j → i = j) : n ≤ m := by
  induction m generalizing n with
  | zero =>
    cases n with
    | zero => exact Nat.le_refl _
    | succ n => exact Fin.elim0 (f ⟨n, Nat.lt_succ_self _⟩)
  | succ m ih =>
    cases n with
    | zero => exact Nat.zero_le _
    | succ n =>
      -- Delete the last input and move its output label to the end.
      let last : Fin (n + 1) := ⟨n, Nat.lt_succ_self _⟩
      let up (i : Fin n) : Fin (n + 1) := ⟨i.val, by omega⟩
      have ne (i : Fin n) : (f (up i)).val ≠ (f last).val := by
        intro eq
        have hit := inj _ _ (Fin.ext eq)
        have same := congrArg Fin.val hit
        change i.val = n at same
        omega
      let g (i : Fin n) : Fin m :=
        ⟨if (f (up i)).val = m then (f last).val else (f (up i)).val, by
          have ni := ne i
          split <;> omega⟩
      apply Nat.succ_le_succ
      apply ih g
      intro i j eq
      have ni := ne i
      have nj := ne j
      have eqv := congrArg Fin.val eq
      dsimp only [g] at eqv
      have orig : (f (up i)).val = (f (up j)).val := by
        split at eqv <;> split at eqv <;> omega
      have upEq := congrArg Fin.val (inj _ _ (Fin.ext orig))
      exact Fin.ext upEq

private theorem collision {i o : Nat} (f : BitVec i → BitVec o) (small : o < i) :
    ∃ x y, x ≠ y ∧ f x = f y := by
  apply Classical.byContradiction
  intro none
  have bound := size_of_injection
    (fun x : Fin (2 ^ i) => (f (BitVec.ofFin x)).toFin) (by
      intro x y eq
      apply Classical.byContradiction
      intro ne
      exact none ⟨_, _, fun h => ne (congrArg BitVec.toFin h),
        BitVec.toFin_inj.mp eq⟩)
  exact Nat.not_le_of_lt (Nat.pow_lt_pow_of_lt (by decide : 1 < 2) small) bound

/-- One nonzero interval difference works at every donor, including all
    choices of the other free bits. The seed is fixed outside the theorem. -/
theorem partners {w i o : Nat} (record : BitVec w → BitVec i → BitVec o)
    (small : o < i)
    (affine : ∀ p u x y, record p (u ^^^ (x ^^^ y)) =
      record p u ^^^ (record 0 x ^^^ record 0 y)) :
    ∃ d : BitVec i, d ≠ 0 ∧ ∀ p u,
      (u ^^^ d) ^^^ d = u ∧ u ^^^ d ≠ u ∧ record p (u ^^^ d) = record p u := by
  obtain ⟨x, y, ne, eq⟩ := collision (record 0) small
  have nz : x ^^^ y ≠ 0 := fun h => ne (BitVec.xor_eq_zero_iff.mp h)
  refine ⟨x ^^^ y, nz, ?_⟩
  intro p u
  refine ⟨?_, ?_, ?_⟩
  · rw [BitVec.xor_assoc, BitVec.xor_self, BitVec.xor_zero]
  · intro fixed
    have z := congrArg (fun v => u ^^^ v) fixed
    dsimp only at z
    rw [← BitVec.xor_assoc, BitVec.xor_self, BitVec.zero_xor] at z
    exact nz z
  · rw [affine, eq, BitVec.xor_self, BitVec.xor_zero]

#print axioms partners

end TapeError
