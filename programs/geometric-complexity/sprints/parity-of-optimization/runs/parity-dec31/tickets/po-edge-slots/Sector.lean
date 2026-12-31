import Std

/- Transverse triangle. Only the binary bookkeeping of actual crossings
   is formalized here. A row may come from many simultaneous changes. -/
namespace Sector
variable {I : Type}
abbrev Vec (I : Type) := I → Bool
def add (x y : Vec I) : Vec I := fun i => (x i ^^ y i)
def zero : Vec I := fun _ => false

/-- Each letter is the slot winning just before the next true ray.
    Each true ray reverses it. Some intervening sector must reverse too. -/
theorem reversal : ∀ a b c : Bool, (!a) ≠ b ∨ (!b) ≠ c ∨ (!c) ≠ a := by
  decide

theorem diff_zero (x y : Vec I) (h : x ≠ y) : add x y ≠ zero := by
  intro e
  apply h
  funext i
  have ei := congrFun e i
  exact (show ∀ p q : Bool, (p ^^ q) = false → p = q by decide) _ _ ei

theorem diff_ne (x y z : Vec I) (h : y ≠ z) : add x y ≠ add x z := by
  intro e
  apply h
  funext i
  exact (show ∀ p q r : Bool, (p ^^ q) = (p ^^ r) → q = r by decide) _ _ _ (congrFun e i)

/-- XOR of the changes of one coordinate vector along an arbitrary path. -/
def total {E : Type} (f : E → Vec I) : List E → Vec I
  | [] => zero
  | a :: t => add (f a) (total f t)

variable {E : Type}

theorem all_zero (f : E → Vec I) (l : List E) (h : ∀ e ∈ l, f e = zero) :
    total f l = zero := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    rw [total, h a (by simp), ih (fun e he => h e (List.mem_cons_of_mem _ he))]
    rfl

theorem diagonal (f g : E → Vec I) (l : List E) (h : ∀ e ∈ l, f e = g e) :
    total f l = total g l := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    rw [total, total, h a (by simp), ih (fun e he => h e (List.mem_cons_of_mem _ he))]

/-- A path with jump sum outside {0,c} uses some jump outside {0,c}. -/
theorem mixed (f : E → Vec I) (l : List E) (c : Vec I)
    (h₀ : total f l ≠ zero) (h₁ : total f l ≠ c) :
    ∃ e ∈ l, f e ≠ zero ∧ f e ≠ c := by
  classical
  apply Classical.byContradiction
  intro hn
  have h : ∀ e ∈ l, f e = zero ∨ f e = c := by
    intro e he
    by_cases hz : f e = zero
    · exact Or.inl hz
    · exact Or.inr (Classical.byContradiction fun ne => hn ⟨e, he, hz, ne⟩)
  have closed (t : List E) (ht : ∀ e ∈ t, f e = zero ∨ f e = c) :
      total f t = zero ∨ total f t = c := by
    induction t with
    | nil => exact Or.inl rfl
    | cons a t ih =>
      have ha := ht a (by simp)
      have hb := ih (fun e he => ht e (List.mem_cons_of_mem _ he))
      rw [total]
      rcases ha with ha|ha <;> rcases hb with hb|hb <;> rw [ha,hb]
      · exact Or.inl rfl
      · right; funext i; simp [add, zero]
      · right; funext i; simp [add, zero]
      · left; funext i; simp [add, zero]
  exact (closed l h).elim h₀ h₁

/-- In a reversing sector the two aggregate changes are x+z and x+y.
    A single physical maximum with fixed path parities into the slots
    could only contribute multiples of one Boolean column (a,b). -/
theorem two_columns (x y z : Vec I) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (l : List E) (f g : E → Vec I)
    (hf : total f l = add x z) (hg : total g l = add x y)
    (a b : Bool) (d : E → Vec I)
    (one : ∀ e ∈ l, f e = (if a then d e else zero) ∧
                     g e = (if b then d e else zero)) : False := by
  cases a with
  | false =>
    apply diff_zero x z xz
    rw [← hf]
    exact all_zero f l (fun e he => (one e he).1)
  | true =>
    cases b with
    | false =>
      apply diff_zero x y xy
      rw [← hg]
      exact all_zero g l (fun e he => (one e he).2)
    | true =>
      apply diff_ne x y z yz
      rw [← hg, ← hf]
      exact diagonal g f l (fun e he => (one e he).2.trans (one e he).1.symm)

#print axioms reversal
#print axioms diff_zero
#print axioms diff_ne
#print axioms all_zero
#print axioms diagonal
#print axioms mixed
#print axioms two_columns
end Sector
