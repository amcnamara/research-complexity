import Std

/- Local reasoning for the increase in source length. The residual DAG
   after the first inversion has no monotonicity hypothesis. -/
namespace Copies

open Classical

theorem halve {α : Type} (f : α → Prop) (z : α) (zero : ¬ f z)
    (g : α → α → Prop) (h : ∀ x y, g x z → g x y)
    (tail : α → α → Prop → Prop)
    (correct : ∀ x y, tail x y (¬g x y) ↔ f x ∨ f y) :
    (∃ a, ¬f a ∧ ∀ y, g a y ∧ (tail a y False ↔ f y)) ∨
    (∀ x, (g x z ∨ tail x z True) ↔ f x) := by
  by_cases witness : ∃ a, ¬ f a ∧ g a z
  · obtain ⟨a, off, on⟩ := witness
    refine Or.inl ⟨a, off, fun y => ⟨h a y on, ?_⟩⟩
    simpa [off, h a y on] using (correct a y)
  · refine Or.inr (fun x => ?_)
    by_cases query : g x z
    · have yes : f x := by
        apply Classical.byContradiction
        intro bad
        exact witness ⟨x, bad, query⟩
      simp [yes, query]
    · simpa [query, zero] using (correct x z)

-- If an old positive circuit is correct up to b-1, take the threshold
-- of its n one-coordinate deletions. Only the top layer needs a fallback.
theorem raise_layer (n b w d : Nat) (h : w ≤ b) (valid : b ≤ n) (f hot : Prop)
    (layer : w=b → (hot ↔ f))
    (keep : w<b → f → n-w ≤ d)
    (reject : w<b → ¬f → d=0)
    (upper : w=b → ¬f → d ≤ n-b) :
    ((b ≤ w ∧ hot) ∨ n-b+1 ≤ d) ↔ f := by
  by_cases top : w=b
  · rw [layer top]
    by_cases ans : f
    · simp [ans, top]
    · have := upper top ans
      simp [ans]
      omega
  · have less : w<b := by omega
    by_cases ans : f
    · have := keep less ans
      simp [ans]
      omega
    · rw [reject less ans]
      simp [ans]
      omega

-- The number of copy doublings is b. Include the loss from n+2 and
-- the case where all available NOTs have already been used up.
theorem recover (L l Lbig r rbig b : Nat) (c src : Int)
    (length : Lbig = l+b) (cost : l ≤ L+1)
    (growth : (r : Int)+1+c-src ≤ rbig)
    (eventual : 0 ≤ (L : Int)-r-c) :
    max ((Lbig : Int)-rbig-src-b) 0 ≤ (L : Int)-r-c := by
  omega

-- M = copies * width. The number to invert is strictly below M / D.
theorem wires (copies width blocks : Nat) (k : Nat) (pos : 0 < copies)
    (step : (2^(k+1))*(blocks-1) < width) {L : Nat}
    (dyadic : copies * width < 2^(L+1))
    (room : k ≤ L) : copies * (blocks-1) + 1 ≤ 2^(L-k) := by
  have hd := Nat.mul_lt_mul_of_pos_left step pos
  have left : (copies * (blocks-1)) * 2^(k+1) < 2^(L+1) := by
    rw [Nat.mul_assoc, Nat.mul_comm (blocks-1)]
    exact Nat.lt_trans hd dyadic
  have right : 2^(L+1) = (2:Nat)^(L-k) * 2^(k+1) := by
    rw [← Nat.pow_add, show L-k+(k+1)=L+1 by omega]
  rw [right] at left
  exact Nat.lt_of_mul_lt_mul_right left

end Copies

#print axioms Copies.halve
#print axioms Copies.raise_layer
#print axioms Copies.recover
#print axioms Copies.wires
