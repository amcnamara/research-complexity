import Std

namespace SiteControl

/-- If the Boolean values are ordered whenever their ranks are, a gate
keeps the value of the selected input, even at new Boolean ties. -/
theorem choose (a b : Nat) (x y : Bool)
    (ab : a ≤ b → x = true → y = true)
    (ba : b ≤ a → y = true → x = true) :
    (x && y) = (if a ≤ b then x else y) ∧
    (x || y) = (if b ≤ a then x else y) := by
  cases x <;> cases y <;> simp_all <;> omega

variable {I V : Type}
abbrev Cube (I : Type) := I → Bool

def Below (x y : Cube I) : Prop := ∀ i, x i = true → y i = true

def Up (f : Cube I → Cube V) : Prop :=
  ∀ x y, Below x y → Below (f x) (f y)

def top (_i : I) : Bool := true

def missing [DecidableEq I] (i : I) (j : I) : Bool := decide (j ≠ i)

/-- One stage of restoring cuts by a positive certificate. -/
theorem restore (f : Cube I → Cube V) (x y low : Cube I)
    (mono : Up f) (le : Below low y) (hi : Below y x)
    (cert : f low = f x) : f y = f x := by
  have h := mono low y le
  rw [cert] at h
  have j := mono y x hi
  funext v
  have a := h v
  have b := j v
  cases hy : f y v <;> cases hx : f x v <;> simp_all

/-- Restrict to the free cube first. Inputs to F are the sites and
the artificial controls at a cut, with the ordinary controls fixed. -/
theorem recover [DecidableEq I] (i : I)
    (g : Cube I → Cube V) (F : Cube I → Cube V → Bool)
    (controlMono : Up g)
    (positive : ∀ x y a b, Below x y → Below a b →
      F x a = true → F y b = true)
    (transmit : ∀ x, F x (g x) = x i)
    (uncovered : g (missing i) = g top) :
    ∀ x, F x (g top) = x i := by
  intro x
  cases h : x i with
  | true =>
    have le : Below x top := fun _ _ => rfl
    exact positive x x (g x) (g top) (fun _ h' => h') (controlMono _ _ le)
      ((transmit x).trans h)
  | false =>
    have lo : Below x (missing i) := by
      intro j hj
      apply decide_eq_true
      exact fun e => by subst j; simp [h] at hj
    cases e : F x (g top) with
    | false => rfl
    | true =>
      have contradiction := positive x (missing i) _ _ lo (fun _ h' => h') e
      rw [← uncovered, transmit] at contradiction
      simp [missing] at contradiction

#print axioms choose
#print axioms restore
#print axioms recover
end SiteControl
