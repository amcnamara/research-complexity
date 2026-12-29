import Colour

namespace Selection

section Observations
variable {I U : Type} (E : I → U → Prop)

/-- One deterministic reply for each Boolean observation, legal for every input. -/
def CommonRule : Prop :=
  ∃ reply : (U → Bool) → Bool, ∀ f i, ∃ x, E i x ∧ f x = reply f

theorem common_iff :
    CommonRule E ↔ ∀ i j, ∃ x, E i x ∧ E j x := by
  classical
  constructor
  · rintro ⟨reply, valid⟩ i j
    let f := fun x => decide (E i x)
    obtain ⟨u, hu, eu⟩ := valid f i
    obtain ⟨v, hv, ev⟩ := valid f j
    have hv' : f v = true := ev.trans (eu.symm.trans (decide_eq_true hu))
    exact ⟨v, of_decide_eq_true hv', hv⟩
  · intro meet
    refine ⟨fun f => if ∀ i, ∃ x, E i x ∧ f x = false then false else true, ?_⟩
    intro f j
    by_cases h : ∀ i, ∃ x, E i x ∧ f x = false
    · simpa only [if_pos h] using h j
    · simp only [if_neg h]
      apply Classical.byContradiction
      intro bad
      apply h
      intro i
      obtain ⟨x, hix, hjx⟩ := meet i j
      cases e : f x with
      | true => exact (bad ⟨x, hjx, e⟩).elim
      | false => exact ⟨x, hix, e⟩
end Observations

abbrev Vertex (U : Type) := Bool × Bool × U

section Graph
variable {U : Type} (zero a : U) (g : U → U)

def next (v : Vertex U) : Vertex U :=
  (true, v.1, if v.1 then v.2.2 else a)

def prev (v : Vertex U) : Vertex U :=
  (v.1 && v.2.1, false, if v.2.1 then g v.2.2 else zero)

theorem graph_source : Source (next a) (prev zero g) (false,false,zero) := by
  simp [Source, prev, next]

theorem graph_answers (ha : g a = a) (c t : Bool) (x : U) :
    Answer (next a) (prev zero g) (false,false,zero) (c,t,x) ↔
      c = true ∧ g x = x ∧ (t = true ∨ x ≠ a) := by
  cases c <;> cases t <;> simp [Answer, next, prev]
  all_goals by_cases e : x = a <;> simp_all [Ne.symm]
end Graph

abbrev Digit := Bool × Bool

-- Letters 0, 1 and 2 stand for 00, 01 and 10.  The omitted letter is z.
def change (z : Fin 3) (x : Digit) : Digit :=
  if z = 0 then (x.1, !x.1)
  else if z = 1 then (x.1, false)
  else (false, x.2)

def chosen (z : Fin 3) : Digit := (false, decide (z = 0))

theorem chosen_fixed : ∀ z, change z (chosen z) = chosen z := by decide

theorem common_digit : ∀ i j, ∃ a b : Bool,
    change i (a,b) = (a,b) ∧ change j (a,b) = (a,b) := by decide

theorem digit_rule : ∀ (z : Fin 3) (a b : Bool),
    change z (a,b) = (a,b) ↔ (a,b) ≠ (true,true) ∧
      (a,b) ≠ (decide (z = 2), decide (z = 1)) := by decide

variable {J : Type}
def graph (z : J → Fin 3) : Vertex (J → Digit) → Prop :=
  Answer (next (fun j => chosen (z j)))
    (prev (fun _ => (false,false)) (fun x j => change (z j) (x j)))
    (false,false,fun _ => (false,false))

theorem graph_rule : CommonRule (graph (J := J)) := by
  rw [common_iff]
  intro z w
  have both (j : J) : ∃ x, change (z j) x = x ∧ change (w j) x = x := by
    obtain ⟨a,b,h⟩ := common_digit (z j) (w j)
    exact ⟨(a,b),h⟩
  let x := fun j => Classical.choose (both j)
  refine ⟨(true,true,x), ?_, ?_⟩
  · unfold graph
    rw [graph_answers _ _ _ (funext fun j => chosen_fixed (z j))]
    exact ⟨rfl, funext fun j => (Classical.choose_spec (both j)).1, Or.inl rfl⟩
  · unfold graph
    rw [graph_answers _ _ _ (funext fun j => chosen_fixed (w j))]
    exact ⟨rfl, funext fun j => (Classical.choose_spec (both j)).2, Or.inl rfl⟩

section Tree
variable {I U : Type} {l b v : Nat}

/-- List length, remaining side bits, remaining membership checks.
    A successful membership check can always return that vertex immediately. -/
inductive Tree (I U : Type) (l : Nat) : Nat → Nat → Type where
  | leaf {b v} (xs : List U) (len : xs.length ≤ l) : Tree I U l b v
  | obs {b v} (f : U → Bool) (yes no : Tree I U l b v) : Tree I U l b v
  | side {b v} (f : I → Bool) (yes no : Tree I U l b v) : Tree I U l (b+1) v
  | check {b v} (x : U) (no : Tree I U l b v) : Tree I U l b (v+1)

variable (reply : (U → Bool) → Bool) (E : I → U → Prop)

def wins (i : I) : {b v : Nat} → Tree I U l b v → Prop
  | _, _, .leaf xs _ => ∃ x ∈ xs, E i x
  | _, _, .obs f a d => if reply f then wins i a else wins i d
  | _, _, .side f a d => if f i then wins i a else wins i d
  | _, _, .check x d => E i x ∨ wins i d

def collect : {b v : Nat} → Tree I U l b v → List U
  | _, _, .leaf xs _ => xs
  | _, _, .obs f a d => if reply f then collect a else collect d
  | _, _, .side _ a d => collect a ++ collect d
  | _, _, .check x d => x :: collect d

theorem collect_bound (t : Tree I U l b v) :
    (collect reply t).length ≤ (v+l) * 2^b := by
  induction t with
  | @leaf b v xs h =>
    simp only [collect]
    have p : 0 < 2^b := Nat.pow_pos (by decide)
    exact Nat.le_trans h (Nat.le_trans (Nat.le_add_left l v) (Nat.le_mul_of_pos_right _ p))
  | obs f a d ha hd =>
    simp only [collect]
    split <;> assumption
  | side f a d ha hd =>
    simp only [collect, List.length_append, Nat.pow_succ, ← Nat.mul_assoc]
    omega
  | @check b v x d hd =>
    have p : 0 < 2^b := Nat.pow_pos (by decide)
    simp only [collect, List.length_cons, Nat.add_mul, Nat.one_mul] at hd ⊢
    omega

theorem collect_hits (i : I) (t : Tree I U l b v) :
    wins reply E i t → ∃ x ∈ collect reply t, E i x := by
  induction t with
  | leaf xs h => exact id
  | obs f a d ha hd =>
    cases e : reply f <;> simp only [wins, collect, e, Bool.false_eq_true, if_false, if_true] <;>
      assumption
  | side f a d ha hd =>
    simp only [wins, collect, List.mem_append]
    split
    · intro h
      obtain ⟨x, hx, ok⟩ := ha h
      exact ⟨x, Or.inl hx, ok⟩
    · intro h
      obtain ⟨x, hx, ok⟩ := hd h
      exact ⟨x, Or.inr hx, ok⟩
  | check x d hd =>
    simp only [wins, collect, List.mem_cons]
    rintro (ok | h)
    · exact ⟨x, Or.inl rfl, ok⟩
    · obtain ⟨y, hy, ok⟩ := hd h
      exact ⟨y, Or.inr hy, ok⟩

theorem common_list (common : CommonRule E) (t : Tree I U l b v)
    (correct : ∀ (r : (U → Bool) → Bool) i, (∀ f, ∃ x, E i x ∧ f x = r f) → wins r E i t) :
    ∃ xs : List U, xs.length ≤ (v+l) * 2^b ∧ ∀ i, ∃ x ∈ xs, E i x := by
  obtain ⟨r, legal⟩ := common
  exact ⟨collect r t, collect_bound r t,
    fun i => collect_hits r E i t (correct r i fun f => legal f i)⟩
end Tree

def letter (x : Digit) : Fin 3 :=
  if x.1 then 2 else if x.2 then 1 else 0

theorem differs : ∀ (z : Fin 3) (a b : Bool),
    change z (a,b) = (a,b) → letter (a,b) ≠ z := by decide

def project (u : Vertex (J → Digit)) : J → Fin 3 :=
  fun j => letter (u.2.2 j)

theorem avoids (z : J → Fin 3) (u : Vertex (J → Digit)) (h : graph z u) :
    ∀ j, project u j ≠ z j := by
  rcases u with ⟨c,t,x⟩
  unfold graph at h
  rw [graph_answers _ _ _ (funext fun j => chosen_fixed (z j))] at h
  intro j
  exact differs (z j) (x j).1 (x j).2 (congrFun h.2.1 j)

/-- The subcube with centre y consists of all z differing from y at every site. -/
def Covers (xs : List (J → Fin 3)) : Prop :=
  ∀ z : J → Fin 3, ∃ y ∈ xs, ∀ j, y j ≠ z j

theorem cover_required {l b v : Nat}
    (t : Tree (J → Fin 3) (Vertex (J → Digit)) l b v)
    (correct : ∀ (r : (Vertex (J → Digit) → Bool) → Bool) z,
      (∀ f, ∃ x, graph z x ∧ f x = r f) → wins r graph z t) :
    ∃ xs : List (J → Fin 3), xs.length ≤ (v+l) * 2^b ∧ Covers xs := by
  obtain ⟨xs, len, hits⟩ := common_list graph graph_rule t correct
  refine ⟨xs.map project, by simpa using len, ?_⟩
  intro z
  obtain ⟨u, mem, ok⟩ := hits z
  exact ⟨project u, List.mem_map.mpr ⟨u,mem,rfl⟩, avoids z u ok⟩

#print axioms cover_required
#print axioms common_list
#print axioms common_iff
#print axioms graph_source
#print axioms graph_answers
#print axioms digit_rule
#print axioms graph_rule
end Selection
