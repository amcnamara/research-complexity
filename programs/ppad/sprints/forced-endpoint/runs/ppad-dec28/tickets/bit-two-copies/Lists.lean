import Std

/- The joint filter on cells is arbitrary. The final list is computed
   from the thresholded approximants alone. -/
namespace TwoCopies.Lists

abbrev Value := Fin 4
abbrev Colour := Fin 8
abbrev Pair := Value × Colour
def pairs : List Pair :=
  (List.finRange 4).flatMap fun a => (List.finRange 8).map fun d => (a,d)

theorem allPairs (p : Pair) : p ∈ pairs := by
  obtain ⟨a,b⟩ := p
  revert a b
  decide
theorem howMany : pairs.length = 32 := by decide

variable {X : Type}
abbrev Tests (X : Type) := Pair → X → Bool

def predicts (f : Tests X) (x : X) (a : Value) (d : Colour) :=
  ∀ e : Colour, f (a,e) x = decide (e = d)

def listed (f : Tests X) (x : X) (d : Colour) :=
  ∃ a : Value, predicts f x a d

theorem unique {f : Tests X} {x : X} {a : Value} {d e : Colour}
    (h : predicts f x a d) (g : predicts f x a e) : d = e := by
  have he := g d
  rw [h d] at he
  simpa using he

def errorAt (h : X → Value) (t : X → Colour) (f : Tests X) (p : Pair) (x : X) :=
  h x = p.1 ∧ f p x ≠ decide (p.2 = t x)

theorem miss {h : X → Value} {t : X → Colour} {f : Tests X} {x : X}
    (m : ¬listed f x (t x)) : ∃ p ∈ pairs, errorAt h t f p x := by
  apply Classical.byContradiction
  intro noError
  apply m
  refine ⟨h x, ?_⟩
  intro e
  apply Classical.byContradiction
  intro wrong
  exact noError ⟨(h x, e), allPairs _, rfl, wrong⟩

open Classical in
noncomputable def count (P : X → Prop) : List X → Nat
  | [] => 0
  | x :: xs => (if P x then 1 else 0) + count P xs

theorem mono {P Q : X → Prop} (cells : List X) (h : ∀ x, P x → Q x) :
    count P cells ≤ count Q cells := by
  classical
  induction cells with
  | nil => simp [count]
  | cons x xs ih =>
    simp only [count]
    specialize h x
    split <;> split <;> simp_all <;> omega

theorem union (P Q : X → Prop) (cells : List X) :
    count (fun x => P x ∨ Q x) cells ≤ count P cells + count Q cells := by
  classical
  induction cells with
  | nil => simp [count]
  | cons x xs ih =>
    simp only [count]
    split <;> split <;> split <;> simp_all <;> omega

theorem cover (E : Pair → X → Prop) (cells : List X) (budget : Nat)
    (small : ∀ p, count (E p) cells ≤ budget) (ps : List Pair) :
    count (fun x => ∃ p ∈ ps, E p x) cells ≤ ps.length * budget := by
  classical
  induction ps with
  | nil =>
    have z : count (fun _ : X => False) cells = 0 := by
      clear small
      induction cells <;> simp_all [count]
    simpa using Nat.le_of_eq z
  | cons p ps ih =>
    have h := union (E p) (fun x => ∃ w ∈ ps, E w x) cells
    simp only [List.length_cons, Nat.add_mul, Nat.one_mul]
    have inc : ∀ x, (∃ a ∈ p :: ps, E a x) → (E p x ∨ ∃ w ∈ ps, E w x) := by
      rintro x ⟨a, ha, er⟩
      rcases List.mem_cons.mp ha with rfl | ta
      · exact Or.inl er
      · exact Or.inr ⟨a, ta, er⟩
    apply Nat.le_trans (mono cells inc)
    have := small p
    omega

theorem failList (h : X → Value) (t : X → Colour) (f : Tests X)
    (cells : List X) (budget : Nat)
    (small : ∀ p, count (errorAt h t f p) cells ≤ budget) :
    count (fun x => ¬listed f x (t x)) cells ≤ 32 * budget := by
  rw [← howMany]
  exact Nat.le_trans (mono cells (fun _ hx => miss hx))
    (cover (errorAt h t f) cells budget small pairs)

#print axioms unique
#print axioms failList
end TwoCopies.Lists
