import Routes

/-! Realize a routing tree as a Cover with common terminal vertices,
then put the upper and lower bounds in precisely the same model. -/

namespace Five

open Forced

variable {A B K : Type} {term : K → A → B → Prop} {X L R : A → Prop} {Y U V : B → Prop}
  {n m : Nat}

def rectangle (P : A → B → Prop) : Prop :=
  ∀ a b a' b', P a b → P a' b' → P a b'

/-- A subtree shares the given sinks. Some of these may have
no incoming edge until the entire tree has been built. -/
structure Part (term : K → A → B → Prop) (X : A → Prop) (Y : B → Prop) (n : Nat) where
  J : Type
  finite : Fintype J
  size : @Fintype.card J finite + 1 = n
  root : J ⊕ K
  child : J → Bool → J ⊕ K
  rank : J → Nat
  height : Nat
  low : ∀ v : J ⊕ K, Sum.elim rank (fun _ => 0) v < height
  down : ∀ j k, Sum.elim rank (fun _ => 0) (child j k) < rank j
  box : J → A → B → Prop
  rect : ∀ j, rectangle (box j)
  allPairs : ∀ a b, X a → Y b → Sum.elim box term root a b
  step : ∀ j a b, box j a b → ∃ k, Sum.elim box term (child j k) a b
  incoming : ∀ j, Sum.inl j = root ∨ ∃ i k, child i k = .inl j

def Part.leaf (k : K) (valid : ∀ a b, X a → Y b → term k a b) : Part term X Y 1 where
  J := Empty
  finite := inferInstance
  size := by simp
  root := .inr k
  child := Empty.elim
  rank := Empty.elim
  height := 1
  low := by rintro (e|t); exact e.elim; exact Nat.zero_lt_one
  down := fun e => e.elim
  box := Empty.elim
  rect := fun e => e.elim
  allPairs := valid
  step := fun e => e.elim
  incoming := fun e => e.elim

def Part.join (p : Part term L U n) (q : Part term R V m)
    (split : ∀ a b, X a → Y b → (L a ∧ U b) ∨ (R a ∧ V b)) :
    Part term X Y (n+m) := by
  letI := p.finite
  letI := q.finite
  let J := Option (p.J ⊕ q.J)
  let inL : p.J → J := fun j => some (.inl j)
  let inR : q.J → J := fun j => some (.inr j)
  let left : p.J ⊕ K → J ⊕ K := Sum.map inL id
  let right : q.J ⊕ K → J ⊕ K := Sum.map inR id
  let edge : J → Bool → J ⊕ K
    | none, false => left p.root
    | none, true => right q.root
    | some (.inl j), k => left (p.child j k)
    | some (.inr j), k => right (q.child j k)
  let box : J → A → B → Prop
    | none => fun a b => X a ∧ Y b
    | some (.inl j) => p.box j
    | some (.inr j) => q.box j
  let rank : J → Nat
    | none => p.height + q.height
    | some (.inl j) => p.rank j
    | some (.inr j) => q.rank j
  have bl (v) : Sum.elim box term (left v) = Sum.elim p.box term v := by cases v <;> rfl
  have br (v) : Sum.elim box term (right v) = Sum.elim q.box term v := by cases v <;> rfl
  have rl (v) : Sum.elim rank (fun _ => 0) (left v) =
      Sum.elim p.rank (fun _ => 0) v := by cases v <;> rfl
  have rr (v) : Sum.elim rank (fun _ => 0) (right v) =
      Sum.elim q.rank (fun _ => 0) v := by cases v <;> rfl
  refine ⟨J,inferInstance,?_,.inl none,edge,rank,p.height+q.height+1,?_,?_,box,?_,
          fun _ _ hx hy => ⟨hx,hy⟩,?_,?_⟩
  · have hp := p.size
    have hq := q.size
    simp only [J,Fintype.card_option,Fintype.card_sum]
    omega
  · rintro (_|t)
    · rename_i v
      rcases v with _|j
      · exact Nat.lt_succ_self _
      cases j with
      | inl j => exact lt_of_lt_of_le (p.low (.inl j)) (by omega)
      | inr j => exact lt_of_lt_of_le (q.low (.inl j)) (by omega)
    · exact Nat.succ_pos _
  · rintro (_|j) k
    · cases k
      · exact (rl p.root).symm ▸ (show Sum.elim p.rank (fun _ => 0) p.root <
          p.height + q.height from lt_of_lt_of_le (p.low _) (by omega))
      · exact (rr q.root).symm ▸ (show Sum.elim q.rank (fun _ => 0) q.root <
          p.height + q.height from lt_of_lt_of_le (q.low _) (by omega))
    · cases j with
      | inl j => exact lt_of_eq_of_lt (rl _) (p.down j k)
      | inr j => exact lt_of_eq_of_lt (rr _) (q.down j k)
  · rintro (_|j)
    · exact fun _ _ _ _ h g => ⟨h.1,g.2⟩
    · cases j with
      | inl j => exact p.rect j
      | inr j => exact q.rect j
  · rintro (_|j) a b h
    · rcases split a b h.1 h.2 with ⟨x,y⟩|⟨x,y⟩
      · exact ⟨false,(bl p.root).symm ▸ p.allPairs a b x y⟩
      · exact ⟨true,(br q.root).symm ▸ q.allPairs a b x y⟩
    · cases j with
      | inl j =>
        obtain ⟨k,hk⟩ := p.step j a b h
        exact ⟨k,(bl (p.child j k)).symm ▸ hk⟩
      | inr j =>
        obtain ⟨k,hk⟩ := q.step j a b h
        exact ⟨k,(br (q.child j k)).symm ▸ hk⟩
  · rintro (_|j)
    · exact .inl rfl
    · right
      cases j with
      | inl j =>
        rcases p.incoming j with h|⟨i,k,h⟩
        · exact ⟨none,false,congrArg left h.symm⟩
        · exact ⟨inL i,k,congrArg left h⟩
      | inr j =>
        rcases q.incoming j with h|⟨i,k,h⟩
        · exact ⟨none,true,congrArg right h.symm⟩
        · exact ⟨inR i,k,congrArg right h⟩


lemma Route.part (h : Route term X Y n) : Nonempty (Part term X Y n) := by
  induction h with
  | leaf k valid => exact ⟨Part.leaf k valid⟩
  | rows _ _ split hl hr =>
    obtain ⟨l⟩ := hl
    obtain ⟨r⟩ := hr
    exact ⟨Part.join l r (fun a _ x y =>
      (split a x).imp (fun v => ⟨v,y⟩) (fun v => ⟨v,y⟩))⟩
  | cols _ _ split hl hr =>
    obtain ⟨l⟩ := hl
    obtain ⟨r⟩ := hr
    exact ⟨Part.join l r (fun _ b x y =>
      (split b y).imp (fun v => ⟨x,v⟩) (fun v => ⟨x,v⟩))⟩

def Required (term : K → A → B → Prop) :=
  ∀ k, ∃ a b, ∀ s, term s a b → s = k

variable (p : Part term (fun _ => True) (fun _ => True) n)

lemma Part.allIncoming (needed : Required term) (v : p.J ⊕ K) :
    v = p.root ∨ ∃ j h, p.child j h = v := by
  cases v with
  | inl j => exact p.incoming j
  | inr k =>
    obtain ⟨a,b,unique⟩ := needed k
    suffices ∀ w, Sum.elim p.box term w a b → w = p.root ∨ (∃ j h, p.child j h = w) →
        Sum.inr k = p.root ∨ ∃ j h, p.child j h = .inr k from
      this p.root (p.allPairs a b trivial trivial) (.inl rfl)
    intro w
    induction w using (measure (Sum.elim p.rank (fun _ : K => 0))).wf.induction with
    | h w ih =>
      intro mem inc
      cases w with
      | inr s =>
        have eq := unique s mem
        subst s
        exact inc
      | inl j =>
        obtain ⟨d,hd⟩ := p.step j _ _ mem
        exact ih _ (p.down j d) hd (.inr ⟨j,d,rfl⟩)

def Part.graph (needed : Required term) (rect : ∀ k, rectangle (term k)) :
    Cover A B p.J K where
  root := p.root
  child := p.child
  rank := Sum.elim p.rank (fun _ => 0)
  down := p.down
  incoming := p.allIncoming needed
  mem := Sum.elim p.box term
  allPairs := fun a b => p.allPairs a b trivial trivial
  step := p.step
  cross := fun k a b c d h g => rect k c d a b g h

variable {I : Type} {odd : Bool}

theorem required : Required (Five.term (I := I) odd) := by
  intro k
  let a := (k.1,k.2.val.2)
  let b : Tables I := fun _ => test odd k.2.val.1 k.2.val.2 true
  refine ⟨a,b,?_⟩
  intro s h
  have lab : s.2.val.1 = k.2.val.1 :=
    own _ _ _ _ ((sound odd s).2 a b h)
  apply Prod.ext h.1.1.symm
  apply Subtype.ext
  apply Prod.ext lab
  have eq := h.1.2.symm
  rw [lab] at eq
  exact eq.trans (Finset.mem_filter.mp k.2.property).2

/-- Cost plus one avoids subtraction. This is exactly the ranked model
used for both lower bounds. -/
def Achieves (I : Type) (odd : Bool) (costPlusOne : Nat) :=
  ∃ (J T : Type) (_ : Fintype J) (_ : Fintype T)
      (G : Graph I J T) (label : T → Clause),
    Valid G odd label ∧ (∀ v, rectangle (G.mem v)) ∧
    Fintype.card (J ⊕ T) + 1 = costPlusOne

theorem construct [Fintype I] [Nonempty I] (odd : Bool) :
    Achieves I odd ((refs odd + 32) * Fintype.card I) := by
  obtain ⟨route,card⟩ := routes (I := I) odd
  obtain ⟨p⟩ := route.part
  letI := p.finite
  have recs (k : Name I odd) : rectangle (Five.term odd k) := (sound odd k).1
  refine ⟨p.J,Name I odd,inferInstance,inferInstance,p.graph required recs,
    fun k => k.2.val.1,fun k => (sound odd k).2,?_,?_⟩
  · rintro (j|k)
    · exact p.rect j
    · exact recs k
  · rw [Fintype.card_sum,card,Nat.add_mul]
    have h := p.size
    omega

theorem optimum (I : Type) [Fintype I] [Nonempty I] (odd : Bool) :
    IsLeast {n | Achieves I odd n} ((if odd then 64 else 65) * Fintype.card I) := by
  constructor
  · cases odd <;> exact construct _
  · rintro n ⟨J,T,fj,ft,G,label,ok,rect,rfl⟩
    cases odd
    · exact evenBound ok (fun w => rect w)
    · exact oddBound ok

#print axioms Five.optimum
end Five
