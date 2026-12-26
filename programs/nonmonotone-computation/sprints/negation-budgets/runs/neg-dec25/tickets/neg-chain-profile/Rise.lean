import Std

/-! The state records the current set of present inputs. Steps commute.
An admissible rising position cannot change under adjacent swaps. -/
namespace GuardRise

variable {I S : Type} (step : I → S → S) (g : S → Bool)

def rise (s : S) : List I → Nat
  | [] => if g s then 0 else 1
  | x :: xs => if g s then 0 else 1 + rise (step x s) xs

theorem atZero (s : S) (w : List I) (h : g s) : rise step g s w = 0 := by
  cases w <;> simp [rise, h]

variable (comm : ∀ i j s, step i (step j s) = step j (step i s))
    (mono : ∀ i s, g s → g (step i s))

include comm mono in
theorem adjacent (s : S) (p : List I) (i j : I) (w : List I) :
    let a := rise step g s (p ++ i :: j :: w)
    let b := rise step g s (p ++ j :: i :: w)
    a ≤ b+1 ∧ b ≤ a+1 := by
  induction p generalizing s with
  | nil =>
    simp only [List.nil_append, rise, comm j i s]
    by_cases h : g s
    · simp [h]
    simp only [h, Bool.false_eq_true, if_false]
    by_cases hi : g (step i s)
    · have h₂ := mono j (step i s) hi
      rw [comm j i s] at h₂
      rw [atZero step g _ w h₂]
      cases gj : g (step j s) <;> simp [hi, gj]
    · by_cases hj : g (step j s)
      · rw [atZero step g _ w (mono i (step j s) hj)]
        simp [hi, hj]
      · simp [hi, hj]
  | cons x p ih =>
    have h := ih (step x s)
    dsimp only at h
    by_cases ht : g s
    · simp [rise, ht]
    · simp only [List.cons_append, rise, ht, Bool.false_eq_true, if_false]
      omega

include comm mono in
theorem independent (s : S) (allowed : Nat → Prop)
    (gap : ∀ a b, allowed a → allowed b → a ≤ b+1 → b ≤ a+1 → a = b)
    (p : List I) {v w : List I} (h : v.Perm w)
    (valid : ∀ u, u.Perm v → allowed (rise step g s (p ++ u))) :
    rise step g s (p ++ v) = rise step g s (p ++ w) := by
  induction h generalizing p with
  | nil => rfl
  | @cons x v w h ih =>
    have hv : ∀ u, u.Perm v → allowed (rise step g s ((p ++ [x]) ++ u)) := by
      intro u hu
      simp only [List.append_assoc, List.singleton_append]
      exact valid _ (List.Perm.cons x hu)
    simpa using ih (p ++ [x]) hv
  | swap i j w =>
    have pair := adjacent step g comm mono s p j i w
    exact gap _ _ (valid _ (.refl _)) (valid _ (List.Perm.swap i j w).symm) pair.1 pair.2
  | trans h₁ h₂ ih₁ ih₂ =>
    exact (ih₁ p valid).trans (ih₂ p (fun u hu => valid u (hu.trans h₁.symm)))

include comm mono in
theorem three (s : S) (k : Nat) {v w : List I} (h : v.Perm w)
    (valid : ∀ u, u.Perm v →
      let a := rise step g s u
      a = k ∨ a = k+2 ∨ a = k+4) : rise step g s v = rise step g s w := by
  exact independent step g comm mono s (fun a => a = k ∨ a = k+2 ∨ a = k+4)
    (by intros; omega) [] h valid

#print axioms adjacent
#print axioms three
end GuardRise
