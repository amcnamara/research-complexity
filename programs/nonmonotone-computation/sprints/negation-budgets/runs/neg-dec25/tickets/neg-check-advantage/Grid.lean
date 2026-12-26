import Std

/- Reconstruct the vote using a coarse grid of *negative* counts.
   Integer threshold semantics, independent of all probability estimates. -/
namespace GridVote

-- b and a stand for the positive output with the NOT wire forced low
-- and high. g is its input. The last summand is the negative count.
theorem charge (a b g : Bool) :
    (if g then b else a).toNat + (g && a).toNat =
      a.toNat + (g && b).toNat := by
  cases a <;> cases b <;> cases g <;> decide

def choose (P Q h B T : Nat) : Prop :=
  ∃ j, j < B ∧ h+(j+1)*T ≤ P ∧ (j+1=B ∨ Q < (j+1)*T)

theorem yes {P Q h B T : Nat} (b : 0 < B) (t : 0 < T)
    (gap : h+Q+T ≤ P) : choose P Q h B T := by
  have floor := Nat.div_mul_le_self Q T
  by_cases last : B ≤ Q / T
  · refine ⟨B-1, by omega, ?_, Or.inl (by omega)⟩
    have m := Nat.mul_le_mul_right T last
    rw [Nat.sub_add_cancel b]
    omega
  · refine ⟨Q/T, by omega, ?_, Or.inr ?_⟩
    · rw [Nat.add_mul, Nat.one_mul]
      omega
    · exact (Nat.div_lt_iff_lt_mul t).mp (by omega)

theorem no {P Q h B T : Nat} (maxQ : Q ≤ B*T)
    (gap : P < h+Q) : ¬choose P Q h B T := by
  rintro ⟨j, _, enoughP, top | next⟩
  · rw [top] at enoughP
    omega
  · omega

theorem separate {P Q h B T W : Nat} (b : 0 < B) (t : 0 < T)
    (maxQ : Q ≤ B*T) (price : W+Q = P) (label : Bool)
    (margin : if label then h+T ≤ W else W < h) :
    choose P Q h B T ↔ label = true := by
  cases label <;> simp at margin ⊢
  · exact no maxQ (by omega)
  · exact yes b t (by omega)

-- For a nested threshold list indexed from 1 through 2*h-1,
-- z is the one charged complement of its middle entry.
theorem fold (lo mid hi : Bool)
    (up : hi = true → mid = true) (down : mid = true → lo = true) :
    let z := !mid
    let out := !((lo && z) || hi)
    (z && out) = !lo ∧ (z || out) = !hi := by
  cases lo <;> cases mid <;> cases hi <;> simp_all

-- Undo one comparator of a monotone sorting network using its stored inputs.
theorem undo (u v : Bool) :
    let bottom := !(u && v)
    let top := !(u || v)
    (top || (v && bottom)) = !u ∧ (top || (u && bottom)) = !v := by
  cases u <;> cases v <;> decide

end GridVote

#print axioms GridVote.charge
#print axioms GridVote.yes
#print axioms GridVote.no
#print axioms GridVote.separate
#print axioms GridVote.fold
#print axioms GridVote.undo
