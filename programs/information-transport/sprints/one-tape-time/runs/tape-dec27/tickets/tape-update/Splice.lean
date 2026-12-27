import Std

/- A side owns the scanned work cell, including on the transition that
   leaves it. State contains the control, active side and work coordinate.
   At a crossing only finitely many coordinates are possible. Both stores
   have the same type (one may use padding). No elapsed time is observable. -/
namespace RowMotion

structure Machine (Q Store : Type) where
  step : Q → Store → Option Bool → Q → Store → Bool → Bool → Prop
  accept : Q → Store → Prop

structure Port (Q : Type) where
  state : Q
  left : Nat
  symbol : Option Bool

abbrev Word := List Bool
variable {Q S : Type} {M : Machine Q S}

def advance (x : Word) (b : Bool) : Word := if b then x.tail else x

/-- The last flag means leaving the current side. Read-only input
    can stay, including on a crossing. Only endmarker halts are needed. -/
inductive Run (M : Machine Q S) : Q → S → S → Word → List (Port Q) → Prop where
  | halt {q a b} (accepts : M.accept q a) : Run M q a b [] []
  | localStep {q a b w q' a' move t}
      (step : M.step q a w.head? q' a' move false)
      (next : Run M q' a' b (advance w move) t) :
      Run M q a b w t
  | cross {q a b w q' a' move t}
      (step : M.step q a w.head? q' a' move true)
      (next : Run M q' b a' (advance w move) t) :
      Run M q a b w (⟨q', (advance w move).length, (advance w move).head?⟩ :: t)

variable {q : Q} {a b : S} {x : Word} {t : List (Port Q)}

/-- No crossing implies that the other store can be replaced freely. -/
theorem passive (r : Run M q a b x t) (ht : t = []) (other : S) :
    Run M q a other x t := by
  induction r with
  | halt h => exact .halt h
  | localStep h _ ih => exact .localStep h (ih ht)
  | cross => contradiction

private theorem joinHead {l u v : Word} (h : v.head? = u.head?) :
    (l ++ v).head? = (l ++ u).head? := by
  cases l <;> simp [h]

/-- Peel a single transition from the first segment. The symbol at
    the replacement point matters when the transition pauses. -/
private theorem restore {move : Bool} {l u : Word} (eq : advance x move = l ++ u) :
    ∃ p : Word, x = p ++ u ∧
      ∀ v : Word, v.head? = u.head? →
        (p ++ v).head? = x.head? ∧ advance (p ++ v) move = l ++ v := by
  cases move with
  | false =>
    change x = l ++ u at eq
    exact ⟨l, eq, fun v h => ⟨by rw [eq]; exact joinHead h, rfl⟩⟩
  | true =>
    cases x with
    | nil =>
      simp [advance] at eq
      obtain ⟨rfl, rfl⟩ := eq
      refine ⟨[], rfl, ?_⟩
      intro v h
      cases v <;> simp_all [advance]
    | cons c rest =>
      change rest = l ++ u at eq
      exact ⟨c :: l, by rw [eq]; rfl, fun _ _ => ⟨rfl, rfl⟩⟩

/-- The first crossing yields a consumed prefix, the new inactive store,
    and a way to replace all later behavior, including the old passive store. -/
theorem splitFirst (r : Run M q a b x t) :
    ∀ (e : Port Q) (es : List (Port Q)), t = e :: es →
      ∃ (p u : Word) (c : S), x = p ++ u ∧
        e.left = u.length ∧ e.symbol = u.head? ∧ Run M e.state b c u es ∧
        ∀ (z : S) (v : Word), v.length = u.length → v.head? = u.head? →
          Run M e.state z c v es → Run M q a z (p ++ v) (e :: es) := by
  induction r with
  | halt => intros; contradiction
  | localStep h _ ih =>
    intro e es he
    obtain ⟨l,u,c,hl,hlen,hsym,rest,replay⟩ := ih e es he
    obtain ⟨p,hp,keep⟩ := restore hl
    refine ⟨p,u,c,hp,hlen,hsym,rest,?_⟩
    intro z v len head later
    obtain ⟨sym,adv⟩ := keep v head
    apply Run.localStep (by rw [sym]; exact h)
    rw [adv]
    exact replay z v len head later
  | cross h next =>
    intro e es he
    cases he
    obtain ⟨p,hp,keep⟩ := restore (move := _) (l := []) (x := _) (u := _) rfl
    refine ⟨p,_,_,hp,rfl,rfl,next,?_⟩
    intro z v len head later
    obtain ⟨sym,adv⟩ := keep v head
    simp only [List.nil_append] at adv
    have hstep := h
    rw [← sym] at hstep
    have final := Run.cross hstep (by rw [adv]; exact later)
    rw [adv, len, head] at final
    exact final


/-- The input prefix consumed before the first exit, or the whole input
    if the run never leaves. -/
def before (x : Word) : List (Port Q) → Nat
  | [] => x.length
  | e :: _ => x.length - e.left

/-- Combine the first run's active side and the second run's passive side.
    No equality of elapsed times or of the starting input symbol is needed.
    The state and first store come from the first run. -/
theorem splice {q' : Q} {a' b' : S} {y : Word}
    (donor : Run M q a b x t) (reference : Run M q' a' b' y t) :
    ∃ z : Word, z.length = x.length ∧ z.head? = x.head? ∧
      z.take (before x t) = x.take (before x t) ∧ Run M q a b' z t := by
  induction t generalizing q q' a a' b b' x y with
  | nil => exact ⟨x, rfl, rfl, rfl, passive donor rfl b'⟩
  | cons e es ih =>
    obtain ⟨p,u,c,eq,hu,su,du,attach⟩ := splitFirst donor e es rfl
    obtain ⟨_,v,_,_,hv,sv,rv,_⟩ := splitFirst reference e es rfl
    obtain ⟨w,hw,sw,_,tail⟩ := ih rv du
    have len : w.length = u.length := hw.trans (hv.symm.trans hu)
    have sym : w.head? = u.head? := sw.trans (sv.symm.trans su)
    refine ⟨p ++ w, ?_, ?_, ?_, attach b' w len sym tail⟩
    · simp [eq, len]
    · rw [eq]; exact joinHead sym
    · have start : before x (e :: es) = p.length := by simp [before, eq, hu]
      rw [start, eq]
      simp

/-- On a common starting view, all whole rows read before the first exit
    can occur on the same reference configuration with an appropriate suffix. -/
theorem rowOnReference {b' : S} {y : Word} {n : Nat}
    (donor : Run M q a b x t) (reference : Run M q a b' y t)
    (sameLength : x.length = y.length) (early : n ≤ before x t) :
    ∃ z : Word, z.length = y.length ∧ z.take n = x.take n ∧ Run M q a b' z t := by
  obtain ⟨z,hz,_,h,r⟩ := splice donor reference
  refine ⟨z,hz.trans sameLength,?_,r⟩
  have h' := congrArg (List.take n) h
  simpa [List.take_take, Nat.min_eq_left early, Nat.min_eq_right early] using h'

#print axioms splitFirst
#print axioms splice
#print axioms rowOnReference
end RowMotion
