import Std

/-!
Local replacement with just two snapshots. The donor gives only the
inside visits. It can have a completely different outside itinerary.
-/
namespace LocalArchive

abbrev Chunk := List Bool

variable {P E I O : Type}

inductive Visits (inside : P → I → Chunk → I → Prop) :
    List P → I → List Chunk → I → Prop
  | stop (a) : Visits inside [] a [] a
  | more {p a w b ps ws c} : inside p a w b → Visits inside ps b ws c →
      Visits inside (p :: ps) a (w :: ws) c

inductive Portion (inside : P → I → Chunk → I → Prop)
    (outside : E → O → Chunk → O → Prop) :
    List (P ⊕ E) → I → O → List Chunk → I → O → Prop
  | stop (a l) : Portion inside outside [] a l [] a l
  | enter {p a w b ps l ws c r} : inside p a w b →
      Portion inside outside ps b l ws c r →
      Portion inside outside (.inl p :: ps) a l (w :: ws) c r
  | leave {e a w l j ps ws c r} : outside e l w j →
      Portion inside outside ps a j ws c r →
      Portion inside outside (.inr e :: ps) a l (w :: ws) c r

def ports : List (P ⊕ E) → List P
  | [] => []
  | .inl p :: ps => p :: ports ps
  | .inr _ :: ps => ports ps

def within : List (P ⊕ E) → List Chunk → List Chunk
  | .inl _ :: ps, w :: ws => w :: within ps ws
  | .inr _ :: ps, _ :: ws => within ps ws
  | _, _ => []

def other : List (P ⊕ E) → List Chunk → List Chunk
  | .inr _ :: ps, w :: ws => w :: other ps ws
  | .inl _ :: ps, _ :: ws => other ps ws
  | _, _ => []

variable {inside : P → I → Chunk → I → Prop}
         {outside : E → O → Chunk → O → Prop}
         {ps : List (P ⊕ E)} {a b c : I} {l r : O} {ws us : List Chunk}

theorem extract (h : Portion inside outside ps a l ws c r) :
    Visits inside (ports ps) a (within ps ws) c := by
  induction h with
  | stop => exact .stop _
  | enter one _ tail => exact .more one tail
  | leave _ _ tail => exact tail

/-- Interior start and finish are arbitrary here. Taking them equal to
    the two actual snapshots gives exactly the old global endpoints. -/
theorem replace {a' c' : I} (h : Portion inside outside ps a l ws c r)
    (donor : Visits inside (ports ps) a' us c') :
    ∃ vs, Portion inside outside ps a' l vs c' r ∧
      within ps vs = us ∧ other ps vs = other ps ws := by
  induction h generalizing a' us with
  | stop =>
    cases donor
    exact ⟨[],.stop _ _,rfl,rfl⟩
  | @enter p a w b ps l ws c r first _ tail =>
    change Visits inside (p :: ports ps) a' us c' at donor
    cases donor with
    | more piece rest =>
      obtain ⟨vs,path,hv,ho⟩ := tail rest
      exact ⟨_,.enter piece path,by simp [within,hv],ho⟩
  | @leave e a w l j ps ws c r first _ tail =>
    obtain ⟨vs,path,hv,ho⟩ := tail donor
    exact ⟨_,.leave first path,hv,by simp [other,ho]⟩

theorem sameArrival {qs : List (P ⊕ E)} {l' r' : O}
    (ref : Portion inside outside ps a l ws c r)
    (donor : Portion inside outside qs a l' us c r')
    (record : ports qs = ports ps) :
    ∃ vs, Portion inside outside ps a l vs c r ∧
      within ps vs = within qs us ∧ other ps vs = other ps ws := by
  have localized := extract donor
  rw [record] at localized
  exact replace ref localized

def Functional (inside : P → I → Chunk → I → Prop) :=
  ∀ p x w y z, inside p x w y → inside p x w z → y = z

theorem readBack {qs : List P} (det : Functional inside)
    (first : Visits inside qs a ws b) (second : Visits inside qs a ws c) :
    b = c := by
  induction first with
  | stop => cases second; rfl
  | more step _ ih =>
    cases second with
    | more alt tail =>
      have eq := det _ _ _ _ _ step alt
      cases eq
      exact ih tail

/-- Entry and exit labels include the next unread letter, or none at the marker.
    This independent interface checks concatenation even for zero advances. -/
structure Port where
  before : Option Bool
  after : Option Bool
  n : Nat

def fits (p : Port) (w : Chunk) :=
  w.length = p.n ∧ (if w = [] then p.after else w.head?) = p.before

inductive Joined : Option Bool → List Port → List Chunk → Option Bool → Prop
  | stop (a) : Joined a [] [] a
  | cons {p w ps ws z} : fits p w → Joined p.after ps ws z →
      Joined p.before (p :: ps) (w :: ws) z

def Seen : List Port → Chunk → Prop
  | [], _ => True
  | p :: ps, s =>
    s.head? = p.before ∧ (s.drop p.n).head? = p.after ∧ Seen ps (s.drop p.n)

theorem held {x z : Option Bool} {ts : List Port} {rest : Chunk}
    (path : Joined x ts ws z) (last : rest.head? = z) :
    (ws.flatten ++ rest).head? = x ∧ Seen ts (ws.flatten ++ rest) := by
  induction path with
  | stop => exact ⟨last,trivial⟩
  | @cons p w ps ws z ok _ tail =>
    obtain ⟨entry,seen⟩ := tail last
    rw [List.flatten_cons,List.append_assoc]
    have start : (w ++ (ws.flatten ++ rest)).head? = p.before := by
      rw [← ok.2]
      cases w <;> simp [entry]
    have skip : (w ++ (ws.flatten ++ rest)).drop p.n = ws.flatten ++ rest := by
      rw [← ok.1,List.drop_left]
    exact ⟨start,by rw [Seen,skip]; exact ⟨start,entry,seen⟩⟩

#print axioms LocalArchive.sameArrival
#print axioms LocalArchive.readBack
#print axioms LocalArchive.held
end LocalArchive
