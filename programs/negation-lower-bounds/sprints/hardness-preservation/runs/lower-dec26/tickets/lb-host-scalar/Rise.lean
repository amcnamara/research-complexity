import Std

/-!
Cardinality forms of the three steps in the repeated comparison proof.
R is the integer spread parameter. The mass counts equally likely trials.
-/
namespace Scalar.Rise

variable {α : Type}

theorem finiteMax (s : List α) (z : α) (hz : z ∈ s) (f : α → Nat) :
    ∃ x ∈ s, ∀ y ∈ s, f y ≤ f x := by
  induction s generalizing z with
  | nil => simp at hz
  | cons a t ih =>
    cases t with
    | nil => exact ⟨a, by simp, fun y h => by simp at h; simp [h]⟩
    | cons b t =>
      obtain ⟨x,hx,hm⟩ := ih b (by simp)
      by_cases h : f a ≤ f x
      · exact ⟨x, List.mem_cons_of_mem _ hx, fun y hy => by
          rcases List.mem_cons.mp hy with rfl | hy
          · exact h
          · exact hm y hy⟩
      · exact ⟨a, by simp, fun y hy => by
          rcases List.mem_cons.mp hy with rfl | hy
          · exact Nat.le_refl _
          · exact Nat.le_trans (hm y hy) (by omega)⟩

/-- Sets are indexed by s. For inclusion of the selected core in y,
j counts added coordinates. Include every possible residual extension
in s, or give the excluded extensions mass zero. -/
theorem selectCore (s : List α) (size mass : α → Nat) (empty : α)
    (R N d : Nat) (r : 0 < R) (has : empty ∈ s) (z : size empty = 0)
    (pos : 0 < mass empty) (large : N ≤ 8^d * mass empty)
    (tails : ∀ x ∈ s, (8*R)^(size x) * mass x ≤ N) :
    ∃ x ∈ s, size x ≤ d ∧ 0 < mass x ∧
      ∀ y ∈ s, ∀ j, size y = size x + j → R^j * mass y ≤ mass x := by
  obtain ⟨x,hx,hm⟩ := finiteMax s empty has (fun y => R^(size y) * mass y)
  have low : mass empty ≤ R^(size x) * mass x := by simpa [z] using hm empty has
  have nz : 0 < mass x := by
    by_cases w : 0 < mass x
    · exact w
    rw [show mass x = 0 by omega, Nat.mul_zero] at low
    omega
  refine ⟨x,hx,?_,nz,?_⟩
  · have bound := tails x hx
    rw [Nat.mul_pow, Nat.mul_assoc] at bound
    have lhs := Nat.le_trans (Nat.mul_le_mul_left (8^size x) low) (Nat.le_trans bound large)
    have h := Nat.le_of_mul_le_mul_right lhs pos
    exact (Nat.pow_le_pow_iff_right (by decide : 1 < 8)).mp h
  · intro y hy j hj
    have h : R^(size y) * mass y ≤ R^(size x) * mass x := hm y hy
    rw [hj, Nat.pow_add, Nat.mul_assoc] at h
    exact Nat.le_of_mul_le_mul_left h (Nat.pow_pos r)

/-- At each specified one of the union, the weight of all three
splits is at most twice the weight retaining it in the first mask. -/
theorem split (a b j d : Nat) (hj : j ≤ d) :
    (a*a+a*b+b*a)^j ≤ 2^d*(a*a+a*b)^j := by
  have h : a*a+a*b+b*a ≤ 2*(a*a+a*b) := by rw [Nat.mul_comm b a]; omega
  calc
    _ ≤ (2*(a*a+a*b))^j := Nat.pow_le_pow_left h j
    _ = 2^j*(a*a+a*b)^j := Nat.mul_pow _ _ _
    _ ≤ _ := Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) hj)

/-- Across equiprobable paths each good step has a strict rank rise.
The final aggregate is at most width times the number of paths. -/
theorem width (paths u : Nat) (rows : List Nat) (agg : Nat → Nat)
    (step : ∀ i, i < rows.length → agg i + rows[i]! ≤ agg (i+1))
    (last : agg rows.length ≤ paths * u) :
    rows.sum ≤ paths * u := by
  suffices ∀ (s : List Nat) (g : Nat → Nat),
      (∀ i, i < s.length → g i + s[i]! ≤ g (i+1)) →
      g 0 + s.sum ≤ g s.length by
    have h := this rows agg step
    omega
  intro s
  induction s with
  | nil => simp
  | cons a s ih =>
    intro g h
    have t : g 0 + a ≤ g 1 := by simpa using h 0 (by simp)
    have v := ih (fun i => g (i+1)) (by
      intro i hi
      simpa using h (i+1) (by simpa using hi))
    change g 1 + s.sum ≤ g (s.length+1) at v
    rw [List.sum_cons, List.length_cons]
    omega

#print axioms selectCore
#print axioms split
#print axioms width
end Scalar.Rise
