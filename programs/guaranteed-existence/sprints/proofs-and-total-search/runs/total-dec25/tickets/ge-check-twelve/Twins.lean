import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic

/-! Explicit signed monomial multiples of the twin equations. The
identity is polynomial: the two arguments x and y are independent. -/

namespace TwinLedger
variable {I R : Type*}

abbrev Word (I : Type*) := List (I × Bool)

structure Side (I : Type*) where
  neg : Bool
  pivot : I
  word : Word I

def keep (i : I) (s : Side I) : Side I :=
  ⟨s.neg, s.pivot, (i, false) :: s.word⟩

def flip (i : I) (s : Side I) : Side I :=
  ⟨!s.neg, s.pivot, (i, false) :: s.word⟩

def sides : Word I → List (Side I)
  | [] => []
  | (i, false) :: w => (sides w).map (keep i)
  | (i, true) :: w => ⟨false, i, w⟩ :: (sides w ++ (sides w).map (flip i))

theorem units (w : Word I) : (sides w).length + 1 ≤ 2^w.length := by
  induction w with
  | nil => simp [sides]
  | cons head w ih =>
    obtain ⟨i, b⟩ := head
    cases b <;> simp only [sides, List.length_map, List.length_append,
      List.length_cons, pow_succ] <;> omega

theorem degree (w : Word I) : ∀ s ∈ sides w, s.word.length + 1 ≤ w.length := by
  induction w with
  | nil => simp [sides]
  | cons head w ih =>
    obtain ⟨i, b⟩ := head
    cases b
    · intro s hs
      obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hs
      exact Nat.succ_le_succ (ih t ht)
    · intro s hs
      rw [sides, List.mem_cons, List.mem_append] at hs
      rcases hs with rfl | h | h
      · exact le_rfl
      · exact Nat.le_succ_of_le (ih _ h)
      · obtain ⟨t, ht, rfl⟩ := List.mem_map.mp h
        exact Nat.succ_le_succ (ih t ht)

variable [CommRing R] (x y : I → R)

def term : Word I → R
  | [] => 1
  | (i, false) :: w => x i * term w
  | (i, true) :: w => y i * term w

def evaluate (s : Side I) : R :=
  (if s.neg then -1 else 1) * (x s.pivot + y s.pivot - 1) * term x y s.word

theorem pos (i : I) (l : List (Side I)) :
    ((l.map (keep i)).map (evaluate x y)).sum =
      x i * (l.map (evaluate x y)).sum := by
  induction l with
  | nil => simp
  | cons s l ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    unfold evaluate keep
    simp only [term]
    ring

theorem neg (i : I) (l : List (Side I)) :
    ((l.map (flip i)).map (evaluate x y)).sum =
      -(x i) * (l.map (evaluate x y)).sum := by
  induction l with
  | nil => simp
  | cons s l ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    unfold evaluate flip
    cases hs : s.neg <;> simp [term, hs] <;> ring

theorem expand (w : Word I) :
    term x y w = term x (fun i => 1 - x i) w + ((sides w).map (evaluate x y)).sum := by
  induction w with
  | nil => simp [term, sides]
  | cons head w ih =>
    obtain ⟨i, b⟩ := head
    cases b
    · rw [term, term, sides, pos, ih]
      ring
    · rw [term, term, sides, List.map_cons, List.sum_cons,
          List.map_append, List.sum_append, neg]
      have base : evaluate x y ⟨false, i, w⟩ = (x i + y i - 1) * term x y w := by
        simp [evaluate]
      rw [base, ih]
      ring

#print axioms units
#print axioms degree
#print axioms expand

end TwinLedger
