import Std

/- The order inequality in compose.md.  Lists keep multiplicities.
   Paths may use an edge in either direction.  Degree and load are
   bounds on the actual numbers of incidences, not average bounds. -/

namespace TapeCompose
variable {I J V E : Type}

def tally (is' : List I) (f : I → Nat) : Nat :=
  match is' with
  | [] => 0
  | x :: xs => f x + tally xs f

theorem plus (xs : List I) (f g : I → Nat) :
    tally xs (fun i => f i + g i) = tally xs f + tally xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [tally, ih]; omega

theorem scale (xs : List I) (f : I → Nat) (n : Nat) :
    tally xs (fun i => n * f i) = n * tally xs f := by
  induction xs with
  | nil => simp [tally]
  | cons x xs ih => simp only [tally, ih, Nat.mul_add]

theorem mono (xs : List I) (f g : I → Nat)
    (bound : ∀ i ∈ xs, f i ≤ g i) : tally xs f ≤ tally xs g := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
    exact Nat.add_le_add (bound x (by simp))
      (ih fun i hi => bound i (List.mem_cons_of_mem _ hi))

theorem one (xs : List I) (f : I → Nat) (i : I)
    (hi : i ∈ xs) : f i ≤ tally xs f := by
  induction xs with
  | nil => simp at hi
  | cons x xs ih =>
    rw [tally]
    rcases List.mem_cons.mp hi with h | h
    · subst x; omega
    · have := ih h
      omega

theorem collect [DecidableEq J] (xs allowed : List J) (sub : xs ⊆ allowed)
    (f : J → Nat) :
    tally xs f ≤ tally allowed (fun j => xs.count j * f j) := by
  induction xs with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨hx, hs⟩ := List.cons_subset.mp sub
    simp only [tally, List.count_cons, Nat.add_mul]
    rw [plus, Nat.add_comm (f x)]
    apply Nat.add_le_add (ih hs)
    have h := one allowed (fun j => (if x == j then 1 else 0) * f j) x hx
    simpa using h

def load [DecidableEq J] (xs : List I) (use : I → List J) (j : J) :=
  tally xs (fun i => (use i).count j)

/-- Count each requested item by its resource instead of its requester. -/
theorem account [DecidableEq J] (xs : List I) (ys : List J)
    (use : I → List J) (sub : ∀ i ∈ xs, use i ⊆ ys) (f : J → Nat) :
    tally xs (fun i => tally (use i) f) ≤
      tally ys (fun j => load xs use j * f j) := by
  induction xs with
  | nil => exact Nat.zero_le _
  | cons i xs ih =>
    have ih' := ih fun z hz => sub z (List.mem_cons_of_mem _ hz)
    simp only [load, tally, Nat.add_mul]
    rw [plus]
    exact Nat.add_le_add (collect _ _ (sub i (by simp)) _) ih'

theorem budget [DecidableEq J] (xs : List I) (ys : List J)
    (use : I → List J) (sub : ∀ i ∈ xs, use i ⊆ ys)
    (limit : Nat) (cap : ∀ j ∈ ys, load xs use j ≤ limit) (f : J → Nat) :
    tally xs (fun i => tally (use i) f) ≤ limit * tally ys f := by
  apply Nat.le_trans (account xs ys use sub f)
  rw [← scale]
  exact mono _ _ _ fun j hj => Nat.mul_le_mul_right _ (cap j hj)

def change (a b : Nat) : Nat := if a = b then 0 else 1

theorem triangle (a b c : Nat) :
    change a c ≤ change a b + change b c := by
  unfold change
  split <;> split <;> split <;> omega

theorem symmetric (a b : Nat) : change a b = change b a := by
  simp [change, eq_comm]

inductive Walk (ends : E → V × V) : V → V → List E → Prop where
  | stop (x : V) : Walk ends x x []
  | step {a b c : V} {e : E} {rest : List E}
      (edge : ends e = (a, b) ∨ ends e = (b, a))
      (tail : Walk ends b c rest) : Walk ends a c (e :: rest)

def cut (ends : E → V × V) (color : V → Nat) (e : E) :=
  change (color (ends e).1) (color (ends e).2)

theorem pathBound (ends : E → V × V) (color : V → Nat)
    {x y : V} {path : List E} (p : Walk ends x y path) :
    change (color x) (color y) ≤ tally path (cut ends color) := by
  induction p with
  | stop => simp [change, tally]
  | @step a b c e rest h _ ih =>
    have same : change (color a) (color b) = cut ends color e := by
      rcases h with h | h
      · simp [cut, h]
      · simp [cut, h, symmetric (color a) (color b)]
    rw [tally, ← same]
    exact Nat.le_trans (triangle _ (color b) _) (Nat.add_le_add_left ih _)

def turns (label : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => turns label n + change (label n) (label (n + 1))

theorem portBound (label : Nat → Nat) (i n : Nat) (h : i ≤ n) :
    change (label 0) (label i) ≤ turns label n := by
  induction n generalizing i with
  | zero => have : i = 0 := by omega
            simp [this, change, turns]
  | succ n ih =>
    rw [turns]
    by_cases j : i ≤ n
    · exact Nat.le_trans (ih i j) (Nat.le_add_right _ _)
    · have : i = n + 1 := by omega
      subst i
      exact Nat.le_trans (triangle _ (label n) _)
        (Nat.add_le_add_right (ih n (Nat.le_refl n)) _)

def incident (ends : E → V × V) (e : E) : List V :=
  [(ends e).1, (ends e).2]

def splitBit (ends : E → V × V) (label : V → Nat → Nat)
    (ports : E → Fin 9 × Fin 9) (e : E) :=
  change (label (ends e).1 (ports e).1.val) (label (ends e).2 (ports e).2.val)

theorem atEdge (ends : E → V × V) (label : V → Nat → Nat)
    (ports : E → Fin 9 × Fin 9) (e : E) :
    cut ends (fun v => label v 0) e ≤ splitBit ends label ports e +
      tally (incident ends e) (fun v => turns (label v) 8) := by
  let a := label (ends e).1
  let b := label (ends e).2
  let i := (ports e).1.val
  let j := (ports e).2.val
  have ai := portBound a i 8 (Nat.le_of_lt_succ (ports e).1.isLt)
  have bj := portBound b j 8 (Nat.le_of_lt_succ (ports e).2.isLt)
  have first := triangle (a 0) (a i) (b 0)
  have last := triangle (a i) (b j) (b 0)
  rw [symmetric (b j) (b 0)] at last
  change change (a 0) (b 0) ≤ change (a i) (b j) + (turns a 8 + (turns b 8 + 0))
  omega

/-- Bound the cut in the original graph using only the split payload bits
    and changes of labels inside tokens in the first copy. The endpoints
    of original edges are identified with vertices in the first layer. -/
theorem order [DecidableEq E] [DecidableEq V]
    (G : List I) (H : List E) (vertices : List V) (d : Nat)
    (start : I → V × V) (ends : E → V × V) (route : I → List E)
    (walks : ∀ i ∈ G, Walk ends (start i).1 (start i).2 (route i))
    (inside : ∀ i ∈ G, route i ⊆ H)
    (loadBound : ∀ e ∈ H, load G route e ≤ d)
    (valid : ∀ e ∈ H, incident ends e ⊆ vertices)
    (degree : ∀ v ∈ vertices, load H (incident ends) v ≤ 3)
    (label : V → Nat → Nat) (ports : E → Fin 9 × Fin 9) :
    tally G (cut start (fun v => label v 0)) ≤
      d * (tally H (splitBit ends label ports) +
        3 * tally vertices (fun v => turns (label v) 8)) := by
  let color := fun v => label v 0
  let price := fun v => turns (label v) 8
  calc
    _ ≤ tally G (fun i => tally (route i) (cut ends color)) := by
      apply mono
      exact fun i hi => pathBound ends color (walks i hi)
    _ ≤ d * tally H (cut ends color) :=
      budget G H route inside d loadBound (cut ends color)
    _ ≤ _ := by
      apply Nat.mul_le_mul_left
      calc
        _ ≤ tally H (fun e => splitBit ends label ports e +
              tally (incident ends e) price) := by
          apply mono
          exact fun e _ => atEdge ends label ports e
        _ = _ := plus H (splitBit ends label ports) (fun e => tally (incident ends e) price)
        _ ≤ _ := Nat.add_le_add_left (budget H vertices (incident ends) valid 3 degree price) _

#print axioms budget
#print axioms pathBound
#print axioms atEdge
#print axioms order

end TapeCompose
