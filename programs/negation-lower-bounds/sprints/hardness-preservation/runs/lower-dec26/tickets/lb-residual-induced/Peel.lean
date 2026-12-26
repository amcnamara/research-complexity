import Std.Tactic

/- Deterministic graph comparison. List each undirected edge once in
   either orientation. The proofs here also work with repetitions. -/
namespace Induced
variable {X : Type} [DecidableEq X]
abbrev Word (X : Type) := X → Bool
abbrev Graph (X : Type) := List (X × X)

def inside (w : Word X) (e : X × X) := w e.1 && w e.2
def touches (p : X) (e : X × X) := decide (e.1 = p ∨ e.2 = p)
def edges (w : Word X) (g : Graph X) := (g.filter (inside w)).length
def active (x : X) (g : Graph X) := ∃ e ∈ g, touches x e = true
def trim (p : X) (g : Graph X) : Graph X := g.filter fun e => !touches p e
def star (r : Word X) (p : X) (g : Graph X) :=
  (g.filter fun e => decide (e.1 = p ∧ r e.2 = true ∨ e.2 = p ∧ r e.1 = true)).length

variable {g : Graph X} {p x : X} {w n r : Word X}

private theorem liftCount {A : Type} (l : List A) (f h : A → Bool)
    (le : ∀ e ∈ l, f e = true → h e = true) :
    (l.filter f).length ≤ (l.filter h).length := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons e es ih =>
    have tail := ih fun a ha => le a (by simp [ha])
    have head := le e (by simp)
    cases hf : f e <;> cases hh : h e <;> simp_all <;> omega

def Keeps (n w : Word X) (x : X) := ∀ y, w y = true → y ≠ x → n y = true
def Covers (n r : Word X) := ∀ y, r y = true → n y = true

omit [DecidableEq X] in
theorem more (g : Graph X) (back : Covers n r) : edges r g ≤ edges n g := by
  apply liftCount
  intro e _ hit
  simp only [inside, Bool.and_eq_true] at *
  exact ⟨back _ hit.1, back _ hit.2⟩

theorem star_le (pHere : n p = true) (back : Covers n r) :
    star r p g ≤ edges n g := by
  apply liftCount
  intro e _ hit
  simp only [decide_eq_true_eq, inside, Bool.and_eq_true] at *
  rcases hit with ⟨eq,h⟩ | ⟨eq,h⟩
  · exact ⟨eq.symm ▸ pHere, back _ h⟩
  exact ⟨back _ h, eq.symm ▸ pHere⟩

theorem untouched (hole : Keeps n w x) (away : ¬active x g) :
    edges w g ≤ edges n g := by
  apply liftCount
  intro e he yes
  have ht : ¬(e.1 = x ∨ e.2 = x) := fun h => away ⟨e, he, decide_eq_true h⟩
  simp only [inside, Bool.and_eq_true] at *
  exact ⟨hole _ yes.1 (fun h => ht (.inl h)), hole _ yes.2 (fun h => ht (.inr h))⟩

theorem trim_le (p : X) (g : Graph X) (w : Word X) :
    edges w (trim p g) ≤ edges w g := by
  unfold trim edges
  rw [List.filter_filter]
  exact liftCount _ _ _ fun _ _ hit => (Bool.and_eq_true _ _ |>.mp hit).1

theorem absent (away : w p ≠ true) : edges w g ≤ edges w (trim p g) := by
  unfold trim edges
  rw [List.filter_filter]
  apply liftCount
  intro e _ hit
  have ht : touches p e = false := by
    simp only [inside, Bool.and_eq_true] at hit
    apply decide_eq_false
    rintro (eq | eq)
    · exact away (eq ▸ hit.1)
    exact away (eq ▸ hit.2)
  simp [ht, hit]

/-- At the terminal graph use either the large-graph count comparison
    or the absence of any induced edge when the hole is active. -/
inductive Peels (w r : Word X) (x : X) : Graph X → List X → Prop
  | stop (g : Graph X) (last : edges w g ≤ edges r g ∨ (active x g → edges w g = 0)) :
      Peels w r x g []
  | step (g : Graph X) (p : X) (ps : List X)
      (enough : edges w g ≤ star r p g)
      (later : Peels w r x (trim p g) ps) : Peels w r x g (p :: ps)

/-- If the hole is on the list it is preceded by a background hit. -/
def earlier (r : Word X) (x : X) : List X → Prop
  | [] => True
  | p :: ps => p ≠ x ∧ (r p = true ∨ earlier r x ps)

theorem peel (hole : Keeps n w x) (back : Covers n r) {ps : List X}
    (steps : Peels w r x g ps) (ok : earlier r x ps) : edges w g ≤ edges n g := by
  induction steps with
  | stop g last =>
    rcases last with small | none
    · exact Nat.le_trans small (more _ back)
    by_cases xh : active x g
    · exact (none xh) ▸ Nat.zero_le _
    exact untouched hole xh
  | step g p ps enough later ih =>
    obtain ⟨ne, test⟩ := ok
    by_cases present : w p = true
    · exact Nat.le_trans enough (star_le (hole _ present ne) back)
    rcases test with yes | next
    · exact Nat.le_trans enough (star_le (back p yes) back)
    exact Nat.le_trans (absent present) (Nat.le_trans (ih next) (trim_le p g n))

/-- The alternative test (13) can be used when deleting the first vertex. -/
def localOK (g : Graph X) (b : Nat) (w r : Word X) (x : X) : Prop :=
  ∃ ps, Peels w r x g ps ∧
    (earlier r x ps ∨ (∃ tail, ps = x :: tail ∧ b ≤ edges r (trim x g)))

/-- If a reserved slot can pass, it needs p. The inequality for the
    retained star is only needed when the hole is incident to the graph.
    The last two bounds use the number z of active background vertices
    and an upper bound c on the number of edges off p. -/
def reservedOK (g : Graph X) (b : Nat) (w r : Word X) (x : X) : Prop :=
  edges w g < b ∨ ∃ p, p ≠ x ∧ edges w (trim p g) < b ∧
    (active x g → w p = true → ∃ c z : Nat, b ≤ c ∧ 4*c ≤ z ∧ z ≤ star r p g + 1 + 2*c)

theorem reserved (b : Nat) (hole : Keeps n w x) (back : Covers n r)
    (ok : reservedOK g b w r x) (pass : b ≤ edges w g) : b ≤ edges n g := by
  rcases ok with stop | ⟨p, ne, need, supply⟩
  · omega
  by_cases has : active x g
  · have yes : w p = true := by
      apply Classical.byContradiction
      intro no
      have low := Nat.le_trans pass (absent no)
      omega
    obtain ⟨c,z,lo,hz,up⟩ := supply has yes
    have cnt : star r p g ≤ edges n g := star_le (hole _ yes ne) back
    omega
  exact Nat.le_trans pass (untouched hole has)

theorem keep (b : Nat) (hole : Keeps n w x) (back : Covers n r)
    (ok : localOK g b w r x ∨ reservedOK g b w r x)
    (pass : b ≤ edges w g) : b ≤ edges n g := by
  rcases ok with ⟨ps, chain, test | ⟨_, _, enough⟩⟩ | protectedCase
  · exact Nat.le_trans pass (peel hole back chain test)
  · exact Nat.le_trans enough (Nat.le_trans (trim_le x g r) (more g back))
  exact reserved b hole back protectedCase pass

#print axioms star_le
#print axioms absent
#print axioms peel
#print axioms reserved
#print axioms keep
end Induced
