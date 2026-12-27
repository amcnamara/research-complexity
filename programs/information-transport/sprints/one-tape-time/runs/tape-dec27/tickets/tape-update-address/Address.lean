import Growth

/- An event on an unchanged site has a frozen endpoint at the site BEFORE
   the step. The label contains the current input letter. A stationary end
   marker costs no extra advances. See checks.md for the translation. -/
namespace Address

open EditGrowth

abbrev Near (x y : Int) : Prop := x - 1 ≤ y ∧ y ≤ x + 1

structure Edges (f : Frozen) (g : Graph) : Prop where
  near : ∀ x y, Near x y → y ∈ ball g 1 x
  stop : ∀ x y, jump f x y → y ∈ ball g 1 x

theorem augment (f : Frozen) :
    ∃ g : Graph, Edges f g ∧ Degree g (f.labels.length + 3) ∧
      Cap g (2 * f.labels.length + 2) := by
  obtain ⟨v, spec, deg, _⟩ := collapse f
  let g : Graph := fun x => (x-1)::(x+1)::v x
  have inc {x y} (h : y ∈ g x) : y ∈ ball g 1 x := by
    rw [ball, List.mem_cons, List.mem_flatMap]
    exact .inr ⟨y, h, center _ _ _⟩
  refine ⟨g, ⟨?_,?_⟩, ?_, ?_⟩
  · intro x y h
    by_cases eq : y = x
    · rw [eq]
      exact center _ _ _
    apply inc
    simp only [g, List.mem_cons]
    unfold Near at h
    omega
  · exact fun x y h => inc (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ ((spec x y).mpr h)))
  · intro x
    have := deg x
    simp only [g, List.length_cons]
    omega
  intro b
  refine ⟨b::(b+1)::(v b ++ v (b+1)), ?_, ?_⟩
  · have := deg b
    have := deg (b+1)
    simp only [List.length_append, List.length_cons]
    omega
  intro x y e h
  simp only [g, List.mem_cons, spec] at e
  simp only [List.mem_cons, List.mem_append, spec]
  rcases e with left | right | ⟨q, valid, endp⟩
  · unfold Cross at h
    omega
  · unfold Cross at h
    omega
  exact firstCross endp valid h

/- Trace f a x q old n log ends with head x, label q. The log records
   every event site and also every visit to an already changed cell. An
   old step is unconstrained apart from unit movement and a valid label.
   A first change with a simultaneous advance costs one new old cell.
   The counter n charges only fresh, nonchanging advances or termination.
   A final answer can be given a dummy successor. -/
inductive Trace (f : Frozen) (a : Int) :
    Int → Int → List Int → Nat → List Int → Prop
  | start {q} (ok : q ∈ f.labels) : Trace f a a q [] 0 []
  | old {x q w n l z p} (past : Trace f a x q w n l) (hit : x ∈ w)
      (step : Near x z) (ok : p ∈ f.labels) :
      Trace f a z p w n (x::l)
  | quiet {x q w n l z p} (past : Trace f a x q w n l) (fresh : x ∉ w)
      (same : f.step x q = (z, some p)) :
      Trace f a z p w n l
  | edit {x q w n l z p} (past : Trace f a x q w n l) (fresh : x ∉ w)
      (event : f.step x q = (x, none)) (step : Near x z) (ok : p ∈ f.labels) :
      Trace f a z p (x::w) n (x::l)
  | read {x q w n l z p} (past : Trace f a x q w n l) (fresh : x ∉ w)
      (event : f.step x q = (x, none)) (step : Near x z) (ok : p ∈ f.labels) :
      Trace f a z p w (n+1) (x::l)

variable {f : Frozen} {g : Graph} {a x y z q p : Int} {w l : List Int} {n r t : Nat}

theorem widen (h : x ∈ ball g r a) (le : r ≤ t) : x ∈ ball g t a := by
  have hh := follow h (center g (t-r) x)
  rwa [show r + (t-r) = t by omega] at hh

theorem restart (ed : Edges f g) (h : x ∈ ball g r a) (s : Near x z)
    (valid : p ∈ f.labels) (tail : Ends f z p y) :
    y ∈ ball g (r+2) a :=
  follow (a := r+1) (b := 1) (follow h (ed.near x z s)) (ed.stop z y ⟨p, valid, tail⟩)

def Safe (f : Frozen) (g : Graph) (a x q : Int) (w l : List Int) (r : Nat) : Prop :=
  (∀ u ∈ w, u ∈ ball g r a) ∧
  (∀ u ∈ l, u ∈ ball g r a) ∧
  (∀ u, Ends f x q u → u ∈ ball g (r+2) a)

theorem freshStep (ed : Edges f g) (ih : Safe f g a x q w l r)
    (event : f.step x q = (x, none)) (step : Near x z) (ok : p ∈ f.labels) :
    Safe f g a z p (x::w) (x::l) (r+2) := by
  have hx := ih.2.2 x (.finish event)
  refine ⟨?_, ?_, fun _ tail => restart ed hx step ok tail⟩
  · intro u m
    rcases List.mem_cons.mp m with eq | old
    · exact eq ▸ hx
    exact widen (ih.1 u old) (by omega)
  intro u m
  rcases List.mem_cons.mp m with eq | old
  · exact eq ▸ hx
  exact widen (ih.2.1 u old) (by omega)

theorem invariant (ed : Edges f g) (run : Trace f a x q w n l) :
    Safe f g a x q w l (2 * (w.length + n)) := by
  induction run with
  | start ok =>
    refine ⟨by simp, by simp, ?_⟩
    exact fun u h => widen (ed.stop a u ⟨_, ok, h⟩) (by simp)
  | @old x q w n l z p _ hit step ok ih =>
    have hx := ih.1 x hit
    refine ⟨ih.1, ?_, fun _ tail => restart ed hx step ok tail⟩
    intro u m
    rcases List.mem_cons.mp m with eq | old
    · exact eq ▸ hx
    exact ih.2.1 u old
  | quiet _ _ same ih =>
    exact ⟨ih.1, ih.2.1, fun u tail => ih.2.2 u (.go same tail)⟩
  | @edit x q w n l z p _ _ event step ok ih =>
    rw [List.length_cons, show 2 * (w.length + 1 + n) = 2 * (w.length + n) + 2 by omega]
    exact freshStep ed ih event step ok
  | @read x q w n l z p _ _ event step ok ih =>
    rw [show 2 * (w.length + (n+1)) = 2 * (w.length + n) + 2 by omega]
    have h := freshStep ed ih event step ok
    exact ⟨fun u m => h.1 u (List.mem_cons_of_mem x m), h.2⟩

/-- One list for all traces, chosen before the trace or its edit locations. -/
theorem common (f : Frozen) (a : Int) (bits edits : Nat) :
    ∃ sites : List Int,
      sites.length ≤ bound (f.labels.length + 3) (2 * (bits + edits + 1))
        (2 * f.labels.length + 2) ∧
      a ∈ sites ∧
      ∀ x q w n l, Trace f a x q w n l → w.length ≤ edits → n ≤ bits+1 →
        ∀ y ∈ l, y ∈ sites := by
  obtain ⟨g, ed, deg, cap⟩ := augment f
  obtain ⟨out, size, covers⟩ := growth _ _ (2 * (bits + edits + 1)) _ deg cap a
  refine ⟨out, size, covers _ (center _ _ _), ?_⟩
  intro x q w n l run hw hn y hy
  exact covers _ (widen ((invariant ed run).2.1 y hy) (by omega))

#print axioms augment
#print axioms invariant
#print axioms common

end Address
