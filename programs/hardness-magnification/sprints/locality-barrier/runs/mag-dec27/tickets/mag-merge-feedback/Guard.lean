import Std

/- The selected blocks are the coordinates I of a word. The rest of the
   truth table is fixed and incorporated in the predicate Y. -/
namespace FeedbackGuard
variable {I A : Type} [DecidableEq I]

def write (x : I → A) (i : I) (b : A) : I → A :=
  fun j => if j = i then b else x j

def partialWord (a b : A) (p : I → Bool) (is : List I) : I → A :=
  fun i => if i ∈ is ∧ p i = true then b else a

theorem replacements (Y : (I → A) → Prop) (a b : A)
    (start : Y (fun _ => a))
    (swap : ∀ x i, Y x → x i = a → Y (write x i b))
    (p : I → Bool) (is : List I) : Y (partialWord a b p is) := by
  induction is with
  | nil => simpa [partialWord] using start
  | cons i is ih =>
    by_cases h : i ∈ is
    · have e : partialWord a b p (i :: is) = partialWord a b p is := by
        funext j
        by_cases hj : j = i
        · subst j
          simp [partialWord, h]
        · simp [partialWord, hj]
      exact e.symm ▸ ih
    cases hp : p i with
    | false =>
      have e : partialWord a b p (i :: is) = partialWord a b p is := by
        funext j
        by_cases hj : j = i
        · subst j
          simp [partialWord, hp]
        · simp [partialWord, hj]
      exact e.symm ▸ ih
    | true =>
      have e : partialWord a b p (i :: is) = write (partialWord a b p is) i b := by
        funext j
        by_cases hj : j = i
        · subst j
          simp [partialWord, hp, write]
        · simp [partialWord, hj, write]
      rw [e]
      exact swap _ i ih (by simp [partialWord, h])

theorem guarded (Y : (I → A) → Prop) (a b : A)
    (is : List I) (full : ∀ i, i ∈ is)
    (start : Y (fun _ => a))
    (swap : ∀ x i, Y x → x i = a → Y (write x i b))
    (small : ¬ ∃ F : (I → Bool) → (I → A), (∀ p, Y (F p)) ∧
       ∀ p q, F p = F q → p = q) : a = b := by
  by_cases hab : a = b
  · exact hab
  apply False.elim
  apply small
  refine ⟨fun p => partialWord a b p is, fun p => replacements Y a b start swap p is, ?_⟩
  intro p q eq
  funext i
  have e := congrFun eq i
  cases hp : p i <;> cases hq : q i <;>
    simp [partialWord, full, hp, hq, hab, Ne.symm hab] at e ⊢

/-- Unit-prefix prescriptions that encode the target cannot hold
    simultaneously for two different copies. -/
theorem unitTie {J : Type} (observed u v : J → Bool)
    (hu : ∀ i, observed i = u i) (hv : ∀ i, observed i = v i) : u = v :=
  funext fun i => (hu i).symm.trans (hv i)

#print axioms replacements
#print axioms guarded
#print axioms unitTie
end FeedbackGuard
