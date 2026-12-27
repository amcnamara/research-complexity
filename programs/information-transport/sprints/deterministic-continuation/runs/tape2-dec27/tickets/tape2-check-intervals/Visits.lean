import Std

/-!
One post-cut continuation. The exterior and a visited region share a
label (entry and return sides, augmented states, or a terminal outcome).
Each participant can take any number of steps per label. A local trace
may modify its private region between visits. The clock never appears.
-/
namespace IntervalCheck

variable {X I L S : Type}

/-- A finite labelled execution with an explicit predicate on the end state. -/
inductive Path {A B : Type} (step : A → B → A → Prop) (finish : A → Prop) :
    A → List B → Prop
  | nil {x} (done : finish x) : Path step finish x []
  | cons {x b y bs} (first : step x b y) (rest : Path step finish y bs) :
      Path step finish x (b :: bs)

variable [DecidableEq I]

def calls (i : I) : List (I × L) → List L
  | [] => []
  | (j,l) :: tail => if i = j then l :: calls i tail else calls i tail

abbrev Outside (X I L : Type) := X → (I × L) → X → Prop
abbrev Inside (I S L : Type) := I → S → L → S → Prop

/-- One exchange updates only the exterior and the addressed region. -/
def joint (env : Outside X I L) (act : Inside I S L) :
    Outside (X × (I → S)) I L :=
  fun x event y =>
    env x.1 event y.1 ∧
    act event.1 (x.2 event.1) event.2 (y.2 event.1) ∧
    ∀ i, i ≠ event.1 → y.2 i = x.2 i

def localPath (act : Inside I S L) (i : I) (s : S) (events : List (I × L)) :=
  Path (act i) (fun _ => True) s (calls i events)

variable {env : Outside X I L} {act : Inside I S L} {ok : X → Prop}
variable {x : X} {m : I → S} {events : List (I × L)}

theorem project (run : Path (joint env act) (fun p => ok p.1) (x,m) events) :
    Path env ok x events ∧ ∀ i, localPath act i (m i) events := by
  induction events generalizing x m with
  | nil =>
    cases run with
    | nil done => exact ⟨.nil done, fun _ => .nil trivial⟩
  | cons e es ih =>
    obtain ⟨j,l⟩ := e
    cases run with
    | @cons _ _ y _ h tail =>
      obtain ⟨ext, parts⟩ := ih (x := y.1) (m := y.2) tail
      refine ⟨.cons h.1 ext, ?_⟩
      intro i
      unfold localPath
      rw [calls]
      split
      · next he => subst i; exact .cons h.2.1 (parts j)
      · next ne =>
          have same : y.2 i = m i := h.2.2 i ne
          rw [← same]
          exact parts i

theorem assemble (ext : Path env ok x events)
    (parts : ∀ i, localPath act i (m i) events) :
    Path (joint env act) (fun p => ok p.1) (x,m) events := by
  induction ext generalizing m with
  | nil done => exact .nil done
  | @cons x e y es first _ ih =>
    obtain ⟨j,l⟩ := e
    have here := parts j
    simp only [localPath, calls, if_pos rfl] at here
    cases here with
    | @cons _ _ v _ enter rest =>
      let next : I → S := fun i => if i = j then v else m i
      apply Path.cons (y := (y,next))
      · exact ⟨first, by simpa [next] using enter, fun i ne => if_neg ne⟩
      apply ih
      intro i
      by_cases he : i = j
      · subst i
        simpa only [localPath, next, if_pos rfl] using rest
      · simpa only [localPath, calls, next, if_neg he] using parts i

/-- Each region can come from its own donor. The full traces, starting
    exterior states and initial tapes of the donors may all disagree. -/
theorem exchange (run : Path (joint env act) (fun p => ok p.1) (x,m) events)
    (replacement : I → S)
    (witness : ∀ i, ∃ (y : X) (u : I → S) (other : List (I × L)),
      Path (joint env act) (fun p => ok p.1) (y,u) other ∧
      u i = replacement i ∧ calls i other = calls i events) :
    Path (joint env act) (fun p => ok p.1) (x,replacement) events := by
  apply assemble (project run).1
  intro i
  obtain ⟨y,u,other,donor,eq,order⟩ := witness i
  unfold localPath
  rw [← eq, ← order]
  exact (project donor).2 i

/-- A read-only gap can answer any finite list of successful calls in
    the reference order. Calls leading to a genuine edit or a loop are
    omitted from the allowed relation. A halt can be a terminal label. -/
def staticGap (allows : I → S → L → Prop) : Inside I S L :=
  fun i s l s' => allows i s l ∧ s' = s

omit [DecidableEq I] in
theorem matchGap {allows : I → S → L → Prop} {i : I} {u v : S} {ls : List L}
    (run : Path (staticGap allows i) (fun _ => True) u ls)
    (entries : ∀ l, allows i u l → allows i v l) :
    Path (staticGap allows i) (fun _ => True) v ls := by
  induction ls with
  | nil => exact .nil trivial
  | cons l ls ih =>
    cases run with
    | cons he tail =>
      obtain ⟨a,rfl⟩ := he
      exact .cons ⟨entries l a, rfl⟩ (ih tail)

theorem gaps {allows : I → S → L → Prop}
    (run : Path (joint env (staticGap allows)) (fun p => ok p.1) (x,m) events)
    (replacement : I → S)
    (entries : ∀ i l, allows i (m i) l → allows i (replacement i) l) :
    Path (joint env (staticGap allows)) (fun p => ok p.1) (x,replacement) events := by
  obtain ⟨ext,parts⟩ := project run
  exact assemble ext (fun i => matchGap (parts i) (entries i))

#print axioms project
#print axioms assemble
#print axioms exchange
#print axioms gaps

end IntervalCheck
