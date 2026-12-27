import Std

/-! Local ternary labels for a total violation relation on triples.
A false flag designates an available bit value. -/
namespace TwoFlags

abbrev Triple (A : Type) := Fin 3 → A

def Prefix (B : Nat) (p s : Nat → Bool) : Prop :=
  p 0 = false ∧ p B = true ∧
    ∀ j, j < B → p j = false → p (j+1) = true → s j = true

theorem selected {B : Nat} {p s : Nat → Bool} (h : Prefix B p s) :
    ∃ j, j < B ∧ s j = true := by
  apply Classical.byContradiction
  intro hn
  have none (k : Nat) (hk : k ≤ B) : p k = false := by
    induction k with
    | zero => exact h.1
    | succ k ih =>
      cases e : p (k+1) with
      | false => rfl
      | true => exact (hn ⟨k, hk, h.2.2 k hk (ih (by omega)) e⟩).elim
  exact Bool.false_ne_true ((none B (Nat.le_refl _)).symm.trans h.2.1)

variable {E V A J : Type}

/-- No assumption that the flag bits encode a consistent input. -/
theorem some_false_clause (ν : V → Triple E) (bad : V → Triple Bool → Prop)
    (total : ∀ z : E → Bool, ∃ v, bad v (fun i => z (ν v i)))
    {B : Nat} (p s : E → Nat → Bool) (flag : E → Nat → Bool → Bool)
    (h : ∀ e, Prefix B (p e) (s e))
    (force : ∀ e j, j < B → s e j = true →
      flag e j false = false ∨ flag e j true = false) :
    ∃ (v : V) (g : Triple Nat) (z : Triple Bool), bad v z ∧
      ∀ i, g i < B ∧ flag (ν v i) (g i) (z i) = false := by
  have choice (e : E) : ∃ t : Nat × Bool, t.1 < B ∧ flag e t.1 t.2 = false := by
    obtain ⟨j, hj, act⟩ := selected (h e)
    rcases force e j hj act with h0 | h1
    · exact ⟨(j, false), hj, h0⟩
    · exact ⟨(j, true), hj, h1⟩
  let f (e : E) := Classical.choose (choice e)
  obtain ⟨v, hv⟩ := total (fun e => (f e).2)
  exact ⟨v, fun i => (f (ν v i)).1, fun i => (f (ν v i)).2, hv,
    fun i => Classical.choose_spec (choice (ν v i))⟩

variable [DecidableEq A]

def row (x : A × J) (j : A) : Option J :=
  if j = x.1 then some x.2 else none

def col (b : A × J → Bool) (j : A) (a : Bool) : Option J → Bool
  | none => true
  | some t => b (j,t) ^^ a

theorem cell (x : A × J) (b : A × J → Bool) (j : A) (a : Bool) :
    col b j a (row x j) = false ↔ j = x.1 ∧ a = b x := by
  by_cases e : j = x.1
  · subst j
    rw [row, if_pos rfl, col]
    change ((b x ^^ a) = false ↔ x.1 = x.1 ∧ a = b x)
    cases a <;> cases b x <;> simp
  · simp [col, row, e]

/-- Pullback of every ternary output. The available value and group
are both unique on the image of the local maps. -/
theorem tuple (x : Triple (A × J)) (b : Triple (A × J → Bool))
    (g : Triple A) (z : Triple Bool) :
    (∀ i, col (b i) (g i) (z i) (row (x i) (g i)) = false) ↔
    g = (fun i => (x i).1) ∧ z = (fun i => b i (x i)) := by
  constructor
  · intro h
    exact ⟨funext (fun i => (cell _ _ _ _ |>.mp (h i)).1),
           funext (fun i => (cell _ _ _ _ |>.mp (h i)).2)⟩
  · rintro ⟨rfl, rfl⟩ i
    exact (cell _ _ _ _).mpr ⟨rfl, rfl⟩

/-- Berman–Karpinski–Scott enforcer with the implication clause. -/
def arc (u v t a b c d : Bool) : Bool :=
  (!u || v || !t) && (t || a || !b) && (a || b || !c) &&
  (b || c || !d) && (b || c || d) && (t || !a || !d) && (t || !a || d)

theorem arc_valid :
    (∀ u v t a b c d : Bool, arc u v t a b c d = true → (u = true → v = true)) ∧
    ∀ u : Bool, arc u u true true true true true = true := by decide

#print axioms selected
#print axioms some_false_clause
#print axioms tuple
#print axioms arc_valid
end TwoFlags
