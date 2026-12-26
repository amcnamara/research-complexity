import Std

/-! Partial signed assignments with a guard-dependent local success condition.
    Adapted from sn-bipartite/Pairs.lean at 21e4134853ff220859d9bb89e6c5089adfaff0f1.
    No hypothesis of simultaneous coverage is made. -/
namespace RandomPairs

variable {I : Type}
abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop
abbrev Vec (I : Type) := I → Bit I
abbrev Graph (I : Type) := I → I → Prop
def sub (x y : Word I) := ∀ k, x k → y k
def mono (a : Bit I) := ∀ ⦃x y⦄, sub x y → a x → a y
def up (x : Word I) (i : I) : Word I := fun k => x k ∨ k = i
def down (x : Word I) (i : I) : Word I := fun k => x k ∧ k ≠ i
def add (x : Word I) (i j : I) : Word I := fun k => x k ∨ k = i ∨ k = j
def cut (x : Word I) (i j : I) : Word I := fun k => x k ∧ k ≠ i ∧ k ≠ j

structure Source (I : Type) where
  a : Bit I
  d : Bit I
  g : Bit I
  ma : mono a
  md : mono d
  mg : mono g
  mf : mono (fun x => a x ∨ (d x ∧ ¬g x))

variable (s : Source I)
def pivot (x : Word I) := ¬s.a x ∧ s.d x
open Classical in
def image (t : Vec I) (x : Word I) (i j : I) : Word I :=
  fun k => if k = i ∨ k = j then ¬t k x else x k
theorem comparable {x y : Word I} (px : pivot s x) (py : pivot s y) (xy : sub x y) :
    s.g x ↔ s.g y :=
  ⟨s.mg xy, fun gy => Classical.byContradiction fun off =>
    (s.mf xy (.inr ⟨px.2, off⟩)).elim py.1 (fun z => z.2 gy)⟩

-- A signed label is written with its receiving endpoint first.
-- r i j k l represents an assignment of edge {i,j}, label {k,l}, to i.
abbrev Requests (I : Type) := I → I → I → I → Prop

structure Plan (I : Type) where
  edge : Graph I
  active : Word I
  endpoints : ∀ ⦃i j⦄, edge i j → active i ∧ active j ∧ i ≠ j
  symm : ∀ ⦃i j⦄, edge i j → edge j i
  plus : Requests I
  minus : Requests I
  safe : ∀ ⦃i j k l m⦄, plus i j k l → minus i k j m →
    k ≠ j → k ≠ m → l ≠ j → l ≠ m → False

variable (p : Plan I) {i j : I} {x : Word I}

def wins (r : Requests I) (i j : I) (y : Word I) :=
  ∀ k, y k → ∃ l, y l ∧ r i j k l

-- Formula (2) on the active positions. Values elsewhere do not enter a pair image.
def aux (i : I) (x : Word I) :=
  ∃ j, p.edge i j ∧ s.a (add x i j) ∧
    ∀ k, cut p.active i j k → s.d (cut x i k) ∨
      ∃ l, cut p.active i j l ∧ p.plus i j k l ∧ x l

def signals : Vec I :=
  fun i x => s.a (up x i) ∨ (s.d (down x i) ∧ aux s p i x)

theorem signalsMono (i : I) : mono (signals s p i) := by
  intro x y xy h
  rcases h with ha | ⟨hd, j, e, a, h⟩
  · exact .inl (s.ma (fun _ t => t.imp (xy _) id) ha)
  · refine .inr ⟨s.md (fun _ t => ⟨xy _ t.1, t.2⟩) hd, j, e,
      s.ma (fun _ t => t.imp (xy _) id) a, ?_⟩
    intro k hk
    rcases h k hk with d | ⟨l,hl,win,xl⟩
    · exact .inl (s.md (fun _ t => ⟨xy _ t.1, t.2⟩) d)
    · exact .inr ⟨l,hl,win,xy _ xl⟩

theorem addSwap (x : Word I) (i j : I) : add x i j = add x j i := by
  funext k
  exact propext (or_congr Iff.rfl (or_comm))

theorem cutSwap (x : Word I) (i j : I) : cut x i j = cut x j i := by
  funext k
  exact propext (and_congr Iff.rfl (and_comm))

theorem keepsD (px : pivot s x) (h : signals s p i x) : s.d (down x i) := by
  rcases h with ha | h
  · have off : ¬x i := fun xi =>
      px.1 (s.ma (fun _ t => t.elim id (fun e => e.symm ▸ xi)) ha)
    exact s.md (fun _ t => ⟨t, fun e => off (e ▸ t)⟩) px.2
  · exact h.1

-- An illegal double insertion forces a one on a winning endpoint.
theorem blockAdd (px : pivot s x) (e : p.edge i j) (ni : ¬x i) (nj : ¬x j)
    (ha : s.a (add x i j)) (win : wins p.plus i j (fun k => p.active k ∧ x k)) :
    signals s p i x := by
  refine .inr ⟨s.md (fun _ t => ⟨t, fun eq => ni (eq ▸ t)⟩) px.2, j, e, ha, ?_⟩
  intro k hk
  by_cases xk : x k
  · obtain ⟨l,⟨al,xl⟩,r⟩ := win k ⟨hk.1,xk⟩
    exact .inr ⟨l, ⟨al, fun h => ni (h ▸ xl), fun h => nj (h ▸ xl)⟩, r, xl⟩
  · exact .inl (s.md (fun _ t => ⟨t, fun h => ni (h ▸ t), fun h => xk (h ▸ t)⟩) px.2)

def covered (r : Requests I) (i j : I) (y : Word I) :=
  wins r i j y ∨ wins r j i y

def addOK (i j : I) (x : Word I) :=
  ¬x i → ¬x j → covered p.plus i j (fun k => p.active k ∧ x k)

def cutOK (i j : I) (x : Word I) :=
  x i → x j → covered p.minus i j (fun k => p.active k ∧ ¬x k)

theorem jointAdd (px : pivot s x) (e : p.edge i j) (ok : addOK p i j x)
    (ha : s.a (add x i j)) :
    signals s p i x ∨ signals s p j x := by
  by_cases xi : x i
  · exact .inr (.inl (s.ma (fun _ t => t.elim Or.inl
      (fun o => o.elim (fun h => .inl (h.symm ▸ xi)) Or.inr)) ha))
  by_cases xj : x j
  · exact .inl (.inl (s.ma (fun _ t => t.elim Or.inl
      (fun o => o.elim Or.inr (fun h => .inl (h.symm ▸ xj)))) ha))
  rcases ok xi xj with h | h
  · exact .inl (blockAdd s p px e xi xj ha h)
  · rw [addSwap] at ha
    exact .inr (blockAdd s p px (p.symm e) xj xi ha h)

-- A negative winner can only signal one if deleting the pair preserves D.
theorem blockCut {k : I} (px : pivot s x) (e : p.edge i k) (xi : x i) (xk : x k)
    (win : wins p.minus i k (fun j => p.active j ∧ ¬x j)) (hi : signals s p i x) :
    s.d (cut x i k) := by
  rcases hi with a | ⟨_,j,f,ha,allK⟩
  · exact (px.1 (s.ma (fun _ t => t.elim id (fun h => h.symm ▸ xi)) a)).elim
  have nj : ¬x j := fun xj => px.1 (s.ma (fun _ t => t.elim id
    (fun o => o.elim (fun h => h.symm ▸ xi) (fun h => h.symm ▸ xj))) ha)
  have kj : k ≠ j := fun h => nj (h ▸ xk)
  obtain ⟨m,⟨_,nm⟩,neg⟩ := win j ⟨(p.endpoints f).2.1,nj⟩
  rcases allK k ⟨(p.endpoints e).2.1, Ne.symm (p.endpoints e).2.2, kj⟩
      with ok | ⟨l,_,pos,xl⟩
  · exact ok
  · exact (p.safe pos neg kj (fun h => nm (h ▸ xk))
      (fun h => nj (h ▸ xl)) (fun h => nm (h ▸ xl))).elim

theorem jointCut (px : pivot s x) (e : p.edge i j) (ok : cutOK p i j x)
    (hi : signals s p i x) (hj : signals s p j x) : s.d (cut x i j) := by
  by_cases xi : x i
  · by_cases xj : x j
    · rcases ok xi xj with h | h
      · exact blockCut s p px e xi xj h hi
      · rw [cutSwap]
        exact blockCut s p px (p.symm e) xj xi h hj
    · exact s.md (fun _ t => ⟨t.1, t.2, fun h => xj (h ▸ t.1)⟩) (keepsD s p px hi)
  · exact s.md (fun _ t => ⟨t.1, fun h => xi (h ▸ t.1), t.2⟩) (keepsD s p px hj)

theorem atPivot (e : p.edge i j) (px : pivot s x)
    (lo : ¬s.g x → addOK p i j x) (hi : s.g x → cutOK p i j x) :
    s.g (image (signals s p) x i j) ↔ s.g x := by
  classical
  let t := signals s p
  have stay (k) (xk : x k) (ki : k = i → ¬t i x) (kj : k = j → ¬t j x) :
      x k ∧ image t x i j k := by
    refine ⟨xk, ?_⟩
    simp only [image]
    split
    · next pair =>
        rcases pair with h | h <;> subst k
        · exact ki rfl
        · exact kj rfl
    · exact xk
  have enter (k) (hk : x k ∨ image t x i j k) :
      x k ∨ (k = i ∧ ¬t i x) ∨ (k = j ∧ ¬t j x) := by
    rcases hk with h | h
    · exact .inl h
    · simp only [image] at h
      split at h
      · next pair =>
          rcases pair with q | q <;> subst k
          · exact .inr (.inl ⟨rfl,h⟩)
          · exact .inr (.inr ⟨rfl,h⟩)
      · exact .inl h
  have lower (ok : cutOK p i j x) : s.d (fun k => x k ∧ image t x i j k) := by
    by_cases hi : t i x
    · by_cases hj : t j x
      · exact s.md (fun k h => stay k h.1 (fun a => (h.2.1 a).elim)
          (fun a => (h.2.2 a).elim)) (jointCut s p px e ok hi hj)
      · exact s.md (fun k h => stay k h.1 (fun a => (h.2 a).elim)
          (fun _ => hj)) (keepsD s p px hi)
    · by_cases hj : t j x
      · exact s.md (fun k h => stay k h.1 (fun _ => hi)
          (fun a => (h.2 a).elim)) (keepsD s p px hj)
      · exact s.md (fun k h => stay k h (fun _ => hi) (fun _ => hj)) px.2
  have upper (ok : addOK p i j x) : ¬s.a (fun k => x k ∨ image t x i j k) := by
    intro hit
    have both := jointAdd s p px e ok (s.ma (fun k h =>
      (enter k h).imp id (fun o => o.imp And.left And.left)) hit)
    have first : t i x := by
      rcases both with hi | hj
      · exact hi
      · refine .inl (s.ma ?_ hit)
        intro k h
        rcases enter k h with hx | hi | hn
        · exact .inl hx
        · exact .inr hi.1
        · exact (hn.2 hj).elim
    have second : t j x := by
      refine .inl (s.ma ?_ hit)
      intro k h
      rcases enter k h with hx | hn | hj
      · exact .inl hx
      · exact (hn.2 first).elim
      · exact .inr hj.1
    apply px.1
    refine s.ma ?_ hit
    intro k h
    rcases enter k h with hx | hi | hj
    · exact hx
    · exact (hi.2 first).elim
    · exact (hj.2 second).elim

  constructor
  · intro gy
    apply Classical.byContradiction
    intro off
    have pu : pivot s (fun k => x k ∨ image t x i j k) :=
      ⟨upper (lo off), s.md (fun _ h => .inl h) px.2⟩
    exact off ((comparable s px pu (fun _ h => .inl h)).mpr
      (s.mg (fun _ h => .inr h) gy))
  · intro gx
    have pd : pivot s (fun k => x k ∧ image t x i j k) :=
      ⟨fun a => px.1 (s.ma (fun _ h => h.1) a), lower (hi gx)⟩
    exact s.mg (fun _ h => h.2) ((comparable s pd px (fun _ h => h.1)).mpr gx)

-- More positive assignments may turn on, with the same graph and active set.
theorem nested (r : Plan I) (ea : p.active = r.active) (ee : p.edge = r.edge)
    (more : ∀ i j k l, p.plus i j k l → r.plus i j k l) :
    signals s p i x → signals s r i x := by
  rintro (a | ⟨d,j,e,a,h⟩)
  · exact .inl a
  · refine .inr ⟨d,j,ee ▸ e,a,?_⟩
    intro k hk
    rw [←ea] at hk ⊢
    rcases h k hk with ok | ⟨l,hl,win,xl⟩
    · exact .inl ok
    · exact .inr ⟨l,hl,more i j k l win,xl⟩

open Classical in
theorem gatedMono (r : Plan I) (ea : p.active = r.active) (ee : p.edge = r.edge)
    (more : ∀ i j k l, p.plus i j k l → r.plus i j k l) (b : Bit I) (mb : mono b) (i : I) :
    mono (fun y => if b y then signals s r i y else signals s p i y) := by
  intro x y xy h
  by_cases onY : b y
  · rw [if_pos onY]
    apply signalsMono s r i xy
    split at h
    · exact h
    · exact nested s p r ea ee more h
  · rw [if_neg onY]
    rw [if_neg (fun bx => onY (mb xy bx))] at h
    exact signalsMono s p i xy h

#print axioms signalsMono
#print axioms atPivot
#print axioms gatedMono

end RandomPairs
