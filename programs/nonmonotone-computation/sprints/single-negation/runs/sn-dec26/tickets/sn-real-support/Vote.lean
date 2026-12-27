import Std

/-! The change of summation in (10) and one-sided block amplification.
    The hypotheses on A hold for real sums. No discrete weight grid
    or gap estimate is used. -/
namespace StrictPairTest

structure Sums (A : Type) [Zero A] [Add A] [LE A] [LT A] : Prop where
  zero : (0 : A) + 0 = 0
  swap : ∀ a b c d : A, (a+b)+(c+d) = (a+c)+(b+d)
  refl : (0 : A) ≤ 0
  add : ∀ {a b c d : A}, a ≤ b → c ≤ d → a+c ≤ b+d
  strict : ∀ {a b c d : A}, a < b → c < d → a+c < b+d
  rightZero : ∀ a : A, a+0 = a
  trans : ∀ {a b c : A}, a ≤ b → b ≤ c → a ≤ c
  no : ∀ {a b : A}, a ≤ b → b < a → False

variable {A I J : Type} [Zero A] [Add A] [LE A] [LT A]

def total (xs : List I) (f : I → A) := (xs.map f).foldr (· + ·) 0

theorem sumZero (xs : List I) (h : Sums A) :
    total xs (fun _ => (0 : A)) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change (0 : A) + total xs _ = 0
    rw [ih, h.zero]

theorem split (h : Sums A) (xs : List I) (f g : I → A) :
    total xs (fun i => f i + g i) = total xs f + total xs g := by
  induction xs with
  | nil => exact h.zero.symm
  | cons x xs ih =>
    change (f x + g x) + total xs _ = (f x + total xs f) + (g x + total xs g)
    rw [ih,h.swap]

theorem switch (h : Sums A) (xs : List I) (ys : List J) (f : I → J → A) :
    total xs (fun i => total ys (f i)) =
      total ys (fun j => total xs (fun i => f i j)) := by
  induction xs with
  | nil => exact (sumZero ys h).symm
  | cons x xs ih =>
    change total ys (f x) + total xs _ =
      total ys (fun j => f x j + total xs (fun i => f i j))
    rw [ih,split h]

theorem sumLe (h : Sums A) (xs : List I) (f g : I → A) (cmp : ∀ x ∈ xs, f x ≤ g x) :
    total xs f ≤ total xs g := by
  induction xs with
  | nil => exact h.refl
  | cons x xs ih =>
    exact h.add (cmp x (by simp)) (ih (fun i hi => cmp i (List.mem_cons_of_mem x hi)))

theorem sumLt (h : Sums A) (xs : List I) (f g : I → A)
    (ne : xs ≠ []) (cmp : ∀ x ∈ xs, f x < g x) :
    total xs f < total xs g := by
  induction xs with
  | nil => exact (ne rfl).elim
  | cons x xs ih =>
    have less := cmp x (by simp)
    by_cases e : xs = []
    · subst xs
      change f x + 0 < g x + 0
      rwa [h.rightZero, h.rightZero]
    · exact h.strict less (ih e (fun i hi => cmp i (List.mem_cons_of_mem x hi)))

-- I indexes atoms, J indexes pairs. u and w are the weighted coverage
-- entries. Credit for atom i is its mass times Q + floor(N²/4).
theorem highReject (h : Sums A) (atoms : List I) (pairs : List J) (ne : pairs ≠ [])
    (u w : I → J → A) (credit : I → A) (cut : A)
    (row : ∀ i ∈ atoms, total pairs (fun j => u i j + w i j) ≤ credit i)
    (budget : total atoms credit ≤ total pairs (fun _ => cut + cut))
    (negative : ∀ j ∈ pairs, cut < total atoms (fun i => w i j)) :
    ¬(∀ j ∈ pairs, cut < total atoms (fun i => u i j)) := by
  intro positive
  have small := h.trans (sumLe h atoms _ _ row) budget
  rw [switch h atoms pairs (fun i j => u i j + w i j)] at small
  apply h.no small
  apply sumLt h pairs _ _ ne
  intro j hj
  rw [split h]
  exact h.strict (positive j hj) (negative j hj)

-- Fix one seed pivot. All blocks accept at a low pivot. At a high
-- pivot a single block with the simultaneous ceiling suffices.
theorem combine {B : Type} (h : Sums A)
    (atoms : List I) (pairs : List J) (ne : pairs ≠ []) (blocks : List B)
    (u w : B → I → J → A) (credit : I → A) (cut : A) (guard : Prop)
    (budget : total atoms credit ≤ total pairs (fun _ => cut + cut))
    (low : ¬guard → ∀ b ∈ blocks, ∀ j ∈ pairs, cut < total atoms (fun i => u b i j))
    (high : guard → ∀ b ∈ blocks, ∀ j ∈ pairs, cut < total atoms (fun i => w b i j))
    (good : guard → ∃ b ∈ blocks, ∀ i ∈ atoms,
      total pairs (fun j => u b i j + w b i j) ≤ credit i) :
    (∀ b ∈ blocks, ∀ j ∈ pairs, cut < total atoms (fun i => u b i j)) ↔ ¬guard := by
  refine ⟨?_,low⟩
  intro accept hg
  obtain ⟨b,hb,row⟩ := good hg
  exact highReject h atoms pairs ne (u b) (w b) credit cut row budget
    (high hg b hb) (accept b hb)

#print axioms highReject
#print axioms combine
end StrictPairTest
