import Std

/- The rank argument for an AND of private copies. The endpoint 1 of
   each copy is called top. The rank may depend on all blocks together. -/
namespace SeedCuts

variable {X : Type}

def vary (v : Nat → X) (i : Nat) (x : X) (j : Nat) := if j = i then x else v j

def ready (g : X → Bool) (top : X) (v : Nat → X) (i : Nat) :=
  (∀ j, g (v j) = true) ∧ ∀ j, i ≤ j → v j = top

theorem extract (T w : Nat) (g : X → Bool) (top : X) (all : g top = true)
    (F : (Nat → X) → Bool) (v : (Nat → X) → Nat)
    (answer : ∀ z, F z = true ↔ ∀ j, j < T → g (z j) = true)
    (rank : ∀ z i, z i = top → ∀ x, v (vary z i x) ≤ v z)
    (cap : v (fun _ => top) < T*(w+1)) :
    ∃ i, i < T ∧ ∃ z, ready g top z i ∧ ∃ a, ∃ u : X → Nat,
      (∀ x, u x ≤ w) ∧ ∀ x j, 0 < j →
        (2*u x + (g x).toNat ≥ j ↔
         2*v (vary z i x) + (F (vary z i x)).toNat ≥ 2*a + j) := by
  apply Classical.byContradiction
  intro no
  have reach : ∀ i, i ≤ T → ∃ z, ready g top z i ∧
      v z + i*(w+1) ≤ v (fun _ => top) := by
    intro i
    induction i with
    | zero =>
      intro _
      exact ⟨fun _ => top,⟨fun _ => all,fun _ _ => rfl⟩,by simp⟩
    | succ i ih =>
      intro hi
      obtain ⟨z,start,budget⟩ := ih (by omega)
      have down := rank z i (start.2 i (Nat.le_refl _))
      have drop : ∃ x, g x = true ∧ v (vary z i x) + (w+1) ≤ v z := by
        apply Classical.byContradiction
        intro stopped
        apply no
        refine ⟨i,hi,z,start,v z-w,fun x => v (vary z i x) - (v z-w),?_,?_⟩
        · intro x
          have := down x
          change v (vary z i x) - (v z-w) ≤ w
          omega
        intro x j hj
        have eq : F (vary z i x) = g x := by
          apply Bool.eq_iff_iff.mpr
          rw [answer]
          constructor
          · intro h
            simpa [vary] using h i hi
          · intro yes l _
            by_cases h : l = i <;> simp [vary,h,yes,start.1]
        rw [eq]
        cases a : g x with
        | true =>
          have bound : ¬ v (vary z i x) + (w+1) ≤ v z := fun h => stopped ⟨x,a,h⟩
          simp only [Bool.toNat_true]
          omega
        | false =>
          simp only [Bool.toNat_false]
          omega
      obtain ⟨x,yes,h⟩ := drop
      refine ⟨vary z i x,⟨?_,?_⟩,?_⟩
      · intro l
        by_cases eq : l = i <;> simp [vary,eq,yes,start.1]
      · intro l hl
        simp [vary,show l ≠ i by omega,start.2 l (by omega)]
      · rw [Nat.succ_mul]
        omega
  obtain ⟨z,_,h⟩ := reach T (Nat.le_refl T)
  omega

/-- If the old width is the quotient at doubled capacity, the new
    width is exactly its integer half, including the slack of one. -/
theorem halve (T b w : Nat) (lo : T*w ≤ b) (hi : b < T*(w+1))
    (w' : Nat) (lo' : T*w' ≤ 2*b+1) (hi' : 2*b+1 < T*(w'+1)) :
    w'/2 = w := by
  have low : 2*w ≤ w' := by
    apply Classical.byContradiction
    intro h
    have e := Nat.mul_le_mul_left T (show w'+1 ≤ w+w by omega)
    rw [Nat.mul_add T w w] at e
    omega
  have high : w' < 2*(w+1) := by
    apply Classical.byContradiction
    intro h
    have e := Nat.mul_le_mul_left T (show (w+1)+(w+1) ≤ w' by omega)
    rw [Nat.mul_add T (w+1) (w+1)] at e
    omega
  omega

/-- Odd cut for the halved rank, computed with one complemented even cut. -/
theorem paired (u i : Nat) (g : Bool) :
    (2*(u/2)+g.toNat ≥ 2*i+1 ↔
      2*u+g.toNat ≥ 4*i+3 ∨ (2*u+g.toNat ≥ 4*i+1 ∧ ¬u ≥ 2*i+1)) := by
  cases g <;> simp only [Bool.toNat_true, Bool.toNat_false] <;> omega

#print axioms extract
#print axioms halve
#print axioms paired
end SeedCuts
