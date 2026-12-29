import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

namespace RecodedRim.Cut

variable {I Q J : Type}

abbrev Step (I Q : Type) := I × (Q → Bool → Q)
abbrev Word (I : Type) := I → Bool

def run : List (Step I Q) → Q → Word I → Q
  | [], q, _ => q
  | (i, f) :: rs, q, x => run rs (f q (x i)) x

def names (rs : List (Step I Q)) := rs.map Prod.fst

theorem same (rs : List (Step I Q)) (q : Q) (x y : Word I)
    (h : ∀ i ∈ names rs, x i = y i) : run rs q x = run rs q y := by
  induction rs generalizing q with
  | nil => rfl
  | cons r rs ih =>
    obtain ⟨i, f⟩ := r
    simp only [names, List.map_cons, List.mem_cons] at h
    simp only [run, h i (.inl rfl)]
    exact ih _ (fun j hj => h _ (.inr hj))

variable [DecidableEq I]

def splice (front : List (Step I Q)) (x y : Word I) : Word I :=
  fun i => if i ∈ names front then x i else y i

def value (front back : List (Step I Q)) (q : Q) (out : Q → Bool) (x : Word I) :=
  out (run back (run front q x) x)

def record (front : List (Step I Q)) (q : Q) (D : Finset I) (x : Word I) :=
  (run front q x, fun i : ↥D => x i.val)

theorem replay (front back : List (Step I Q)) (q : Q) (out : Q → Bool) (D : Finset I)
    (cover : ∀ i ∈ names front, i ∈ names back → i ∈ D) (x y : Word I)
    (eq : record front q D x = record front q D y) :
    value front back q out (splice front x y) = value front back q out y := by
  have states : run front q x = run front q y := congrArg Prod.fst eq
  have bits : ∀ i ∈ D, x i = y i :=
    fun i hi => congrFun (congrArg Prod.snd eq) ⟨i, hi⟩
  have left := same front q (splice front x y) x (fun i hi => if_pos hi)
  have right : ∀ i ∈ names back, splice front x y i = y i := by
    intro i hi
    by_cases hf : i ∈ names front
    · exact (if_pos hf).trans (bits i (cover i hf hi))
    · exact if_neg hf
  unfold value
  rw [left, states, same back _ _ y right]

/-- Only one splice needs to be legal and force the alternate verdict. -/
theorem count [Fintype J] [Fintype Q] (front back : List (Step I Q)) (q : Q)
    (out : Q → Bool) (D : Finset I) (cover : ∀ i ∈ names front, i ∈ names back → i ∈ D)
    (words : (J → Bool) → Word I)
    (bad : ∀ a b, a ≠ b →
      value front back q out (splice front (words a) (words b)) ≠
          value front back q out (words b) ∨
      value front back q out (splice front (words b) (words a)) ≠
          value front back q out (words a)) :
    2 ^ Fintype.card J ≤ Fintype.card Q * 2 ^ D.card := by
  classical
  have inj : Function.Injective (fun a => record front q D (words a)) := by
    intro a b h
    by_contra ne
    rcases bad a b ne with ab | ba
    · exact ab (replay front back q out D cover _ _ h)
    · exact ba (replay front back q out D cover _ _ (Eq.symm h))
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_bool,
    Fintype.card_coe] using Fintype.card_le_of_injective _ inj

/-- At each selected edge the physical endpoint and edge coordinate are on
    opposite sides of the cut. The other endpoint is fixed, giving a known XOR. -/
theorem mismatch (front : List (Step I Q)) (x z : J → I)
    (away : ∀ j, z j ∈ names front ↔ x j ∉ names front)
    (other : J → Bool) (words : (J → Bool) → Word I)
    (varies : ∀ a j, words a (x j) = a j)
    (check : ∀ a j, words a (z j) = (a j ^^ other j))
    (a b : J → Bool) (ne : a ≠ b) :
    ∃ j, splice front (words a) (words b) (z j) ≠
        (splice front (words a) (words b) (x j) ^^ other j) := by
  obtain ⟨j, diff⟩ : ∃ j, a j ≠ b j := by
    by_contra h
    exact ne (funext (fun j => by_contra fun d => h ⟨j, d⟩))
  refine ⟨j, ?_⟩
  by_cases h : x j ∈ names front
  · simp only [splice, away, h, not_true_eq_false, ↓reduceIte, check, varies]
    cases hv : other j <;> simp [Ne.symm diff]
  · simp only [splice, away, h, not_false_eq_true, ↓reduceIte, check, varies]
    cases hv : other j <;> simp [diff]

/-- On a variable right shore, each decoded bit is inherited from one
    of the two consistent inputs. Its weight is fixed by its field place. -/
def weight (places : List J) (pow : J → Nat) (x : J → Bool) : Nat :=
  (places.map (fun j => if x j then pow j else 0)).sum

def mix (s a b : J → Bool) : J → Bool := fun j => if s j then a j else b j

theorem total (places : List J) (pow : J → Nat) (s a b : J → Bool) :
    weight places pow (mix s a b) + weight places pow (mix s b a) =
      weight places pow a + weight places pow b := by
  induction places with
  | nil => rfl
  | cons j js ih =>
    unfold weight at *
    simp only [List.map_cons, List.sum_cons]
    cases e : s j <;> simp only [mix, e, Bool.false_eq_true, ↓reduceIte] at * <;> omega

theorem opposite (places : List J) (pow : J → Nat) (s t a b : J → Bool)
    (ne : weight places pow (mix s a b) ≠ weight places pow (mix t a b)) :
    (weight places pow (mix s a b) > weight places pow (mix t a b) ∧
     weight places pow (mix s b a) < weight places pow (mix t b a)) ∨
    (weight places pow (mix s a b) < weight places pow (mix t a b) ∧
     weight places pow (mix s b a) > weight places pow (mix t b a)) := by
  have hs := total places pow s a b
  have ht := total places pow t a b
  omega

#print axioms same
#print axioms replay
#print axioms count
#print axioms mismatch
#print axioms total
#print axioms opposite
end RecodedRim.Cut
