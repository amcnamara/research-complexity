import Std

namespace Move

/- A decreasing trace from at least p to below half must have a
   sufficiently large loss before reaching half. -/
theorem crossing (d p : Nat) (w : Nat → Nat)
    (start : p ≤ w 0) (finish : 2*w d < p)
    (down : ∀ i, i < d → w (i+1) ≤ w i) :
    ∃ i, i < d ∧ p ≤ 2*w i ∧ p ≤ 2*d*(w i - w (i+1)) := by
  have find : ∀ j, j ≤ d → 2*w j < p →
      ∃ t, t < j ∧ p ≤ 2*w t ∧ 2*w (t+1) < p := by
    intro j
    induction j with
    | zero => intro h h'; omega
    | succ j ih =>
      intro h h'
      by_cases b : p ≤ 2*w j
      · exact ⟨j, by omega, b, h'⟩
      obtain ⟨t,lt,k⟩ := ih (by omega) (by omega)
      exact ⟨t,by omega,k⟩
  obtain ⟨t,lt,b,a⟩ := find d (by omega) finish
  have prev : ∀ i, i ≤ t → w t ≤ w i := by
    have go : ∀ j, j ≤ t → w t ≤ w (t-j) := by
      intro j
      induction j with
      | zero => intro h; simp
      | succ j ih =>
        intro h
        have k := down (t-(j+1)) (by omega)
        rw [show t-(j+1)+1=t-j by omega] at k
        exact Nat.le_trans (ih (by omega)) k
    intro i hi
    simpa [Nat.sub_sub_self hi] using go (t-i) (by omega)
  apply Classical.byContradiction
  intro bad
  have cum : ∀ i, i ≤ t+1 → 2*d*w 0 ≤ 2*d*w i + i*p := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro hi
      have q := prev i (by omega)
      have small : 2*d*(w i-w (i+1)) < p :=
        Nat.lt_of_not_ge (fun r => bad ⟨i, by omega, by omega, r⟩)
      rw [Nat.mul_sub] at small
      rw [Nat.succ_mul i p]
      have h := ih (by omega)
      omega
  have q := cum (t+1) (by omega)
  have first := Nat.mul_le_mul_left (2*d) start
  have last := Nat.mul_lt_mul_of_pos_left a (show 0 < d by omega)
  rw [← Nat.mul_assoc, Nat.mul_comm d 2] at last
  have l := Nat.mul_le_mul_right p (show t+1 ≤ d by omega)
  rw [Nat.mul_assoc] at first
  omega

/- Rebinding to the true low address. q is retained size and a is
   returned address on that binding. Capital letters refer to the no. -/
theorem sameAddress (m r s w W q a Q C u v : Nat)
    (start : w+u=m) (endpt : W+v=m+r) (short : s < r)
    (ordered : w ≤ W ∧ u ≤ v)
    (live : m ≤ q+a) (child : Q+C ≤ m+s) (jump : a ≤ C)
    (gap : q ≤ Q) :
    (w-q ≤ a-u) ∧ (w-q ≤ C-u) ∧
    (w-q ≤ W-Q+r) ∧ (w-q ≤ C-v+r) ∧
    (Q-q)+(C-a) ≤ s := by
  omega

theorem alignment (m r w W u v : Nat)
    (lo : m ≤ w+u) (hi : W+v ≤ m+r) (order : u ≤ v ∧ w ≤ W) :
    W-w+(v-u) ≤ r ∧ m-w ≤ u ∧ v ≤ m+r-W := by
  omega

#print axioms crossing
#print axioms sameAddress
#print axioms alignment
end Move
