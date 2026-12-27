import Std

/- A sequence of input substitutions.  x contains the untouched inputs,
   y is the accumulator, and u is the other variable.  Each constructor
   of Next is implemented by one gate feeding the old input port. -/
namespace FeedbackSaturation

variable {I : Type}
abbrev Sig (I : Type) := (I → Bool) → Bool → Bool → Bool

inductive Next (f : Sig I) : Sig I → Prop
  | beginTerm : Next f (fun x y u => f x (y || u) u)
  | meet (i : I) : Next f (fun x y u => f x y (u && x i))
  | join (i : I) : Next f (fun x y u => f x y (u || x i))
  | flip : Next f (fun x y u => f x y (!u))
  | finish : Next f (fun x y _ => f x y true)

inductive Path (base : Sig I) : Sig I → Prop
  | start : Path base base
  | more {f g : Sig I} : Path base f → Next f g → Path base g

def term : List (I × Bool) → (I → Bool) → Bool
  | [], _ => true
  | (i,b) :: rest, x => (if b then x i else !(x i)) && term rest x

def dnf : List (List (I × Bool)) → (I → Bool) → Bool
  | [], _ => false
  | a :: rest, x => term a x || dnf rest x

theorem finishTerm {base f : Sig I} (p : Path base f) (a : List (I × Bool)) :
    Path base (fun x y _ => f x y (term a x)) := by
  induction a generalizing f with
  | nil => exact p.more .finish
  | cons head rest ih =>
    obtain ⟨i, b⟩ := head
    cases b
    · have h := ih (((p.more .flip).more (.join i)).more .flip)
      simpa [term, Bool.and_comm] using h
    · have h := ih (p.more (.meet i))
      simpa [term, Bool.and_comm] using h

def seed (guard background : (I → Bool) → Bool) : Sig I :=
  fun x y _ => if guard x then y else background x

theorem realize (guard background : (I → Bool) → Bool)
    (terms : List (List (I × Bool))) :
    Path (seed guard background)
      (fun x y _ => if guard x then y || dnf terms x else background x) := by
  induction terms with
  | nil => simpa [seed, dnf] using (Path.start (base := seed guard background))
  | cons a rest ih =>
    have h := finishTerm (ih.more .beginTerm) a
    simpa [dnf, Bool.or_assoc] using h

def Fixed (guard background : (I → Bool) → Bool) (f : Sig I) : Prop :=
  ∀ x, guard x = false → ∀ y u, f x y u = background x

theorem unchanged {guard background : (I → Bool) → Bool} {f : Sig I}
    (p : Path (seed guard background) f) : Fixed guard background f := by
  induction p with
  | start =>
    intro x hx y u
    simp [seed, hx]
  | more _ st ih =>
    intro x hx y u
    cases st <;> apply ih x hx

theorem exactSize (cost : Sig I → Nat) (s : Nat)
    (unit : ∀ f g, Next f g → cost g ≤ cost f + 1)
    (guard background : (I → Bool) → Bool)
    (start : cost (seed guard background) ≤ s)
    (terms : List (List (I × Bool)))
    (hard : s < cost (fun x y _ => if guard x then y || dnf terms x else background x)) :
    ∃ f, Fixed guard background f ∧ cost f = s := by
  apply Classical.byContradiction
  intro no
  have small : ∀ f, Path (seed guard background) f → cost f < s := by
    intro f path
    have ne : ∀ g, Path (seed guard background) g → cost g ≠ s :=
      fun g pg he => no ⟨g, unchanged pg, he⟩
    induction path with
    | start =>
      have := ne _ .start
      omega
    | more prev st ih =>
      have := ne _ (prev.more st)
      have := unit _ _ st
      omega
  exact Nat.lt_asymm hard (small _ (realize guard background terms))

/-- Given the average bound for groups of 16 positions, surviving
    both suffix values in every clean group beats the log count. -/
theorem enough (N M q bad K : Nat)
    (avg : bad * N ≤ 16 * M * q)
    (room : K * N + 32 * M * q < 2 * M * N) :
    K < 2 * (M - bad) := by
  have h : K * N + 2 * (bad * N) < 2 * M * N := by
    apply Nat.lt_of_le_of_lt _ room
    apply Nat.add_le_add_left
    apply Nat.le_trans (Nat.mul_le_mul_left 2 avg)
    rw [← Nat.mul_assoc, ← Nat.mul_assoc]
    exact Nat.le_refl _
  rw [← Nat.mul_assoc, ← Nat.add_mul] at h
  have := Nat.lt_of_mul_lt_mul_right h
  omega

#print axioms realize
#print axioms unchanged
#print axioms exactSize
#print axioms enough
end FeedbackSaturation
