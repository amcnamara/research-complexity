import Taps

/-! A backwards count at a boundary of actual signals. Operate on
truth functions, so two physical wires agreeing everywhere are allowed
to collapse. Every added gate has at most two operands. It may read
the same operand twice or ignore either bit. -/

namespace PinBoundary
open Inspect

variable {V : Type} {N : Nat}

abbrev Signal (V : Type) := Word V → Bool

def old (f : Signal V) := ∃ v, f = fun w => w v

inductive Added (V : Type) : Nat → (Signal V → Prop) → Prop where
  | start : Added V 0 old
  | step {R : Nat} {available : Signal V → Prop}
      (prev : Added V R available) (a b : Signal V) (op : Bool → Bool → Bool)
      (ha : available a) (hb : available b) :
      Added V (R+1) (fun f => f = (fun x => op (a x) (b x)) ∨ available f)

def same (L : List (Signal V)) (x y : Word V) :=
  ∀ f ∈ L, f x = f y

private theorem oldList (L : List (Signal V)) (h : ∀ f ∈ L, old f) :
    ∃ A : List V, A.length = L.length ∧ ∀ x y, agree A x y → same L x y := by
  induction L with
  | nil => exact ⟨[], rfl, by simp [same]⟩
  | cons f L ih =>
    obtain ⟨v, rfl⟩ := h f (by simp)
    obtain ⟨A, size, good⟩ := ih (fun g hg => h g (by simp [hg]))
    refine ⟨v :: A, by simp [size], ?_⟩
    intro x y eq g hg
    rcases List.mem_cons.mp hg with rfl | rest
    · exact eq v (by simp)
    exact good x y (fun u hu => eq u (by simp [hu])) g rest

/-- Expand one gate once, even with repeated occurrences among the
needed signals. Every occurrence is determined by the same two values. -/
theorem boundary {R : Nat} {available : Signal V → Prop} (dag : Added V R available)
    (L : List (Signal V)) (h : ∀ f ∈ L, available f) :
    ∃ A : List V, A.length ≤ L.length + R ∧ ∀ x y, agree A x y → same L x y := by
  classical
  induction dag generalizing L with
  | start =>
    obtain ⟨A, siz, ok⟩ := oldList L h
    exact ⟨A, by omega, ok⟩
  | @step r avail prev a b op ha hb ih =>
    let g : Signal V := fun x => op (a x) (b x)
    by_cases used : g ∈ L
    · let tail := L.filter (fun f => decide (f ≠ g))
      have short : tail.length < L.length :=
        List.length_filter_lt_length_iff_exists.mpr ⟨g, used, by simp⟩
      have before : ∀ f ∈ a :: b :: tail, avail f := by
        intro f hf
        rcases List.mem_cons.mp hf with rfl | rest
        · exact ha
        rcases List.mem_cons.mp rest with rfl | rest
        · exact hb
        obtain ⟨inside, ne⟩ := List.mem_filter.mp rest
        exact (h f inside).resolve_left (of_decide_eq_true ne)
      obtain ⟨A, siz, ok⟩ := ih _ before
      refine ⟨A, by simp only [List.length_cons] at siz; omega, ?_⟩
      intro x y e f hf
      have ask := ok x y e
      by_cases fg : f = g
      · rw [fg]
        change op (a x) (b x) = op (a y) (b y)
        rw [ask a (by simp), ask b (by simp)]
      exact ask f (by simp [tail, hf, fg])
    obtain ⟨A, siz, ok⟩ := ih L (fun f hf =>
      (h f hf).resolve_left (fun e => used (by change f = g at e; rw [← e]; exact hf)))
    exact ⟨A, by omega, ok⟩

/-- The old labels may include empty and repeated sets. For a fixed
output vector built with extra gates the necessary price is R + D. -/
theorem price {R : Nat} {available : Signal V → Prop}
    (dag : Added V R available) (L : List (Signal V)) (h : ∀ f ∈ L, available f)
    (z : Word V) (unit : Fin N → Word V) (nest : laminar z unit)
    (seen : ∀ i, ¬same L (unit i) z)
    (id : ∀ i j, same L (unit i) (unit j) → i = j) :
    N ≤ R + L.length := by
  obtain ⟨A, size, determines⟩ := boundary dag L h
  have bound := fixedWidth A unit nest
    (fun i e => seen i (determines _ _ e))
    (fun i j e => id i j (determines _ _ e))
  omega

#print axioms boundary
#print axioms price

end PinBoundary
