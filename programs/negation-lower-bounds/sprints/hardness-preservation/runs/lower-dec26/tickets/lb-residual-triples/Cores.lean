import Std.Tactic

/- A finite family can list each edge once in any vertex order.
   The deterministic comparison even allows repeated edges.
   The probabilistic construction uses simplicity separately. -/
namespace CoreCounts
variable {X : Type} [DecidableEq X]

abbrev Word (X : Type) := X → Bool
abbrev Family (X : Type) := List (List X)
abbrev Singles (X : Type) := List (X × Nat)

def full (w : Word X) (e : List X) := e.all w
def cnt (w : Word X) (g : Family X) := (g.filter (full w)).length
def includes (s e : List X) := s.all fun y => decide (y ∈ e)
def trim (s : List X) (g : Family X) := g.filter fun e => !includes s e

/-- Count the incident edges whose points outside s are in the background. -/
def paid (r : Word X) (s : List X) (g : Family X) :=
  (g.filter fun e =>
    includes s e && e.all (fun y => decide (y ∈ s) || r y)).length

def covers (n w : Word X) := ∀ y, w y = true → n y = true
def keeps (n w : Word X) (x : X) := ∀ y, w y = true → y ≠ x → n y = true
def active (x : X) (g : Family X) := ∃ e ∈ g, x ∈ e

private theorem liftCount {A : Type} (l : List A) (f h : A → Bool)
    (le : ∀ e ∈ l, f e = true → h e = true) :
    (l.filter f).length ≤ (l.filter h).length := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons e es ih =>
    have tail := ih fun a ha => le a (by simp [ha])
    have head := le e (by simp)
    cases hf : f e <;> cases hh : h e <;> simp_all <;> omega

variable {w r n : Word X} {x : X} {s : List X} {g : Family X}

omit [DecidableEq X] in
theorem more (g : Family X) (back : covers n r) : cnt r g ≤ cnt n g := by
  apply liftCount
  intro e _ hit
  simp only [full, List.all_eq_true] at *
  exact fun y hy => back _ (hit y hy)

theorem pay (here : full n s = true) (back : covers n r) :
    paid r s g ≤ cnt n g := by
  apply liftCount
  intro e _ hit
  simp only [full, List.all_eq_true, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at *
  intro y hy
  exact (hit.2 y hy).elim (here y) (back y)

theorem trim_le (s : List X) (g : Family X) (w : Word X) :
    cnt w (trim s g) ≤ cnt w g := by
  unfold trim cnt
  rw [List.filter_filter]
  exact liftCount _ _ _ fun _ _ h => (Bool.and_eq_true _ _ |>.mp h).1

theorem missed (absent : full w s ≠ true) :
    cnt w g ≤ cnt w (trim s g) := by
  unfold trim cnt
  rw [List.filter_filter]
  apply liftCount
  intro e _ hit
  have no : includes s e ≠ true := by
    intro sub
    apply absent
    simp only [includes, full, List.all_eq_true, decide_eq_true_eq] at *
    exact fun y hy => hit y (sub y hy)
  simp [hit, Bool.eq_false_iff.mpr no]

omit [DecidableEq X] in
theorem survive (hole : keeps n w x) (yes : full w s = true) (away : x ∉ s) :
    full n s = true := by
  simp only [full, List.all_eq_true] at *
  exact fun y hy => hole y (yes y hy) (fun eq => away (eq ▸ hy))

omit [DecidableEq X] in
theorem inactive (hole : keeps n w x) (away : ¬active x g) : cnt w g ≤ cnt n g := by
  apply liftCount
  intro e he yes
  exact survive hole yes fun hx => away ⟨e, he, hx⟩

/-- Record levels only at singleton steps. On the local route, larger
    cores have the first exclusion in (12) and the terminal family has
    (7) or the second exclusion. Reserved slots need neither exclusion. -/
inductive Trace (w r : Word X) (x : X) (tested : Prop) :
    Family X → Singles X → Prop
  | stop (g : Family X) (endTest : tested →
      cnt w g ≤ cnt r g ∨ (active x g → cnt w g = 0)) : Trace w r x tested g []
  | group (g : Family X) (s : List X) (ps : Singles X)
      (enough : cnt w g ≤ paid r s g)
      (away : tested → full w s = true → x ∉ s)
      (later : Trace w r x tested (trim s g) ps) : Trace w r x tested g ps
  | single (g : Family X) (p : X) (d : Nat) (ps : Singles X)
      (upper : cnt w g ≤ d) (lower : d ≤ paid r [p] g)
      (later : Trace w r x tested (trim [p] g) ps) :
      Trace w r x tested g ((p,d) :: ps)

variable {ps : Singles X} {tested : Prop} {p : X} {d b : Nat}

/-- A retained singleton pays its level even if preceding larger
    cores have been removed. No local collision estimate is used here. -/
theorem level (steps : Trace w r x tested g ps) (mem : (p,d) ∈ ps)
    (back : covers n r) (present : n p = true) : d ≤ cnt n g := by
  induction steps with
  | stop => simp at mem
  | group g s ps _ _ _ ih =>
    exact Nat.le_trans (ih mem) (trim_le s g n)
  | single g v k ps _ lower _ ih =>
    rcases List.mem_cons.mp mem with eq | later
    · cases eq
      exact Nat.le_trans lower (pay (by simp [full, present]) back)
    exact Nat.le_trans (ih later) (trim_le [v] g n)

/-- Read the singleton list until a background hit or a level below
    the quota. A hole before either event is forbidden. -/
def test (r : Word X) (x : X) (b : Nat) : Singles X → Prop
  | [] => True
  | (v,k) :: rest => k < b ∨ (v ≠ x ∧ (r v = true ∨ test r x b rest))

theorem follow (steps : Trace w r x True g ps) (hole : keeps n w x)
    (back : covers n r) (ok : test r x b ps) (yes : b ≤ cnt w g) :
    b ≤ cnt n g := by
  induction steps with
  | stop g terminal =>
    rcases terminal trivial with le | no
    · exact Nat.le_trans yes (Nat.le_trans le (more g back))
    by_cases inc : active x g
    · have zero := no inc
      omega
    exact Nat.le_trans yes (inactive hole inc)
  | group g s ps enough away _ ih =>
    by_cases complete : full w s = true
    · have retained := survive hole complete (away trivial complete)
      exact Nat.le_trans yes (Nat.le_trans enough (pay retained back))
    exact Nat.le_trans (ih ok (Nat.le_trans yes (missed complete))) (trim_le s g n)
  | single g v k ps upper lower _ ih =>
    rcases ok with small | ⟨ne, hit⟩
    · omega
    have settle : n v = true → b ≤ cnt n g := fun hv =>
      Nat.le_trans yes (Nat.le_trans upper (Nat.le_trans lower (pay (by simp [full, hv]) back)))
    by_cases hv : w v = true
    · exact settle (hole v hv ne)
    rcases hit with hr | cont
    · exact settle (back v hr)
    have absent : full w [v] ≠ true := by simpa [full] using hv
    exact Nat.le_trans (ih cont (Nat.le_trans yes (missed absent))) (trim_le [v] g n)

/-- The three options are (8) or direct activation, the local sequence,
    and protection of the first singleton in the original hypergraph. -/
def good (g : Family X) (b : Nat) (w r : Word X) (x : X) : Prop :=
  b ≤ cnt r g ∨
  (∃ ps, Trace w r x True g ps ∧ test r x b ps) ∨
  ∃ p d ps, Trace w r x False g ((p,d)::ps) ∧ p ≠ x ∧ b ≤ d ∧ cnt w (trim [p] g) < b

theorem keep (hole : keeps n w x) (back : covers n r)
    (ok : good g b w r x) (yes : b ≤ cnt w g) : b ≤ cnt n g := by
  rcases ok with force | ⟨ps, steps, htest⟩ | ⟨p,d,ps,steps,ne,pays,off⟩
  · exact Nat.le_trans force (more _ back)
  · exact follow steps hole back htest yes
  have hp : w p = true := by
    apply Classical.byContradiction
    intro no
    have absent : full w [p] ≠ true := by simpa [full] using no
    have high : b ≤ cnt w (trim [p] g) := Nat.le_trans yes (missed absent)
    omega
  exact Nat.le_trans pays (level steps (by simp) back (hole p hp ne))

#print axioms pay
#print axioms missed
#print axioms level
#print axioms follow
#print axioms keep
end CoreCounts
