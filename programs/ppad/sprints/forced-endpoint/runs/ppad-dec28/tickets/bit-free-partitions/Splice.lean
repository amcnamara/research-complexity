import Std

/- One possible occurrence of a DAG gate is described by a one-hole
   context of the unfolded circuit. Contexts at the same gate can differ. -/
namespace TraceCut

abbrev Bits (I : Type) := I → Bool
abbrev Sites (I : Type) := I → Prop

inductive Form (I : Type) where
  | unit : Form I
  | zero : Form I
  | lit : I → Bool → Form I
  | mul : Form I → Form I → Form I
  | add : Form I → Form I → Form I

variable {I : Type}

def holds (x : Bits I) : Form I → Prop
  | .unit => True
  | .zero => False
  | .lit i b => x i = b
  | .mul f g => holds x f ∧ holds x g
  | .add f g => holds x f ∨ holds x g

def scope : Form I → Sites I
  | .unit | .zero => fun _ => False
  | .lit i _ => fun j => i = j
  | .mul f g | .add f g => fun j => scope f j ∨ scope g j

theorem keepInside {x y : Bits I} (f : Form I)
    (h : ∀ i, scope f i → x i = y i) (hx : holds x f) : holds y f := by
  induction f with
  | unit => trivial
  | zero => exact hx
  | lit i b => exact (h i rfl).symm.trans hx
  | mul p q l r =>
    exact ⟨l (fun i hi => h i (.inl hi)) hx.1, r (fun i hi => h i (.inr hi)) hx.2⟩
  | add p q l r =>
    rcases hx with hl | hr
    · exact .inl (l (fun i hi => h i (.inl hi)) hl)
    · exact .inr (r (fun i hi => h i (.inr hi)) hr)

/-- Sites used by the actual chosen accepting trace. -/
inductive Reads (x : Bits I) : Form I → Sites I → Prop where
  | unit : Reads x .unit (fun _ => False)
  | lit (i : I) (b : Bool) : x i = b → Reads x (.lit i b) (fun j => i = j)
  | mul {p q : Form I} {s t : Sites I} :
      Reads x p s → Reads x q t → Reads x (.mul p q) (fun i => s i ∨ t i)
  | left {p q : Form I} {s : Sites I} : Reads x p s → Reads x (.add p q) s
  | right {p q : Form I} {s : Sites I} : Reads x q s → Reads x (.add p q) s

theorem keepOutside {x y : Bits I} {f : Form I} {s : Sites I}
    (r : Reads x f s) (h : ∀ i, s i → x i = y i) : holds y f := by
  induction r with
  | unit => trivial
  | lit i b e => exact (h i rfl).symm.trans e
  | mul _ _ l r =>
    exact ⟨l (fun i hi => h i (.inl hi)), r (fun i hi => h i (.inr hi))⟩
  | left _ l => exact .inl (l h)
  | right _ r => exact .inr (r h)

inductive Context (I : Type) where
  | hole : Context I
  | mulL : Context I → Form I → Context I
  | mulR : Form I → Context I → Context I
  | addL : Context I → Form I → Context I
  | addR : Form I → Context I → Context I

def plug (g : Form I) : Context I → Form I
  | .hole => g
  | .mulL c q => .mul (plug g c) q
  | .mulR p c => .mul p (plug g c)
  | .addL c q => .add (plug g c) q
  | .addR p c => .add p (plug g c)

def outside : Context I → Form I
  | .hole => .unit
  | .mulL c q => .mul (outside c) q
  | .mulR p c => .mul p (outside c)
  | .addL c _ | .addR _ c => outside c

theorem rebuild (x : Bits I) (g : Form I) (c : Context I)
    (hg : holds x g) (hc : holds x (outside c)) : holds x (plug g c) := by
  induction c with
  | hole => exact hg
  | mulL c q ih => exact ⟨ih hc.1, hc.2⟩
  | mulR p c ih => exact ⟨hc.1, ih hc.2⟩
  | addL c q ih => exact .inl (ih hc)
  | addR p c ih => exact .inr (ih hc)

/-- A dictionary records the values on a superset of the overlap. It need
    not describe which occurrence was reached, or how often it was reused. -/
def hit (root g : Form I) (B H : Sites I) (v x : Bits I) : Prop :=
  holds x g ∧ (∀ i, H i → x i = v i) ∧
    ∃ c s, plug g c = root ∧ Reads x (outside c) s ∧ ∀ i, s i → B i → H i

variable (B H : Sites I) [DecidablePred B]

def splice (x y : Bits I) : Bits I := fun i => if B i then x i else y i

theorem sound {root g : Form I} {v x y : Bits I}
    (inside : ∀ i, scope g i → B i)
    (hx : hit root g B H v x) (hy : hit root g B H v y) :
    holds (splice B x y) root := by
  obtain ⟨hg, px, _⟩ := hx
  obtain ⟨_, py, c, s, eq, reads, same⟩ := hy
  rw [← eq]
  apply rebuild
  · apply keepInside g _ hg
    intro i hi
    simp [splice, inside i hi]
  · apply keepOutside reads
    intro i hi
    by_cases h : B i
    · simp only [splice, if_pos h]
      exact (py i (same i hi h)).trans (px i (same i hi h)).symm
    · simp [splice, h]

theorem forcedZero {root g : Form I} {v : Bits I} {i j : I}
    (inside : ∀ k, scope g k → B k) (hi : B i) (hj : ¬B j)
    (edge : ∀ z, holds z root → z i = false ∨ z j = false) :
    (∀ x, hit root g B H v x → x i = false) ∨
    (∀ x, hit root g B H v x → x j = false) := by
  by_cases all : ∀ x, hit root g B H v x → x i = false
  · exact .inl all
  apply Or.inr
  intro y hy
  apply Classical.byContradiction
  intro ny
  apply all
  intro x hx
  have e := edge _ (sound B H inside hx hy)
  simp [splice, hi, hj, ny] at e
  exact e
/- Negative-only traces after a replacement of the leaves. -/
def negative : Form I → Prop
  | .unit | .zero => True
  | .lit _ b => b = false
  | .mul f g | .add f g => negative f ∧ negative g

variable [DecidableEq I]
def pair (i j : I) : Bits I := fun k => decide (k = i ∨ k = j)

theorem readsEnd {x : Bits I} {f : Form I} {s : Sites I}
    (i j : I) (r : Reads x f s) (neg : negative f)
    (miss : ¬ holds (pair i j) f) :
    (s i ∧ x i = false) ∨ (s j ∧ x j = false) := by
  induction r with
  | unit => exact False.elim (miss trivial)
  | lit k b e =>
    have hb : b = false := neg
    have hk : k = i ∨ k = j := by
      apply Classical.byContradiction
      exact fun h => miss (by simp [holds, pair, hb, h])
    rcases hk with rfl | rfl
    · exact .inl ⟨rfl, e.trans hb⟩
    · exact .inr ⟨rfl, e.trans hb⟩
  | @mul first _ _ _ _ _ l r =>
    by_cases p : holds (pair i j) first
    · rcases r neg.2 (fun q => miss ⟨p, q⟩) with ⟨hs, h⟩ | ⟨hs, h⟩
      · exact .inl ⟨.inr hs, h⟩
      · exact .inr ⟨.inr hs, h⟩
    · rcases l neg.1 p with ⟨hs, h⟩ | ⟨hs, h⟩
      · exact .inl ⟨.inl hs, h⟩
      · exact .inr ⟨.inl hs, h⟩
  | left _ l => exact l neg.1 (fun h => miss (.inl h))
  | right _ r => exact r neg.2 (fun h => miss (.inr h))

theorem bothSides {x : Bits I} {g : Form I} {c : Context I}
    {s t : Sites I} {z u w : I}
    (inner : Reads x g s) (outer : Reads x (outside c) t)
    (ng : negative g) (nc : negative (outside c))
    (insideRejects : ¬ holds (pair z u) g)
    (insideAccepts : holds (pair z w) g)
    (rootRejects : ¬ holds (pair z w) (plug g c))
    (hu : x u = true) (hw : x w = true) : s z ∧ t z ∧ x z = false := by
  have outsideRejects : ¬ holds (pair z w) (outside c) :=
    fun e => rootRejects (rebuild _ _ _ insideAccepts e)
  rcases readsEnd z u inner ng insideRejects with ⟨zs, hz⟩ | ⟨_, bad⟩
  · rcases readsEnd z w outer nc outsideRejects with ⟨zt, _⟩ | ⟨_, bad⟩
    · exact ⟨zs, zt, hz⟩
    · simp [hw] at bad
  · simp [hu] at bad

end TraceCut

#print axioms TraceCut.sound
#print axioms TraceCut.forcedZero
#print axioms TraceCut.bothSides

/- Downward version of the semantic multilinearity argument of Jukna,
   arXiv:2207.08701v3, Lemmas 6 and 7. An arbitrary supporting set suffices. -/
namespace TraceCut

variable {I : Type}

def supports (p : Form I) (s : Sites I) : Prop :=
  ∀ x y : Bits I, (∀ i, s i → x i = y i) → holds x p → holds y p

def apart (s t : Sites I) : Prop := ∀ i, s i → t i → False

inductive Semantic : Form I → Prop where
  | unit : Semantic .unit
  | zero : Semantic .zero
  | lit (i : I) (b : Bool) : Semantic (.lit i b)
  | add {p q : Form I} : Semantic p → Semantic q → Semantic (.add p q)
  | mul {p q : Form I} {s t : Sites I} :
      Semantic p → Semantic q → supports p s → supports q t → apart s t → Semantic (.mul p q)

def erasePositive : Form I → Form I
  | .zero => .zero
  | .unit => .unit
  | .lit _ true => .unit
  | .lit i false => .lit i false
  | .add p q => .add (erasePositive p) (erasePositive q)
  | .mul p q => .mul (erasePositive p) (erasePositive q)

theorem upwardWitness {p : Form I} (hp : Semantic p) (x : Bits I)
    (hx : holds x (erasePositive p)) :
    ∃ y : Bits I, (∀ i, x i = true → y i = true) ∧ holds y p := by
  classical
  induction hp with
  | unit => exact ⟨x, fun _ e => e, trivial⟩
  | zero => exact False.elim hx
  | lit i b =>
    cases b
    · exact ⟨x, fun _ e => e, hx⟩
    · exact ⟨fun _ => true, fun _ _ => rfl, rfl⟩
  | add _ _ l r =>
    rcases hx with hl | hr
    · obtain ⟨y, e, h⟩ := l hl
      exact ⟨y, e, .inl h⟩
    · obtain ⟨y, e, h⟩ := r hr
      exact ⟨y, e, .inr h⟩
  | @mul p q s t _ _ sp sq dis l r =>
    obtain ⟨y, ey, hy⟩ := l hx.1
    obtain ⟨z, ez, hz⟩ := r hx.2
    refine ⟨splice s y z, ?_, sp y _ ?_ hy, sq z _ ?_ hz⟩
    · intro i hi
      simp [splice, ey i hi, ez i hi]
    · intro i hi
      simp [splice, hi]
    · intro i hi
      have hn : ¬ s i := fun e => dis i e hi
      simp [splice, hn]

/-- A chosen negative trace with disjoint sets of reads at every AND. -/
inductive Single (x : Bits I) : Form I → Sites I → Prop where
  | unit : Single x .unit (fun _ => False)
  | lit (i : I) : x i = false → Single x (.lit i false) (fun j => i = j)
  | mul {p q : Form I} {s t : Sites I} :
      Single x p s → Single x q t → apart s t → Single x (.mul p q) (fun i => s i ∨ t i)
  | left {p q : Form I} {s : Sites I} : Single x p s → Single x (.add p q) s
  | right {p q : Form I} {s : Sites I} : Single x q s → Single x (.add p q) s

theorem Single.trace {x : Bits I} {p : Form I} {s : Sites I}
    (a : Single x p s) : Reads x p s := by
  induction a with
  | unit => exact .unit
  | lit i h => exact .lit i false h
  | mul _ _ _ l r => exact .mul l r
  | left _ l => exact .left l
  | right _ r => exact .right r

theorem restrictTrace {x : Bits I} {p : Form I} {s U : Sites I} [DecidablePred U]
    (a : Single (splice U x (fun _ => true)) p s) :
    Single x p s ∧ (∀ i, s i → U i) := by
  induction a with
  | unit => exact ⟨.unit, fun _ e => False.elim e⟩
  | lit i h =>
    have hi : U i := by
      apply Classical.byContradiction
      intro hn
      simp [splice, hn] at h
    exact ⟨.lit i (by simpa [splice, hi] using h), fun _ e => e ▸ hi⟩
  | mul _ _ dis l r =>
    exact ⟨.mul l.1 r.1 dis, fun i h => h.elim (l.2 i) (r.2 i)⟩
  | left _ l => exact ⟨.left l.1, l.2⟩
  | right _ r => exact ⟨.right r.1, r.2⟩

theorem singleTrace {p : Form I} (hp : Semantic p) (x : Bits I) (hx : holds x p) :
    ∃ s, Single x (erasePositive p) s := by
  classical
  induction hp generalizing x with
  | unit => exact ⟨_, .unit⟩
  | zero => exact False.elim hx
  | lit i b =>
    cases b
    · exact ⟨_, .lit i hx⟩
    · exact ⟨_, .unit⟩
  | add _ _ l r =>
    rcases hx with hl | hr
    · obtain ⟨s, e⟩ := l x hl
      exact ⟨s, .left e⟩
    · obtain ⟨s, e⟩ := r x hr
      exact ⟨s, .right e⟩
  | @mul p q s t _ _ sp sq dis l r =>
    obtain ⟨_, a⟩ := l (splice s x (fun _ => true))
      (sp x _ (fun i h => by simp [splice, h]) hx.1)
    obtain ⟨_, b⟩ := r (splice t x (fun _ => true))
      (sq x _ (fun i h => by simp [splice, h]) hx.2)
    obtain ⟨al, asub⟩ := restrictTrace a
    obtain ⟨br, bsub⟩ := restrictTrace b
    exact ⟨_, .mul al br (fun i ha hb => dis i (asub i ha) (bsub i hb))⟩

end TraceCut

#print axioms TraceCut.upwardWitness
#print axioms TraceCut.Single.trace
#print axioms TraceCut.singleTrace
