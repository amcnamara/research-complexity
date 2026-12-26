import Std

/- Indexed masks and the two formal reply implications from compose.md.
   The indices need not be finite for these semantic statements.
   Size and monotone implementation of the combiners are separate. -/
namespace BandTree
abbrev W (I : Type) := I → Prop
variable {I : Type}
def sub (x y : W I) := ∀ i, x i → y i
def join (x y : W I) : W I := fun i => x i ∨ y i
def drop (x y : W I) : W I := fun i => x i ∧ ¬ y i
def misses (d x : W I) := ∀ i, x i → ¬ d i
def mono (g : W I → Prop) := ∀ ⦃x y⦄, sub x y → g x → g y
def sw (G A B : W I → Prop) (x : W I) := A x ∨ (B x ∧ ¬ G x)

structure Piece (I : Type) where
  P : Type
  Q : Type
  ins : P → W I
  del : Q → W I
  run : W I → (P → Prop) → (Q → Prop) → Prop

structure Good (g : W I → Prop) (t : Piece I) : Prop where
  pass : ∀ x a b, (∀ u, g (join x (t.ins u)) → a u) →
    (∀ d, misses (t.del d) x → b d) → t.run x a b
  fail : ∀ x a b, (∀ u, sub (t.ins u) x → ¬a u) →
    (∀ d, ¬g (drop x (t.del d)) → ¬b d) → ¬t.run x a b

variable {H J G A B : W I → Prop} {s t : Piece I}

theorem applyRoot (ok : Good G t) (ord : ∀ x, A x → B x)
    (ma : mono A) (mb : mono B) (m : mono (sw G A B)) (x : W I) :
    t.run x (fun u => A (join x (t.ins u))) (fun d => B (drop x (t.del d))) ↔
      sw G A B x := by
  constructor
  · intro out
    apply Classical.byContradiction
    intro bad
    refine ok.fail x _ _ ?_ ?_ out
    · intro u hu yes
      apply bad
      exact Or.inl (ma (fun i h => h.elim id (hu i)) yes)
    · intro d hd yes
      apply bad
      exact m (fun _ h => h.1) (Or.inr ⟨yes, hd⟩)
  · intro yes
    apply ok.pass
    · intro u hu
      have up : sw G A B (join x (t.ins u)) := m (fun _ h => Or.inl h) yes
      exact up.elim id (fun h => False.elim (h.2 hu))
    · intro d hd
      exact mb (fun i h => ⟨h, hd i h⟩) (yes.elim (ord x) And.left)

def either (s t : Piece I) : Piece I where
  P := s.P ⊕ t.P
  Q := s.Q × t.Q
  ins := Sum.elim s.ins t.ins
  del := fun d => join (s.del d.1) (t.del d.2)
  run := fun x a b => t.run x (fun u => a (.inr u))
    (fun d => s.run x (fun v => a (.inl v)) (fun e => b (e,d)))

theorem eitherGood (hs : Good H s) (ht : Good J t)
    (mh : mono H) (mj : mono J) :
    Good (fun x => H x ∨ J x) (either s t) where
  pass := by
    intro x a b ha hb
    apply ht.pass
    · exact fun u hj => ha (.inr u) (.inr hj)
    · intro d hd
      apply hs.pass
      · exact fun v hh => ha (.inl v) (.inl hh)
      · intro e he
        exact hb (e,d) (fun i hi h => h.elim (he i hi) (hd i hi))
  fail := by
    intro x a b ha hb
    apply ht.fail
    · exact fun u => ha (.inr u)
    · intro d hd
      apply hs.fail
      · exact fun v => ha (.inl v)
      · intro e he
        apply hb (e,d)
        rintro (hh|hj)
        · apply he
          exact mh (fun i h => ⟨h.1, fun h' => h.2 (Or.inl h')⟩) hh
        · apply hd
          exact mj (fun i h => ⟨h.1, fun h' => h.2 (Or.inr h')⟩) hj

def both (s t : Piece I) : Piece I where
  P := s.P × t.P
  Q := s.Q ⊕ t.Q
  ins := fun u => join (s.ins u.1) (t.ins u.2)
  del := Sum.elim s.del t.del
  run := fun x a b => t.run x (fun u => s.run x (fun v => a (v,u))
    (fun e => b (.inl e))) (fun d => b (.inr d))

theorem bothGood (hs : Good H s) (ht : Good J t)
    (mh : mono H) (mj : mono J) :
    Good (fun x => H x ∧ J x) (both s t) where
  pass := by
    intro x a b ha hb
    apply ht.pass
    · intro u hj
      apply hs.pass
      · intro v hh
        apply ha (v,u)
        exact ⟨mh (fun i h => h.imp_right Or.inl) hh,
               mj (fun i h => h.imp_right Or.inr) hj⟩
      · exact fun e => hb (.inl e)
    · exact fun d => hb (.inr d)
  fail := by
    intro x a b ha hb
    apply ht.fail
    · intro u hu
      apply hs.fail
      · intro v hv
        exact ha (v,u) (fun i h => h.elim (hv i) (hu i))
      · exact fun e he => hb (.inl e) (fun h => he h.1)
    · exact fun d hd => hb (.inr d) (fun h => hd h.2)

#print axioms applyRoot
#print axioms eitherGood
#print axioms bothGood

/- Weighted rows. Use just the coverage condition. No numerical or
   distinctness assumptions are needed for the logic of the combiner. -/
structure Shape (I : Type) where
  Row : Type
  Col : Row → Type
  Port : (i : Row) → Col i → Type
  lab : (i : Row) → (j : Col i) → Port i j → I
  listed : (i : Row) → (Col i → Prop) → Prop
  patterns : ((i : Row) → Option (Col i)) → Prop

namespace Shape
variable (r : Shape I)
abbrev Pattern := (i : r.Row) → Option (r.Col i)
def occ (x : W I) (i : r.Row) (j : r.Col i) := ∃ k, x (r.lab i j k)
def full (x : W I) (i : r.Row) := ∀ j, r.occ x i j
def guard (x : W I) := ∃ i, r.full x i
def outside (x : W I) (i : r.Row) (t : r.Col i → Prop) :=
  ∀ j, ¬t j → r.occ x i j
def covers := ∀ x, ¬r.guard x → ∃ w, r.patterns w ∧
  (∀ i j, w i = some j → ¬r.occ x i j) ∧
  (∀ i, w i = none → ∃ t, r.listed i t ∧ r.outside x i t)

structure Fill where
  i : r.Row
  t : r.Col i → Prop
  listed : r.listed i t
  choose : (j : r.Col i) → t j → r.Port i j

def add : Option r.Fill → W I
  | none => fun _ => False
  | some a => fun k => ∃ j h, r.lab a.i j (a.choose j h) = k

def erase (w : r.Pattern) : W I :=
  fun k => ∃ i j p, w i = some j ∧ r.lab i j p = k

def test (x : W I) (a : Option r.Fill → Prop) (i : r.Row) :=
  ∃ t, ∃ e : r.listed i t, r.outside x i t ∧
    ∀ σ, a (some ⟨i,t,e,σ⟩)

def piece : Piece I where
  P := Option r.Fill
  Q := {w : r.Pattern // r.patterns w}
  ins := r.add
  del := fun w => r.erase w.val
  run := fun x a b => a none ∨ ∃ w, b w ∧ ∀ i, w.val i = none → r.test x a i

theorem good (cover : r.covers) : Good r.guard r.piece where
  pass := by
    intro x a b ha hb
    by_cases high : r.guard x
    · left
      apply ha none
      obtain ⟨i,h⟩ := high
      refine ⟨i,fun j => ?_⟩
      obtain ⟨k,hk⟩ := h j
      exact ⟨k,Or.inl hk⟩
    obtain ⟨w,hw,holes,skip⟩ := cover x high
    right
    refine ⟨⟨w,hw⟩,hb _ ?_,?_⟩
    · rintro k hx ⟨i,j,p,hw',eq⟩
      exact holes i j hw' ⟨p,eq.symm ▸ hx⟩
    · intro i hi
      obtain ⟨t,e,out⟩ := skip i hi
      refine ⟨t,e,out,fun σ => ha _ ?_⟩
      refine ⟨i,fun j => ?_⟩
      by_cases hj : t j
      · exact ⟨σ j hj,Or.inr ⟨j,hj,rfl⟩⟩
      · obtain ⟨p,hp⟩ := out j hj
        exact ⟨p,Or.inl hp⟩
  fail := by
    intro x a b ha hb hit
    rcases hit with hn | ⟨w,hw,tests⟩
    · exact ha none (fun _ h => False.elim h) hn
    apply hb w _ hw
    rintro ⟨i,h⟩
    have miss : w.val i = none := by
      cases e : w.val i with
      | none => rfl
      | some j =>
        obtain ⟨p,hp⟩ := h j
        exact False.elim (hp.2 ⟨i,j,p,e,rfl⟩)
    obtain ⟨t,e,_,all⟩ := tests i miss
    let σ : (j : r.Col i) → t j → r.Port i j :=
      fun j _ => Classical.choose (h j)
    apply ha (some ⟨i,t,e,σ⟩) _ (all σ)
    rintro k ⟨j,hj,eq⟩
    subst k
    exact (Classical.choose_spec (h j)).1

#print axioms good
end Shape
end BandTree
