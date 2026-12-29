import Std

/- Consecutive disjoint pairs of a path. The first and second coordinates
   refer to order within the pair, regardless of the site names. -/
namespace PhaseCost

abbrev Pair := Bool × Bool

def weight : List Pair → Nat
  | [] => 0
  | (x, y) :: rows => x.toNat + y.toNat + weight rows

def holes : List Pair → Nat
  | [] => 0
  | (x, y) :: rows => (if x || y then 0 else 1) + holes rows

def legal : Bool → List Pair → Prop
  | _, [] => True
  | prev, (x, y) :: rows =>
    (prev = true → x = false) ∧ (x = true → y = false) ∧ legal y rows

theorem deficit {rows : List Pair} {prev : Bool} (h : legal prev rows) :
    weight rows + holes rows = rows.length := by
  induction rows generalizing prev with
  | nil => rfl
  | cons a rows ih =>
    rcases a with ⟨x,y⟩
    obtain ⟨_, excl, rest⟩ := h
    have := ih rest
    cases x <;> cases y <;> simp [weight, holes] at * <;> omega

/-- No 01 pair can precede a 10 pair in a run with no 00 pair. -/
theorem after_second {rows : List Pair} (h : legal true rows)
    (hz : holes rows = 0) : rows = List.replicate rows.length (false, true) := by
  induction rows with
  | nil => rfl
  | cons a rows ih =>
    rcases a with ⟨x,y⟩
    obtain ⟨pre, _, rest⟩ := h
    have hx := pre rfl
    subst x
    cases y
    · simp [holes] at hz
    · have hz' : holes rows = 0 := by simpa [holes] using hz
      simp only [List.length_cons, List.replicate_succ]
      exact congrArg (List.cons (false, true)) (ih rest hz')

theorem shape {rows : List Pair} {prev : Bool} (h : legal prev rows)
    (hz : holes rows = 0) :
    ∃ a b : Nat, rows = List.replicate a (true, false) ++ List.replicate b (false, true) := by
  induction rows generalizing prev with
  | nil => exact ⟨0, 0, rfl⟩
  | cons a rows ih =>
    rcases a with ⟨x,y⟩
    obtain ⟨_, excl, rest⟩ := h
    cases x
    · cases y
      · simp [holes] at hz
      · have hz' : holes rows = 0 := by simpa [holes] using hz
        refine ⟨0, rows.length+1, ?_⟩
        simp only [List.replicate_zero, List.nil_append, List.replicate_succ]
        exact congrArg (List.cons (false, true)) (after_second rest hz')
    · have hy := excl rfl
      subst y
      have hz' : holes rows = 0 := by simpa [holes] using hz
      obtain ⟨i,j,eq⟩ := ih rest hz'
      refine ⟨i+1,j,?_⟩
      simp [eq, List.replicate_succ]

theorem saturated {rows : List Pair} (h : legal false rows)
    (hw : weight rows = rows.length) :
    ∃ a b : Nat, rows = List.replicate a (true, false) ++ List.replicate b (false, true) := by
  have := deficit h
  exact shape h (by omega)

theorem converse (i j : Nat) :
    legal false (List.replicate i (true, false) ++ List.replicate j (false, true)) := by
  induction i with
  | zero =>
    simp only [List.replicate_zero, List.nil_append]
    suffices ∀ prev, legal prev (List.replicate j (false,true)) from this false
    induction j with
    | zero => simp [legal]
    | succ j ih => simp [List.replicate_succ, legal, ih]
  | succ i ih => simpa [List.replicate_succ, legal] using ih

#print axioms deficit
#print axioms after_second
#print axioms shape
#print axioms saturated
#print axioms converse
end PhaseCost
